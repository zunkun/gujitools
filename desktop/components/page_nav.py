# -*- coding: utf-8 -*-
"""页码切换控件：上一页 / 下一页（图片拼版与各步骤预览共用）。

用户 2026-12-28：「所有步骤右下角要有 页码切换上一页下一页，跟 图片拼版
一样的组件」。两按钮的图标、文案、提示与启用规则（首页禁用上一页、末页
禁用下一页）只在 :class:`PageNav` 实现一次；步骤预览用
:func:`bind_strip_navigation` 把它接到左侧缩略图条上，图片拼版自己管状态。
"""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QHBoxLayout, QWidget
from qfluentwidgets import FluentIcon as FIF, PushButton

from desktop.ui import theme as T


class PageNav(QWidget):
    """「上一页 / 下一页」两按钮；只发 ``step_requested(delta)``，不碰业务。"""

    #: 翻页增量：``-1`` 上一页 / ``+1`` 下一页
    step_requested = Signal(int)

    def __init__(self, parent=None, *, noun: str = ""):
        """``noun``：提示语里的对象（拼版传「拼版」，步骤预览不传）。"""
        super().__init__(parent)
        self._current = -1
        self._total = 0
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(T.SPACE_SM)

        prev_target = f"上一页{noun}" if noun else "上一页"
        self.prev_button = PushButton(FIF.PAGE_LEFT, "上一页")
        self.prev_button.setToolTip(f"切到{prev_target}（← / ↑）")
        self.prev_button.clicked.connect(lambda: self.step_requested.emit(-1))
        row.addWidget(self.prev_button)

        next_target = f"下一页{noun}" if noun else "下一页"
        self.next_button = PushButton(FIF.PAGE_RIGHT, "下一页")
        self.next_button.setToolTip(f"切到{next_target}（→ / ↓）")
        self.next_button.clicked.connect(lambda: self.step_requested.emit(1))
        row.addWidget(self.next_button)
        self._sync_enabled()

    def set_state(self, current: int, total: int) -> None:
        """更新当前页（0-based，-1 = 无页）与总页数，并刷新按钮启用态。"""
        self._current = int(current)
        self._total = max(0, int(total))
        self._sync_enabled()

    def current(self) -> int:
        """当前页下标（0-based，-1 = 无页）。"""
        return self._current

    def total(self) -> int:
        """总页数。"""
        return self._total

    def _sync_enabled(self) -> None:
        # 首页没有「上一页」，末页没有「下一页」；无页 / 单页两键都禁用
        self.prev_button.setEnabled(self._current > 0)
        self.next_button.setEnabled(
            0 <= self._current < self._total - 1
        )


def bind_strip_navigation(nav: PageNav, strip, total_provider) -> None:
    """把 ``PageNav`` 绑到左侧缩略图条（``ThumbStrip``）上。

    按钮点一下走 ``strip.navigate(forward)`` —— 与键盘方向键同一条路；
    启用态跟着「当前行 + 真实页数」走。除了 ``currentRowChanged``，还要
    监听 model 的增删/重置（列表换了一批、清空、删除条目都会改总页数），
    以及 ``order_changed``（打印列表删除/拖动后缓存才同步完）。
    """
    def sync(*_args) -> None:
        # 控件销毁时 QListWidget 析构清行也会发 rowsRemoved：此时 C++ 对象
        # 可能已经没了，迟到的同步直接丢弃（否则打印一串 RuntimeError）
        try:
            nav.set_state(strip.currentRow(), int(total_provider() or 0))
        except RuntimeError:
            return

    strip.currentRowChanged.connect(sync)
    model = strip.model()
    model.rowsInserted.connect(sync)
    model.rowsRemoved.connect(sync)
    model.modelReset.connect(sync)
    order_changed = getattr(strip, "order_changed", None)
    if order_changed is not None:
        order_changed.connect(sync)
    nav.step_requested.connect(lambda delta: strip.navigate(delta > 0))
    sync()


__all__ = ["PageNav", "bind_strip_navigation"]
