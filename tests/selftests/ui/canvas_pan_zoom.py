# -*- coding: utf-8 -*-
"""打印排版画布 / 图片拼版画布的缩放与空白拖动画布平移自测。

守护用户 2026-12-28 的两条要求：
1. 第四步「PDF排版」的版面编辑画布（``PrintLayoutCanvas``）支持滚轮缩放
   （光标锚点、100%–400%、右上角操作条），并且**纸张外部/空白处左键拖动
   可平移画布**（任意倍率；页面可被拖出窗口，仅保留 48px 可见防拖丢）；
2. 拼版操作画布（``ImpositionCanvas``）**空白区域左键拖动可平移画布**，
   且平移后滚轮缩放仍以光标为锚、拖动图片仍只改图片平面坐标。

⚠️ 纯控件自测（离屏），只落一张临时 PNG 供拼版画布贴图，不起子进程。
"""
from __future__ import annotations

NAME = "canvas_pan_zoom"
DEPENDS: list[str] = []
TITLE = "排版画布缩放平移 + 拼版画布空白平移"


def run(ctx) -> None:
    from pathlib import Path

    from PySide6.QtCore import QEvent, QPoint, QPointF, QRectF, Qt
    from PySide6.QtGui import QColor, QImage, QMouseEvent, QWheelEvent
    from PySide6.QtTest import QTest

    from desktop.components.imposition.canvas import ImpositionCanvas
    from desktop.components.viewers.print_layout_canvas import PrintLayoutCanvas
    from tests.selftests._context import ok, pump

    app = ctx.app

    def wheel(widget, pos: QPointF, delta: int) -> None:
        event = QWheelEvent(
            pos, widget.mapToGlobal(pos.toPoint()), QPoint(0, 0),
            QPoint(0, delta), Qt.MouseButton.NoButton,
            Qt.KeyboardModifier.NoModifier,
            Qt.ScrollPhase.ScrollUpdate, False,
        )
        app.sendEvent(widget, event)
        app.processEvents()

    def mouse(widget, kind, pos: QPointF, button, buttons) -> None:
        event = QMouseEvent(
            kind, pos, widget.mapToGlobal(pos.toPoint()), button, buttons,
            Qt.KeyboardModifier.NoModifier,
        )
        app.sendEvent(widget, event)
        app.processEvents()

    def drag(widget, start: QPointF, dx: float, dy: float) -> None:
        mouse(widget, QEvent.Type.MouseButtonPress, start,
              Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton)
        for step in range(1, 5):
            mouse(widget, QEvent.Type.MouseMove,
                  QPointF(start.x() + dx * step / 4, start.y() + dy * step / 4),
                  Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton)
        mouse(widget, QEvent.Type.MouseButtonRelease,
              QPointF(start.x() + dx, start.y() + dy),
              Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton)

    def click(button) -> None:
        QTest.mouseClick(button, Qt.MouseButton.LeftButton)
        app.processEvents()

    # ================================================================ 1 排版画布
    canvas = PrintLayoutCanvas()
    canvas.resize(600, 500)
    canvas.show()
    pump(app, times=3)
    image = QImage(800, 1200, QImage.Format.Format_RGB32)
    image.fill(QColor("#ffffff"))
    canvas.set_page(210.0, 297.0, image, [20.0, 20.0, 170.0, 257.0])
    pump(app, times=4)

    ok("排版画布：初始为适应窗口 100%，操作条可见",
       abs(canvas.zoom - 1.0) < 1e-9
       and not canvas._zoom_bar.isHidden()
       and canvas._zoom_bar.pct_label.text() == "100%"
       and not canvas._zoom_bar.out_btn.isEnabled()
       and canvas._zoom_bar.in_btn.isEnabled(),
       f"zoom={canvas.zoom} pct={canvas._zoom_bar.pct_label.text()}")
    fit_px = canvas._px_per_mm
    fit_off = (canvas._off_x, canvas._off_y)
    fit_rect = list(canvas._rect_mm)

    anchor = QPointF(canvas.width() * 0.6, canvas.height() * 0.4)
    mm_before = canvas._to_mm(anchor)
    wheel(canvas, anchor, 120)
    mm_after = canvas._to_mm(anchor)
    ok("排版画布滚轮放大：光标锚点下的页面 mm 点不动",
       abs(canvas.zoom - 1.15) < 1e-6
       and abs(mm_before[0] - mm_after[0]) < 1e-4
       and abs(mm_before[1] - mm_after[1]) < 1e-4,
       f"zoom={canvas.zoom} mm {mm_before} → {mm_after}")
    ok("排版画布缩放：px/mm 按倍率放大，百分比同步",
       abs(canvas._px_per_mm - fit_px * 1.15) < 1e-6
       and canvas._zoom_bar.pct_label.text() == "115%",
       f"px/mm={canvas._px_per_mm} pct={canvas._zoom_bar.pct_label.text()}")
    wheel(canvas, anchor, -120)
    ok("排版画布滚轮缩小回 100% 居中", abs(canvas.zoom - 1.0) < 1e-6
       and abs(canvas._off_x - fit_off[0]) < 0.01
       and abs(canvas._off_y - fit_off[1]) < 0.01,
       f"zoom={canvas.zoom} off=({canvas._off_x:.2f},{canvas._off_y:.2f})")

    # 滚轮夹在 100%–400%
    for _ in range(30):
        wheel(canvas, QPointF(300, 250), 120)
    ok("排版画布放大地在 400%", abs(canvas.zoom - 4.0) < 1e-6
       and canvas._zoom_bar.pct_label.text() == "400%"
       and not canvas._zoom_bar.in_btn.isEnabled(),
       f"zoom={canvas.zoom} pct={canvas._zoom_bar.pct_label.text()}")
    for _ in range(60):
        wheel(canvas, QPointF(300, 250), -120)
    ok("排版画布缩小夹在 100%", abs(canvas.zoom - 1.0) < 1e-6
       and canvas._zoom_bar.pct_label.text() == "100%",
       f"zoom={canvas.zoom}")

    # 按钮档位与适应窗口
    click(canvas._zoom_bar.in_btn)
    click(canvas._zoom_bar.in_btn)
    ok("排版画布放大按钮：100% → 125% → 150%",
       abs(canvas.zoom - 1.5) < 1e-6, f"zoom={canvas.zoom}")
    click(canvas._zoom_bar.out_btn)
    ok("排版画布缩小按钮回上一档 125%", abs(canvas.zoom - 1.25) < 1e-6,
       f"zoom={canvas.zoom}")
    click(canvas._zoom_bar.fit_btn)
    pump(app, times=2)
    ok("排版画布点适应窗口回 100% 居中",
       abs(canvas.zoom - 1.0) < 1e-6
       and abs(canvas._off_x - fit_off[0]) < 0.01
       and abs(canvas._off_y - fit_off[1]) < 0.01,
       f"zoom={canvas.zoom} off=({canvas._off_x:.2f},{canvas._off_y:.2f})")

    # 纸张外部空白处左键拖动 = 平移画布（100% 也可拖）
    rect_events: list = []
    canvas.rect_changed.connect(rect_events.append)
    page_w = canvas._page_w_mm * canvas._px_per_mm
    page_h = canvas._page_h_mm * canvas._px_per_mm
    page_rect = QRectF(canvas._off_x, canvas._off_y, page_w, page_h)
    outside = QPointF(max(5.0, page_rect.left() / 2), page_rect.center().y())
    ok("准备：选点位于纸张外部", not page_rect.contains(outside),
       f"page={page_rect} point={outside}")
    off_before = (canvas._off_x, canvas._off_y)
    mouse(canvas, QEvent.Type.MouseButtonPress, outside,
          Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton)
    ok("纸张外部按下左键进入画布平移（闭合手，不碰页面坐标）",
       canvas._mode == "pan"
       and canvas.cursor().shape() == Qt.CursorShape.ClosedHandCursor,
       f"mode={canvas._mode} cursor={canvas.cursor().shape()}")
    for step in range(1, 5):
        mouse(canvas, QEvent.Type.MouseMove,
              QPointF(outside.x() - 15 * step, outside.y() - 10 * step),
              Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton)
    mouse(canvas, QEvent.Type.MouseButtonRelease,
          QPointF(outside.x() - 60, outside.y() - 40),
          Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton)
    ok("纸张外部拖动平移画布：视图偏移跟手 -60,-40，页面/图片坐标不变",
       abs((canvas._off_x - off_before[0]) + 60) < 0.01
       and abs((canvas._off_y - off_before[1]) + 40) < 0.01
       and canvas._rect_mm == fit_rect and not rect_events,
       f"Δoff=({canvas._off_x - off_before[0]:.2f},"
       f"{canvas._off_y - off_before[1]:.2f}) rect={canvas._rect_mm}")
    ok("平移后「适应窗口」按钮变可用；松手退出平移",
       canvas._zoom_bar.fit_btn.isEnabled() and canvas._mode is None,
       f"fit_enabled={canvas._zoom_bar.fit_btn.isEnabled()} mode={canvas._mode}")

    # 猛拖允许纸张拖出窗口，但至少保留 48px 可见
    page_rect2 = QRectF(canvas._off_x, canvas._off_y, page_w, page_h)
    outside2 = QPointF(max(5.0, page_rect2.left() / 2), page_rect2.center().y())
    drag(canvas, outside2, -4000, -3000)
    page_rect3 = QRectF(canvas._off_x, canvas._off_y, page_w, page_h)
    visible_w = max(0.0, min(float(canvas.width()), page_rect3.right())
                    - max(0.0, page_rect3.left()))
    visible_h = max(0.0, min(float(canvas.height()), page_rect3.bottom())
                    - max(0.0, page_rect3.top()))
    ok("纸张可被拖出窗口很远，但每方向至少留 48px 可见（不拖丢）",
       abs(visible_w - min(48.0, page_w)) < 2
       and abs(visible_h - min(48.0, page_h)) < 2
       and page_rect3.left() < 0 and page_rect3.top() < 0,
       f"visible=({visible_w:.1f},{visible_h:.1f}) page={page_rect3}")
    click(canvas._zoom_bar.fit_btn)
    pump(app, times=2)

    # 放大后可在纸张内空白处拖动平移（页面盖满窗口时也有空白可抓）
    click(canvas._zoom_bar.in_btn)
    click(canvas._zoom_bar.in_btn)
    click(canvas._zoom_bar.in_btn)          # 200%
    pump(app, times=2)
    # 图片框在页面内留白（rect 20..190/20..277），取图片框外但纸内的点
    pr = canvas._rect_px()
    page_px = QRectF(
        canvas._off_x, canvas._off_y,
        canvas._page_w_mm * canvas._px_per_mm,
        canvas._page_h_mm * canvas._px_per_mm,
    )
    inside_page_blank = QPointF(page_px.center().x(), page_px.top() + 4)
    ok("放大后准备点位于纸内但图片框外", page_px.contains(inside_page_blank)
       and not pr.contains(inside_page_blank),
       f"point={inside_page_blank} pr={pr} page={page_px}")
    off_before = (canvas._off_x, canvas._off_y)
    drag(canvas, inside_page_blank, 50, 30)
    ok("放大后纸内空白处拖动同样平移画布（矩形不改）",
       abs((canvas._off_x - off_before[0]) - 50) < 0.01
       and abs((canvas._off_y - off_before[1]) - 30) < 0.01
       and canvas._rect_mm == fit_rect,
       f"Δoff=({canvas._off_x - off_before[0]:.2f},"
       f"{canvas._off_y - off_before[1]:.2f})")
    # 放大/平移后拖图片框仍是移动图片（不是平移画布）
    r = canvas._rect_px()
    center = QPointF(r.center())
    rect_before = list(canvas._rect_mm)
    off_before = (canvas._off_x, canvas._off_y)
    drag(canvas, center, 30, 20)
    ok("放大并平移后拖图片框仍是移动图片（画布偏移不变）",
       canvas._rect_mm != rect_before
       and abs(canvas._off_x - off_before[0]) < 0.01
       and abs(canvas._off_y - off_before[1]) < 0.01,
       f"rect {rect_before} → {canvas._rect_mm}")
    # 窗口尺寸变化保留缩放
    canvas.resize(700, 600)
    pump(app, times=2)
    ok("排版画布窗口变化保留缩放倍率", abs(canvas.zoom - 2.0) < 1e-6,
       f"zoom={canvas.zoom}")
    canvas.close()
    canvas.deleteLater()

    # ================================================================ 2 拼版画布
    tmp = Path(ctx.tmp) / "canvas_pan_zoom"
    tmp.mkdir(parents=True, exist_ok=True)
    png = tmp / "0001.png"
    img = QImage(400, 600, QImage.Format.Format_RGB32)
    img.fill(QColor("#d9e2ec"))
    img.save(str(png))

    imp = ImpositionCanvas()
    imp.resize(600, 600)
    imp.show()
    pump(app, times=3)
    imp.set_page([{
        "file": str(png), "rect": [0.0, 0.0, 400.0, 600.0], "rotation": 0.0,
    }])
    pump(app, times=4)
    ok("拼版画布初始倍率 1.0（适配可视区）", abs(imp._zoom - 1.0) < 1e-9, "")
    ok("拼版画布右上角缩放操作条可见：100%、适应不可用、放大可用",
       not imp._zoom_bar.isHidden()
       and imp._zoom_bar.pct_label.text() == "100%"
       and imp._zoom_bar.in_btn.isEnabled()
       and not imp._zoom_bar.fit_btn.isEnabled(),
       f"hidden={imp._zoom_bar.isHidden()} pct={imp._zoom_bar.pct_label.text()}")
    click(imp._zoom_bar.in_btn)
    ok("拼版操作条放大按钮：倍率 ×1.25 且百分比同步",
       abs(imp._zoom - 1.25) < 1e-6
       and imp._zoom_bar.pct_label.text() == "125%"
       and imp._zoom_bar.fit_btn.isEnabled(),
       f"zoom={imp._zoom} pct={imp._zoom_bar.pct_label.text()}")
    click(imp._zoom_bar.out_btn)
    ok("拼版操作条缩小按钮：回到 100%",
       abs(imp._zoom - 1.0) < 1e-6
       and imp._zoom_bar.pct_label.text() == "100%",
       f"zoom={imp._zoom}")
    # 回归（2026-12-28 用户报「图片拼版右上角缩放组件点击不生效」）：
    # 按钮点完必须真的重绘画布——旧实现 _zoom_at 只改几何不 update，
    # 百分比变了但画面不动，看着就是点了没反应。⚠️ 只数 Paint 事件不够：
    # 百分比文字变化会让操作条下方那 173×26 小片区域也收到一次局部重绘，
    # 必须要求画过的区域覆盖大半张画布才算真重绘。
    from PySide6.QtCore import QEvent as _QEvent, QObject as _QObject

    class _PaintArea(_QObject):
        def __init__(self):
            super().__init__()
            self.max_area = 0

        def eventFilter(self, obj, event):
            if event.type() == _QEvent.Type.Paint:
                rect = event.rect()
                self.max_area = max(
                    self.max_area, rect.width() * rect.height()
                )
            return False

    canvas_area = imp.width() * imp.height()
    counter = _PaintArea()
    imp.installEventFilter(counter)
    counter.max_area = 0
    click(imp._zoom_bar.in_btn)
    ok("拼版操作条点击放大：画布整幅重绘（不只改倍率/百分比）",
       counter.max_area >= canvas_area * 0.5 and abs(imp._zoom - 1.25) < 1e-6,
       f"paint_area={counter.max_area}/{canvas_area} zoom={imp._zoom}")
    counter.max_area = 0
    click(imp._zoom_bar.out_btn)
    ok("拼版操作条点击缩小：画布整幅重绘并回到 100%",
       counter.max_area >= canvas_area * 0.5 and abs(imp._zoom - 1.0) < 1e-6,
       f"paint_area={counter.max_area}/{canvas_area} zoom={imp._zoom}")
    imp.removeEventFilter(counter)
    imp.select(0)
    ok("准备：选中图片", imp.selected() == 0, "")

    item_px = imp._rect_px(0)
    blank = QPointF(10.0, 10.0)
    ok("准备：选点位于图片外空白", not imp._item_contains_px(0, blank),
       f"item={item_px} point={blank}")
    changed: list = []
    imp.items_changed.connect(changed.append)
    off_before = (imp._off_x, imp._off_y)
    mouse(imp, QEvent.Type.MouseButtonPress, blank,
          Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton)
    ok("拼版空白处按下左键：取消选中并进入画布平移（闭合手）",
       imp._mode == "pan" and imp.selected() == -1
       and imp.cursor().shape() == Qt.CursorShape.ClosedHandCursor,
       f"mode={imp._mode} sel={imp.selected()} cursor={imp.cursor().shape()}")
    for step in range(1, 5):
        mouse(imp, QEvent.Type.MouseMove,
              QPointF(blank.x() + 12.5 * step, blank.y() + 8 * step),
              Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton)
    mouse(imp, QEvent.Type.MouseButtonRelease, QPointF(blank.x() + 50, blank.y() + 32),
          Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton)
    ok("拼版空白拖动平移画布：视图偏移 +50,+32，图片坐标不变/不落盘",
       abs((imp._off_x - off_before[0]) - 50) < 0.01
       and abs((imp._off_y - off_before[1]) - 32) < 0.01
       and imp.items()[0]["rect"] == [0.0, 0.0, 400.0, 600.0]
       and not changed and imp._mode is None,
       f"Δoff=({imp._off_x - off_before[0]:.2f},"
       f"{imp._off_y - off_before[1]:.2f}) changed={changed}")

    # 平移后滚轮缩放仍以光标为锚；空白平移在放大后照常
    imp._zoom_at(QPointF(imp.width() * 0.55, imp.height() * 0.45), 1.5)
    anchor = QPointF(imp.width() * 0.6, imp.height() * 0.4)
    unit_before = imp._to_units(anchor)
    wheel(imp, anchor, 120)
    unit_after = imp._to_units(anchor)
    ok("拼版平移后滚轮缩放仍以光标为锚（平移/缩放互不干扰）",
       abs(unit_before[0] - unit_after[0]) < 1e-4
       and abs(unit_before[1] - unit_after[1]) < 1e-4,
       f"{unit_before} → {unit_after}")
    off_before = (imp._off_x, imp._off_y)
    blank2 = QPointF(10.0, imp.height() - 10.0)
    if imp._item_contains_px(0, blank2):
        blank2 = QPointF(imp.width() - 10.0, 10.0)
    drag(imp, blank2, -40, 25)
    ok("拼版放大后空白拖动仍可平移画布",
       abs((imp._off_x - off_before[0]) + 40) < 0.01
       and abs((imp._off_y - off_before[1]) - 25) < 0.01,
       f"Δoff=({imp._off_x - off_before[0]:.2f},"
       f"{imp._off_y - off_before[1]:.2f})")

    # 拖图片仍是移动图片，不是平移画布
    imp.select(0)
    center = imp._rect_px(0).center()
    off_before = (imp._off_x, imp._off_y)
    rect_before = list(imp.items()[0]["rect"])
    drag(imp, QPointF(center), 25, 15)
    ok("拼版拖图片仍然移动图片（画布偏移不变、图片坐标更新）",
       imp.items()[0]["rect"] != rect_before
       and abs(imp._off_x - off_before[0]) < 0.01
       and abs(imp._off_y - off_before[1]) < 0.01,
       f"rect {rect_before} → {imp.items()[0]['rect']}")

    # 换页归一倍率与平移
    imp.set_page([{
        "file": str(png), "rect": [0.0, 0.0, 400.0, 600.0], "rotation": 0.0,
    }])
    pump(app, times=2)
    ok("拼版换页归一：倍率 1.0 且平移归零",
       abs(imp._zoom - 1.0) < 1e-9 and imp._pan_x == 0.0
       and imp._pan_y == 0.0,
       f"zoom={imp._zoom} pan=({imp._pan_x},{imp._pan_y})")

    # 红色对齐线：只比两图外接框高度上下各多出一点（不再画满整个控件）
    imp.set_page([
        {"file": str(png), "rect": [400.0, 0.0, 400.0, 600.0], "rotation": 0.0},
        {"file": str(png), "rect": [0.0, 0.0, 400.0, 600.0], "rotation": 0.0},
    ])
    pump(app, times=3)

    def red_spine_span(image):
        ys = []
        xs = []
        for y in range(image.height()):
            for x in range(max(0, int(image.width() * 0.35)),
                           min(image.width(), int(image.width() * 0.65))):
                c = image.pixelColor(x, y)
                if c.red() > 170 and c.green() < 90 and c.blue() < 90:
                    ys.append(y)
                    xs.append(x)
        return (min(xs) if xs else -1, max(xs) if xs else -1,
                min(ys) if ys else -1, max(ys) if ys else -1)

    def bbox_screen_y(widget) -> tuple[float, float]:
        boxes = [widget._item_box_units(item) for item in widget._items]
        top = min(b[1] for b in boxes)
        bottom = max(b[3] for b in boxes)
        return (widget._off_y + top * widget._px_per_unit,
                widget._off_y + bottom * widget._px_per_unit)

    shot1 = imp.grab().toImage()
    top1, bottom1 = bbox_screen_y(imp)
    xmin, xmax, ymin, ymax = red_spine_span(shot1)
    ok("拼版红色对齐线存在且在两图之间", ymin >= 0 and ymax > ymin,
       f"x=({xmin},{xmax}) y=({ymin},{ymax})")
    ok("拼版红色对齐线只比图片高度上下各多出一点（不再画满整控件）",
       ymin >= top1 - 13.0 and ymax <= bottom1 + 13.0
       and ymin > top1 - 20.0 and (ymax - ymin) <= (bottom1 - top1) + 26.0
       and ymin > 20,
       f"line y=({ymin},{ymax}) img y=({top1:.1f},{bottom1:.1f})")

    # 缩小后红线跟着变短（旧行为会一直是控件高度 600）
    imp._zoom_at(QPointF(imp.width() / 2.0, imp.height() / 2.0), 0.5)
    pump(app, times=3)
    shot2 = imp.grab().toImage()
    top2, bottom2 = bbox_screen_y(imp)
    _xmin2, _xmax2, ymin2, ymax2 = red_spine_span(shot2)
    ok("缩小后红色对齐线跟着图片高度变短（不随控件越缩越高）",
       ymin2 >= top2 - 13.0 and ymax2 <= bottom2 + 13.0
       and (ymax2 - ymin2) <= (bottom2 - top2) + 26.0
       and (ymax2 - ymin2) < (ymax - ymin) - 40,
       f"line2 y=({ymin2},{ymax2}) img y=({top2:.1f},{bottom2:.1f}) "
       f"before h={ymax - ymin}")
    # 操作条「适应窗口」归一缩放与平移
    imp._pan_x = 30.0
    imp._pan_y = -20.0
    imp._apply_pan_offset()
    imp._sync_zoom_bar()
    click(imp._zoom_bar.fit_btn)
    pump(app, times=2)
    ok("拼版操作条点适应窗口：倍率回 1.0 且平移归零",
       abs(imp._zoom - 1.0) < 1e-9 and imp._pan_x == 0.0
       and imp._pan_y == 0.0 and imp._zoom_bar.pct_label.text() == "100%",
       f"zoom={imp._zoom} pan=({imp._pan_x},{imp._pan_y})")
    imp.close()
    imp.deleteLater()
    pump(app, times=2)
