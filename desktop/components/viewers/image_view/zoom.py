# -*- coding: utf-8 -*-
"""``ImageView`` Mixin：**预览缩放/平移**与右上角缩放操作条。

设计口径
========
- **百分比以「适应窗口」为 100%**：各步骤中间预览的来源不同（PDF 矢量页、
  去底色透明 PNG、打印合成图……），不存在统一的「原始像素」基准，倍率只
  表达"相对适应窗口的显示大小"。双击大图打开的预览弹窗仍按原图像素给 100%。
- **只给只读预览启用**（``ImageView(..., zoomable=True)``）。检测版框画布左键
  已被画框/移框/缩放手柄占满，本轮不启用（``zoomable=False``）。
- **缩放/平移只改视图，不改图也不改框坐标**：坐标映射仍统一走
  ``_scale_x/_scale_y/_offset_x/_offset_y``，``_to_image_coords``、命中判断、
  画框全部自动跟着走；叠加层的绘制原点由 ``_draw_origin_x/_draw_origin_y``
  给出（适应路径＝位图内局部坐标 0；放大路径＝控件里图片左上角）。
- **检测版框也可缩放**（2026-12-28）：左键三段语义（手柄/框内/空白画框）一字
  不动，平移改用**中键拖动**或**空格 + 左键拖动**；可编辑态的空白左键仍是画新框。
- 适应状态（``_zoom == 1`` 且无平移）仍走 ``RenderMixin._rerender`` 原来的
  整图缩放路径——常规查看像素级不变；放大后才走「把可见部分合成到视口大小
  位图」的路径，内存不随倍率膨胀。
"""
from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QHBoxLayout, QWidget
from qfluentwidgets import (
    CaptionLabel, FluentIcon as FIF, TransparentPushButton, TransparentToolButton,
)

from desktop.ui import theme as T

if TYPE_CHECKING:
    from ._host import ImageViewHost
else:
    ImageViewHost = object


#: 以「适应窗口」为 100% 的缩放范围与步进
MIN_ZOOM = 1.0
MAX_ZOOM = 4.0
#: 滚轮一格的倍率（连续缩放手感，不落档位；与预览弹窗同一口径）
WHEEL_ZOOM_STEP = 1.15
#: 放大/缩小按钮走的档位（相对适应窗口）
ZOOM_STOPS = (1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0)
#: 操作条距预览区边缘的留白（逻辑像素）
ZOOM_BAR_MARGIN = 10
#: 自由平移时每个方向至少要留在视口里可见的图片像素（逻辑像素）：
#: 允许把图片边缘拖到窗口之外（用户 2026-12-28），但不允许拖到完全看不见。
PAN_KEEP_VISIBLE_PX = 48


class ZoomBar(QWidget):
    """浮在预览区右上角的缩放操作条：缩小 / 百分比 / 放大 / 适应窗口。

    只在有图且启用缩放时显示；自绘半透明白底圆角药丸（不引样式表），按钮
    用 qfluentwidgets 的透明按钮（与提示条 ``HintBanner`` 的关闭钮同一路）。
    """

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("previewZoomBar")
        layout = QHBoxLayout(self)
        layout.setContentsMargins(4, 2, 4, 2)
        layout.setSpacing(0)
        self.out_btn = TransparentToolButton(self)
        self.out_btn.setIcon(FIF.ZOOM_OUT)
        self.out_btn.setFixedSize(26, 26)
        self.out_btn.setToolTip("缩小（滚轮向下）")
        self.pct_label = CaptionLabel("100%", self)
        self.pct_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.pct_label.setFixedWidth(44)
        self.pct_label.setToolTip(
            "当前显示倍率（适应窗口 = 100%）；放大后可拖动画面平移（图片内外均可起拖）"
        )
        self.in_btn = TransparentToolButton(self)
        self.in_btn.setIcon(FIF.ZOOM_IN)
        self.in_btn.setFixedSize(26, 26)
        self.in_btn.setToolTip("放大（滚轮向上）")
        self.fit_btn = TransparentPushButton(self)
        self.fit_btn.setIcon(FIF.FIT_PAGE)
        self.fit_btn.setText("适应窗口")
        self.fit_btn.setFixedHeight(26)
        self.fit_btn.setToolTip("回到适应窗口（100%）")
        layout.addWidget(self.out_btn)
        layout.addWidget(self.pct_label)
        layout.addWidget(self.in_btn)
        layout.addWidget(self.fit_btn)
        self.hide()

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt 命名
        """自绘半透明白底圆角药丸 + 细描边（压在图上也要读得清）。"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        fill = QColor(T.SURFACE)
        fill.setAlpha(236)
        painter.setPen(QPen(QColor(T.BORDER_STRONG), 1))
        painter.setBrush(fill)
        painter.drawRoundedRect(
            self.rect().adjusted(0, 0, -1, -1), T.RADIUS_SM, T.RADIUS_SM
        )


class ZoomMixin(ImageViewHost):
    """缩放状态、右上角操作条、滚轮缩放与拖动画布平移。

    平移是**拖动视图**（不改图片/框坐标）：**任何倍率（含 100%）**在预览区任意
    位置都能起拖——图片内、图片外空白处同等对待，内容跟手移动；图片边缘可被
    拖出窗口外（只保留至少 ``PAN_KEEP_VISIBLE_PX`` 可见以防拖丢）。
    - 只读预览：左键或中键拖动即可平移；
    - 检测版框（可编辑框）：左键语义保留给手柄/框/画新框，平移用**中键拖动**、
      **空格 + 左键拖动**（空格手形）或**图片外空白处左键拖动**。
    """

    # ------------------------------------------------------------------ 初始化
    def _init_zoom(self, zoomable: bool) -> None:
        self._zoomable = bool(zoomable)
        self._zoom = 1.0
        self._pan_x = 0.0
        self._pan_y = 0.0
        self._panning = False
        #: 检测版框模式下的临时手形（按住空格）：此时左键拖动改为平移
        self._space_pan = False
        #: 拖框时的鼠标屏幕位置与边缘自动平移定时器（见 EditMixin）
        self._drag_mouse_pos = None
        self._auto_pan_timer = None
        self._pan_mouse: tuple[float, float] = (0.0, 0.0)
        self._pan_origin: tuple[float, float] = (0.0, 0.0)
        self._fit_disp_w = 0.0
        self._fit_disp_h = 0.0
        self._fit_scale_x = 1.0
        self._fit_scale_y = 1.0
        #: 叠加层绘制原点：适应路径＝位图内局部坐标 0；放大路径＝控件里图片左上角
        self._draw_origin_x = 0.0
        self._draw_origin_y = 0.0
        #: 当前图片显示尺寸（逻辑像素），供叠加层/底边虚线/平移边界使用
        self._overlay_w = 0.0
        self._overlay_h = 0.0
        self._zoom_bar = self._build_zoom_bar()

    def _build_zoom_bar(self) -> ZoomBar:
        bar = ZoomBar(self)
        bar.out_btn.clicked.connect(lambda *_args: self.zoom_out())
        bar.in_btn.clicked.connect(lambda *_args: self.zoom_in())
        bar.fit_btn.clicked.connect(lambda *_args: self.reset_zoom())
        return bar

    # ------------------------------------------------------------------ 对外
    @property
    def zoom(self) -> float:
        """当前缩放倍率（1.0 = 适应窗口 = 100%）。"""
        return self._zoom

    def set_zoom_enabled(self, enabled: bool) -> None:
        """运行期开关缩放能力；关闭时回到适应窗口并隐藏操作条。"""
        enabled = bool(enabled)
        if enabled == self._zoomable:
            return
        self._zoomable = enabled
        if not enabled:
            self._reset_zoom_view()
            self.setCursor(Qt.CursorShape.ArrowCursor)
        self._sync_zoom_ui()
        if self._pixmap is not None:
            self._rerender()

    def zoom_in(self) -> None:
        """放大到下一档（无法再大时停在最大值）。"""
        if not self._zoomable or self._pixmap is None:
            return
        for stop in ZOOM_STOPS:
            if stop > self._zoom + 1e-6:
                self._set_zoom_at(stop, None)
                return
        self._set_zoom_at(MAX_ZOOM, None)

    def zoom_out(self) -> None:
        """缩小到上一档（最小停在适应窗口）。"""
        if not self._zoomable or self._pixmap is None:
            return
        for stop in reversed(ZOOM_STOPS):
            if stop < self._zoom - 1e-6:
                self._set_zoom_at(stop, None)
                return
        self._set_zoom_at(MIN_ZOOM, None)

    def reset_zoom(self) -> None:
        """回到适应窗口（100%，取消平移）。"""
        if not self._zoomable or self._pixmap is None:
            return
        self._reset_zoom_view()
        self._rerender()
        self._sync_zoom_ui()
        if not self._boxes_editable or self._space_pan or self._panning:
            self._sync_zoom_cursor()

    # ------------------------------------------------------------------ 内部
    def _reset_zoom_view(self) -> None:
        self._zoom = 1.0
        self._pan_x = 0.0
        self._pan_y = 0.0
        self._panning = False
        self._space_pan = False

    def _set_zoom_at(self, zoom: float, anchor: QPointF | None = None) -> None:
        """缩放到 ``zoom`` 并让 ``anchor``（控件坐标；默认中心）下的图片点不动。"""
        if not self._zoomable or self._pixmap is None:
            return
        target = min(MAX_ZOOM, max(MIN_ZOOM, float(zoom)))
        if abs(target - self._zoom) < 1e-6:
            return
        if anchor is None:
            anchor = QPointF(self.width() / 2.0, self.height() / 2.0)
        sx = self._scale_x or 1e-9
        sy = self._scale_y or 1e-9
        # 锚点处的图片坐标（按缩放前的映射算）
        ix = (anchor.x() - self._offset_x) / sx
        iy = (anchor.y() - self._offset_y) / sy
        new_sx = self._fit_scale_x * target
        new_sy = self._fit_scale_y * target
        new_disp_w = self._fit_disp_w * target
        new_disp_h = self._fit_disp_h * target
        # 缩放后让该图片点仍落在 anchor 上，再换算成相对居中的平移量
        new_off_x = anchor.x() - ix * new_sx
        new_off_y = anchor.y() - iy * new_sy
        self._zoom = target
        self._pan_x = new_off_x - (self.width() - new_disp_w) / 2.0
        self._pan_y = new_off_y - (self.height() - new_disp_h) / 2.0
        self._clamp_pan()
        self._rerender()
        self._sync_zoom_ui()
        # 可编辑态平时光标由框悬停逻辑管，滚轮时别把它改成张开手
        if not self._boxes_editable or self._space_pan or self._panning:
            self._sync_zoom_cursor()

    def _clamp_pan(self) -> None:
        """自由平移的**防丢失**下限：图片边缘可拖到窗口外，但至少留一点可见。

        用户 2026-12-28：①无论是否放大（含 100% 适应窗口）都要能拖动；②放大
        后允许图片边缘被拖到窗口之外（旧规则要求大图不露白、小图居中，导致
        x 轴出不了窗口、y 轴也只能挪到贴边）。现在只保证每个方向还有
        ``PAN_KEEP_VISIBLE_PX`` 可见——拖出很远也不会把图彻底拖丢，要回正就点
        「适应窗口」。算出的是相对居中位置的 ``_pan`` 上下限。
        """
        if self._fit_disp_w <= 0.0 or self._fit_disp_h <= 0.0:
            self._pan_x = 0.0
            self._pan_y = 0.0
            return
        disp_w = self._fit_disp_w * self._zoom
        disp_h = self._fit_disp_h * self._zoom
        keep_w = min(PAN_KEEP_VISIBLE_PX, disp_w)
        keep_h = min(PAN_KEEP_VISIBLE_PX, disp_h)
        max_x = max(0.0, (self.width() + disp_w) / 2.0 - keep_w)
        max_y = max(0.0, (self.height() + disp_h) / 2.0 - keep_h)
        self._pan_x = min(max(self._pan_x, -max_x), max_x)
        self._pan_y = min(max(self._pan_y, -max_y), max_y)

    def _can_pan(self) -> bool:
        """当前是否可拖动画布：有图且启用缩放即可（100% 也允许，不限倍率）。"""
        if not self._zoomable or self._pixmap is None:
            return False
        return True

    def _can_autopan(self) -> bool:
        """拖框到边缘时是否启动自动平移：只在放大（>100%）后启用。

        100% 适应窗口时整图都在视口里，拖框靠近边缘就自动卷动画面会让人
        画不准（且很容易误触发）；手动拖动仍可在 100% 使用（见 ``_can_pan``）。
        """
        return self._can_pan() and self._zoom > MIN_ZOOM + 1e-6

    def _begin_pan(self, pos: QPointF) -> bool:
        """按下中键 / 允许的左键：开始拖动画布（任意倍率，含 100%）。

        ⚠️ 刻意**不判断按压点是否落在图片内**：图片四周/单侧的空白区也可以
        起拖（用户 2026-12-28）——抓的是画布视图，不是图片对象，拖到哪都按
        鼠标位移平移，内容跟着手走。检测版框（可编辑）模式下左键正常按下
        不会走到这里（走框编辑），只有中键、空格+左键、图片外空白左键才会。
        """
        if not self._can_pan():
            return False
        self._panning = True
        self._pan_mouse = (float(pos.x()), float(pos.y()))
        self._pan_origin = (self._pan_x, self._pan_y)
        self.setCursor(Qt.CursorShape.ClosedHandCursor)
        return True

    def _pan_to(self, pos: QPointF) -> None:
        if not self._panning:
            return
        self._pan_x = self._pan_origin[0] + float(pos.x()) - self._pan_mouse[0]
        self._pan_y = self._pan_origin[1] + float(pos.y()) - self._pan_mouse[1]
        self._clamp_pan()
        self._rerender()
        # 100% 拖出画面后「适应窗口」按钮要变成可用（pan 非 0）
        self._sync_zoom_ui()

    def _end_pan(self) -> None:
        if not self._panning:
            return
        self._panning = False
        self._sync_zoom_cursor()

    def _sync_zoom_cursor(self) -> None:
        """缩放/平移态的光标反馈。

        - 拖拽中：闭合手；
        - 空格手形（检测版框）：可平移时张开手，否则箭头；
        - 只读预览：有图即可平移（100% 也可），统一张开手；
        - 可编辑框但没按空格/没在拖：**不碰光标**——手柄缩放/框内移动/空白箭头
          由 ``EditMixin._hover_cursor_at`` 负责，不能被张开手覆盖。
        """
        if not self._zoomable or self._pixmap is None:
            return
        if self._panning:
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
            return
        if self._space_pan:
            self.setCursor(
                Qt.CursorShape.OpenHandCursor
                if self._can_pan() else Qt.CursorShape.ArrowCursor
            )
            return
        if self._boxes_editable:
            return
        if self._can_pan():
            self.setCursor(Qt.CursorShape.OpenHandCursor)
        else:
            self.setCursor(Qt.CursorShape.ArrowCursor)

    def _sync_zoom_ui(self) -> None:
        """按当前状态刷新浮动操作条（显隐 / 百分比 / 按钮可用性 / 位置）。"""
        bar = getattr(self, "_zoom_bar", None)
        if bar is None:
            return
        visible = bool(self._zoomable and self._pixmap is not None)
        bar.setVisible(visible)
        if not visible:
            return
        bar.pct_label.setText(f"{round(self._zoom * 100)}%")
        bar.out_btn.setEnabled(self._zoom > MIN_ZOOM + 1e-6)
        bar.in_btn.setEnabled(self._zoom < MAX_ZOOM - 1e-6)
        bar.fit_btn.setEnabled(
            self._zoom > MIN_ZOOM + 1e-6
            or abs(self._pan_x) > 1e-6
            or abs(self._pan_y) > 1e-6
        )
        self._position_zoom_bar()

    def _position_zoom_bar(self) -> None:
        """把操作条摆在预览区右上角（窗口尺寸变化后重排）。"""
        bar = getattr(self, "_zoom_bar", None)
        if bar is None or bar.isHidden():
            return
        bar.adjustSize()
        x = max(
            ZOOM_BAR_MARGIN, self.width() - bar.width() - ZOOM_BAR_MARGIN
        )
        bar.move(x, ZOOM_BAR_MARGIN)
        bar.raise_()

    # ------------------------------------------------------------------ 滚轮
    def wheelEvent(self, event) -> None:  # noqa: N802
        """滚轮缩放：以**光标下的那一点**为锚点；未启用缩放时交回默认。"""
        delta = event.angleDelta().y() if (
            self._zoomable and self._pixmap is not None
        ) else 0
        if not delta:
            super().wheelEvent(event)
            return
        factor = WHEEL_ZOOM_STEP ** (delta / 120.0)
        self._set_zoom_at(self._zoom * factor, event.position())
        event.accept()
