# -*- coding: utf-8 -*-
"""后台任务串行队列：同一时刻只做一件，按优先级一件一件来。

为什么要它（用户 2026-11-29）
=============================

启动后有三件"不急但吃资源"的活：

===================  ==========================================  ==========
任务                 实际开销                                    入口
===================  ==========================================  ==========
详情页预热           导入 400~700ms（后台线程）+ 构造 300ms      ``app.py``
                     （主线程，挑空闲档口）                      + 列表页导入
YOLO 模型预热        torch 导入 + 载权重（常驻服务子进程，吃核）   ``app.py``
字体扫描             ``fc-list`` 0.2s / fontTools 11~15s（子进程） 详情页构造
===================  ==========================================  ==========

原先三件活**各自**用自己的 ``QTimer`` / 线程排队，于是完全可能在同一个时刻
一起开跑：torch 正在载权重、字体扫描同时在啃 2965 个文件的 cmap、详情页又
在主线程上装配控件——CPU、磁盘、GIL 一起被抢。用户的口径很明确：**后台活也
要有个队列，一件一件来**。

顺序（用户指定的优先级）
========================

1. :data:`PRIORITY_DETAIL_PREWARM` —— 用户还在列表页时就把详情页备好；
2. :data:`PRIORITY_YOLO_PREWARM` —— 点「执行」之前把模型热好；
3. :data:`PRIORITY_FONT_SCAN` —— 只是补字体下拉列表，最不着急。

排队规则
========

1. **同一时刻只跑一件**：上一件 ``is_done()`` 为真才启动下一件。
2. **优先级小的先跑**；同优先级按登记先后。高优先级的活还在等自己的前置
   条件（典型是 YOLO 要等前台连续 30 秒无输入）时，**后面的活不许插队** ——
   这就是"有先后"。
3. **但也不许饿死**：前一件等条件超过 :data:`_STARVE_LIMIT_S` 还不动，就让
   下一件先跑（YOLO 那个 30 秒门槛在用户一直操作时永远不会满足，字体扫描
   不能因此一辈子轮不上）。任何时刻仍然**只有一件在跑**。
4. **超时放行**：一件活起来后卡住（主线程迟迟等不到空闲、子进程僵死）超过
   ``timeout_s``，记一笔日志、让下一件先走 —— 绝不把队列永久堵死。注意
   放行只是"不再等它"，已经起来的活没法撤回（线程/子进程无法凭空消失），
   所以每件的超时值都按"正常应该早就结束了"来定。

实现口径
========

- 全部方法都在**主线程**调用；:meth:`BackgroundTaskQueue.submit` 只登记
  ``(key, priority, start, is_done, is_ready)`` 四个可选回调，不阻塞；
- ``start()`` 必须**立刻返回**（起线程 / 起 QProcess），耗时要靠
  ``is_done()`` 轮询 —— 队列本身只做毫秒级判定，绝不自己干重活；
- 轮询节拍分两档：有活在跑 120ms（尽快发现跑完），只剩等条件的活 500ms
  （少唤醒一次 CPU 无所谓，反正没东西可跑）；
- 队列空了就**停表**，程序静置时零唤醒。
"""

from __future__ import annotations

import os
import time
from dataclasses import dataclass
from typing import Callable

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtWidgets import QApplication

# ---------------------------------------------------------------- 优先级
#: 数字小的先跑。三档的**相对顺序**是用户 2026-11-29 定死的，别随意改：
#: 「详情页预热 → YOLO 加载 → 字体扫描」。
PRIORITY_DETAIL_PREWARM = 10
PRIORITY_YOLO_PREWARM = 20
#: 只问一句「模型在不在」的轻量探测，排在真正加载之后（它不该抢加载的带宽）
PRIORITY_YOLO_PROBE = 30
PRIORITY_FONT_SCAN = 40

#: 有活在跑时的轮询间隔（ms）
_BUSY_TICK_MS = 120
#: 只剩「等前置条件」的活时，慢一点问（ms）
_WAITING_TICK_MS = 500

#: 排头那件等自己的前置条件最多让后面等多久（秒）。超过就跳过它先跑下一件，
#: 免得"YOLO 等 30 秒空闲"这种条件在用户一直操作时把字体扫描饿死。
_STARVE_LIMIT_S = 60.0

#: 想看排队过程时设它：``GUJI_TASK_QUEUE_DEBUG=1``（写进崩溃日志，不进界面）
_DEBUG_ENV = "GUJI_TASK_QUEUE_DEBUG"


def _log(text: str) -> None:
    """写一行排障日志（队列是后台设施，任何日志失败都不该往外抛）。"""
    try:
        from utils.crash_log import log

        log(text)
    except Exception:  # noqa: BLE001 - 留痕失败不影响调度
        pass


def _debug(text: str) -> None:
    if os.environ.get(_DEBUG_ENV):
        _log(f"[后台队列] {text}")


@dataclass
class _Job:
    """队列里的一件活。

    :param start: 启动它（**必须立刻返回**，起线程/起进程就完事）。
    :param is_done: 跑完了吗（主线程轮询，只许做廉价的判定）。
    :param is_ready: 前置条件满足了吗；``None`` 表示随时可跑。
    :param timeout_s: 等它多久算"卡住"（秒），超时放行并记日志。
    """

    key: str
    label: str
    priority: int
    start: Callable[[], None]
    is_done: Callable[[], bool]
    is_ready: Callable[[], bool] | None
    timeout_s: float
    order: int = 0
    started_at: float = 0.0
    #: 从什么时候开始"没就绪"（0 = 此刻就绪）；饥饿保护按它计时
    blocked_since: float = 0.0


class BackgroundTaskQueue(QObject):
    """单线程（主线程）驱动的串行任务队列，见模块文档。

    信号是给排障与自测用的：``job_started``/``job_finished`` 各带一个 key，
    界面**不需要**连它们（后台活不该让用户看见进度条）。
    """

    job_started = Signal(str)
    #: (key, status)，status ∈ {"done", "timeout", "error"}
    job_finished = Signal(str, str)
    #: 队列空了（没有待跑、也没有在跑的）
    all_idle = Signal()

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._jobs: list[_Job] = []
        self._current: _Job | None = None
        self._order = 0
        self._closed = False
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)
        # 粗粒度计时器：排队晚几十毫秒无感，却能让内核合并唤醒、省一点电
        self._timer.setTimerType(Qt.TimerType.CoarseTimer)

    # ------------------------------------------------------------ 对外接口
    def submit(
        self,
        key: str,
        label: str,
        priority: int,
        start: Callable[[], None],
        is_done: Callable[[], bool],
        *,
        is_ready: Callable[[], bool] | None = None,
        timeout_s: float = 60.0,
    ) -> bool:
        """登记一件活（幂等：同 key 已在队里就不再重复登记）。

        :return: True=本次真的入队；False=已被去重（对方更急的优先级会合并）。
        """
        if self._closed:
            return False
        if self._current is not None and self._current.key == key:
            return False   # 同一件活正在跑：不再排第二份
        for job in self._jobs:
            if job.key == key:
                # 已经排着了：只把优先级往"更急"的方向收，不重复登记
                if priority < job.priority:
                    job.priority = priority
                    job.label = label
                return False
        self._order += 1
        self._jobs.append(_Job(
            key=key,
            label=label,
            priority=priority,
            start=start,
            is_done=is_done,
            is_ready=is_ready,
            timeout_s=max(1.0, float(timeout_s)),
            order=self._order,
        ))
        _debug(f"入队 {label}({key}) priority={priority}")
        self._arm_timer(busy=True)
        # 立刻试一拍：启动路径不希望为了等 120ms 的节拍而白等
        QTimer.singleShot(0, self._tick)
        return True

    def cancel(self, key: str) -> bool:
        """撤掉一件**还没开始**的活（正在跑的不撤：撤不掉，只能等它）。"""
        for job in list(self._jobs):
            if job.key == key:
                self._jobs.remove(job)
                _debug(f"撤销 {job.label}({key})")
                return True
        return False

    def is_running(self, key: str | None = None) -> bool:
        """正在跑的是不是 ``key``（不传 = 有没有活在跑）。"""
        if self._current is None:
            return False
        return key is None or self._current.key == key

    def is_pending(self, key: str) -> bool:
        """``key`` 还在队里（等条件或正在跑），即"还没轮到/还没跑完"。"""
        if self._current is not None and self._current.key == key:
            return True
        return any(job.key == key for job in self._jobs)

    def snapshot(self) -> list[dict]:
        """当前排队/运行状态（排障与自测用，按将要执行的顺序）。"""
        rows = []
        if self._current is not None:
            job = self._current
            rows.append({
                "key": job.key, "label": job.label,
                "priority": job.priority, "state": "running",
                "elapsed_s": round(time.monotonic() - job.started_at, 2),
            })
        for job in sorted(self._jobs, key=lambda j: (j.priority, j.order)):
            ready = self._safe(job.is_ready, True)
            rows.append({
                "key": job.key, "label": job.label,
                "priority": job.priority,
                "state": "waiting" if ready else "blocked",
                "elapsed_s": 0.0,
            })
        return rows

    def shutdown(self) -> None:
        """退出前停表清队（**不**负责停线程/子进程，那些由各自的模块收尾）。"""
        self._closed = True
        try:
            self._timer.stop()
        except RuntimeError:  # Qt 对象已析构
            pass
        self._jobs.clear()
        self._current = None

    # ------------------------------------------------------------ 调度核心
    def _tick(self) -> None:
        if self._closed:
            return
        try:
            self._tick_once()
        except RuntimeError:
            # 退出时定时器可能还挂着、壳层对象已被 Qt 析构 —— 安静收摊
            self.shutdown()
        except Exception as exc:  # noqa: BLE001 - 调度出错不该把界面拖下水
            _log(f"[后台队列] 调度异常（已忽略）：{exc!r}")
            self._current = None
            self._arm_timer(busy=False)

    def _tick_once(self) -> None:
        # ---- 1. 手上这件：跑完了收尾；卡太久放行 ----
        if self._current is not None:
            job = self._current
            if self._safe(job.is_done, False):
                self._finish("done")
            elif time.monotonic() - job.started_at > job.timeout_s:
                self._finish("timeout")
            else:
                self._arm_timer(busy=True)
                return

        # ---- 2. 挑下一件：优先级最高的"已就绪"活 ----
        # 循环是为了让"秒完成"的活（缓存命中的字体扫描、页面已建好的预热）
        # 不各吃一个 120ms 节拍，而是同一拍里连着处理完。
        for _ in range(len(self._jobs) + 1):
            job = self._pick()
            if job is None:
                if self._jobs:
                    # 只剩等前置条件的活：慢节拍继续等，不算空
                    self._arm_timer(busy=False)
                else:
                    self._arm_timer(busy=False)
                    self.all_idle.emit()
                return
            self._begin(job)
            if self._current is not job:
                continue  # start() 抛异常，已按 error 收尾，接着挑
            if not self._safe(job.is_done, True):
                self._arm_timer(busy=True)
                return
            self._finish("done")  # 启动即完成（缓存命中/已建好）
        self._arm_timer(busy=False)

    def _pick(self) -> _Job | None:
        """挑下一件：严格按优先级，但排头的活等太久时跳过它。

        - 排在前面的活还没就绪 → **队列就等它**（这就是"有先后"），除非它已经
          等了超过 :data:`_STARVE_LIMIT_S`；
        - 跳过的活不会丢：它仍在队里，条件一满足就会被挑走。
        """
        now = time.monotonic()
        waiting = sorted(self._jobs, key=lambda j: (j.priority, j.order))
        for job in waiting:
            if job.is_ready is None or self._safe(job.is_ready, True):
                job.blocked_since = 0.0
            elif not job.blocked_since:
                job.blocked_since = now
        for job in waiting:
            if job.is_ready is not None and not self._safe(job.is_ready, True):
                if now - job.blocked_since <= _STARVE_LIMIT_S:
                    return None          # 排头在等条件：后面的活排队等着
                _debug(
                    f"{job.label}({job.key}) 等条件超过 {_STARVE_LIMIT_S:.0f}s，"
                    f"先让后面的活跑"
                )
                continue
            return job
        return None

    def _begin(self, job: _Job) -> None:
        self._jobs.remove(job)
        self._current = job
        job.started_at = time.monotonic()
        _debug(f"开始 {job.label}({job.key})")
        self.job_started.emit(job.key)
        try:
            job.start()
        except Exception as exc:  # noqa: BLE001 - 单件活失败不该卡住队列
            _log(f"[后台队列] {job.label} 启动失败：{exc!r}")
            self._finish("error")

    def _finish(self, status: str) -> None:
        job = self._current
        if job is None:
            return
        self._current = None
        spent = time.monotonic() - job.started_at
        if status == "timeout":
            _log(
                f"[后台队列] {job.label}({job.key}) 超过 {job.timeout_s:.0f}s "
                f"仍未结束，先放行下一件（它仍在后台自行收尾）"
            )
        else:
            _debug(f"结束 {job.label}({job.key}) → {status}，用时 {spent:.2f}s")
        self.job_finished.emit(job.key, status)

    def _arm_timer(self, *, busy: bool) -> None:
        """按当前状态设节拍；队列空了就停表（静置时零唤醒）。"""
        if self._closed:
            return
        if self._current is None and not self._jobs:
            self._timer.stop()
            return
        interval = _BUSY_TICK_MS if busy else _WAITING_TICK_MS
        try:
            if not self._timer.isActive():
                self._timer.start(interval)
            elif self._timer.interval() != interval:
                self._timer.setInterval(interval)
        except RuntimeError:  # Qt 对象已析构
            pass

    @staticmethod
    def _safe(callback: Callable[[], bool] | None, default: bool) -> bool:
        """调一个"问一句"的回调；它抛异常就按 ``default`` 处理。

        ⚠️ 退出路径上这些回调访问的页面/窗口可能已经被 Qt 析构（``RuntimeError:
        Internal C++ object already deleted``），队列不能因此崩掉。
        """
        if callback is None:
            return default
        try:
            return bool(callback())
        except Exception:  # noqa: BLE001 - 判定失败按默认值走
            return default


# ---------------------------------------------------------------- 进程内单例
_QUEUE: BackgroundTaskQueue | None = None


def queue() -> BackgroundTaskQueue:
    """进程内唯一的队列（首次调用时创建 —— 需要已有 QApplication）。"""
    global _QUEUE
    if _QUEUE is None:
        _QUEUE = BackgroundTaskQueue()
    return _QUEUE


def submit(
    key: str,
    label: str,
    priority: int,
    start: Callable[[], None],
    is_done: Callable[[], bool],
    *,
    is_ready: Callable[[], bool] | None = None,
    timeout_s: float = 60.0,
) -> bool:
    """把一件后台活登记进队列（**没有 Qt 环境时同步跑**，保证 CLI 里照常工作）。

    调用方只需保证 ``start`` 立刻返回、``is_done`` 廉价 —— 其余交给队列。
    """
    if QApplication.instance() is None:
        # CLI / 无 Qt 的脚本路径：没有事件循环可排队，直接做掉（这些路径本来
        # 也没有"别和界面抢资源"的诉求）。
        try:
            start()
        except Exception:  # noqa: BLE001 - 后台优化失败不该影响主流程
            pass
        return False
    return queue().submit(
        key, label, priority, start, is_done,
        is_ready=is_ready, timeout_s=timeout_s,
    )


def shutdown() -> None:
    """退出前停表（幂等；不负责停线程/子进程）。"""
    if _QUEUE is not None:
        _QUEUE.shutdown()


def is_pending(key: str) -> bool:
    """这件活还在队里吗（等条件 / 正在跑）。没建过队列 ⇒ False。"""
    return _QUEUE is not None and _QUEUE.is_pending(key)
