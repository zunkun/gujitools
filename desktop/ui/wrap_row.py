# -*- coding: utf-8 -*-
"""一行放不下就把尾部「动作区」换到下一行的布局。

背景（2026-12-25 用户截图）：PDF 排版预览顶部是「版面编辑 / 打印效果 / 原图」
分段开关 +「撤销本页修改 / 下载本页图片 / 打印本页」三颗按钮，原来硬塞在一条
``QHBoxLayout`` 里。宽屏够放时没事，但窗口一窄（1440 宽的机器上右侧控制面板
一宽，或 1366×768 @125% 这种逻辑宽只有 ~1092 的屏）整行宽度小于控件最小宽
之和时，``QHBoxLayout`` 会把所有控件压到最小宽度以下：按钮互相叠字、开关的
各段文字也糊成一团。

规则：

- **宽屏不动**：一行放得下时与原来的 ``QHBoxLayout`` 逐像素一致——主控件
  （分段开关）贴左，``addStretch()`` 之后的动作按钮贴右、同一基线居中；
- **窄屏折行**：放不下时主控件独占第一行，动作按钮整体换到下一行并**左对齐**
  （与上方主控件左缘对齐，用户 2026-12-25 要求；贴右会显得悬空）；
  一行还放不下就继续按可用宽度贪心折行；
- **不索取整行宽度**：``minimumSize`` 只取「单个最宽控件」，不把容器撑宽——
  这是窗口被缩小后不再溢出的根据；高度经 ``heightForWidth`` 交给父布局按
  实际折行数分配（父布局必须支持 hfw，``QBoxLayout`` 默认支持）。

写法与普通布局一致::

    row = WrapRowLayout(spacing=T.SPACE_SM)
    row.addWidget(self.toggle)
    row.addStretch()                 # 此后的控件算「动作区」，靠右并在必要时折行
    row.addWidget(self.reset_button)
    parent_layout.addLayout(row)
"""

from __future__ import annotations

from PySide6.QtCore import QRect, QSize, Qt
from PySide6.QtWidgets import QLayout, QLayoutItem, QSizePolicy, QSpacerItem


class WrapRowLayout(QLayout):
    """主控件 + 动作区的一行工具栏；放不下时动作区整体换到下一行。"""

    def __init__(self, parent=None, spacing: int = 6):
        """``spacing`` 为控件之间与折行后的行距（像素）。"""
        super().__init__(parent)
        self._items: list[QLayoutItem] = []
        self._spacing = int(spacing)
        self.setContentsMargins(0, 0, 0, 0)

    # ------------------------------------------------------------------ 装配
    def addItem(self, item: QLayoutItem) -> None:
        self._items.append(item)

    def addStretch(self, stretch: int = 0) -> None:  # noqa: ARG002 - 与 QBoxLayout 同签名
        """放一个水平伸缩项：它把当前位置分成「左侧主控件」与「右侧动作区」。

        动作区在宽屏时靠右；折到下一行后改为左对齐（见 ``_arrange``）。
        """
        self.addItem(
            QSpacerItem(0, 0, QSizePolicy.Policy.Expanding,
                        QSizePolicy.Policy.Minimum)
        )

    def count(self) -> int:
        return len(self._items)

    def itemAt(self, index: int) -> QLayoutItem | None:
        if 0 <= index < len(self._items):
            return self._items[index]
        return None

    def takeAt(self, index: int) -> QLayoutItem | None:
        if 0 <= index < len(self._items):
            return self._items.pop(index)
        return None

    # -------------------------------------------------------------- QLayout 几何
    def expandingDirections(self) -> Qt.Orientation:
        return Qt.Orientation(0)

    def hasHeightForWidth(self) -> bool:
        return True

    def heightForWidth(self, width: int) -> int:
        return self._arrange(QRect(0, 0, width, 0), test_only=True)

    def setGeometry(self, rect: QRect) -> None:
        super().setGeometry(rect)
        self._arrange(rect, test_only=False)

    def sizeHint(self) -> QSize:
        """首选尺寸 = 单行并排（宽屏形态）：父布局按它决定是否需要折行。"""
        lead, trail = self._sections()
        width = self._row_width(lead)
        if trail:
            width += (self._spacing if lead else 0) + self._row_width(trail)
        height = max(
            (it.sizeHint().height() for it in lead + trail),
            default=0,
        )
        return QSize(width, height)

    def minimumSize(self) -> QSize:
        """最小尺寸只取「最宽的单个控件」：折行后不需要整行宽度。"""
        widgets = [
            it for it in self._visible()
            if it.widget() is not None
        ]
        width = max(
            (it.minimumSize().width() for it in widgets),
            default=0,
        )
        height = max(
            (it.sizeHint().height() for it in widgets),
            default=0,
        )
        margin = self.contentsMargins()
        return QSize(
            width + margin.left() + margin.right(),
            height + margin.top() + margin.bottom(),
        )

    # ------------------------------------------------------------------ 内部
    def _visible(self) -> list[QLayoutItem]:
        """参与布局的项：隐藏控件跳过，伸缩项保留（它是分界标记）。"""
        result: list[QLayoutItem] = []
        for item in self._items:
            widget = item.widget()
            if widget is not None and widget.isHidden():
                continue
            result.append(item)
        return result

    def _sections(self) -> tuple[list[QLayoutItem], list[QLayoutItem]]:
        """按伸缩项切成（左侧主控件，右侧动作区）。"""
        lead: list[QLayoutItem] = []
        trail: list[QLayoutItem] = []
        after_stretch = False
        for item in self._visible():
            if item.spacerItem() is not None:
                after_stretch = True
                continue
            (trail if after_stretch else lead).append(item)
        return lead, trail

    def _row_width(self, items: list[QLayoutItem]) -> int:
        return (
            sum(it.sizeHint().width() for it in items)
            + self._spacing * max(0, len(items) - 1)
        )

    def _arrange(self, rect: QRect, test_only: bool) -> int:
        """计算并（非 ``test_only`` 时）落位；返回含边距的总高度。"""
        margin = self.contentsMargins()
        available = max(1, rect.width() - margin.left() - margin.right())
        left = rect.x() + margin.left()
        top = rect.y() + margin.top()
        spacing = self._spacing
        lead, trail = self._sections()
        lead_w = self._row_width(lead)
        trail_w = self._row_width(trail)

        if trail and lead_w + (spacing if lead else 0) + trail_w <= available:
            # 宽屏：同一行，主控件贴左、动作按钮贴右
            row_h = max(it.sizeHint().height() for it in lead + trail)
            if not test_only:
                self._place_line(lead, left, top, row_h, spacing, test_only)
                self._place_line(
                    trail, left + available - trail_w, top, row_h, spacing,
                    test_only,
                )
            bottom = top + row_h
        else:
            # 窄屏：主控件一行，动作区折到下面（每行贴右）
            bottom = top
            if lead:
                bottom = self._place_rows(
                    lead, left, bottom, available, align_right=False,
                    test_only=test_only,
                )
            if trail:
                if lead:
                    bottom += spacing
                # 折行后左对齐（与上方主控件同左缘），不再贴右
                bottom = self._place_rows(
                    trail, left, bottom, available, align_right=False,
                    test_only=test_only,
                )
        return bottom - rect.y() + margin.bottom()

    def _place_rows(self, items: list[QLayoutItem], left: int, top: int,
                    available: int, *, align_right: bool,
                    test_only: bool) -> int:
        """把 ``items`` 按可用宽度贪心折成多行；返回底部 y 坐标。"""
        if not items:
            return top
        spacing = self._spacing
        rows: list[list[QLayoutItem]] = []
        current: list[QLayoutItem] = []
        current_w = 0
        for item in items:
            width = item.sizeHint().width()
            needed = width if not current else current_w + spacing + width
            if current and needed > available:
                rows.append(current)
                current, current_w = [item], width
            else:
                current.append(item)
                current_w = needed
        if current:
            rows.append(current)

        y = top
        for index, row in enumerate(rows):
            if index:
                y += spacing
            row_h = max(it.sizeHint().height() for it in row)
            row_w = self._row_width(row)
            x = left + (max(0, available - row_w) if align_right else 0)
            self._place_line(row, x, y, row_h, spacing, test_only)
            y += row_h
        return y

    @staticmethod
    def _place_line(items: list[QLayoutItem], x: int, top: int, row_h: int,
                    spacing: int, test_only: bool) -> None:
        """一行内从左到右落位（等距 ``spacing``），纵向按行高居中。"""
        if test_only:
            return
        for index, item in enumerate(items):
            if index:
                x += spacing
            hint = item.sizeHint()
            y = top + max(0, (row_h - hint.height()) // 2)
            item.setGeometry(QRect(x, y, hint.width(), hint.height()))
            x += hint.width()
