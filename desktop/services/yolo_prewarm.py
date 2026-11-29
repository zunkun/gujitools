# -*- coding: utf-8 -*-
"""YOLO 预加载：程序启动 / 进任务详情页后，只在 GUI 空闲时后台热模型。

## 为什么

「检测文本框」真正执行时，常驻 YOLO 服务若还没载模型，第一页要白等约 5 秒
（frozen 下 `import torch` + 首次 `YOLO(weights)`）。用户点「执行」之前通常
已经进过详情页、在页面里停留了一阵——这段时间足够后台把模型热好，等他真点
「执行」时服务里早就是现成的。

## 设计口径（用户 2026-10-13）

1. **加载条件**：两条入口——
   - **启动预热**：``desktop/app.py::main`` 启动后排程检查，不必先进入「检测文本框」；
     只有前台应用连续 30 秒无输入、且没有模态窗口时，才开始真正加载；
   - **详情页预热**：本任务流程图里有「检测文本框」节点，**且**这一步从没
     执行过（跑过一次就只探测）。判定收在纯函数 :func:`detect_pending` 里，
     可脱离页面单测。
2. **全局只加载一次**：本会话只做一次真正的预热（:func:`claim_prewarm_slot`
   的槽位语义）；之后每次进任务详情只做一次**轻量探测**（向服务发一条
   ``status``，不拉起、不加载）。
3. **不影响主线程 / 让出 CPU**：
   - 主线程只做毫秒级的条件判定与 ``QTimer.singleShot`` 排程；
   - 重活（拉起服务、torch 导入、载模型）全部发生在**常驻服务子进程**里，
     Windows 降低进程优先级；Linux 预热时限制为一个 CPU，真检测开始时恢复
     原 CPU affinity（见 ``functions/yolo_service.priority``）；
   - 调度线程只是 socket 收发，OS 阻塞等待，不占 CPU；
   - **与详情页预热、字体扫描共用一条串行队列**
     （``desktop.services.background_tasks``，用户 2026-11-29）：三件后台活
     同一时刻只跑一件，本项排第二（详情页预热之后、字体扫描之前）。
4. **失败无声**：预加载是体验优化，任何失败（服务起不来、权重缺失、Qt
   环境缺失）都只写服务日志，绝不影响进页面，也绝不回落到 GUI 主进程内
   加载模型（那会违反「GUI 主进程禁重依赖」）。

⚠️ 与常驻服务生命周期的关系（用户 2026-11-03 口径）：服务在**一个 GUI 会话内**
常驻、模型只加载一次——重复执行检测只发 ``warmup``/``status`` 复用现成模型
（服务端 ``was_loaded`` 为真时 ``model_load_seconds`` 恒为 0，不再重载）。
**GUI 退出时** ``desktop/app.py`` 主动调 ``shutdown_service()``，所以重启程序会
重新加载（启动预热把这笔开销提前到空闲档口）。**数据包更新**则由
``data_package_worker`` 先关服务释放旧权重句柄、切 sidecar、再重新热起新模型。
只有显式设 ``GUJI_YOLO_TTL`` 才有空闲自退（测试/排障用）。
"""

from __future__ import annotations

import threading

from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import QApplication

#: 进详情页后延迟多久再动手（毫秒）。这段时间让页面渲染、清单刷新、
#: 缩略图加载先跑完——「在其他界面逗留的时候」的空闲档口。
PREWARM_DELAY_MS = 2000

#: 探测（二次进入）同样延迟：反正不加载，晚点问也无妨
PROBE_DELAY_MS = PREWARM_DELAY_MS

#: 真正预热前要求的 GUI 空闲时间：避免启动/操作时与界面争资源
PREWARM_IDLE_SECONDS = 30.0

#: 预热在后台队列里最多占多久（秒）：含服务冷启动 + torch 导入 + 载权重
PREWARM_TIMEOUT_S = 180.0
#: 轻量探测的超时（秒）：一次 socket 收发
PROBE_TIMEOUT_S = 15.0

#: 排程槽位锁与「本会话是否已排过真正预热」的标记
_slot_lock = threading.Lock()
_prewarm_claimed = False


def _log(text: str) -> None:
    """写一条客户端日志（**延迟导入** functions：模块级不许碰重依赖）。"""
    try:
        from functions.yolo_service import client_log as _write

        _write(text)
    except Exception:  # noqa: BLE001 - 日志失败不该影响排程
        pass


# ---------------------------------------------------------------- 条件判定
def detect_pending(slots, detect_state: dict | None) -> bool:
    """预加载条件：流程里有「检测文本框」节点，且这一步没执行过。

    ``slots``：本任务流程的槽位表（``store.task_slots`` / 页面 ``flow_slots``，
    元素带 ``step`` 属性——鸭子类型访问，不 import 页面层的东西）；
    ``detect_state``：``store.stage_states(task_id)["detect"]``（无记录时
    传 ``None`` 或让页面直接取，``stage_states`` 的静态键永远存在）。

    「没执行过」= runs.json 里没有这一步的任何记录（status 停在 pending、
    done/total 为 0、completed 为 False）。执行过哪怕失败/中断都算执行过
    ——那时模型多半已经就绪，或用户在走整页兜底，都轮不到预加载。
    """
    has_node = any(
        getattr(slot, "step", None) == "detect" for slot in (slots or ())
    )
    if not has_node:
        return False
    if not detect_state:
        return True
    return not (
        detect_state.get("completed")
        or detect_state.get("total")
        or detect_state.get("status", "pending") != "pending"
    )


# ---------------------------------------------------------------- 排程槽位
def claim_prewarm_slot() -> str | None:
    """领取本会话的排程槽位：第一次 ``"prewarm"``，之后 ``"probe"``。

    纯逻辑、锁内一次判定，调用方据此决定起哪条后台线（自测直接驱动它
    验证「全局只加载一次、二次只检测」）。返回 ``None`` 不会发生——每次
    进入详情页至少值得探测一次；将来若要限频在这里改。
    """
    global _prewarm_claimed
    with _slot_lock:
        if not _prewarm_claimed:
            _prewarm_claimed = True
            return "prewarm"
        return "probe"


def _reset_for_tests() -> None:
    """清掉会话级标记（仅自测用）。"""
    global _prewarm_claimed
    with _slot_lock:
        _prewarm_claimed = False


# ---------------------------------------------------------------- 主线程入口
def request_prewarm(delay_ms: int = PREWARM_DELAY_MS) -> None:
    """进任务详情页时调用（**主线程**，条件已由页面核过）。

    第一次：延迟 ``delay_ms`` 后把「预热」登记进后台队列；之后：只登记
    「轻量探测」。真正的启动时机由队列统一安排——它与详情页预热、字体扫描
    串行（用户 2026-11-29：后台活也要有先后，同一时刻只跑一件）。

    没有 Qt 环境时放弃预热：不能为体验优化影响正常操作。
    """
    mode = claim_prewarm_slot()
    try:
        QTimer.singleShot(max(0, delay_ms), lambda: _enqueue(mode))
    except Exception:  # noqa: BLE001 - 排程失败不影响进页面
        _log("YOLO 预加载排程失败（无 Qt 环境？），本次放弃")


class _WorkerHandle:
    """把「起一个 daemon 线程」包成队列要的 ``start`` / ``is_done`` 两件事。"""

    def __init__(self) -> None:
        self._done = threading.Event()

    def launch(self, target, name: str) -> None:
        """起线程后立刻返回；线程结束置位（**线程里绝不碰 Qt 对象**）。"""

        def run() -> None:
            try:
                target()
            finally:
                self._done.set()

        threading.Thread(target=run, name=name, daemon=True).start()

    def is_done(self) -> bool:
        return self._done.is_set()


def _enqueue(mode: str) -> None:
    """把预热/探测登记进后台队列（串行：预热排在字体扫描之前）。"""
    from desktop.services.background_tasks import (  # noqa: PLC0415
        PRIORITY_YOLO_PROBE,
        PRIORITY_YOLO_PREWARM,
        is_pending,
        submit,
    )

    if mode != "prewarm":
        # 真正预热还排在队里（等空闲）时，"探测"毫无意义——它想问的是
        # "模型热好了吗"，而模型这会儿还没开始载。
        if is_pending("yolo-prewarm"):
            return
        handle = _WorkerHandle()
        submit(
            key="yolo-probe",
            label="YOLO 状态探测",
            priority=PRIORITY_YOLO_PROBE,
            start=lambda: handle.launch(_probe_worker, "yolo-probe"),
            is_done=handle.is_done,
            timeout_s=PROBE_TIMEOUT_S,
        )
        return

    handle = _WorkerHandle()
    submit(
        key="yolo-prewarm",
        label="YOLO 模型预热",
        priority=PRIORITY_YOLO_PREWARM,
        start=lambda: handle.launch(_prewarm_worker, "yolo-prewarm"),
        is_done=handle.is_done,
        # 前置条件：前台连续 30 秒无输入、无模态窗。队列会**跳过**没就绪的活
        # 先去干下一件（否则字体扫描会被这个 30 秒门槛饿死），同一时刻仍只有
        # 一件在跑。
        is_ready=prewarm_ready,
        timeout_s=PREWARM_TIMEOUT_S,
    )


def prewarm_ready() -> bool:
    """队列的就绪判据：现在可以让 YOLO 开始在后台载模型了吗。

    ⚠️ 没有输入监护器（离屏自测、CLI）时**放行**：与队列化之前"没有监护器就
    不设空闲门槛"的口径一致，否则自测里永远等不到预热。
    """
    app = QApplication.instance()
    if app is None:
        return False
    if getattr(app, "_input_watch", None) is None:
        return True
    return _gui_is_idle(app)


def _gui_is_idle(app: QApplication) -> bool:
    """只有前台应用持续无输入且没有模态窗时才允许开始模型预热。"""
    watch = getattr(app, "_input_watch", None)
    if watch is None:
        return False
    return _can_start_prewarm(
        app.applicationState() == Qt.ApplicationState.ApplicationActive,
        app.activeModalWidget() is not None,
        watch.idle_seconds(),
    )


def _can_start_prewarm(
    app_active: bool, has_modal: bool, idle_seconds: float,
) -> bool:
    """预热的纯就绪判据，便于验证空闲门槛。"""
    return (
        app_active
        and not has_modal
        and idle_seconds >= PREWARM_IDLE_SECONDS
    )


# ---------------------------------------------------------------- 后台线程
def _prewarm_worker() -> None:
    """真正的预热：拉起/复用常驻服务并载模型（重活在服务子进程里）。"""
    from functions import yolo_service as ys

    # 服务被显式关掉（GUJI_YOLO_SERVICE=0）时不预载——用户/环境明确不要它
    if not ys._service_enabled():
        return
    # 权重缺失：服务即使拉起来也永远载不了模型，预热必然白跑
    try:
        import utils

        utils.model_path()
    except Exception as exc:  # noqa: BLE001
        ys.client_log(f"YOLO 预加载跳过：{exc}")
        return
    backend, seconds = ys.warm_up_service_only()
    if backend == "service":
        ys.client_log(
            f"YOLO 预加载完成（模型在常驻服务里就绪，"
            f"本次加载 {seconds:.1f}s，预热期间限制 CPU 竞争）"
        )
    else:
        ys.client_log(f"YOLO 预加载未走成（backend={backend}），检测时再按需加载")


def _probe_worker() -> None:
    """二次进入：只查一次「模型是否已加载」，不拉起、不加载。"""
    from functions import yolo_service as ys

    loaded = ys.service_model_loaded()
    if loaded is True:
        ys.client_log("YOLO 预加载探测：模型已就绪（复用常驻服务，不重复加载）")
    elif loaded is False:
        ys.client_log(
            "YOLO 预加载探测：服务在但模型未就绪"
            "（本会话已预热过，按「全局只加载一次」口径不再加载）"
        )
    else:
        ys.client_log("YOLO 预加载探测：暂无常驻服务（本会话已预热过，不再拉起）")
