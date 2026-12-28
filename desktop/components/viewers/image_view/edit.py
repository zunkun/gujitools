# -*- coding: utf-8 -*-
"""``ImageView`` Mixin：**鼠标/键盘编辑**。

框的选中/拖拽/四角缩放/双击/右键/键盘删除。（从 ``image_view.py`` 拆出，2026-10-07；方法体逐字未改）。
"""
from __future__ import annotations

from PySide6.QtCore import QPointF, QTimer, Qt
from PySide6.QtGui import QCursor
from .styles import HANDLE_RADIUS, _HANDLE_CURSORS
from utils.box_geometry import box_too_small, min_box_sides
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._host import ImageViewHost
else:
    ImageViewHost = object


#: 手绘新框的最小拖动距离（图片像素，单边）：低于它视为「只是点了一下」，
#: 静默忽略、不提示「画框太小」（用户 2026-11-22）。
_NEW_BOX_MIN_DRAG_PX = 3

#: 拖框（画新框/移框/拖角）时，鼠标进入视口边缘这么多逻辑像素内就开始
#: 自动平移视野（放大后要能一次画完/拖到屏外的框——用户 2026-12-28）。
AUTOPAN_EDGE_PX = 32
#: 自动平移节拍（毫秒）与每拍步长（逻辑像素）：越靠边越快，离开边缘即停。
AUTOPAN_INTERVAL_MS = 16
AUTOPAN_MIN_STEP = 3.0
AUTOPAN_MAX_STEP = 18.0


class EditMixin(ImageViewHost):
    """框的选中/拖拽/四角缩放/双击/右键/键盘删除。"""

    # ------------------------------------------------------------------ 坐标
    def _to_image_coords(self, pos: QPointF) -> tuple[float, float]:
        """控件坐标 → 图片原始像素坐标。"""
        return (
            (pos.x() - self._offset_x) / self._scale_x,
            (pos.y() - self._offset_y) / self._scale_y,
        )

    def _hover_cursor_at(self, pos: QPointF) -> Qt.CursorShape | None:
        """框编辑态的悬停光标：手柄方向 / 框内移动手 / 空白箭头。

        非框编辑或没图时返回 ``None``（交给缩放/默认逻辑）。缩放倍率变了也
        成立：手柄命中半径与光标坐标都在屏幕像素域，映射由 ``_hit_*`` 统一算。
        """
        if not self._boxes_editable or self._pixmap is None:
            return None
        if self._boxes:
            corner = self._hit_handle(pos)
            if corner is not None:
                return _HANDLE_CURSORS[corner]
            ix, iy = self._to_image_coords(pos)
            if self._hit_box(ix, iy) is not None:
                return Qt.CursorShape.PointingHandCursor
        else:
            ix, iy = self._to_image_coords(pos)
        # 图片外空白：左键拖动是平移画布（放大/100% 都可），给张开手提示
        size = self._image_size
        if (
            size is not None and self._zoomable
            and not (0 <= ix <= size.width() and 0 <= iy <= size.height())
        ):
            return (
                Qt.CursorShape.OpenHandCursor
                if self._can_pan() else Qt.CursorShape.ArrowCursor
            )
        return Qt.CursorShape.ArrowCursor

    def _restore_hover_cursor(self) -> None:
        """松开空格手形后按当前鼠标位置恢复悬停光标（不依赖下一次移动）。"""
        pos = self.mapFromGlobal(QCursor.pos())
        shape = self._hover_cursor_at(QPointF(pos))
        if shape is not None:
            self.setCursor(shape)
        else:
            self._sync_zoom_cursor()


    def _handle_rects(self, box) -> list[tuple[int, int, float, float]]:
        """选中框四角手柄的显示位图坐标区域 [(corner, cx, cy, r)]。

        与 _draw_boxes 的绘制坐标系一致（display 位图原点，不含居中偏移）；
        命中判断时由 _hit_handle 先减去偏移换算回该坐标系。
        """
        x1, y1, x2, y2 = box
        corners = [
            (x1 * self._scale_x, y1 * self._scale_y),
            (x2 * self._scale_x, y1 * self._scale_y),
            (x2 * self._scale_x, y2 * self._scale_y),
            (x1 * self._scale_x, y2 * self._scale_y),
        ]
        return [
            (i, cx, cy, HANDLE_RADIUS)
            for i, (cx, cy) in enumerate(corners)
        ]


    def _hit_handle(self, pos: QPointF) -> int | None:
        if self._selected is None or self._selected >= len(self._boxes):
            return None
        # 鼠标在控件坐标，display 位图以 (offset_x, offset_y) 为原点居中
        px = pos.x() - self._offset_x
        py = pos.y() - self._offset_y
        for corner, cx, cy, r in self._handle_rects(self._boxes[self._selected]):
            if abs(px - cx) <= r + 2 and abs(py - cy) <= r + 2:
                return corner
        return None


    def _hit_box(self, ix: float, iy: float) -> int | None:
        """命中检测：返回被点中的框下标（后画的优先），未命中返回 None。"""
        for index in range(len(self._boxes) - 1, -1, -1):
            x1, y1, x2, y2 = self._boxes[index]
            if x1 <= ix <= x2 and y1 <= iy <= y2:
                return index
        return None


    @staticmethod
    def _normalize(box) -> list[int]:
        x1, x2 = sorted((box[0], box[2]))
        y1, y2 = sorted((box[1], box[3]))
        return [int(round(x1)), int(round(y1)), int(round(x2)), int(round(y2))]


    def _commit_edit(self) -> None:
        self.boxes_edited.emit([list(box) for box in self._boxes])


    # ------------------------------------------------------------------ 鼠标
    def mousePressEvent(self, event) -> None:  # noqa: N802
        # 缩放平移优先于框编辑：
        # - 只读预览：放大后左键/中键都能拖动画布；
        # - 检测版框（框可编辑）：左键语义一字不动（手柄/框内/空白画框），
        #   平移只认**中键拖动**或**空格 + 左键拖动**（2026-12-28 需求）。
        if self._zoomable and self._pixmap is not None:
            button = event.button()
            if button == Qt.MouseButton.MiddleButton:
                if self._begin_pan(event.position()):
                    event.accept()
                    return
            elif button == Qt.MouseButton.LeftButton and (
                self._space_pan or not self._boxes_editable
            ):
                if self._begin_pan(event.position()):
                    event.accept()
                    return
                if self._space_pan:
                    # 空格手形但当前没有可平移余量（100% 适应窗口）：吞掉本次
                    # 按下，别让它掉进「空白画新框」里误画一个框。
                    event.accept()
                    return
        if self._boxes_editable and event.button() == Qt.MouseButton.LeftButton and self._pixmap is not None:
            ix, iy = self._to_image_coords(event.position())
            # 1) 选中框的缩放手柄
            corner = self._hit_handle(event.position())
            if corner is not None:
                self._mode = "resize"
                self._drag_index = self._selected
                self._resize_corner = corner
                self._dirty = False
                self._drag_mouse_pos = QPointF(event.position())
                return
            # 2) 点中某个框 → 选中并进入拖动
            index = self._hit_box(ix, iy)
            if index is not None:
                self._select(index)
                self._drag_index = index
                self._mode = "move"
                self._dirty = False
                x1, y1, _, _ = self._boxes[index]
                self._grab_dx = ix - x1
                self._grab_dy = iy - y1
                self.setCursor(Qt.CursorShape.ClosedHandCursor)
                self._rerender()
                self._drag_mouse_pos = QPointF(event.position())
                return
            # 3) 空白处 → 图片内才手绘新框；图片外空白不算画框、也不弹提示
            #    （用户 2026-12-28：画布外拖一下不该画出框/报错；框满时点空白
            #    只取消选中，不再提示「已达上限」）。
            size = self._image_size
            inside = bool(
                size is not None
                and 0 <= ix <= size.width() and 0 <= iy <= size.height()
            )
            if not inside or len(self._boxes) >= self.max_boxes:
                # 图外空白：放大后左键拖动直接平移画布（图像外没有画框语义，
                # 用户 2026-12-28）；未放大/框满时退化为点击取消选中。
                if not inside and self._begin_pan(event.position()):
                    event.accept()
                    return
                self._select(None)
                self._rerender()
                return
            self._select(None)
            self._mode = "new"
            self._new_start = (ix, iy)
            self._rerender()
            self._drag_mouse_pos = QPointF(event.position())
            return
        super().mousePressEvent(event)


    def _drag_update(self, pos: QPointF) -> None:
        """按控件坐标 ``pos`` 更新当前框拖动（move/resize/new）并重绘。

        抽出来是因为**边缘自动平移**每一拍都要用「鼠标最后的屏幕位置」重算
        一次终点——视口动了、鼠标没动，同一个屏幕点对应的图片坐标也变了。
        """
        ix, iy = self._to_image_coords(pos)
        if self._mode == "move" and self._drag_index is not None and self._image_size is not None:
            x1, y1, x2, y2 = self._boxes[self._drag_index]
            width, height = x2 - x1, y2 - y1
            nx1 = min(max(ix - self._grab_dx, 0), self._image_size.width() - width)
            ny1 = min(max(iy - self._grab_dy, 0), self._image_size.height() - height)
            self._boxes[self._drag_index] = [
                round(nx1), round(ny1), round(nx1 + width), round(ny1 + height)
            ]
            self._dirty = True
            self._rerender()
            return
        if self._mode == "resize" and self._drag_index is not None:
            box = list(self._boxes[self._drag_index])
            anchor_x, anchor_y = {
                0: (box[2], box[3]), 1: (box[0], box[3]),
                2: (box[0], box[1]), 3: (box[2], box[1]),
            }[self._resize_corner]
            # ⚠️ 拖角必须夹在图幅内（与 move 分支、new 松手时的夹取同口径）：
            #    不夹的话 boxes.json 里会存进负坐标/超界框，下游 rembg 预览、
            #    提交合成、打印按越界框算出错误区域（2026-09-26 第二轮审计）。
            assert self._image_size is not None  # resize 模式下必有图幅尺寸
            ix = min(max(ix, 0), self._image_size.width())
            iy = min(max(iy, 0), self._image_size.height())
            self._boxes[self._drag_index] = self._normalize(
                [anchor_x, anchor_y, ix, iy]
            )
            self._dirty = True
            self._rerender()
            return
        if self._mode == "new" and self._new_start is not None:
            sx, sy = self._new_start
            self._ghost_box = self._normalize([sx, sy, ix, iy])
            self._rerender()
            return

    def _autopan_axis(self, value: float, size: float) -> float:
        """单轴自动平移量：返回 ``_pan`` 增量（正值把图片往右/下推、露出左/上侧）。

        鼠标进入距边缘 ``AUTOPAN_EDGE_PX`` 的带状区才生效，越靠边越快；在带外
        返回 0。用控件逻辑尺寸算，所以不能用 0/负尺寸（未布局）兜底成 0。
        """
        if size <= 0:
            return 0.0
        edge = AUTOPAN_EDGE_PX
        if value < edge:
            t = min(1.0, (edge - value) / edge)
            return AUTOPAN_MIN_STEP + (AUTOPAN_MAX_STEP - AUTOPAN_MIN_STEP) * t
        if value > size - edge:
            t = min(1.0, (value - (size - edge)) / edge)
            return -(AUTOPAN_MIN_STEP + (AUTOPAN_MAX_STEP - AUTOPAN_MIN_STEP) * t)
        return 0.0

    def _update_autopan(self, pos: QPointF) -> None:
        """拖框过程中按鼠标是否贴近视口边缘启/停自动平移定时器（仅放大后）。"""
        if (
            self._mode not in ("move", "resize", "new")
            or not self._can_autopan()
        ):
            self._stop_autopan()
            return
        edge = AUTOPAN_EDGE_PX
        if (
            edge <= pos.x() <= self.width() - edge
            and edge <= pos.y() <= self.height() - edge
        ):
            self._stop_autopan()
            return
        timer = self._auto_pan_timer
        if timer is None:
            timer = QTimer(self)
            timer.setInterval(AUTOPAN_INTERVAL_MS)
            timer.timeout.connect(self._on_autopan_tick)
            self._auto_pan_timer = timer
        if not timer.isActive():
            timer.start()

    def _stop_autopan(self) -> None:
        """停止边缘自动平移（松手/双击/失焦/离开边缘/移到头都会调）。"""
        timer = self._auto_pan_timer
        if timer is not None and timer.isActive():
            timer.stop()

    def _on_autopan_tick(self) -> None:
        """自动平移一拍：移视口 → 刷新映射 → 按鼠标屏幕位置重算框终点。"""
        if self._mode not in ("move", "resize", "new") or self._drag_mouse_pos is None:
            self._stop_autopan()
            return
        if not self._can_autopan():
            self._stop_autopan()
            return
        pos = self._drag_mouse_pos
        dx = self._autopan_axis(pos.x(), float(self.width()))
        dy = self._autopan_axis(pos.y(), float(self.height()))
        if dx == 0.0 and dy == 0.0:
            self._stop_autopan()
            return
        old_x, old_y = self._pan_x, self._pan_y
        self._pan_x += dx
        self._pan_y += dy
        self._clamp_pan()
        if self._pan_x == old_x and self._pan_y == old_y:
            # 已到可平移边界（防丢失下限）：暂停，等鼠标再动时重新启动
            self._stop_autopan()
            return
        self._rerender()                     # 先按新平移刷新映射
        self._drag_update(pos)               # 再按鼠标位置重算框/橡皮筋

    def mouseMoveEvent(self, event) -> None:  # noqa: N802
        if self._panning:
            self._pan_to(event.position())
            return
        pos = event.position()
        if self._mode in ("move", "resize", "new"):
            self._drag_mouse_pos = QPointF(pos)
            self._drag_update(pos)
            self._update_autopan(pos)
            return
        # 悬停光标
        if self._space_pan:
            # 按住空格 = 手形工具：可平移时张开手（不可平移时给箭头，左键也不画框）
            self.setCursor(
                Qt.CursorShape.OpenHandCursor
                if self._can_pan() else Qt.CursorShape.ArrowCursor
            )
            return
        shape = self._hover_cursor_at(event.position())
        if shape is not None:
            self.setCursor(shape)
            return
        if self._zoomable:
            self._sync_zoom_cursor()
            return
        super().mouseMoveEvent(event)


    def mouseReleaseEvent(self, event) -> None:  # noqa: N802
        self._stop_autopan()
        self._drag_mouse_pos = None
        if self._panning:
            self._end_pan()
            if self._space_pan:
                self.setCursor(
                    Qt.CursorShape.OpenHandCursor
                    if self._can_pan() else Qt.CursorShape.ArrowCursor
                )
            else:
                shape = self._hover_cursor_at(event.position())
                if shape is not None:
                    self.setCursor(shape)
                else:
                    self._sync_zoom_cursor()
            event.accept()
            return
        if self._mode == "move" and self._drag_index is not None:
            self._drag_index = None
            self._mode = None
            self.setCursor(Qt.CursorShape.PointingHandCursor)
            if self._dirty:
                self._commit_edit()
            self._dirty = False
            return
        if self._mode == "resize" and self._drag_index is not None:
            self._drag_index = None
            self._mode = None
            if self._dirty:
                self._commit_edit()
            self._dirty = False
            return
        if self._mode == "new" and self._new_start is not None:
            ix, iy = self._to_image_coords(event.position())
            box = self._normalize([self._new_start[0], self._new_start[1], ix, iy])
            self._new_start = None
            self._mode = None
            self._ghost_box = None
            if self._image_size is None:
                # 没有图幅尺寸：框坐标没有参照系，不入库（原逻辑同样跳过）
                self._rerender()
                return
            # 已达框数上限：静默丢弃本次手绘（按下时已拦，防拖拽期间宿主写入
            # 新框导致超限），不弹提示。
            if len(self._boxes) >= self.max_boxes:
                self._rerender()
                return
            # 只是点了一下（没有真正拖出框）→ 静默忽略，不提示"太小"。
            # 用户 2026-11-22：「在页面点击一下……此时是 0×0 不应该提示，因为没有画框」；
            # 点击时手抖常留下 1~2px 位移，一并算作没画框。
            if (
                box[2] - box[0] < _NEW_BOX_MIN_DRAG_PX
                or box[3] - box[1] < _NEW_BOX_MIN_DRAG_PX
            ):
                self._rerender()
                return
            # 太小（画了个几十像素的小块）→ **不生效**，并即时说出来。
            # 用户 2026-11-16：「太小的话不生效、不显示，可以即时消息提示」。
            if box_too_small(box, self._image_size):
                self.box_too_small.emit(self._too_small_message(box))
                self._rerender()
                return
            box = [
                min(max(box[0], 0), self._image_size.width()),
                min(max(box[1], 0), self._image_size.height()),
                min(max(box[2], 0), self._image_size.width()),
                min(max(box[3], 0), self._image_size.height()),
            ]
            self._boxes.append(box)
            self._select(len(self._boxes) - 1)
            self._commit_edit()
            self._rerender()
            return
        super().mouseReleaseEvent(event)

    def _too_small_message(self, _box) -> str:
        """手绘的框太小 → 提示文案（一句话说完，用户 2026-11-22：话太多）。

        标题由宿主给出「画框太小」，这里只补一句「至少多大」。
        """
        min_w, min_h = min_box_sides(self._image_size)
        return f"太小没有生效（本页至少 {min_w}×{min_h} 像素）"

    def mouseDoubleClickEvent(self, event) -> None:  # noqa: N802
        """双击 → ``double_clicked``（宿主打开图片预览弹窗）。

        ⚠️ 必须把本次按下可能已经开始的"手绘新框"清干净：双击的第一下会先落到
        ``mousePressEvent`` 的"空白处 → 手绘"分支，不清就会在图上留一个跟着
        鼠标跑的橡皮筋残影，而且第二下松开还会真的落一个框。
        """
        if event.button() == Qt.MouseButton.LeftButton and self._pixmap is not None:
            self._stop_autopan()
            self._drag_mouse_pos = None
            self._mode = None
            self._new_start = None
            self._drag_index = None
            self._ghost_box = None
            self._rerender()
            self.double_clicked.emit()
            return
        super().mouseDoubleClickEvent(event)


    def contextMenuEvent(self, event) -> None:  # noqa: N802
        """右键大图 → ``context_menu_requested``（宿主弹「查看 / 编辑」菜单）。

        没有图时不弹（没有可查看/可编辑的东西），交给默认处理。框编辑用的是
        左键（见 mousePressEvent），右键不参与，两者不打架。
        """
        if self._pixmap is not None:
            self.context_menu_requested.emit()
            event.accept()
            return
        super().contextMenuEvent(event)


    def keyPressEvent(self, event) -> None:  # noqa: N802
        if (
            self._zoomable and self._boxes_editable
            and event.key() == Qt.Key.Key_Space and not event.isAutoRepeat()
        ):
            # 空格手形：按住期间左键改为拖动画布（仅检测版框用得上；只读预览
            # 左键本来就是平移）。
            self._space_pan = True
            if not self._panning:
                self._sync_zoom_cursor()
            event.accept()
            return
        if self._boxes_editable and self._selected is not None and event.key() in (
            Qt.Key.Key_Delete, Qt.Key.Key_Backspace,
        ):
            del self._boxes[self._selected]
            # ⚠️ 先清选中再提交：只剩一个框时它的**类型不会被删除影响**
            #    （半幅仍是半幅、整幅仍是整幅），类型与"剩几个框"无关。
            self._select(None)
            self._commit_edit()
            self._rerender()
            return
        super().keyPressEvent(event)

    def keyReleaseEvent(self, event) -> None:  # noqa: N802
        """松开空格：退出临时手形；正在拖的平移继续到鼠标松开为止。"""
        if (
            self._zoomable and self._boxes_editable
            and event.key() == Qt.Key.Key_Space and not event.isAutoRepeat()
        ):
            self._space_pan = False
            if not self._panning:
                self._restore_hover_cursor()
            event.accept()
            return
        super().keyReleaseEvent(event)

    def focusOutEvent(self, event) -> None:  # noqa: N802
        """失焦时清掉空格手形/进行中的平移/自动平移，避免状态粘住。"""
        if self._zoomable and self._space_pan:
            self._space_pan = False
        if self._panning:
            self._end_pan()
        self._stop_autopan()
        super().focusOutEvent(event)
