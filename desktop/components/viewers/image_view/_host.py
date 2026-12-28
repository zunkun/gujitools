# -*- coding: utf-8 -*-
"""ImageView 的**宿主面**声明——仅供类型检查，运行期从不加载。

拆分后每个 Mixin 都是独立类，pyright 看不到兄弟 Mixin / 主类 / Qt 基类上的
成员（``self._image`` / ``self.mapFromScene`` …），会把它们整块报成
``reportAttributeAccessIssue``。这里把「主类 + 全部兄弟 Mixin」的成员面集中
声明一次，各 Mixin 在**类型检查期**以 ImageViewHost 为基类继承进来：

    if TYPE_CHECKING:
        from ._host import ImageViewHost
    else:
        ImageViewHost = object        # 运行期退化成 object ⇒ MRO 与行为零改动

⚠️ 成员落点 / 签名改动后要同步本文件——守卫
``tests/selftests/ui/viewer_split.py`` 会核对它覆盖了全部成员。
"""
from __future__ import annotations

from PySide6.QtCore import QPointF, QSize, Signal
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtWidgets import QLabel
from typing import Any


class ImageViewHost(QLabel):
    """``ImageView`` 的成员面：主类 + 2 个 Mixin。

    只有注解与 ``...`` 桩，没有任何实现——不要在这里写逻辑。
    """

    # ---- 状态 ----
    MAX_PREVIEW_EDGE: int
    MIN_PREVIEW_EDGE: int
    _boxes: Any
    _boxes_editable: Any
    _dirty: bool
    _dpr: Any
    _drag_index: Any
    _drag_mouse_pos: Any
    _auto_pan_timer: Any
    _draw_origin_x: float
    _draw_origin_y: float
    _edge_dashed: bool
    _fit_disp_h: float
    _fit_disp_w: float
    _fit_scale_x: float
    _fit_scale_y: float
    _full_mode: bool
    _ghost_box: Any
    _grab_dx: Any
    _grab_dy: Any
    _image_size: Any
    _mode: str | None
    _new_start: tuple[Any, ...] | tuple[float, float] | None
    _offset_x: float | int
    _offset_y: float | int
    _overlay_h: float
    _overlay_w: float
    _pan_mouse: tuple[float, float]
    _pan_origin: tuple[float, float]
    _pan_x: float
    _pan_y: float
    _panning: bool
    _pixmap: Any
    _pixmap_version: int
    _reference_boxes: Any
    _resize_corner: Any
    _scale_x: Any
    _scale_y: Any
    _scaled_base: Any
    _scaled_key: Any
    _selected: Any
    _side_override: str | None
    _single_column: bool
    _space_pan: bool
    _zoom: float
    _zoom_bar: Any
    _zoomable: bool
    boxes_edited: Signal
    box_too_small: Signal
    context_menu_requested: Signal
    double_clicked: Signal
    selection_changed: Signal

    # ---- 方法（主类 + 各 Mixin）----
    def _autopan_axis(self, value: float, size: float) -> float:
        ...

    def _begin_pan(self, pos: QPointF) -> bool:
        ...

    def _build_zoom_bar(self) -> Any:
        ...

    def _can_autopan(self) -> bool:
        ...

    def _can_pan(self) -> bool:
        ...

    def _clamp_pan(self) -> None:
        ...

    def _commit_edit(self) -> None:
        ...

    def _drag_update(self, pos: QPointF) -> None:
        ...

    def _draw_boxes(self, painter: QPainter) -> None:
        ...

    def _on_autopan_tick(self) -> None:
        ...

    def _stop_autopan(self) -> None:
        ...

    def _update_autopan(self, pos: QPointF) -> None:
        ...

    def _draw_edge(self, painter: QPainter) -> None:
        ...

    def _draw_overlays(self, painter: QPainter) -> None:
        ...

    def _draw_reference_boxes(self, painter: QPainter) -> None:
        ...

    def _end_pan(self) -> None:
        ...

    def _handle_rects(self, box) -> list[tuple[int, int, float, float]]:
        ...

    def _hit_box(self, ix: float, iy: float) -> int | None:
        ...

    def _hit_handle(self, pos: QPointF) -> int | None:
        ...

    def _hover_cursor_at(self, pos: QPointF) -> Any:
        ...

    def _init_zoom(self, zoomable: bool) -> None:
        ...

    @staticmethod
    def _normalize(box) -> list[int]:
        ...

    def _pan_to(self, pos: QPointF) -> None:
        ...

    def _pen_width(self, logical: int | float) -> float:
        ...

    def _position_zoom_bar(self) -> None:
        ...

    def _rerender(self) -> None:
        ...

    def _rerender_zoomed(self, dpr: float) -> None:
        ...

    def _reset_zoom_view(self) -> None:
        ...

    def _restore_hover_cursor(self) -> None:
        ...

    def _select(self, index: int | None) -> None:
        ...

    def _set_zoom_at(self, zoom: float, anchor: QPointF | None = None) -> None:
        ...

    def _sync_zoom_cursor(self) -> None:
        ...

    def _sync_zoom_ui(self) -> None:
        ...

    def _to_image_coords(self, pos: QPointF) -> tuple[float, float]:
        ...

    def _too_small_message(self, box) -> str:
        ...

    def _update_mapping(self, scaled: QPixmap) -> None:
        ...

    def reset_zoom(self) -> None:
        ...

    def set_zoom_enabled(self, enabled: bool) -> None:
        ...

    def wheelEvent(self, event) -> None:  # noqa: N802
        ...

    def zoom_in(self) -> None:
        ...

    def zoom_out(self) -> None:
        ...

    @property
    def zoom(self) -> float:
        ...

    def box_kinds(self) -> list:
        ...

    def clear_image(self, text: str = "无预览") -> None:
        ...

    def contextMenuEvent(self, event) -> None:  # noqa: N802
        ...

    def event(self, event) -> bool:  # noqa: N802
        ...

    @property
    def full_mode(self) -> bool:
        ...

    @property
    def has_image(self) -> bool:
        ...

    def focusOutEvent(self, event) -> None:  # noqa: N802
        ...

    def keyPressEvent(self, event) -> None:  # noqa: N802
        ...

    def keyReleaseEvent(self, event) -> None:  # noqa: N802
        ...

    @property
    def max_boxes(self) -> int:
        ...

    def mouseDoubleClickEvent(self, event) -> None:  # noqa: N802
        ...

    def mouseMoveEvent(self, event) -> None:  # noqa: N802
        ...

    def mousePressEvent(self, event) -> None:  # noqa: N802
        ...

    def mouseReleaseEvent(self, event) -> None:  # noqa: N802
        ...

    def preview_edge(self) -> int:
        ...

    def resizeEvent(self, event) -> None:  # noqa: N802
        ...

    def select_box(self, index: int) -> None:
        ...

    def selected_index(self) -> int:
        ...

    def set_boxes(self, boxes: list, image_size: QSize, full: bool = False,
                  selected: int | None = None) -> None:
        ...

    def set_boxes_editable(self, editable: bool) -> None:
        ...

    def set_edge_dashed(self, enabled: bool) -> None:
        ...

    def set_image(self, image, boxes=None, image_size: QSize | None = None) -> None:
        ...

    def set_reference_boxes(self, boxes: list) -> None:
        ...

    def set_single_column(self, single_column: bool) -> None:
        ...

    def set_side_override(self, side: str | None) -> None:
        ...

    def side_override(self) -> str | None:
        ...

    def single_column(self) -> bool:
        ...
