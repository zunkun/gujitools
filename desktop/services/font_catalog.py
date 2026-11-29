# -*- coding: utf-8 -*-
"""第四步的字体候选目录：已知候选 + 后台扫一次的系统字体。

为什么要这个模块
----------------
`utils.fonts.selectable_entries()` 是一张**静态候选表**，查它只花几毫秒，
足以覆盖日常字体。但用户自己装的补字字体（花园明朝、BabelStone Han…）只有
真扫描才能发现，而它们恰恰是古籍异体字最需要的。

扫描的代价取决于系统给不给索引：有 fontconfig 时（Linux 常态）
``fc-list :charset=…`` 一次缓存查询 **0.2 秒**就完事，一个字体文件都不读；
没有索引（Windows/macOS）才退回 fontTools 逐文件读 cmap（本机 2965 个字体
11~15 秒），而 fontTools 是**纯 Python**——放进 GUI 进程的线程里会一路抢 GIL，
所有绘制/布局都被拖慢一倍以上（实测同一段控件建+绘制 24ms → 52ms，用户日志里
甚至出现 5.3 秒无响应）。所以无论哪条路，规矩都一样：

1. **扫描跑在独立子进程**（`_ScanProcess` → ``python -m utils.font_scan``）：
   GUI 进程零 GIL 竞争，界面完全不受影响；子进程自己把 nice 调低，尽量让路；
2. **命中磁盘缓存就一个字体文件都不读**（缓存放在用户级 cache 目录，不是
   /tmp——tmpfs 每次重启清空，等于每次开机都重扫，那正是"第一次启动卡、
   第二次就好"的根因）；
3. **全局只启动一次**，**启动时机交给后台串行队列**（
   ``desktop.services.background_tasks``，排在三件后台活的最后：详情页预热 →
   YOLO 预热 → 字体扫描），且**绝不挡住出 PDF 的路**：生成 PDF 只用
   `utils.fonts` 的静态候选表，本模块纯粹服务于"给用户看的字体列表"。

用户在前三步干活的那点空闲，足够后台把列表补全；直接进第四步也能用，
只是列表是静态候选（扫描完成后会自动补进来）。
"""

from __future__ import annotations

from PySide6.QtCore import QObject, QProcess, QTimer, Signal

from utils.fonts import selectable_entries

#: 「自动」项：值用空串，与参数默认 None 对齐（空 → 自动按仿宋优先）
AUTO_LABEL = "自动（仿宋优先）"
AUTO_VALUE = ""

#: 字体扫描在后台队列里最多占多久（秒）。Linux fontconfig 0.2s；没有索引的
#: 平台要逐文件读 cmap（本机 2965 个字体 11~15s），给足余量但不无限等。
FONT_SCAN_TIMEOUT_S = 120.0


def _load_cached():
    """读已校验的字体缓存；没有/过期返回 ``None``（**不触发扫描**）。"""
    try:
        from utils.font_scan import cached_entries

        return cached_entries()
    except Exception:  # noqa: BLE001 - 缓存读坏了就当没有，退回子进程扫描
        return None


class _ScanProcess(QObject):
    """子进程里扫系统字体（Linux 走 fontconfig 0.2s；无索引的平台上十几秒）。

    ⚠️ 为什么是进程不是线程（2026-11-29）：fontTools 逐字体解 cmap 是纯 Python
    的 CPU 密集活，独占 GIL；而本项目的界面控件大量是 Python 子类（qfluentwidgets
    的 paintEvent 都要回 Python），于是扫描期间界面被拖慢一倍以上，用户看到的
    就是"刚启动那十几秒特别卡"。换个进程，GIL 各归各的，界面完全不受影响；
    子进程自己 nice 到后台优先级（`utils.font_scan.lower_priority`），其余活照常先行。
    """

    finished_entries = Signal(object)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._proc: QProcess | None = None
        self._stopped = False

    # ------------------------------------------------------------ 生命周期
    def start(self) -> bool:
        """起子进程；起不动（没有 Python、被安全策略拦）返回 False。"""
        from utils.font_scan import scan_command

        program, cwd = scan_command()
        proc = QProcess(self)
        if cwd:
            proc.setWorkingDirectory(cwd)
        # 合并输出：扫描只打一行日志，留着便于排障（不进 GUI 日志）
        proc.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        proc.finished.connect(self._on_finished)
        proc.errorOccurred.connect(self._on_error)
        self._proc = proc
        try:
            proc.start(program[0], program[1:])
        except Exception:  # noqa: BLE001 - 起不来就当没有字体列表
            self._proc = None
            return False
        return True

    def is_running(self) -> bool:
        proc = self._proc
        return (
            proc is not None
            and proc.state() != QProcess.ProcessState.NotRunning
        )

    def terminate(self) -> None:
        """**不等待**地请子进程收手（信号处理/退出路径用）。"""
        self._stopped = True
        proc = self._proc
        if proc is not None and proc.state() != QProcess.ProcessState.NotRunning:
            proc.terminate()

    def wait(self, timeout_ms: int = 1000) -> bool:
        """等子进程结束；超时返回 False（调用方决定要不要 kill）。"""
        proc = self._proc
        if proc is None:
            return True
        if proc.state() == QProcess.ProcessState.NotRunning:
            return True
        return proc.waitForFinished(max(0, int(timeout_ms)))

    def kill(self) -> None:
        proc = self._proc
        if proc is not None and proc.state() != QProcess.ProcessState.NotRunning:
            proc.kill()

    # -------------------------------------------------------------- 回调
    def _on_finished(self, code: int, status) -> None:  # noqa: ANN001 - Qt 签名
        self._proc = None
        self._discard_sender()
        if self._stopped:
            return  # 退出中：别回调界面（下拉框可能已经拆了）
        # 结果一律从缓存里取：子进程就是写缓存的，GUI 侧读 JSON 只要几毫秒，
        # 不必为传结果再开一条管道。
        entries = _load_cached() or ()
        self.finished_entries.emit(list(entries))

    def _on_error(self, *_args) -> None:  # noqa: ANN002 - Qt 签名
        # 起不动（FailedToStart）时 finished 不会来，这里兜底收尾
        proc = self._proc
        if proc is not None and proc.error() == QProcess.ProcessError.FailedToStart:
            self._proc = None
            self._discard_sender()
            if not self._stopped:
                self.finished_entries.emit([])

    def _discard_sender(self) -> None:
        """把结束了的 QProcess 对象交还给 Qt 回收（不然后台对象一直挂在父上）。"""
        proc = self.sender()
        if isinstance(proc, QProcess):
            proc.deleteLater()


class FontCatalog(QObject):
    """字体候选目录（进程内单例，见 `catalog()`）。

    - ``choices()``：立刻给出可用列表（静态候选 + 已扫到的），**不阻塞**；
    - ``start_scan()``：缓存命中直接补进列表，否则后台子进程扫一次，完成后发
      ``scan_finished``。重复调用直接返回。
    """

    scan_finished = Signal(object)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._extra: list = []
        self._started = False
        # ⚠️ 进程对象必须持有引用：QProcess 被回收时子进程就没人管了
        self._proc: _ScanProcess | None = None

    def choices(self) -> list[tuple[str, str]]:
        """下拉候选 ``(中文显示, 参数值)``：自动 + 已知 + 扫描到的。

        ⚠️ 按**显示名**去重：扫描结果里常出现与已知候选同名的字体（都叫
        "楷体"），留两个同名项对用户没有意义，还容易选错。
        """
        items: list[tuple[str, str]] = [(AUTO_LABEL, AUTO_VALUE)]
        seen: set[str] = set()
        for entry in list(selectable_entries()) + list(self._extra):
            if entry.display in seen:
                continue
            seen.add(entry.display)
            items.append((entry.display, entry.display))
        return items

    def is_scanning(self) -> bool:
        """后台扫描是否在跑（界面可据此显示"扫描中"）。"""
        proc = self._proc
        return proc is not None and proc.is_running()

    def is_started(self) -> bool:
        """本会话是否已经请求过扫描（``start_scan`` 只干一次活）。

        True ⇒ 列表要么已经就绪、要么正在后台跑，**不必再排一次队**
        （``start_background_scan`` 被多处调用时避免登记空转的活）。
        """
        return self._started

    def start_scan(self) -> None:
        """补齐字体列表；**只启动一次**，且缓存命中时不起任何进程。

        调用时机无所谓（进第四步、回到第一步、启动预构造详情页都行）：
        命中缓存是几毫秒的 JSON 读，未命中才起低优先级子进程，主线程始终不被拖住。
        """
        if self._started:
            return
        self._started = True
        cached = _load_cached()
        if cached is not None:
            # ⚠️ 走一拍再发信号：调用方可能正在构造下拉框（print_panel.__init__），
            #    当场 emit 会让它在自己还没建完时就收到"刷新列表"。
            QTimer.singleShot(0, lambda: self._on_scanned(list(cached)))
            return
        proc = _ScanProcess(self)
        proc.finished_entries.connect(self._on_scanned)
        self._proc = proc
        if not proc.start():
            self._proc = None

    def _on_scanned(self, entries) -> None:
        """扫描完成（或缓存命中）：记下结果并通知界面刷新下拉。"""
        self._extra = list(entries or [])
        self._proc = None
        self.scan_finished.emit(self.choices())

    def stop_scan(self) -> None:
        """**只发中止请求**，不等待：给信号处理函数用（那里不能阻塞）。"""
        proc = self._proc
        if proc is not None:
            proc.terminate()

    def shutdown(self, timeout_ms: int = 1000) -> None:
        """退出前收尾扫描子进程：先请它收手，等不到才强杀。

        ⚠️ 为什么必须有这一步：扫描要跑十几秒，用户随时可能在它跑着时退出。
        ``terminate()`` 会让子进程在下一个字体文件前停在 ``fontTools`` 里
        （SIGTERM），``kill()`` 是最后手段——反正马上就退，比留着野进程干净。
        ⚠️ 换进程后这里**不再有** "QThread: Destroyed while thread is still
        running" 的 SIGABRT 风险（2026-11-28 的 hupper 退出码 -6 就是这个），
        但野进程仍要收：只管子进程句柄。
        """
        proc = self._proc
        if proc is None:
            return
        proc.terminate()
        if not proc.wait(max(0, timeout_ms)):
            try:
                from utils.crash_log import log

                log("[exit] 字体扫描进程未在限期内退出，强制终止")
            except Exception:  # noqa: BLE001 - 留痕失败不该影响退出
                pass
            proc.kill()
            proc.wait(500)
        self._proc = None


_CATALOG: FontCatalog | None = None


def catalog() -> FontCatalog:
    """进程内唯一的字体目录（首次调用时创建，需要已有 QApplication）。"""
    global _CATALOG
    if _CATALOG is None:
        _CATALOG = FontCatalog()
    return _CATALOG


def start_background_scan() -> None:
    """补齐系统字体列表：**登记到后台队列，排最后**（缓存命中则零成本）。

    ⚠️ 为什么不直接起子进程（用户 2026-11-29）：启动后同时有几件后台活
    （详情页预热 / YOLO 载模型 / 字体扫描），各起各的会撞在一起抢 CPU 与磁盘。
    统一走 ``desktop.services.background_tasks`` 的串行队列：详情页预热 →
    YOLO 预热 → 字体扫描，同一时刻只跑一件。

    字体列表只有第四步「设置」用到，**谁都不急**，所以排最后；缓存命中时
    ``start_scan`` 只是读一次 JSON 并排一拍信号，"启动即完成"，不占队列带宽。
    """
    try:
        from desktop.services.background_tasks import (  # noqa: PLC0415
            PRIORITY_FONT_SCAN,
            submit,
        )

        cat = catalog()
        if cat.is_started():
            return  # 已经排过/扫过：列表要么就绪、要么正在跑，别登记空转的活
        submit(
            key="font-scan",
            label="字体扫描",
            priority=PRIORITY_FONT_SCAN,
            start=cat.start_scan,
            is_done=lambda: not cat.is_scanning(),
            timeout_s=FONT_SCAN_TIMEOUT_S,
        )
    except Exception:
        # 没有 Qt 环境（CLI / 自测）时直接放弃：列表退化为静态候选，
        # 不影响生成 PDF
        pass


def stop_background_scan() -> None:
    """请求中止后台扫描（**不阻塞**，信号处理函数里可调）。"""
    if _CATALOG is not None:
        try:
            _CATALOG.stop_scan()
        except Exception:  # noqa: BLE001 - 退出路径尽力而为
            pass


def shutdown_background_scan(timeout_ms: int = 1000) -> None:
    """退出前等后台扫描收手；没建过目录就直接返回（不无中生有）。"""
    if _CATALOG is not None:
        try:
            _CATALOG.shutdown(timeout_ms)
        except Exception:  # noqa: BLE001 - 退出路径尽力而为
            pass
