# -*- coding: utf-8 -*-
"""QTBUG-135335 的兜底：宿主窗口 expose 之后**强制标脏重绘一次**。

上游 bug（不是我们的代码问题）
------------------------------
`QTBUG-135335 Qt widgets don't always repaint in response to expose events`
（报告人 Vlad Zahorodnii / KWin，指派 Tor Arne Vestbø，**影响版本仅 6.10**，
状态 ``Reported``，无修复版本，更新于 2025-11-21）：

    QtWayland QPA 依赖一个假设：窗口需要新内容时发 expose，客户端就会重绘。
    但 widget 程序里常常相反——QPA 发了 expose，``QWidgetRepaintManager``
    **直接把请求丢掉**（哪怕窗口尺寸已经变了）。

对我们的现象来说这正是那根钉子：临时窗（图片预览）盖住宿主再关掉时，合成器把
宿主从 "suspended" 放回 "resumed"、QtWayland 也就发一条 expose 要求出新的帧；
可 QWidgetRepaintManager 认为"尺寸没变、没什么要画的" ⇒ **整页永远停在最后一帧**。
而输入与逻辑完全不受影响（点击照收、状态照变、点图片还能再弹一次），Python 栈上
也什么都看不到——就是我们追了一整天的那份现场。

兜底做法
--------
在宿主 ``QWindow`` 上拦 ``Expose``；**只看"未暴露 → 暴露"这一刻**，替它调一次
``QWidget.update()``——把重绘引回 Qt 认可的脏区路径，repaint manager 不会丢。
平时移动/缩放的 expose 不动，避免多余整窗重绘（也就不会有闪）。

⚠️ 只在原生 Wayland 上装：xcb 下没有这个 bug（用户实测：同一份代码
``QT_QPA_PLATFORM=xcb`` 完全正常），Linux 现在默认就走 xcb（见
``desktop/ui/qt_platform.py``）。这条是给"显式想留在原生 Wayland"的人兜底的。
"""

from __future__ import annotations

import time

from PySide6.QtCore import QEvent, QObject

#: 兜底日志的最小间隔（秒）：触发一次记一行，连发时按这个节流。
LOG_EVERY_S = 2.0


def should_repaint(was_exposed: bool, now_exposed: bool) -> bool:
    """要不要补一次整窗重绘：**只在"未暴露 → 暴露"这一跳**。

    其余情况（一直暴露、转为未暴露）都不补：前者不该多画，后者画了也看不见。
    """
    return bool(now_exposed) and not bool(was_exposed)


class ExposeRepaintFilter(QObject):
    """挂在宿主 ``QWindow`` 上：expose 后按需补一次 ``update()``。"""

    def __init__(self, window) -> None:  # noqa: ANN001 - QWidget
        """``window`` 须是已上屏的顶层控件（``windowHandle()`` 非空）。"""
        super().__init__(window)
        self._window = window
        self._exposed = self._current()
        #: 生效次数（自测/排障用）
        self.repaints = 0
        self._last_log = 0.0

    # ------------------------------------------------------------------ 内部
    def _current(self) -> bool:
        try:
            handle = self._window.windowHandle()
            return bool(handle is not None and handle.isExposed())
        except (RuntimeError, AttributeError):
            return False

    def _log(self, text: str) -> None:
        """写一行留痕（节流；取证设施失败静默）。

        ⚠️ 这是排查"Wayland 下页面还冻不冻"的唯一信号：正常使用它**不该**频繁出现；
        如果关一次弹窗就冒一行、页面却还是不动，说明这条兜底不够，得回去看
        ``QWidgetRepaintManager`` 的 flush 侧。
        """
        now = time.monotonic()
        if now - self._last_log < LOG_EVERY_S:
            return
        self._last_log = now
        try:
            from utils.crash_log import breadcrumb

            breadcrumb(text)
        except Exception:  # noqa: BLE001 - 取证设施不许影响功能
            pass

    def eventFilter(self, obj, event) -> bool:  # noqa: N802 - Qt 签名
        try:
            if event.type() != QEvent.Type.Expose:
                return False
            now = self._current()
            was, self._exposed = self._exposed, now
            if should_repaint(was, now):
                self.repaints += 1
                # 走 QWidget::update()：标脏 → 由 repaint manager 自己合成一次
                self._window.update()
                self._log(f"[expose] 重新可见 → 补一次整窗重绘"
                          f"（第 {self.repaints} 次）")
        except Exception:  # noqa: BLE001 - 过滤器里绝不能抛
            pass
        return False  # 只看不拦（Expose 仍交给 Qt 自己处理）


def install(window) -> "ExposeRepaintFilter | None":
    """给宿主窗口装上兜底（幂等；非原生 Wayland 返回 ``None`` 不装）。

    为什么挑平台：这个 bug 只在原生 Wayland 的 widget 程序上观察到；xcb/Windows/
    macOS 装了只会多一次无害的 ``update()``，没必要。
    """
    from PySide6.QtGui import QGuiApplication

    try:
        if not str(QGuiApplication.platformName()).startswith("wayland"):
            return None
        handle = window.windowHandle()
        if handle is None:
            return None  # 还没上屏：等 showEvent 再装
    except (RuntimeError, AttributeError):
        return None

    existing = getattr(window, "_expose_repaint", None)
    if existing is not None:
        return existing
    watch = ExposeRepaintFilter(window)
    handle.installEventFilter(watch)
    window._expose_repaint = watch  # type: ignore[attr-defined]
    return watch
