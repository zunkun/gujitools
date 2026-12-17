# -*- coding: utf-8 -*-
"""屏幕生命周期取证 + 空屏瞬间的窗口藏匿（2026-12-17）。

背景（当天 06:44 生产崩溃）：用户在改显示器分辨率的同时操作拼版，06:44:28
主窗口 expose 时 Qt 连报三条 ``cached device pixel ratio value was stale``
（＝显示重配置已发生），06:44:43 创建某个新原生窗口时 Qt 的屏幕清单为空，
直接 ``qFatal``：``Cannot create window: no screens available``，进程当场死。

Qt 对显示器重配置（改分辨率/缩放、拔插屏、RDP 断连）的处理是「先删屏再加
屏」：删到 0 块的瞬间再去创建原生窗口（对话框/菜单/tooltip 都算）就会撞上
这条致命错误。这不是应用代码的 bug，但应用可以**避开**：

1. **取证**：把 ``screenAdded`` / ``screenRemoved`` / ``primaryScreenChanged``
   与每块屏的 ``geometryChanged``（＝分辨率真变了）、
   ``logicalDotsPerInchChanged``（＝缩放变了）接进 crash.log 面包屑。下次再
   崩，一翻日志就知道屏幕什么时候少、什么时候回来、致命错误落在哪个空档。
2. **藏匿**：屏幕删到 0 块时把所有可见顶层窗口 ``hide()``（记下清单），屏幕
   回来时再 ``show()`` 原样恢复。界面藏了用户就点不到 ⇒ 不会新开对话框，
   qFatal 最主要的入口就没了；Qt 内部自建的窗口（tooltip 之类）管不到，但
   界面不可见时它们同样没有触发机会。正常改分辨率（屏幕不归零）完全不触发
   藏匿，用户无感。
3. **收敛刷新**：屏幕事件停 400ms 后把可见顶层窗口 ``hide + show`` 重新
   上屏一次，并对 ``QMainWindow`` 重补 ``WS_MINIMIZEBOX`` 样式位——对付
   stale DPR 的「窗口变小/文字变小/多出不搭小窗口」（2026-12-17 用户实拍）：
   Qt 重建 ``WS_POPUP`` 主窗的原生窗口后，旧 expose 用的还是缓存 DPR，且
   ``enable_native_minimize`` 打的样式位随原生窗口重建而丢。

⚠️ 纯观测 + 显隐，不碰任何业务状态；装不上/信号异常都只打一行，绝不拦启动
（与 ``qt_log`` / ``input_watch`` 同一口径）。
"""

from __future__ import annotations

from PySide6.QtCore import QTimer

_hidden: list = []
_installed = False
#: 重配置收敛去抖：屏幕事件停了这么久才刷新窗口（一次改分辨率会连发一串事件）
_REFRESH_DEBOUNCE_MS = 400
_refresh_timer: QTimer | None = None


def _screen_summary(screen) -> str:  # noqa: ANN001 - QScreen
    try:
        g = screen.geometry()
        return (f"{screen.name()}({g.width()}x{g.height()}@"
                f"{g.x()},{g.y()} dpr={screen.devicePixelRatio():g})")
    except Exception:  # noqa: BLE001 - 摘要拿不到就算了
        return "?"


def _handle(kind: str, screen=None) -> None:  # noqa: ANN001
    """屏幕事件统一落点：写面包屑 + 空屏藏匿/回来恢复。"""
    try:
        from PySide6.QtGui import QGuiApplication

        from utils.crash_log import breadcrumb

        app = QGuiApplication.instance()
        if app is None:
            return
        screens = app.screens()
        detail = ""
        if screens:
            detail = "：" + "; ".join(_screen_summary(s) for s in screens)
        breadcrumb(f"屏幕事件 {kind}：现存 {len(screens)} 块{detail}")
        if not screens:
            _hide_all()
        elif _hidden:
            _restore_all()
        else:
            _schedule_refresh()
    except Exception:  # noqa: BLE001 - 守卫绝不能成为新的故障源
        pass


def _schedule_refresh() -> None:
    """屏幕重配置收敛后（事件停 400ms）把顶层窗口重新上屏一次。

    为什么（2026-12-17 用户实拍症状）：改分辨率/缩放期间 Qt 对 ``WS_POPUP``
    无边框主窗的原生窗口处理有 stale DPR 问题——用户看到「多出一个不搭的小
    窗口（还能最小化）」「整个窗口变小、文字变小」。事件收敛后
    ``hide + show`` 强制全新 expose（DPR/几何按新屏幕重算），并对主窗口重补
    ``WS_MINIMIZEBOX`` 样式位（原生窗口一旦被重建，``enable_native_minimize``
    打的位就丢了——那是「小窗口带最小化按钮」的直接嫌疑）。
    """
    global _refresh_timer
    if _refresh_timer is None:
        _refresh_timer = QTimer()
        _refresh_timer.setSingleShot(True)
        _refresh_timer.setInterval(_REFRESH_DEBOUNCE_MS)
        _refresh_timer.timeout.connect(_refresh_windows)
    try:
        _refresh_timer.start()
    except RuntimeError:
        pass


def _refresh_windows() -> None:
    """收敛后的窗口刷新：重新 expose + 主窗样式位重补。绝不抛。"""
    try:
        from PySide6.QtGui import QGuiApplication
        from PySide6.QtWidgets import QMenu, QMainWindow

        app = QGuiApplication.instance()
        if app is None or not app.screens() or _hidden:
            return  # 没屏/还处在空屏藏匿态：交给 hide/restore 流程
        touched = 0
        for widget in app.topLevelWidgets():
            try:
                if not widget.isVisible() or isinstance(widget, QMenu):
                    continue
                if isinstance(widget, QMainWindow):
                    from desktop.ui.native_minimize import (
                        enable_native_minimize,
                    )

                    enable_native_minimize(widget)
                widget.hide()
                widget.show()
                widget.update()
                touched += 1
            except RuntimeError:
                continue  # C++ 对象已删
        from utils.crash_log import breadcrumb

        breadcrumb(f"屏幕重配置收敛：刷新 {touched} 个顶层窗口"
                   "（重新上屏 + 主窗最小化样式位重补）")
    except Exception:  # noqa: BLE001
        pass


def _hide_all() -> None:
    """屏幕清零：藏起所有可见顶层窗口（只做一次，重复事件不叠）。"""
    if _hidden:
        return
    try:
        from PySide6.QtGui import QGuiApplication

        app = QGuiApplication.instance()
        if app is None:
            return
        for widget in app.topLevelWidgets():
            try:
                if widget.isVisible():
                    _hidden.append(widget)
                    widget.hide()
            except RuntimeError:
                continue  # C++ 对象已删，跳过
        if _hidden:
            from utils.crash_log import breadcrumb

            breadcrumb(f"空屏藏匿：已隐藏 {len(_hidden)} 个顶层窗口，"
                       "屏幕恢复时自动摆回")
    except Exception:  # noqa: BLE001
        pass


def _restore_all() -> None:
    """屏幕回来：把藏过的窗口原样摆回（show 保留最大化状态）。"""
    while _hidden:
        widget = _hidden.pop()
        try:
            widget.show()
        except RuntimeError:
            continue
    from utils.crash_log import breadcrumb

    breadcrumb("屏幕恢复：被藏匿的顶层窗口已摆回")


def _connect_screen(screen) -> None:  # noqa: ANN001
    """给一块屏挂几何/DPI 变化的取证钩子（含 screenAdded 带来的新屏）。"""
    try:
        screen.geometryChanged.connect(
            lambda *_: _handle("几何变化", screen))
        screen.logicalDotsPerInchChanged.connect(
            lambda *_: _handle("缩放变化", screen))
    except Exception:  # noqa: BLE001
        pass


def install(app) -> None:  # noqa: ANN001 - QApplication
    """装上屏幕生命周期守卫（幂等；失败静默，绝不抛）。"""
    global _installed
    if _installed:
        return
    _installed = True
    try:
        app.screenAdded.connect(_on_screen_added)
        app.screenRemoved.connect(_on_screen_removed)
        app.primaryScreenChanged.connect(_on_primary_changed)
        for screen in app.screens():
            _connect_screen(screen)
        from utils.crash_log import breadcrumb

        breadcrumb(f"屏幕守卫就位：现存 {len(app.screens())} 块")
    except Exception:  # noqa: BLE001 - 守卫装不上不该拦住界面
        _installed = False


def _on_screen_added(screen) -> None:  # noqa: ANN001
    _connect_screen(screen)
    _handle("新增", screen)


def _on_screen_removed(_screen) -> None:
    _handle("移除")


def _on_primary_changed(_screen) -> None:
    _handle("主屏变更")


def hidden_count() -> int:
    """当前被藏匿的顶层窗口数（自测/排查用）。"""
    return len(_hidden)
