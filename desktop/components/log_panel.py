# -*- coding: utf-8 -*-
"""执行日志：底部状态条 + 点击唤出的浮层。

原来日志是页面底部一张常驻卡片——空闲时是一块空白卡占着位置，展开时又把
预览区压扁。现在拆成两层：

- **状态条**（常驻，高 28px，不画卡片底，只画一条上分隔线）：状态圆点 +
  标题 + 最近一条输出，右侧是展开按钮。整条可点，点击即唤出浮层。
  出错时圆点与摘要变红，不打开也能看到。
- **浮层**（按需）：从状态条上方升起，盖在预览区下缘而**不挤压**布局，内含
  完整日志（等宽字体，方便看堆栈与路径）。「清空日志」**悬浮**在日志区
  右下角、不占布局空间（用户 2026-12-01）。Esc、点击浮层外或再点状态条关闭。

浮层是状态条父控件（详情页）的子控件，因此只在首次打开时才挂到页面上，
并随状态条的位置/尺寸重排。
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtCore import QEvent, QPoint, QRectF, Qt
from PySide6.QtGui import QColor, QPainter

if TYPE_CHECKING:
    # 仅用于类型标注；`from __future__ import annotations` 下注解不求值，
    # 但名字仍需存在，否则 pyflakes 报 undefined name。
    from PySide6.QtWidgets import QTextEdit
from PySide6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QSizePolicy, QWidget,
)
from qfluentwidgets import FluentIcon as FIF, TextEdit, ToolButton

from desktop.ui import theme as T
from desktop.ui.widgets import Card, Divider, apply_to, ui_font

#: 常驻状态条高度（2026-12-01 用户：压小的是**这条空间**，不是按钮——
#: 按钮保持原 26px 高度不动；28 = 26 + 上下各 1px 呼吸边距）
BAR_HEIGHT = 28
#: 浮层默认高度；上方空间不足时自动收窄
POPUP_HEIGHT = 260
#: 浮层与状态条之间的留白
POPUP_GAP = 6
#: 浮层最小高度（再矮就不值得显示了）
POPUP_MIN_HEIGHT = 140

#: 判定"这条输出是错误"的关键字（只看最后一行）
_ERROR_KEYS = ("错误", "失败", "Traceback", "[stderr]", "Error")


def apply_log_view_style(view: QTextEdit) -> None:
    """给日志文本域套上"浅底内嵌字段"样式。

    样式必须设在控件自身、而不是写进 `style.py` 的全局 QSS：
    qfluentwidgets 的 `TextEdit` 在构造时会给控件设置自己的样式表，而控件级
    样式表的优先级高于应用级，写在全局 QSS 里的 `#logView` 规则会被它盖掉
    （实测底色始终是白的、描边也不生效）。
    """
    view.setStyleSheet(
        f"QTextEdit#logView {{"
        f" background: {T.SURFACE_SOFT};"
        f" border: 1px solid {T.BORDER};"
        f" border-radius: {T.RADIUS_MD}px;"
        f" padding: 6px 8px;"
        f"}}"
    )


class _LogOverlay(Card):
    """浮在页面上方的日志浮层：标题行 + 完整日志文本域。

    对外的 ``log_view`` 就是这里的 QTextEdit，页面各处沿用
    ``self.log_view.append`` 的既有调用方式。
    """

    def __init__(self, parent=None):
        """构建标题行（含关闭按钮）、分隔线与日志文本域。"""
        super().__init__(
            parent, padding=T.SPACE_SM, spacing=T.SPACE_SM, radius=T.RADIUS_LG,
            fill=T.SURFACE, border=T.BORDER_STRONG,
        )
        self.setObjectName("logOverlay")
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)

        header = QHBoxLayout()
        header.setContentsMargins(T.SPACE_XS, 0, 0, 0)
        header.setSpacing(T.SPACE_SM)
        title = QLabel("执行日志")
        apply_to(title, T.SIZE_CAPTION, bold=True, color=T.INK)
        header.addWidget(title)
        header.addStretch()
        self.close_button = ToolButton(FIF.CLOSE)
        self.close_button.setToolTip("收起日志（Esc）")
        self.close_button.setFixedSize(26, 26)
        header.addWidget(self.close_button)
        self.box.addLayout(header)
        self.box.addWidget(Divider())

        self.log_view = TextEdit()
        self.log_view.setObjectName("logView")
        self.log_view.setReadOnly(True)
        self.log_view.setFont(ui_font(T.SIZE_CAPTION))
        apply_log_view_style(self.log_view)
        self.box.addWidget(self.log_view, 1)

        # ---- 「清空日志」悬浮在日志区右下角（用户 2026-12-01）----
        # ⚠️ **不是布局里的一行**：它是 log_view 的子控件，盖在灰色日志区
        # 上面、不占任何布局空间（上一版单独占一行，把日志区压矮了一截）。
        # 挂在 log_view（而非其 viewport）上 ⇒ 文本滚动时按钮**不动**；
        # 日志区尺寸一变（浮层定位/窗口缩放）就按它的 Resize 事件重贴右下角。
        self.clear_button = ToolButton(FIF.DELETE, self.log_view)
        self.clear_button.setToolTip("清空日志")
        self.clear_button.setFixedSize(26, 26)
        self.log_view.installEventFilter(self)
        self._place_clear_button()

    def _place_clear_button(self) -> None:
        """把悬浮的清空按钮贴到日志区**右下角**（随日志区尺寸变化重贴）。"""
        btn = self.clear_button
        log = self.log_view
        btn.move(log.width() - btn.width() - 8, log.height() - btn.height() - 8)
        btn.raise_()

    def eventFilter(self, obj, event) -> bool:  # noqa: N802 (Qt 命名)
        """日志文本域尺寸一变就把悬浮按钮重贴右下角（首建/浮层定位都靠它）。"""
        if obj is self.log_view and event.type() == QEvent.Type.Resize:
            self._place_clear_button()
        return False


class LogPanel(QWidget):
    """执行日志状态条：一行摘要，点击唤出日志浮层。

    ``log_view`` 属性指向浮层里的 QTextEdit，页面各处沿用既有的
    ``self.log_view.append(...)`` 调用方式，无需改动调用点。
    """

    def __init__(self, parent=None):
        """构建状态条外观与（尚未挂到页面上的）日志浮层。"""
        super().__init__(parent)
        self._expanded = False
        self._filter_installed = False
        # 浮层先建出来（未 show 也未挂父），这样 log_view 在页面组装阶段
        # （self.log_view = self.log_panel.log_view）就已经可用
        self._overlay = _LogOverlay()
        self.log_view = self._overlay.log_view
        # 「清空日志」住进浮层右下角（用户 2026-12-01），但 ``clear_button``
        # 属性**保留在面板上**：详情页 progress_ui 与独立任务 base.py 都连着
        # ``log_panel.clear_button.clicked``（它们要顺带清掉合并器里压着的行），
        # 改名/挪走会静默断掉这层接线。
        self.clear_button = self._overlay.clear_button

        self.setFixedHeight(BAR_HEIGHT)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setToolTip("点击查看完整执行日志")

        row = QHBoxLayout(self)
        # 左侧留出 18px 给自绘的状态圆点
        row.setContentsMargins(18, 0, 0, 0)
        row.setSpacing(T.SPACE_SM)

        self.title = QLabel("执行日志")
        apply_to(self.title, T.SIZE_CAPTION, bold=True, color=T.INK_SOFT)
        row.addWidget(self.title)

        self.summary = QLabel("暂无输出")
        apply_to(self.summary, T.SIZE_CAPTION, color=T.INK_FAINT)
        row.addWidget(self.summary, 1)

        self.toggle_button = ToolButton(FIF.UP)
        self.toggle_button.setToolTip("展开 / 收起执行日志")
        self.toggle_button.setFixedSize(26, 26)
        self.toggle_button.clicked.connect(self.toggle)
        row.addWidget(self.toggle_button)

        #: 「打开任务目录」（用户 2026-10-06：从页头**移到右下角**；2026-10-18
        #: 改成图标 + 文字）。⚠️ **宿主挂进来**而不是本类自己建：本面板是通用
        #: 组件，**不知道**任务是什么、也没有 store——"打开哪个目录"是详情页的
        #: 事。让宿主 :meth:`set_task_dir_action` 交来一个已接好线的按钮，本
        #: 面板只管摆位。
        self.task_dir_slot = QWidget()
        self._task_dir_layout = QHBoxLayout(self.task_dir_slot)
        self._task_dir_layout.setContentsMargins(0, 0, 0, 0)
        self._task_dir_layout.setSpacing(0)
        row.addWidget(self.task_dir_slot)

        self.clear_button.clicked.connect(self.log_view.clear)
        self._overlay.close_button.clicked.connect(lambda: self.set_expanded(False))
        self.log_view.textChanged.connect(self._refresh_bar)
        self._sync_arrow()

    # ------------------------------------------------------------------ 状态
    def set_task_dir_action(self, button) -> None:
        """把宿主做好的「打开任务目录」按钮摆到状态条**最右端**（右下角）。

        ⚠️ **在尺寸计算前设进去**：状态条是 ``setFixedHeight(BAR_HEIGHT)`` 的
        固定高控件，布局在 ``show`` 时才算；按钮晚一步挂进来虽然也显示得下，
        但自测里"它在不在、在哪"的几何断言会读到未生效的布局。宿主应在
        构造完面板后立刻调本方法。
        """
        if button is None:
            return
        self._task_dir_layout.addWidget(button)
        button.show()

    def toggle(self) -> None:
        """在展开 / 收起之间切换（取反当前状态）。"""
        self.set_expanded(not self._expanded)

    def set_expanded(self, expanded: bool) -> None:
        """展开或收起日志浮层，并同步箭头方向与状态条摘要。

        展开时把浮层挂到页面、定位到状态条正上方并显示，同时滚到底部；
        收起时仅隐藏浮层（日志内容保留）。
        """
        expanded = bool(expanded)
        if expanded:
            self._attach_overlay()
            self._position_overlay()
            self._overlay.show()
            self._overlay.raise_()
            bar = self.log_view.verticalScrollBar()
            bar.setValue(bar.maximum())
            self._install_filter()
        else:
            self._overlay.hide()
            self._remove_filter()
        self._expanded = expanded
        self._sync_arrow()
        self._refresh_bar()

    def _last_nonempty_line(self) -> str:
        """日志里最后一条非空行。

        ⚠️ **不许用 `toPlainText()`**（2026-09-26 审计）：那是**整篇日志的拷贝**，
        而逐页打印的阶段会连着追加几百上千行 → 每来一行就拷一次全文再
        `splitlines()` 一次，整体 O(n²)，日志越长界面越卡（detect/extract 跑起来
        尤其明显）。QTextDocument 的 `lastBlock()` 直接给最后一段，代价与长度无关；
        末端连续空行才往回走几步。

        ⚠️ **块内可能含 ``\\n``**（`desktop.ui.log_throttle.LogCoalescer` 一次
        ``append`` 多行的结果），所以取"最后一段"之后还要按 ``\\n`` 拆行取最后一个
        非空片段 —— 否则状态条摘要会显示一整块多行文本。
        """
        doc = self.log_view.document()
        block = doc.lastBlock()
        while block.isValid():
            text = block.text()
            for piece in reversed(text.splitlines()):
                if piece.strip():
                    return piece
            block = block.previous()
        return ""

    def _state(self, last_line: str | None = None) -> str:
        """当前日志状态：``error`` / ``info`` / ``idle``（决定圆点与摘要颜色）。"""
        line = self._last_nonempty_line() if last_line is None else last_line
        if not line.strip():
            return "idle"
        return "error" if any(k in line for k in _ERROR_KEYS) else "info"

    def _sync_arrow(self) -> None:
        self.toggle_button.setIcon(FIF.DOWN if self._expanded else FIF.UP)

    def _refresh_bar(self) -> None:
        """按日志内容刷新状态圆点与摘要行（每条日志都调，必须 O(1)）。

        ⚠️ 顺手 ``raise_()``：日志正在刷说明这个阶段在跑，而此时**别的兄弟控件
        会被抬上来**（预览刷新、懒加载面板构造、hover 时被 raise_ 的工具列……），
        浮层一旦被压下去就成了"看得见、点不动"（用户 2026-10-16 报的 × 点不动
        就是这一类）。每次刷新把它摁回最上层，代价 O(1)。
        """
        if self._expanded:
            self._overlay.raise_()
        last = self._last_nonempty_line()
        state = self._state(last)
        if state == "idle":
            self.summary.setText("暂无输出")
            apply_to(self.summary, T.SIZE_CAPTION, color=T.INK_FAINT)
        else:
            elided = self.summary.fontMetrics().elidedText(
                last,
                Qt.TextElideMode.ElideRight,
                max(self.width() - 180, 120),
            )
            self.summary.setText(elided)
            apply_to(
                self.summary, T.SIZE_CAPTION,
                color=T.DANGER if state == "error" else T.INK_SOFT,
            )
        self.update()

    # ------------------------------------------------------------------ 浮层
    def _attach_overlay(self) -> None:
        """把浮层挂到状态条的父控件（详情页）上，成为覆盖层。"""
        host = self.parentWidget()
        if host is None or self._overlay.parentWidget() is host:
            return
        self._overlay.setParent(host)
        self._overlay.setWindowFlags(Qt.WindowType.Widget)

    def _position_overlay(self) -> None:
        """把浮层定位到状态条正上方，宽度与状态条对齐、高度自适应。"""
        host = self._overlay.parentWidget()
        if host is None:
            return
        top_left = self.mapTo(host, QPoint(0, 0))
        available = top_left.y() - POPUP_GAP
        height = max(POPUP_MIN_HEIGHT, min(POPUP_HEIGHT, available))
        self._overlay.setGeometry(
            top_left.x(), top_left.y() - height, self.width(), height
        )
        # 每次重排都把它抬到最上层：页面里任何"后 show / 后 raise_()"的兄弟控件
        # 都会盖住它（见 _refresh_bar 与 _overlay_hit 的注释）。
        self._overlay.raise_()

    # ------------------------------------------------------------- 事件处理
    def _install_filter(self) -> None:
        app = QApplication.instance()
        if app is not None and not self._filter_installed:
            app.installEventFilter(self)
            self._filter_installed = True

    def _remove_filter(self) -> None:
        app = QApplication.instance()
        if app is not None and self._filter_installed:
            app.removeEventFilter(self)
            self._filter_installed = False

    @staticmethod
    def _hit(widget: QWidget, global_pos: QPoint) -> bool:
        """全局坐标是否落在控件可见区域内。"""
        return widget.isVisible() and widget.rect().contains(
            widget.mapFromGlobal(global_pos)
        )

    @classmethod
    def _overlay_hit(cls, overlay: QWidget, global_pos: QPoint) -> bool:
        """浮层是否**真正接住**了这个点——按 z 序判，不只看几何。

        ⚠️ 只看 ``rect().contains`` 会漏掉一类真实故障（用户 2026-10-16 报
        「执行日志浮层的 × 点不动」）：详情页里总有别的兄弟控件在**叠放上压过
        浮层**（预览卡刷新、懒面板构造、hover 后被 raise_ 的工具列、透明遮罩……），
        此时这个点在**几何上属于浮层、事件却落到那个兄弟控件上** —— 于是 × 点不动，
        连"点浮层外收起"的兜底也不触发（几何判定说"在浮层里"，不该收起）。
        这里从宿主往下逐层找**该点最上层的控件**，只有它是浮层或其后代才算真命中。
        """
        if not cls._hit(overlay, global_pos):
            return False
        host = overlay.parentWidget()
        if host is None:
            return True
        top: QWidget = host
        while True:
            child = top.childAt(top.mapFromGlobal(global_pos))
            if child is None:
                break
            top = child
        if top is host:
            return True     # 该点上没有子控件 ⇒ 就是浮层自己（几何已经判过一遍）
        return top is overlay or overlay.isAncestorOf(top)

    def eventFilter(self, obj, event) -> bool:  # noqa: N802 (Qt 命名)
        """浮层打开期间：Esc 或点击浮层/状态条之外的任意位置即收起。

        ⚠️ 判"在不在浮层里"用的是 :meth:`_overlay_hit`（**带 z 序**）而不是裸几何：
        被别的兄弟控件盖住时，点那儿按"点在浮层外"处理 —— 收起浮层，而不是
        一声不响地把点击吞掉（那正是"× 点不动"给人的观感）。
        """
        if not self._expanded:
            return False
        etype = event.type()
        if etype == QEvent.Type.KeyPress:
            if event.key() == Qt.Key.Key_Escape:
                self.set_expanded(False)
                return True
        elif etype == QEvent.Type.MouseButtonPress:
            pos = event.globalPosition().toPoint()
            # 点状态条本身交给它自己的 mouseRelease 处理（切换），避免闪烁
            if not self._overlay_hit(self._overlay, pos) and not self._hit(self, pos):
                self.set_expanded(False)
        return False

    def mouseReleaseEvent(self, event) -> None:  # noqa: N802
        """点击状态条空白处即可唤出 / 收起浮层。"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.toggle()
        super().mouseReleaseEvent(event)

    def resizeEvent(self, event) -> None:  # noqa: N802
        super().resizeEvent(event)
        self._refresh_bar()
        if self._expanded:
            self._position_overlay()

    def moveEvent(self, event) -> None:  # noqa: N802
        super().moveEvent(event)
        if self._expanded:
            self._position_overlay()

    def paintEvent(self, event) -> None:  # noqa: N802
        """画一条上分隔线与状态圆点（不画卡片底，比整张卡片轻）。"""
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(0, 0, self.width(), 1, QColor(T.BORDER_SOFT))
        state = self._state()
        dot = QColor(
            T.DANGER if state == "error"
            else T.ACCENT if state == "info"
            else T.INK_DISABLED
        )
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(dot)
        painter.drawEllipse(
            QRectF(6.0, self.height() / 2 - 3.5, 7.0, 7.0)
        )
