# -*- coding: utf-8 -*-
"""垂直缩略图条控件。"""

from __future__ import annotations

from PySide6.QtCore import QPoint, QRect, QSize, Qt, QTimer, Signal
from PySide6.QtGui import (
    QColor, QCursor, QDrag, QFontMetrics, QIcon, QPainter, QPalette, QPen, QPixmap,
)
from PySide6.QtWidgets import (
    QAbstractItemView, QListWidget, QListWidgetItem,
    QStyle, QStyledItemDelegate, QStyleOptionViewItem,
)

from desktop.ui import theme as T

#: 文字行左右留白（px）：页码/文件名只在行内居中，不贴条目边
LABEL_SIDE_MARGIN = 4
#: 文字行在字体行高之外再留的余量（px）：给下伸部与呼吸感，**不含**裁切风险
LABEL_EXTRA_H = 8
#: 选中框：圆角半径 / 边框粗细（px）。选中态**必须**有可见的框
SELECT_RADIUS = 5
SELECT_BORDER = 2
#: 悬停时条目底色的不透明度（选中是**实色**浅底，见 _ThumbDelegate）
HOVER_FILL_ALPHA = 140
#: 缩略图左右与**下方**的留白（px）。用户 2026-11-29：「选中框顶部没有完全
#: 套住图片，顶部要比图片高一点，留些空白」——条目里给图标留 padding，
#: 选中框才框得比图片大一圈，不会贴着图片边缘压住笔画。
ITEM_PAD = 6
#: 缩略图**上方**的留白（px），比左右再宽一截。用户 2026-11-29 二次反馈
#: 「padding-top 再多一点」：框顶与图片之间要明显空出一段，细边框才有
#: "套住整页"的观感，而不是压在图片上沿。
ITEM_PAD_TOP = 12


def label_band(fm: QFontMetrics) -> int:
    """文字行高度：**按字体实际行高**算，绝不低于 ``ThumbStrip.LABEL_H``。

    这是"文字只显示半截"的唯一防线（用户 2026-11-29 截图）：文字行高度一旦
    按某个固定常数给（早先 ``LABEL_H=24``、后来给页码列表的 ``32``），字体一
    变大（系统字体、样式表 font-size、高分屏换算差异）行高就会超过它，Qt 只会
    把多出来的部分**从底部裁掉**——看起来就是"文字只剩上半截"。

    改成"常数只是下限 + 跟随字体行高"之后，任何字体下都留得够。
    """
    return max(ThumbStrip.LABEL_H, int(fm.height()) + LABEL_EXTRA_H)


def thumb_item_height(display_h: int, fm: QFontMetrics) -> int:
    """条目高度 = 图实际显示高（夹在 ``[MIN_DISPLAY_H, ICON_SIZE.height()]``）
    + 文字行 + 上留白（``ITEM_PAD_TOP``）+ 下留白（``ITEM_PAD``）。

    条目高度与 :class:`_ThumbDelegate` 画图标/文字用的是同一套数：图标区
    上边让出 ``ITEM_PAD_TOP``、左右与下边各让出 ``ITEM_PAD``，文字行在图标
    之下——两处一旦各算一份就会出现"文字比留白高 ⇒ 底部被裁掉半行"
    （2026-11-29 截图）。
    """
    icon_h = max(
        ThumbStrip.MIN_DISPLAY_H,
        min(int(display_h), ThumbStrip.ICON_SIZE.height()),
    )
    return icon_h + label_band(fm) + ITEM_PAD_TOP + ITEM_PAD


class _ThumbDelegate(QStyledItemDelegate):
    """缩略图条目自绘：图标在上（上留 ``ITEM_PAD_TOP``、左右下留 ``ITEM_PAD``）、
    **文字行固定画在条目底部**。

    ⚠️ 为什么要自绘（2026-11-29）：``QStyledItemDelegate`` 自己摆文字时，文字区
    是从 ``option.decorationSize``（= 视图 ``iconSize``，恒为 116×156）往**下**推
    出来的——它只知道"图标占了多高"这个声明值，不知道条目实际多高、也不知道
    样式表 padding 又吃掉了多少。条目高度是逐条按图算的（见
    :meth:`ThumbStrip._item_hint`），两者一旦对不上，文字区就只剩几个像素，
    画出来就是"字只有上半截"。

    这里把两件事解耦：图标画在 ``条目高 - 文字行`` 的区域里，文字画满**整个**
    文字行（高度由 :func:`label_band` 按字体行高给）。文字行的位置与高度都不再
    依赖图标声明尺寸，任何字体/缩放/样式表下都完整。

    ⚠️ 选中态**自己画**（用户 2026-11-29 反馈「选中第二页，第XX页字没了」）：
    原先背景交给 ``QStyle`` 画、文字取 ``HighlightedText``（白）——可选中底色是
    浅色（主题色叠在浅底上），白字落在浅底上等于消失；而且选中底色被不透明的
    页面缩略图整个盖住，只剩文字行一条蓝带，用户根本看不出"选中了哪一页"。
    现在改成：选中 = **主题色 2px 圆角边框框住整条 + 主色浅底**，文字一律用
    ``Text``（深色），与底色对比始终够，框也一眼可见。

    ⚠️ 配色**照抄「图片拼版」左列**（``_PageEntry.paintEvent``）：边框
    ``theme.ACCENT``、选中底 ``theme.ACCENT_SOFT``。用户 2026-11-29：
    「图片拼版选中框和背景是软件系统绿色配色，将其他步骤也都改成一样的绿色
    配色」——之前这里取的是 ``palette.Highlight``（系统蓝），四个步骤里只有
    拼版是青绿色，观感割裂。
    """

    @staticmethod
    def _paint_fill(painter: QPainter, rect: QRect, color: QColor) -> None:
        """条目底色（缩略图会盖住中间，只剩四周一圈）。"""
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(color)
        painter.drawRoundedRect(
            rect.adjusted(1, 1, -1, -1), SELECT_RADIUS, SELECT_RADIUS
        )
        painter.restore()

    @staticmethod
    def _paint_frame(painter: QPainter, rect: QRect, accent: QColor) -> None:
        """选中框：主题色圆角边框，**画在最后**（缩略图之后再画，不会被盖住）。"""
        inset = SELECT_BORDER // 2
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(accent, SELECT_BORDER))
        painter.drawRoundedRect(
            rect.adjusted(inset, inset, -inset, -inset),
            SELECT_RADIUS, SELECT_RADIUS,
        )
        painter.restore()

    def paint(self, painter: QPainter, option, index) -> None:  # noqa: N802 - Qt 覆写
        opt = QStyleOptionViewItem(option)
        self.initStyleOption(opt, index)
        selected = bool(opt.state & QStyle.StateFlag.State_Selected)
        hovered = bool(
            opt.state & QStyle.StateFlag.State_MouseOver
        ) and not selected
        accent = QColor(T.ACCENT)

        if selected:
            self._paint_fill(painter, opt.rect, QColor(T.ACCENT_SOFT))
        elif hovered:
            hover = QColor(T.ACCENT_SOFT)
            hover.setAlpha(HOVER_FILL_ALPHA)
            self._paint_fill(painter, opt.rect, hover)

        band = label_band(QFontMetrics(opt.font))
        # 图标区：上边留 ITEM_PAD_TOP、左右与下边留 ITEM_PAD，选中框（画在条目
        # 边上）才比图片大一圈，顶部空出一截不贴图片上沿（用户 2026-11-29）。
        icon_rect = opt.rect.adjusted(
            ITEM_PAD, ITEM_PAD_TOP, -ITEM_PAD, -(band + ITEM_PAD)
        )
        if icon_rect.height() > 1 and not opt.icon.isNull():
            opt.icon.paint(
                painter, icon_rect,
                Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop,
            )

        text = opt.text or ""
        if text and band > 0:
            painter.save()
            painter.setFont(opt.font)
            # ⚠️ 不取 HighlightedText：选中底色是浅色时白字会"消失"（见类文档）
            painter.setPen(opt.palette.color(QPalette.ColorRole.Text))
            rect = QRect(
                opt.rect.left() + LABEL_SIDE_MARGIN,
                opt.rect.bottom() - band + 1,
                max(opt.rect.width() - 2 * LABEL_SIDE_MARGIN, 1),
                band,
            )
            painter.drawText(
                rect,
                Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter,
                QFontMetrics(opt.font).elidedText(
                    text, Qt.TextElideMode.ElideMiddle, rect.width()
                ),
            )
            painter.restore()

        if selected:
            # 最后画边框：缩略图是不透明的，先画会被它压掉一截
            self._paint_frame(painter, opt.rect, accent)


class ThumbStrip(QListWidget):
    """垂直缩略图条：图标在上、标签在下，加载完成前显示占位图。

    默认**不可拖动**（前三步的页面顺序由数据层决定）；第四步的待打印
    列表调 ``set_reorderable(True)`` 打开内部拖放排序，顺序变化发
    ``order_changed``。

    ⚠️ 条目尺寸只有一个事实来源（本类的 ``ICON_SIZE`` / ``GRID_SIZE`` /
    ``STRIP_WIDTH`` / ``DECODE_EDGE``）：调用方解码缩略图时必须用
    ``DECODE_EDGE`` 当"最长边"，不要写字面量 96——竖开本页面受**高度**
    约束，解码边取小了缩略图就只剩条目宽度的一半（缩略图看起来"没占满"）。
    """

    # 条目图标**框**：古籍页（竖开本，宽高比 ≈0.5~0.7）要尽量顶满条目宽度，
    # 所以框本身也得是竖的。早先是偏方的 96x128，竖页按"最长边=框宽 96"解码后
    # 只剩 55px 宽、约条目宽度的一半（用户反馈的正是这个）。
    ICON_SIZE = QSize(116, 156)
    # 默认文字行高度（条目布局的**下限**；真实高度跟随字体行高，见 label_band）
    LABEL_H = 24
    #: 条目之间的**可见间隙**（px）。⚠️ 这是条目外唯一的间距来源：条目
    #: 自己不再留任何余量（高度按图算，见 _item_hint），所以调间距只改这里。
    #: ⚠️ 必须定义在 ``GRID_SIZE`` **之前**：条宽算式要用它（见 STRIP_WIDTH）。
    ITEM_SPACING = 6
    # 条目网格 = 图标框 + 上留白 + 文字行 + 下留白：缩略图不贴条目边，
    # 选中框才有"比图片大一圈"的观感（见 ITEM_PAD / ITEM_PAD_TOP）
    GRID_SIZE = QSize(
        ICON_SIZE.width() + 2 * ITEM_PAD,
        ICON_SIZE.height() + LABEL_H + ITEM_PAD_TOP + ITEM_PAD,
    )
    # 控件固定宽度 = 网格宽 + **条目左右两侧的 spacing**（IconMode 下 spacing
    # 会同时加在条目左侧和右侧）+ 竖向滚动条 + 边框余量。
    # ⚠️ 少 1px 就会挤出一条横向滚动条（2026-11-29 截图底部那条细灰条）：
    # 条目 x 偏移 = ITEM_SPACING，视口宽至少要 GRID_W + 2*ITEM_SPACING。
    STRIP_WIDTH = GRID_SIZE.width() + 2 * ITEM_SPACING + 12
    # 缩略图**解码最长边**。⚠️ ImageListWorker 的 edge 是"最长边"语义：
    # 竖页受高度约束，只有取框的长边，竖页才能真的用满框宽。
    DECODE_EDGE = max(ICON_SIZE.width(), ICON_SIZE.height())

    @staticmethod
    def decode_edge(dpr: float = 1.0, base: int | None = None) -> int:
        """按 dpr 给出的缩略图**解码最长边**（调用方在**主线程**算好后传进 worker）。

        ``base`` 是逻辑像素下的基准边，默认取 ``DECODE_EDGE``（= 图标框长边）。

        ⚠️ 高分屏下条目本身是按 dpr 放大绘制的，只解码到逻辑尺寸就等于让 Qt
        再放大一次 → 缩略图发糊。这与右侧大图 ``ImageView.preview_edge`` 是
        同源问题（那边实测 150% 缩放下锐度差 7.6 倍）。
        """
        logical = ThumbStrip.DECODE_EDGE if base is None else int(base)
        return max(1, int(round(logical * (dpr or 1.0))))


    current_path_changed = Signal(int, str)
    order_changed = Signal()
    #: 用户按了 Delete/Backspace（仅在 ``set_deletable(True)`` 时发出）。
    #: 本控件**自己不删条目**——删什么、要不要落盘由宿主决定。
    delete_requested = Signal()

    #: 滚轮一格的翻页步长（**条目数**）。
    #:
    #: ⚠️ 不能沿用 Qt 默认。``IconMode`` 下 QListView 是按滚动条的 ``singleStep``
    #: / ``QApplication::wheelScrollLines()``（Windows 的"每次滚动行数"）推步长的，
    #: 实测一格翻 **3 个条目**，而且条目越矮、系统行数设置越大就翻得越多
    #: （矮条目 80px 时一格仍翻 3 条；系统设成 12 行就是十几页）——用户反馈的
    #: "一滚就翻十几页" 就是这个。改成自己按条目算，翻页量与条目高矮、系统设置
    #: 都无关。
    #:
    #: ⚠️ 2026-11-29 由 5 改成 1：用户「滚动太快，一下子页数跳转跨度太大」。
    #: 缩略图条目高约 190px，视口只放得下三四条，一格 5 条等于一次跳一屏多；
    #: 改成**一格一条**（≈ 一格一行），手感与普通列表一致。
    WHEEL_STEP_ITEMS = 1

    #: 允许的最小图标显示高度（再矮的图也不把条目压得点不到）
    MIN_DISPLAY_H = 56

    def __init__(self, parent=None):
        """初始化条目尺寸与流式布局；当前行变化发出 current_path_changed(行号, 路径)。

        ⚠️ 必须监听 ``currentRowChanged`` 而不是只接 ``itemClicked``：
        键盘翻页（方向键 / PageUp / PageDown）与程序化 ``setCurrentRow``
        只会改 currentRow、**不产生点击**，只接 itemClicked 就会出现
        「翻页了但右侧预览不更新，切到别的视图模式再切回来才正常」。
        """
        super().__init__(parent)
        self.setFixedWidth(ThumbStrip.STRIP_WIDTH)
        self.setViewMode(QListWidget.ViewMode.IconMode)
        self.setFlow(QListWidget.Flow.TopToBottom)
        self.setWrapping(False)
        self.setMovement(QListWidget.Movement.Static)
        self.setResizeMode(QListWidget.ResizeMode.Adjust)
        # ⚠️ **不设** gridSize：网格单元一旦统一高度（哪怕是"取最高那张"），
        # 比它矮的条目就会在自己格子里留白——页面宽高比一有差异，留白大小
        # 还各不相同，用户看到的就是"同高图间距 0、不同高图间距很大"。
        # 条目高度改为**逐条按图算**（见 add_page_item / set_item_icon 的
        # setSizeHint）：条目 = 该图实际显示高度 + 文字行，一格不多。
        self.setIconSize(QSize(ThumbStrip.ICON_SIZE))
        self.setSpacing(ThumbStrip.ITEM_SPACING)
        self.setStyleSheet("QListWidget::item { padding: 0px; }")
        # 图标在上、文字行贴底的**自绘**委托（见 _ThumbDelegate）：文字行的
        # 高度与位置由本控件按字体行高给，不吃 Qt 那套按 iconSize 推的几何。
        self.setItemDelegate(_ThumbDelegate(self))
        self._placeholder = self._make_placeholder()
        self._reorderable = False
        #: 是否响应 Delete/Backspace（第四步的待打印列表打开；前三步关着——
        #: 那里的页序与集合由数据层决定，键盘一按就删太危险）
        self._deletable = False
        #: 滚轮 delta 的**余量**：触控板/高分辨率滚轮会连发小于一格(120)的
        #: delta，攒够一格才翻；不累加的话一次轻推就会连翻好几格。
        self._wheel_rest = 0
        #: 拖动中的**源行号**与**落点行号**（0..count，= 插到该行之前）。
        #: 两者都是 None = 没在拖。落点由 ``_drop_row_at`` 现算，用来画插入线。
        self._drag_source_row: int | None = None
        self._drop_row: int | None = None
        self.setDragDropMode(QAbstractItemView.DragDropMode.NoDragDrop)
        self.model().rowsMoved.connect(self._on_rows_moved)
        # 当前行变化（鼠标点击 / 键盘方向键 / 程序化 setCurrentRow 都会走到）
        self.currentRowChanged.connect(self._on_current_row_changed)
        # 「条目尺寸变了别把当前行挤出视口」的**合并**复核（见 set_item_icon）：
        # 一批缩略图陆续到达时只排一个定时器，不是每张都排一个。
        self._keep_current_timer = QTimer(self)
        self._keep_current_timer.setSingleShot(True)
        self._keep_current_timer.setInterval(0)
        self._keep_current_timer.timeout.connect(self._restore_current_visible)
        self._keep_current_armed = False

    # ---------------------------------------------------------------- 滚轮
    def wheelEvent(self, event) -> None:  # noqa: N802
        """滚轮按**条目**翻页：一格滚轮 = ``WHEEL_STEP_ITEMS`` 个条目。

        刻意不调 ``super()``：Qt 那条路径按 singleStep / 系统"滚动行数"算步长
        （见 WHEEL_STEP_ITEMS 的说明），会把一格变成十几页。这里自己算目标行号
        并把该行落到顶端，翻页量恒定。
        """
        delta = event.angleDelta().y()
        if not delta:
            return super().wheelEvent(event)
        if self.verticalScrollBar().maximum() <= 0:
            # 内容不足一屏：本控件没啥可滚，把滚轮让给外层滚动区（别吞掉）
            event.ignore()
            return
        self._wheel_rest += delta
        notches = int(self._wheel_rest / 120)  # 向下滚为负
        self._wheel_rest -= notches * 120
        event.accept()
        if notches:
            self._scroll_items(-notches * self.WHEEL_STEP_ITEMS)

    def _scroll_items(self, rows: int) -> None:
        """把最上面那条平移 rows 个条目（正 = 向下看后面的页），两端自动夹住。"""
        count = self.count()
        if count <= 0 or not rows:
            return
        target = max(0, min(count - 1, self._first_visible_row() + rows))
        bar = self.verticalScrollBar()
        # ⚠️ 值域是**像素**（IconMode 下 QListView 就是这么报的），所以按逐条
        # sizeHint 累计出目标行顶端再落值；直接用 singleStep 会因条目高矮不一而漂。
        bar.setValue(min(self._row_top(target), bar.maximum()))

    def _item_hint(self, display_h: int) -> QSize:
        """条目的 sizeHint：宽固定，高 = 图实际显示高 + 文字行 + 上下留白。

        ⚠️ 这是"间距可控"的关键：条目高度跟着**这张图**走，不留格子余量，
        条目之间的空隙就只剩 ``ITEM_SPACING`` 一个来源。
        QListView 在 gridSize 未设置时使用每条的 sizeHint 布局，因此高度
        可以逐条不同。

        高度算式在 :func:`thumb_item_height`（与委托画图共用），测试也直接
        用它算期望值——三处各写一份就会出现"文字被裁""图标被压"。
        """
        return QSize(
            ThumbStrip.GRID_SIZE.width(),
            thumb_item_height(display_h, self.fontMetrics()),
        )

    def _on_current_row_changed(self, row: int) -> None:
        """当前行变化 → 通知宿主切换预览（**并且把这一条滚进视口**）。

        清空列表期间会来 -1，此时条目已不存在，直接忽略。

        ⚠️ **滚进视口是硬要求**（用户 2026-11-21：「按方向键切页，切到超出
        可视范围的那页时左列不跟着滚，那一页根本看不见」）：本控件是四个步骤
        左侧缩略图条的**唯一实现**（提取/检测/去底色/打印），所有"换当前页"
        的路——方向键 ``navigate``、删除/插入后的 ``setCurrentRow``、宿主恢复
        上次停留页——最后都落到这个信号上。Qt 自己的 ``setCurrentIndex`` 顺带
        会滚，但**布局脏了/条目刚重建**时算出来的位置是旧几何（Qt 只在
        ``scrollTo`` 里补跑一次布局，视口尺寸那几拍还在变），实测会差十几像素
        到整条看不见。这里显式再滚一次，滚的是"滚动区里看得见"，已经可见时
        是空操作，不会把用户手动滚好的位置顶掉。
        """
        if row < 0:
            return
        item = self.item(row)
        if item is None:
            return
        self.ensure_row_visible(row)
        self.current_path_changed.emit(row, item.data(Qt.ItemDataRole.UserRole) or "")

    def ensure_row_visible(self, row: int | None = None) -> None:
        """把第 ``row`` 条（``None`` = 当前行）滚进视口，滚动区里看得见为止。

        与 ``ImpositionPageList.ensure_visible`` 同一口径：只在**整条不完全
        可见**时才滚（``EnsureVisible`` 的语义），已经看得见就一点不动。
        """
        row = self.currentRow() if row is None else int(row)
        if not (0 <= row < self.count()):
            return
        item = self.item(row)
        if item is None:
            return
        self.scrollToItem(item, QAbstractItemView.ScrollHint.EnsureVisible)

    # ---------------------------------------------------------------- 排序
    def set_reorderable(self, on: bool) -> None:
        """打开/关闭条目内部拖放排序（第四步待打印列表用）。"""
        self._reorderable = bool(on)
        self.setDragDropMode(
            QAbstractItemView.DragDropMode.InternalMove
            if self._reorderable
            else QAbstractItemView.DragDropMode.NoDragDrop
        )
        self.setDefaultDropAction(Qt.DropAction.MoveAction)
        self.setDragEnabled(self._reorderable)
        self.setAcceptDrops(self._reorderable)
        self.viewport().setAcceptDrops(self._reorderable)
        # 落点指示器**自己画**（见 _paint_drop_indicator）：Qt 在 IconMode 下的
        # 默认指示器只是一条几乎看不见的细线，用户反馈"拖了不知道落到哪"。
        self.setDropIndicatorShown(False)

    def move_row(self, row: int, delta: int) -> bool:
        """把第 ``row`` 条上移/下移 ``delta`` 个位置；越界不动（返回 False）。

        右键「上移 / 下移」走这里。条目高度逐条不同，重排后滚轮用的前缀和
        必须作废（``_invalidate_prefix``）；当前行跟到新位置，右侧预览随之翻页。
        """
        count = self.count()
        target = row + delta
        if delta == 0 or not (0 <= row < count and 0 <= target < count):
            return False
        item = self.takeItem(row)
        if item is None:
            return False
        self.insertItem(target, item)
        self._invalidate_prefix()
        self.setCurrentRow(target)
        if self._reorderable:
            self.order_changed.emit()
        return True

    def _on_rows_moved(self, *_args) -> None:
        """拖放发生后通知宿主（仅在可排序状态下转发）。"""
        # 行换了位置 = 前缀和（滚轮/可见窗口靠它）也失效了
        self._invalidate_prefix()
        if self._reorderable:
            self.order_changed.emit()

    def set_deletable(self, on: bool) -> None:
        """打开/关闭 Delete/Backspace 删除（只发信号，删不删由宿主定）。"""
        self._deletable = bool(on)

    # ---------------------------------------------------------------- 拖动效果
    def startDrag(self, supported_actions) -> None:  # noqa: N802
        """拖起缩略图时带上一张**半透明快照**跟着鼠标走。

        Qt 默认的 InternalMove 拖动没有任何"拿起来"的反馈（IconMode 下尤其
        像"条目凭空消失"）；这里自己建 QDrag，MIME 仍取模型的（落点搬运由
        ``dropEvent`` 完成）。
        """
        if not self._reorderable:
            return super().startDrag(supported_actions)
        index = self.currentIndex()
        item = self.currentItem()
        if not index.isValid() or item is None:
            return
        data = self.model().mimeData([index])
        if data is None:
            return
        pixmap, hotspot = self._drag_pixmap(item)
        drag = QDrag(self)
        drag.setMimeData(data)
        drag.setPixmap(pixmap)
        drag.setHotSpot(hotspot)
        self._drag_source_row = index.row()
        self._drop_row = index.row()
        self.viewport().update()
        drag.exec(Qt.DropAction.MoveAction)
        self._drag_source_row = None
        self._drop_row = None
        self.viewport().update()

    def _drag_pixmap(self, item) -> tuple[QPixmap, QPoint]:
        """拖动快照：条目当前样子的半透明副本 + 主题色边框。"""
        rect = self.visualItemRect(item)
        if rect.isEmpty():
            rect = QRect(QPoint(0, 0), ThumbStrip.ICON_SIZE)
        source = self.viewport().grab(rect)
        pixmap = QPixmap(source.size())
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setOpacity(0.78)
        painter.drawPixmap(0, 0, source)
        painter.setOpacity(1.0)
        painter.setPen(QPen(QColor(T.ACCENT), 2))
        painter.drawRect(pixmap.rect().adjusted(1, 1, -2, -2))
        painter.end()
        cursor = self.viewport().mapFromGlobal(QCursor.pos())
        hotspot = cursor - rect.topLeft()
        hotspot.setX(max(0, min(hotspot.x(), max(pixmap.width() - 1, 0))))
        hotspot.setY(max(0, min(hotspot.y(), max(pixmap.height() - 1, 0))))
        return pixmap, hotspot

    def dragEnterEvent(self, event) -> None:  # noqa: N802
        if self._reorderable and event.source() is self:
            event.acceptProposedAction()
            return
        super().dragEnterEvent(event)

    def dragMoveEvent(self, event) -> None:  # noqa: N802
        if not self._reorderable or event.source() is not self:
            return super().dragMoveEvent(event)
        pos = event.position().toPoint()
        self._auto_scroll_for_drag(pos)
        row = self._drop_row_at(pos)
        if row != self._drop_row:
            self._drop_row = row
            self.viewport().update()
        event.acceptProposedAction()

    def dragLeaveEvent(self, event) -> None:  # noqa: N802
        self._drop_row = None
        self.viewport().update()
        super().dragLeaveEvent(event)

    def dropEvent(self, event) -> None:  # noqa: N802
        """内部拖动松手：按算好的落点搬条目（落点线所见即所得）。"""
        if not self._reorderable or event.source() is not self:
            return super().dropEvent(event)
        source = (
            self._drag_source_row
            if self._drag_source_row is not None
            else self.currentRow()
        )
        target = self._drop_row
        self._drag_source_row = None
        self._drop_row = None
        self.viewport().update()
        if source < 0 or target is None or self.count() <= 0:
            event.ignore()
            return
        # 先移除再插入：落点在源之后时，移除这一条会让目标位置前移一格
        insert_at = target - 1 if target > source else target
        insert_at = max(0, min(insert_at, self.count() - 1))
        if insert_at == source:
            event.acceptProposedAction()
            return
        item = self.takeItem(source)
        if item is None:
            event.ignore()
            return
        self.insertItem(insert_at, item)
        self._invalidate_prefix()
        self.setCurrentRow(insert_at)
        self.order_changed.emit()
        event.acceptProposedAction()

    def _drop_row_at(self, pos) -> int:
        """把落点坐标换算成「插到第几行之前」（0..count）。"""
        for row in range(self.count()):
            item = self.item(row)
            if item is None:
                continue
            rect = self.visualItemRect(item)
            if rect.isEmpty():
                continue
            if pos.y() < rect.center().y():
                return row
        return self.count()

    def _auto_scroll_for_drag(self, pos) -> None:
        """拖到上下边缘时按条目滚动，长清单才拖得到远处的页。"""
        height = self.viewport().height()
        if height <= 0:
            return
        margin = 24
        if pos.y() < margin:
            self._scroll_items(-1)
        elif pos.y() > height - margin:
            self._scroll_items(1)

    def paintEvent(self, event) -> None:  # noqa: N802
        super().paintEvent(event)
        if self._drag_source_row is None or self._drop_row is None:
            return
        self._paint_drag_feedback()

    def _paint_drag_feedback(self) -> None:
        """拖动反馈：源条目淡出 + 落点处一条主题色插入线。"""
        row = self._drag_source_row
        target = self._drop_row
        if row is None or target is None:
            return
        painter = QPainter(self.viewport())
        if 0 <= row < self.count():
            rect = self.visualItemRect(self.item(row))
            if not rect.isEmpty():
                painter.fillRect(rect, QColor(255, 255, 255, 165))
        y = self._row_top(target) - self.verticalScrollBar().value()
        y -= ThumbStrip.ITEM_SPACING // 2
        y = max(1, min(y, max(1, self.viewport().height() - 2)))
        painter.setPen(QPen(QColor(T.ACCENT), 3))
        painter.drawLine(6, y, max(6, self.viewport().width() - 8), y)
        painter.end()

    def navigate(self, forward: bool) -> None:
        """方向键翻页：移动当前行（夹在两端，不回绕）。

        主预览的方向键导航入口——「焦点在哪里，哪里就切换」：焦点在主界面
        的非输入控件上时由详情页转到这里（四个步骤的预览组件共用本方法）；
        焦点落在本条上时 QListWidget 的方向键本来就移动选择，语义一致。
        ``setCurrentRow`` 会触发 ``currentRowChanged``，预览刷新由各组件
        既有的联动完成。
        """
        row = self.currentRow() + (1 if forward else -1)
        row = max(0, min(self.count() - 1, row))
        if row != self.currentRow():
            self.setCurrentRow(row)

    def keyPressEvent(self, event) -> None:  # noqa: N802
        """Delete/Backspace → ``delete_requested``。

        ⚠️ 第四步工具条的提示写着「Delete 删除选中」，原先没有任何地方接这个
        键——提示是空头支票，按下去毫无反应。这里只负责把键翻成信号，
        「删哪些、要不要落盘」仍归宿主（``PrintPreviewWidget.remove_selected``）。
        """
        if self._deletable and event.key() in (
            Qt.Key.Key_Delete, Qt.Key.Key_Backspace,
        ):
            self.delete_requested.emit()
            event.accept()
            return
        if event.key() in (Qt.Key.Key_Left, Qt.Key.Key_Right):
            # ⚠️ 竖排条里 ←/→ **没有相邻格**，QListWidget 对它们毫无反应
            # （↑/↓ 却能移动选择——用户 17:57 报「上下可以切换、左右不行」）。
            # 把 ←/→ 翻译成翻页（与 ↑/↓ 同义）：焦点落在条上也要能左右切换。
            self.navigate(event.key() == Qt.Key.Key_Right)
            event.accept()
            return
        super().keyPressEvent(event)

    @staticmethod
    def _make_placeholder() -> QIcon:
        """占位缩略图：浅灰底 + 边框，避免出现"加载中"文字。"""
        size = ThumbStrip.ICON_SIZE
        pixmap = QPixmap(size.width(), size.height())
        pixmap.fill(QColor("#e8ecf1"))
        painter = QPainter(pixmap)
        pen = QPen(QColor("#b8c0cc"), 1, Qt.PenStyle.DashLine)
        painter.setPen(pen)
        painter.drawRect(2, 2, size.width() - 5, size.height() - 5)
        painter.end()
        return QIcon(pixmap)

    def release_icons(self) -> None:
        """把**所有**条目的缩略图换回共享占位图（离开步骤时释放解码位图）。

        条目的 QIcon 是"解码一次就存进去"的：几十页就是几十 MB，而重建
        成本只是重新从缓存小图解码（几十 ms/页，且分批）。离开这一步时丢掉，
        回来由宿主重装（见各预览控件的 ``release_buffers``/``restore_buffers``）。

        ⚠️ 只换图标，**不动 sizeHint / 文字 / 当前行**：条目高度是按真实图
        比例算过的，一起收回去会让整列缩回占位高度，用户滚到的位置跟着漂；
        而 ``add_page_item`` 之后再回来重装时，行号与选中也要原地不动。
        """
        placeholder = getattr(self, "_placeholder", None)
        if placeholder is None:
            return
        for row in range(self.count()):
            item = self.item(row)
            if item is not None:
                item.setIcon(placeholder)

    def add_placeholder(self, text: str) -> None:
        """追加一个纯文字占位条目（无图标，如"缩略图加载中…"）。"""
        self.addItem(QListWidgetItem(text))
        self._invalidate_prefix()

    def add_page_item(self, label: str, path: str = "") -> None:
        """新增一个带占位图的条目，缩略图就绪后由 set_item_icon 替换。

        占位图按满框（ICON_SIZE）给 sizeHint——此时还不知道这张图的宽高比；
        真实缩略图一到就由 set_item_icon 按实际比例改小。
        """
        item = QListWidgetItem(self._placeholder, label)
        item.setData(Qt.ItemDataRole.UserRole, path)
        item.setSizeHint(self._item_hint(ThumbStrip.ICON_SIZE.height()))
        self.addItem(item)
        self._invalidate_prefix()

    def set_item_icon(self, index: int, image, path: str, label: str) -> None:
        """替换某条目的图标/文字/路径（缩略图异步就绪后回调）。

        ⚠️ **条目变矮会把当前行挤出视口**（2026-11-21 实测）：占位图按满框给
        sizeHint（高 182），真实缩略图一到就按比例改小（宽页只剩 ~80）。当前行
        **上方**那几条一变矮，它们之后的所有条目在像素上整体上移，而滚动条的
        值是像素——当前行就跑到视口上面去了（实测第 51 条直接从视口消失，且
        滚动条已到 max）。所以这里先记下"改之前当前行是看得见的"，改完让
        :meth:`_restore_current_visible` 补一拍复核；只有**改之前就看得见**才补，
        用户自己滚走看别处时不会被拽回来。
        """
        if index >= self.count():
            return
        item = self.item(index)
        pixmap = QPixmap.fromImage(image)
        item.setIcon(QIcon(pixmap))
        item.setText(label)
        item.setData(Qt.ItemDataRole.UserRole, path)
        # 该图放进 116×156 框后的实际显示高度（等比缩放取小系数）——
        # 条目高度就按它定（_item_hint），条目内不再留任何空白
        display = pixmap.size().scaled(
            ThumbStrip.ICON_SIZE, Qt.AspectRatioMode.KeepAspectRatio
        )
        current = self.currentRow()
        keep_current = index < current and self.is_row_visible(current)
        item.setSizeHint(self._item_hint(display.height()))
        self._invalidate_prefix()
        self.scheduleDelayedItemsLayout()
        if keep_current and not self._keep_current_armed:
            # 合并成一拍：一批缩略图陆续到达只复核一次（见 __init__）
            self._keep_current_armed = True
            self._keep_current_timer.start()

    def _restore_current_visible(self) -> None:
        """条目尺寸变了（缩略图到货）：当前行若被挤出视口，补滚回来。"""
        self._keep_current_armed = False
        row = self.currentRow()
        if row < 0:
            return
        item = self.item(row)
        if item is None:
            return
        # `setSizeHint` 之后布局是**延迟**执行的：先把它跑完，否则拿到的是旧几何
        self.executeDelayedItemsLayout()
        rect = self.visualItemRect(item)
        if rect.isEmpty():
            return
        height = self.viewport().height()
        if rect.top() >= 0 and rect.bottom() <= height:
            return
        self.ensure_row_visible(row)

    # ------------------------------------------------------ 前缀和（审计 D7）
    #: ⚠️ `_row_top`/`_first_visible_row` 原先每次滚轮都逐条 `sizeHint()` 累计
    #: （2400 页 = 每次 2400 次跨 C++ 调用，滚轮明显发涩）。现在维护一份
    #: 「条目顶端偏移」前缀和，条目增删/换图（高度变）时置脏，滚轮 O(log n)。
    _prefix: list[int] | None = None

    def _invalidate_prefix(self) -> None:
        self._prefix = None

    def _ensure_prefix(self) -> list[int]:
        """构建/返回前缀和：`_prefix[i]` = 第 i 条顶端距内容顶端的像素。"""
        if self._prefix is not None and len(self._prefix) == self.count() + 1:
            return self._prefix
        step = self.spacing()
        prefix = [0]
        acc = 0
        for i in range(self.count()):
            acc += self.item(i).sizeHint().height() + step
            prefix.append(acc)
        self._prefix = prefix
        return prefix

    def _row_top(self, row: int) -> int:
        """第 row 条顶端距内容顶端的像素偏移（前缀和直接查表）。"""
        prefix = self._ensure_prefix()
        return prefix[max(0, min(row, self.count()))]

    def _first_visible_row(self) -> int:
        """当前最上面那条的行号（前缀和上二分，不依赖 indexAt 的间隙行为）。"""
        import bisect

        value = self.verticalScrollBar().value()
        prefix = self._ensure_prefix()
        # 找第一条「下边界 > value」的条目：_prefix[row+1] > value
        row = bisect.bisect_right(prefix, value) - 1
        return max(0, min(row, self.count() - 1))

    def visible_row_range(self) -> tuple[int, int]:
        """当前**看得见**的首/末行号（闭区间；空列表返回 ``(0, -1)``）。

        缩略图按可见窗口懒加载（见 ``ThumbsMixin``）：只有这个区间（外加上下
        预取边距）里的条目才值得解码。千页书一次性把缩略图全解出来，即使分批
        也会长时间占着一个核——用户实际只看得见首屏那几行。

        ⚠️ 视口高为 0（控件还没 show / 离屏自测）时退化成"返回首行"：调用方
        自己会加预取边距，不会变成一张都不加载。
        """
        import bisect

        count = self.count()
        if count <= 0:
            return (0, -1)
        bar = self.verticalScrollBar()
        prefix = self._ensure_prefix()
        top = max(0, bar.value())
        viewport_h = max(0, self.viewport().height())
        first = bisect.bisect_right(prefix, top) - 1
        first = max(0, min(first, count - 1))
        if viewport_h <= 0:
            return (first, first)
        # 末行 = 顶端仍落在视口下边界之内的最后一条
        last = bisect.bisect_left(prefix, top + viewport_h) - 1
        last = max(first, min(last, count - 1))
        return (first, last)

    def is_row_visible(self, row: int) -> bool:
        """第 ``row`` 条此刻是否在可见窗口内（含边界）。"""
        first, last = self.visible_row_range()
        return first <= int(row) <= last
