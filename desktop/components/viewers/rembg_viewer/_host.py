# -*- coding: utf-8 -*-
"""RembgPreviewWidget 的**宿主面**声明——仅供类型检查，运行期从不加载。

拆分后每个 Mixin 都是独立类，pyright 看不到兄弟 Mixin / 主类 / Qt 基类上的
成员（``self._image`` / ``self.mapFromScene`` …），会把它们整块报成
``reportAttributeAccessIssue``。这里把「主类 + 全部兄弟 Mixin」的成员面集中
声明一次，各 Mixin 在**类型检查期**以 RembgViewerHost 为基类继承进来：

    if TYPE_CHECKING:
        from ._host import RembgViewerHost
    else:
        RembgViewerHost = object        # 运行期退化成 object ⇒ MRO 与行为零改动

⚠️ 成员落点 / 签名改动后要同步本文件——守卫
``tests/selftests/ui/viewer_split.py`` 会核对它覆盖了全部成员。
"""
from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtGui import QImage
from PySide6.QtWidgets import QWidget
from desktop.components.page_nav import PageNav
from desktop.components.viewers.image_view import ImageView
from desktop.components.viewers.image_zoom_dialog import ZoomPopupMixin, ZoomTarget
from desktop.components.viewers.thumb_strip import ThumbStrip
from desktop.components.viewers.thumbs_loader import ThumbsMixin
from desktop.ui.widgets import SegmentedToggle
from pathlib import Path
from qfluentwidgets import CaptionLabel
from typing import Any


class RembgViewerHost(QWidget, ThumbsMixin, ZoomPopupMixin):
    """``RembgPreviewWidget`` 的成员面：主类 + 2 个 Mixin。

    只有注解与 ``...`` 桩，没有任何实现——不要在这里写逻辑。
    """

    # ---- 状态 ----
    _border_mm: Any
    _boxes_provider: Any
    _cached_thumbs: Any
    _display_identity: Any
    _entries: Any
    _load_inflight: Any
    _load_token: Any
    _mode: Any
    _page_width_provider: Any
    _paths: Any
    _pending_caption: Any
    _pending_identity: Any
    _border_provider: Any
    _buffers_released: Any
    _rembg_dir: Any
    _preview_dir: Any
    _single_column_book: Any
    _side_for: Any
    _thumb_provider: Any
    current_changed: Signal
    image_saved: Signal
    page_nav: PageNav
    strip: ThumbStrip
    toggle: SegmentedToggle
    toggle_caption: CaptionLabel
    view: ImageView

    # ---- 方法（主类 + 各 Mixin）----
    def _book_slots(self, path_text: str, boxes: list) -> list:
        ...

    def _demoted_slots(self) -> dict:
        ...

    def _build_entries(self) -> list[dict]:
        ...

    def _current_entry(self) -> dict | None:
        ...

    def _clear_display(self, text: str) -> None:
        ...

    def _display(self, token, image) -> None:
        ...

    def _identity_of(self, source, effect) -> tuple:
        ...

    @staticmethod
    def _native_size(path) -> Any:
        ...

    def show_live_failed(self, message: str) -> None:
        ...

    @staticmethod
    def _fill_icon(image: QImage) -> QImage:
        ...

    def _load_display(self) -> None:
        ...

    def _load_failed(self, token, msg: str) -> None:
        ...

    def _load_page_thumbs(self, entries: list[dict],
                          rows: list[int] | None = None) -> None:
        ...

    def _on_zoom_image_saved(self, path_text: str, image=None) -> None:
        ...

    def _rebuild_entries(self, force_strip: bool = False) -> None:
        ...

    def _resolve_source(self, entry: dict) -> tuple:
        ...

    def _result_full_image(self, entry: dict | None = None) -> Path | None:
        ...

    def _select_entry(self, index: int) -> None:
        ...

    def _select_image(self, index: int, _path: str) -> None:
        ...

    def _set_mode(self, mode: str) -> None:
        ...

    def _sync_toggle(self, has_result: bool) -> None:
        ...

    def _zoom_index(self) -> int:
        ...

    def _zoom_target(self, index: int) -> ZoomTarget | None:
        ...

    def current_display_path(self) -> str | None:
        ...

    def current_entry_path(self) -> str | None:
        ...

    @property
    def result_dir(self) -> Path | None:
        ...

    def refresh_running_results(self, changed: set[str]) -> None:
        ...

    def set_result_dir(self, path: Path | None) -> None:
        ...

    def navigate(self, forward: bool) -> None:
        ...

    def refresh_display(self) -> None:
        ...

    def refresh_page(self, path_text: str) -> None:
        ...

    def reload_thumb(self, path_text: str) -> None:
        ...

    def set_cached_thumb(self, path_text: str, cache: str) -> None:
        ...

    def set_cached_thumbs(self, mapping: dict[str, str]) -> None:
        ...

    def set_images(
        self,
        paths: list[Path | str],
        rembg_dir: Path | None,
        boxes_provider=None,
        border_provider=None,
        thumb_provider=None,
        preview_dir: Path | None = None,
    ) -> None:
        ...

    def show_live_pending(self) -> None:
        ...

    def release_buffers(self) -> None:
        ...

    def restore_buffers(self) -> None:
        ...

    def set_preview_dir(self, path: Path | None) -> None:
        ...

    def clear_preview_dir(self) -> None:
        ...
