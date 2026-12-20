# -*- coding: utf-8 -*-
"""只按**当前页**报尺寸的 ``QStackedWidget``。

## 为什么需要

Qt 的 ``QStackedWidget`` 把**所有**页（包括当前隐藏的）的最小尺寸取最大值
作为自己的 ``minimumSizeHint``。于是「创建任务」页里"常规任务 / 聚合任务"
切换面板时，常规任务的滚动高度被更高的聚合任务页撑住：图上早就没内容了，
页面还能往下滚一大段空白；反过来切到聚合任务也拿不到它自己该有的高度。

这个控件在切换页时把隐藏页的尺寸贡献摘掉（只报当前页），并在
``currentChanged`` 时 ``updateGeometry()``，让外层滚动区的高度跟着当前页走。
"""

from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QStackedWidget, QWidget


class CurrentPageStack(QStackedWidget):
    """``QStackedWidget`` + 「最小/建议尺寸只看当前页」。"""

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.currentChanged.connect(self._on_current_changed)

    def _on_current_changed(self, _index: int) -> None:
        # 切页后外层布局必须重新问一次尺寸（否则仍按切页前的几何排）
        self.updateGeometry()

    def sizeHint(self) -> QSize:  # noqa: N802 - Qt 命名
        current = self.currentWidget()
        if current is None:
            return super().sizeHint()
        return current.sizeHint()

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - Qt 命名
        current = self.currentWidget()
        if current is None:
            return super().minimumSizeHint()
        return current.minimumSizeHint()


__all__ = ["CurrentPageStack"]
