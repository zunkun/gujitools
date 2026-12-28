# -*- coding: utf-8 -*-
"""中间预览区缩放自测（滚轮缩放 + 右上角操作条 + 放大后拖动平移）。

守护三件事：
1. 只读步骤的 ``ImageView(zoomable=True)``：滚轮以光标为锚缩放、右上角操作条
   显示倍率并可缩小/放大/适应窗口、放大后左键拖动平移且不越界；
2. 缩放只改视图不改数据：``_to_image_coords`` 正反映射一致，渲染出的位图
   始终是视口大小（不随倍率造巨图）；
3. 检测版框（``show_boxes=True`` / 默认 ``ImageView()``）不启用缩放——
   左键语义保持原样，操作条不出现。

⚠️ 纯控件层自测，不起子进程/不读真实文件；宿主只验证构造后的开关口径。
"""
from __future__ import annotations

NAME = "preview_canvas_zoom"
DEPENDS: list[str] = []
TITLE = "预览画布缩放（滚轮 + 右上角操作条 + 拖动平移）"


def run(ctx) -> None:
    from PySide6.QtCore import QEvent, QPoint, QPointF, QSize, Qt
    from PySide6.QtGui import (
        QColor, QImage, QKeyEvent, QMouseEvent, QPainter, QWheelEvent,
    )
    from PySide6.QtTest import QTest

    from desktop.components.viewers.image_view import ImageView
    from desktop.components.viewers.image_view.zoom import (
        MAX_ZOOM, MIN_ZOOM, WHEEL_ZOOM_STEP, ZOOM_BAR_MARGIN, ZOOM_STOPS,
    )
    from tests.selftests._context import ok, pump

    app = ctx.app

    def make_image(width: int = 1000, height: int = 1400) -> QImage:
        """白底图 + 正中一块红色标记（用于验放大后画到了正确位置）。"""
        image = QImage(width, height, QImage.Format.Format_RGB32)
        image.fill(QColor("#ffffff"))
        painter = QPainter(image)
        painter.fillRect(width // 2 - 100, height // 2 - 100, 200, 200,
                         QColor("#ff0000"))
        painter.end()
        return image

    def send_wheel(view: ImageView, pos: QPointF, delta: int) -> None:
        event = QWheelEvent(
            pos, view.mapToGlobal(pos.toPoint()), QPoint(0, 0),
            QPoint(0, delta), Qt.MouseButton.NoButton,
            Qt.KeyboardModifier.NoModifier,
            Qt.ScrollPhase.ScrollUpdate, False,
        )
        app.sendEvent(view, event)
        app.processEvents()

    def send_mouse(view: ImageView, kind, pos: QPointF,
                   button=Qt.MouseButton.NoButton,
                   buttons=Qt.MouseButton.NoButton) -> None:
        event = QMouseEvent(
            kind, pos, view.mapToGlobal(pos.toPoint()), button, buttons,
            Qt.KeyboardModifier.NoModifier,
        )
        app.sendEvent(view, event)
        app.processEvents()

    def drag(view: ImageView, start: QPointF, dx: float, dy: float) -> None:
        """在 view 上模拟一次左键拖动（按下→分步移动→松开）。"""
        send_mouse(view, QEvent.Type.MouseButtonPress, start,
                   Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton)
        for step in range(1, 6):
            p = QPointF(start.x() + dx * step / 5, start.y() + dy * step / 5)
            send_mouse(view, QEvent.Type.MouseMove, p,
                       Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton)
        end = QPointF(start.x() + dx, start.y() + dy)
        send_mouse(view, QEvent.Type.MouseButtonRelease, end,
                   Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton)

    def click(button) -> None:
        QTest.mouseClick(button, Qt.MouseButton.LeftButton)

    def offsets(view: ImageView) -> tuple[float, float]:
        return float(view._offset_x), float(view._offset_y)

    # ---------------------------------------------------------------- 1
    view = ImageView("无预览", zoomable=True)
    view.resize(800, 600)
    view.show()
    pump(app, times=3)
    view.set_image(make_image())
    pump(app, times=3)
    bar = view._zoom_bar
    ok("启用缩放：有图后右上角操作条出现（不是藏起来的）",
       not bar.isHidden(), f"hidden={bar.isHidden()}")
    ok("操作条挂在预览控件上并靠右上角",
       bar.parent() is view and bar.y() == ZOOM_BAR_MARGIN
       and bar.x() > view.width() / 2
       and bar.x() + bar.width() <= view.width(),
       f"bar=({bar.x()},{bar.y()},{bar.width()}x{bar.height()}) view={view.width()}x{view.height()}")
    ok("初始为适应窗口：100%、缩小与适应按钮不可用、放大可用",
       view.zoom == MIN_ZOOM and bar.pct_label.text() == "100%"
       and not bar.out_btn.isEnabled() and not bar.fit_btn.isEnabled()
       and bar.in_btn.isEnabled(),
       f"zoom={view.zoom} pct={bar.pct_label.text()}")

    fit_scale = (view._scale_x, view._scale_y)
    fit_offsets = offsets(view)
    ok("初始适应窗口的映射是原来的整图居中显示（图完整可见）",
       abs(view._offset_x + 1000 * view._scale_x / 2 - 400) < 1.0
       and abs(view._offset_y + 1400 * view._scale_y / 2 - 300) < 1.0,
       f"scale={fit_scale} offsets={fit_offsets}")

    # ---------------------------------------------------------------- 2
    anchor = QPointF(260, 240)
    before = view._to_image_coords(anchor)
    send_wheel(view, anchor, 120)
    after = view._to_image_coords(anchor)
    ok("滚轮向上放大：倍率乘 WHEEL_ZOOM_STEP，百分比同步",
       abs(view.zoom - WHEEL_ZOOM_STEP) < 1e-6
       and bar.pct_label.text() == f"{round(WHEEL_ZOOM_STEP * 100)}%",
       f"zoom={view.zoom} pct={bar.pct_label.text()}")
    ok("滚轮以光标为锚：光标下的图片点缩放前后精确不动",
       abs(before[0] - after[0]) < 0.05 and abs(before[1] - after[1]) < 0.05,
       f"before={before} after={after}")
    rendered = view.pixmap()
    ok("放大后渲染位图仍是视口大小（不随倍率造巨图）",
       not rendered.isNull()
       and rendered.width() == view.width()
       and rendered.height() == view.height(),
       f"pixmap={rendered.width()}x{rendered.height()} view={view.width()}x{view.height()}")
    ok("放大后缩小/适应按钮变可用",
       bar.out_btn.isEnabled() and bar.fit_btn.isEnabled(), "")

    send_wheel(view, anchor, -120)
    ok("滚轮向下缩小回到 100%（并吸附回居中）",
       abs(view.zoom - MIN_ZOOM) < 1e-6
       and offsets(view) == fit_offsets,
       f"zoom={view.zoom} offsets={offsets(view)} fit={fit_offsets}")

    # 连续 ± 滚轮：锚点漂移不累积（放大到 2x 后，图比视口大，锚点可一直保住）
    click(bar.in_btn)
    click(bar.in_btn)
    pump(app, times=2)
    ok("放大按钮走档位：1.0 → 1.25 → 1.5",
       abs(view.zoom - 1.5) < 1e-6 and bar.pct_label.text() == "150%",
       f"zoom={view.zoom} pct={bar.pct_label.text()}")
    click(bar.in_btn)
    pump(app, times=2)
    ok("再点放大到 200%", abs(view.zoom - 2.0) < 1e-6, f"zoom={view.zoom}")
    # 缩回 1.5 让图大于视口但仍能锚定（2x 时更高倍）
    anchor2 = QPointF(300, 260)
    target = view._to_image_coords(anchor2)
    worst = 0.0
    for step in range(8):
        send_wheel(view, anchor2, 120 if step % 2 == 0 else -120)
        view._rerender()
        now = view._to_image_coords(anchor2)
        worst = max(worst, abs(now[0] - target[0]), abs(now[1] - target[1]))
    ok("连续 8 次滚轮后锚点漂移不累积（<0.5 图像像素）",
       worst < 0.5, f"最差 {worst:.4f}px")

    # ---------------------------------------------------------------- 3 极值
    for _ in range(30):
        send_wheel(view, QPointF(400, 300), 120)
    ok("放大夹在上限 400%",
       abs(view.zoom - MAX_ZOOM) < 1e-6 and bar.pct_label.text() == "400%"
       and not bar.in_btn.isEnabled(),
       f"zoom={view.zoom} pct={bar.pct_label.text()}")
    for _ in range(60):
        send_wheel(view, QPointF(400, 300), -120)
    ok("缩小夹在下限 100%（适应窗口）且居中复位",
       abs(view.zoom - MIN_ZOOM) < 1e-6 and bar.pct_label.text() == "100%"
       and not bar.out_btn.isEnabled()
       and abs(view._offset_x - fit_offsets[0]) < 0.01
       and abs(view._offset_y - fit_offsets[1]) < 0.01,
       f"zoom={view.zoom} offsets={offsets(view)} fit={fit_offsets}")

    # 档位表：放大/缩小按钮逐档走且不漂移
    clicks = []
    for _ in range(len(ZOOM_STOPS) - 1):
        click(bar.in_btn)
        clicks.append(round(view.zoom, 6))
    ok("放大按钮逐档走到上限（档位表）",
       clicks == list(ZOOM_STOPS[1:]) and abs(view.zoom - MAX_ZOOM) < 1e-6,
       f"clicks={clicks}")
    click(bar.out_btn)
    pump(app, times=2)
    ok("缩小按钮退回上一档", abs(view.zoom - ZOOM_STOPS[-2]) < 1e-6,
       f"zoom={view.zoom}")

    # ---------------------------------------------------------------- 4 适应按钮
    click(bar.fit_btn)
    pump(app, times=3)
    ok("点「适应窗口」回到 100% 并居中",
       abs(view.zoom - MIN_ZOOM) < 1e-6
       and abs(view._offset_x - fit_offsets[0]) < 0.01
       and abs(view._offset_y - fit_offsets[1]) < 0.01
       and bar.pct_label.text() == "100%",
       f"zoom={view.zoom} offsets={offsets(view)}")

    # ---------------------------------------------------------------- 5 平移
    # 100% 适应窗口也能拖动，且图片边缘可以被拖到窗口之外（自由平移）
    off0 = offsets(view)
    drag(view, QPointF(400, 300), -300, -200)
    ok("100% 适应窗口下左键拖动也能平移画布（图片跟手 -300,-200）",
       abs((view._offset_x - off0[0]) + 300) < 0.01
       and abs((view._offset_y - off0[1]) + 200) < 0.01,
       f"Δoff=({view._offset_x - off0[0]:.2f},{view._offset_y - off0[1]:.2f})")
    ok("100% 拖动后图片边缘已到窗口之外（左/上边缘为负）",
       view._offset_x < -1 and view._offset_y < -1,
       f"off=({view._offset_x:.1f},{view._offset_y:.1f})")
    click(bar.fit_btn)
    pump(app, times=3)
    ok("拖到窗口外后点「适应窗口」可回到 100% 居中",
       offsets(view) == fit_offsets, f"{offsets(view)} vs {fit_offsets}")

    click(bar.in_btn)
    click(bar.in_btn)
    click(bar.in_btn)
    click(bar.in_btn)
    click(bar.in_btn)          # 1.0 → 3.0（两个方向都留出足够平移余量）
    pump(app, times=2)
    assert abs(view.zoom - 3.0) < 1e-6
    off_before = offsets(view)
    img_before = view._to_image_coords(QPointF(400, 300))
    send_mouse(view, QEvent.Type.MouseButtonPress, QPointF(400, 300),
               Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton)
    ok("放大后按住左键进入平移（光标变闭合手形）",
       view._panning and view.cursor().shape() == Qt.CursorShape.ClosedHandCursor,
       f"panning={view._panning} cursor={view.cursor().shape()}")
    for step in range(1, 5):
        p = QPointF(400 - 15 * step, 300 - 10 * step)
        send_mouse(view, QEvent.Type.MouseMove, p,
                   Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton)
    send_mouse(view, QEvent.Type.MouseButtonRelease, QPointF(340, 260),
               Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton)
    img_after = view._to_image_coords(QPointF(400, 300))
    ok("拖动位移与鼠标位移一致（图片跟手走 -60,-40 逻辑像素）",
       abs((view._offset_x - off_before[0]) + 60) < 0.01
       and abs((view._offset_y - off_before[1]) + 40) < 0.01,
       f"Δoff=({view._offset_x - off_before[0]:.2f},{view._offset_y - off_before[1]:.2f})")
    ok("拖动后同一屏幕点对应的图片坐标按比例移动（映射自洽）",
       abs((img_after[0] - img_before[0]) * view._scale_x - 60) < 0.5
       and abs((img_after[1] - img_before[1]) * view._scale_y - 40) < 0.5,
       f"Δimg=({img_after[0] - img_before[0]:.1f},{img_after[1] - img_before[1]:.1f})")
    ok("松手后光标回到张开手形",
       not view._panning
       and view.cursor().shape() == Qt.CursorShape.OpenHandCursor,
       f"panning={view._panning} cursor={view.cursor().shape()}")

    # 放大后渲染内容位置：红色标记块中心应落在映射出的屏幕坐标上
    disp_w, disp_h = view._fit_disp_w * view.zoom, view._fit_disp_h * view.zoom
    bx = view._offset_x + 500 * view._scale_x
    by = view._offset_y + 700 * view._scale_y
    ok("放大后红块中心按映射落在视口内（用于像素核对）",
       0 <= bx < view.width() and 0 <= by < view.height(),
       f"({bx:.1f},{by:.1f}) 不在 800x600 视口")
    color = view.pixmap().toImage().pixelColor(int(bx), int(by))
    ok("放大后画面真的画出了图片内容（红块中心为红色）",
       color.red() > 200 and color.green() < 80 and color.blue() < 80,
       f"color={color.name()} at ({bx:.1f},{by:.1f})")

    # 猛拖：允许图片边缘拖出窗口很远，但每个方向至少保留 48px 可见（不拖丢）
    drag(view, QPointF(400, 300), -5000, -5000)
    disp_w, disp_h = view._fit_disp_w * view.zoom, view._fit_disp_h * view.zoom
    off_x, off_y = offsets(view)

    def visible_span(off, disp, viewport):
        return max(0.0, min(float(viewport), off + disp) - max(0.0, off))

    keep_w = min(48.0, disp_w)
    keep_h = min(48.0, disp_h)
    ok("猛拖后图片可被拖出窗口，但至少保留 48px 可见（不至于拖丢）",
       abs(visible_span(off_x, disp_w, view.width()) - keep_w) < 2
       and abs(visible_span(off_y, disp_h, view.height()) - keep_h) < 2,
       f"off=({off_x:.1f},{off_y:.1f}) disp=({disp_w:.1f},{disp_h:.1f}) "
       f"可见=({visible_span(off_x, disp_w, view.width()):.1f},"
       f"{visible_span(off_y, disp_h, view.height()):.1f})")
    ok("拖动期间渲染位图始终是视口大小（不会越拖越大）",
       view.pixmap().width() == view.width()
       and view.pixmap().height() == view.height(),
       str(view.pixmap().size()))

    # ---------------------------------------------------------------- 6 生命周期
    view.resize(900, 700)
    pump(app, times=3)
    ok("窗口尺寸变化保留缩放倍率，操作条重新贴到右上角",
       abs(view.zoom - 3.0) < 1e-6
       and bar.x() + bar.width() <= view.width()
       and bar.x() > view.width() / 2,
       f"zoom={view.zoom} bar=({bar.x()},{bar.width()}) view_w={view.width()}")
    off_x, off_y = offsets(view)
    disp_w, disp_h = view._fit_disp_w * view.zoom, view._fit_disp_h * view.zoom
    ok("窗口变化后图片仍至少保留 48px 可见（不会被拖丢）",
       visible_span(off_x, disp_w, view.width()) >= min(48.0, disp_w) - 1
       and visible_span(off_y, disp_h, view.height()) >= min(48.0, disp_h) - 1,
       f"off=({off_x:.1f},{off_y:.1f}) disp=({disp_w:.1f},{disp_h:.1f})")

    view.set_image(make_image(900, 1200))
    pump(app, times=2)
    ok("换图（set_image）复位为 100% 适应窗口",
       abs(view.zoom - MIN_ZOOM) < 1e-6 and view._pan_x == 0.0
       and view._pan_y == 0.0 and bar.pct_label.text() == "100%",
       f"zoom={view.zoom} pan=({view._pan_x},{view._pan_y})")

    # 图片外部空白处起拖：抓的是画布视图，不是图片对象
    click(bar.in_btn)
    pump(app, times=2)
    assert abs(view.zoom - 1.25) < 1e-6
    blank = QPointF(20, 350)   # 竖版页放大到 125% 后左侧空白（图宽 ≈630 < 视口 900）
    send_mouse(view, QEvent.Type.MouseMove, blank)
    ok("放大后悬停在图片外空白处也是张开手光标（可拖）",
       view.cursor().shape() == Qt.CursorShape.OpenHandCursor,
       f"cursor={view.cursor().shape()}")
    off_blank = offsets(view)
    send_mouse(view, QEvent.Type.MouseButtonPress, blank,
               Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton)
    ok("在图片外空白处按下也能起拖平移",
       view._panning and view.cursor().shape() == Qt.CursorShape.ClosedHandCursor,
       f"panning={view._panning} cursor={view.cursor().shape()}")
    send_mouse(view, QEvent.Type.MouseMove, QPointF(60, 330),
               Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton)
    send_mouse(view, QEvent.Type.MouseButtonRelease, QPointF(60, 330),
               Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton)
    ok("空白处起拖：画布（图片）跟手移动 +40,-20 逻辑像素",
       abs((view._offset_x - off_blank[0]) - 40) < 0.01
       and abs((view._offset_y - off_blank[1]) + 20) < 0.3,
       f"Δoff=({view._offset_x - off_blank[0]:.2f},{view._offset_y - off_blank[1]:.2f})")

    click(bar.in_btn)
    pump(app, times=2)
    view.clear_image("空了")
    pump(app, times=2)
    ok("清空图片：隐藏操作条并复位倍率",
       bar.isHidden() and abs(view.zoom - MIN_ZOOM) < 1e-6
       and not view._panning,
       f"hidden={bar.isHidden()} zoom={view.zoom}")

    view.set_image(make_image())
    pump(app, times=2)
    view.set_zoom_enabled(False)
    pump(app, times=2)
    ok("运行期关闭缩放：操作条隐藏、倍率复位",
       bar.isHidden() and abs(view.zoom - MIN_ZOOM) < 1e-6, "")
    off0 = offsets(view)
    send_wheel(view, QPointF(400, 300), 120)
    drag(view, QPointF(400, 300), -50, -50)
    ok("关闭缩放后滚轮与拖动都不改变视图",
       abs(view.zoom - MIN_ZOOM) < 1e-6 and offsets(view) == off0, "")
    view.set_zoom_enabled(True)
    pump(app, times=2)
    ok("重新开启缩放：操作条恢复显示", not bar.isHidden(), "")

    # 双击打开大图弹窗的信号照旧
    fired = []
    view.double_clicked.connect(lambda: fired.append(1))
    send_mouse(view, QEvent.Type.MouseButtonDblClick, QPointF(400, 300),
               Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton)
    ok("缩放预览上双击大图仍发出 double_clicked",
       len(fired) == 1, f"fired={len(fired)}")
    view.close()
    view.deleteLater()

    # ---------------------------------------------------------------- 7 检测/默认不启用
    plain = ImageView("无预览")
    plain.resize(800, 600)
    plain.show()
    pump(app, times=2)
    plain.set_image(make_image())
    pump(app, times=2)
    ok("默认 ImageView（未开 zoomable）操作条不显示", plain._zoom_bar.isHidden(), "")
    base_off = offsets(plain)
    send_wheel(plain, QPointF(400, 300), 120)
    drag(plain, QPointF(400, 300), -60, -30)
    ok("默认 ImageView 滚轮不缩放、拖动不平移（检测框画布语义不变）",
       abs(plain.zoom - 1.0) < 1e-9 and offsets(plain) == base_off,
       f"zoom={plain.zoom} offsets={offsets(plain)}")
    plain.close()
    plain.deleteLater()

    # ---------------------------------------------------------------- 7b 检测版框：缩放 + 中键/空格平移
    edit = ImageView("无预览", zoomable=True)
    edit.resize(800, 600)
    edit.show()
    pump(app, times=3)
    edit.set_image(make_image())
    edit.set_boxes([[100, 100, 600, 800]], QSize(1000, 1400))
    edit.set_boxes_editable(True)
    pump(app, times=3)
    ok("检测版框（框可编辑 + zoomable）右上角操作条照常显示",
       not edit._zoom_bar.isHidden() and edit._zoom_bar.pct_label.text() == "100%", "")

    def key_space(kind) -> None:
        app.sendEvent(edit, QKeyEvent(
            kind, Qt.Key.Key_Space, Qt.KeyboardModifier.NoModifier,
        ))
        app.processEvents()

    # 未放大（100%）：中键/空格也都能平移（所有画布任何倍率可拖）
    fit_off = offsets(edit)
    boxes_fit = [list(b) for b in edit._boxes]
    send_mouse(edit, QEvent.Type.MouseButtonPress, QPointF(300, 200),
               Qt.MouseButton.MiddleButton, Qt.MouseButton.MiddleButton)
    send_mouse(edit, QEvent.Type.MouseMove, QPointF(250, 170),
               Qt.MouseButton.NoButton, Qt.MouseButton.MiddleButton)
    send_mouse(edit, QEvent.Type.MouseButtonRelease, QPointF(250, 170),
               Qt.MouseButton.MiddleButton, Qt.MouseButton.NoButton)
    ok("100% 时中键拖动也能平移画布（图片跟手 -50,-30，框不动）",
       abs((edit._offset_x - fit_off[0]) + 50) < 0.01
       and abs((edit._offset_y - fit_off[1]) + 30) < 0.01
       and edit._boxes == boxes_fit,
       f"Δoff=({edit._offset_x - fit_off[0]:.2f},{edit._offset_y - fit_off[1]:.2f})")
    edit.reset_zoom()
    pump(app, times=2)
    key_space(QEvent.Type.KeyPress)
    ok("100% 按空格也显示张开手（手形工具就绪）",
       edit.cursor().shape() == Qt.CursorShape.OpenHandCursor,
       f"cursor={edit.cursor().shape()}")
    off_at_fit = offsets(edit)
    drag(edit, QPointF(650, 480), 40, 30)
    ok("空格手形下 100% 左键拖动＝平移画布（不画框，位移 +40,+30）",
       edit._boxes == boxes_fit
       and abs((edit._offset_x - off_at_fit[0]) - 40) < 0.01
       and abs((edit._offset_y - off_at_fit[1]) - 30) < 0.01,
       f"boxes={edit._boxes} Δoff=({edit._offset_x - off_at_fit[0]:.2f},"
       f"{edit._offset_y - off_at_fit[1]:.2f})")
    key_space(QEvent.Type.KeyRelease)
    ok("松开空格退出临时手形", not edit._space_pan, "")
    edit.reset_zoom()
    pump(app, times=2)

    # 放大到 150%
    click(edit._zoom_bar.in_btn)
    click(edit._zoom_bar.in_btn)
    pump(app, times=2)
    ok("检测版框可正常放大（1.0 → 1.25 → 1.5）",
       abs(edit.zoom - 1.5) < 1e-6, f"zoom={edit.zoom}")
    sx, sy = edit._scale_x, edit._scale_y
    ox, oy = offsets(edit)

    # 图片内空白处悬停：仍是箭头（左键是画框，不能显示可拖张开手）
    send_mouse(edit, QEvent.Type.MouseMove, QPointF(600, 500))
    ok("放大后可编辑态：图片内空白悬停光标仍是箭头（不误导为平移）",
       edit.cursor().shape() == Qt.CursorShape.ArrowCursor,
       f"cursor={edit.cursor().shape()}")

    # 左键空白拖动仍画新框（不是平移）
    pan_before = (edit._pan_x, edit._pan_y)
    press_img = (
        (520 - ox) / sx, (380 - oy) / sy,
    )
    drag(edit, QPointF(520, 380), 230, 200)
    ok("放大后左键在空白处拖动仍是画新框（语义不变）",
       len(edit._boxes) == 2
       and abs(edit._pan_x - pan_before[0]) < 1e-6
       and abs(edit._pan_y - pan_before[1]) < 1e-6,
       f"boxes={len(edit._boxes)} pan={edit._pan_x},{edit._pan_y}")
    new_box = edit._boxes[-1]
    ok("放大状态下画出的新框仍是原图像素坐标（按映射反算正确）",
       abs(new_box[0] - press_img[0]) <= 2
       and abs(new_box[1] - press_img[1]) <= 2
       and new_box[2] == 1000 and new_box[3] <= 1400,
       f"box={new_box} press_img=({press_img[0]:.1f},{press_img[1]:.1f})")

    # 左键框内拖动仍是移动框（不是平移）
    box0_before = list(edit._boxes[0])
    center_img = (
        (box0_before[0] + box0_before[2]) / 2,
        (box0_before[1] + box0_before[3]) / 2,
    )
    center_view = QPointF(
        edit._offset_x + center_img[0] * sx,
        edit._offset_y + center_img[1] * sy,
    )
    pan_before = (edit._pan_x, edit._pan_y)
    drag(edit, center_view, 30, 20)
    ok("放大后左键拖框仍是移动框（不触发平移，框坐标按原图像素平移）",
       abs(edit._boxes[0][0] - box0_before[0] - 30 / sx) <= 2
       and abs(edit._boxes[0][1] - box0_before[1] - 20 / sy) <= 2
       and abs(edit._boxes[0][2] - edit._boxes[0][0] - (box0_before[2] - box0_before[0])) <= 1
       and edit._pan_x == pan_before[0] and edit._pan_y == pan_before[1],
       f"box0={edit._boxes[0]} before={box0_before} pan={edit._pan_x},{edit._pan_y}")

    # 左键角手柄仍是缩框（不是平移）
    edit.select_box(0)
    pump(app, times=1)
    box0 = list(edit._boxes[0])
    handle_view = QPointF(
        edit._offset_x + box0[0] * sx, edit._offset_y + box0[1] * sy,
    )
    pan_before = (edit._pan_x, edit._pan_y)
    drag(edit, handle_view, 20, 12)
    ok("放大后拖角手柄仍是缩放框（不触发平移）",
       abs(edit._boxes[0][0] - box0[0] - 20 / sx) <= 2
       and abs(edit._boxes[0][1] - box0[1] - 12 / sy) <= 2
       and edit._boxes[0][2] == box0[2] and edit._boxes[0][3] == box0[3]
       and edit._pan_x == pan_before[0] and edit._pan_y == pan_before[1],
       f"box0={edit._boxes[0]} before={box0}")

    # 中键拖动：任何位置（这里是框内）都平移画布，框坐标不变
    boxes_before = [list(b) for b in edit._boxes]
    off_before = offsets(edit)
    box_center = QPointF(
        edit._offset_x + (boxes_before[0][0] + boxes_before[0][2]) / 2 * sx,
        edit._offset_y + (boxes_before[0][1] + boxes_before[0][3]) / 2 * sy,
    )
    send_mouse(edit, QEvent.Type.MouseButtonPress, box_center,
               Qt.MouseButton.MiddleButton, Qt.MouseButton.MiddleButton)
    ok("中键按在框上进入平移（闭合手）而非移动框",
       edit._panning and edit.cursor().shape() == Qt.CursorShape.ClosedHandCursor
       and edit._mode is None,
       f"panning={edit._panning} mode={edit._mode} cursor={edit.cursor().shape()}")
    send_mouse(edit, QEvent.Type.MouseMove, QPointF(box_center.x() - 40, box_center.y() - 30),
               Qt.MouseButton.NoButton, Qt.MouseButton.MiddleButton)
    send_mouse(edit, QEvent.Type.MouseButtonRelease, QPointF(box_center.x() - 40, box_center.y() - 30),
               Qt.MouseButton.MiddleButton, Qt.MouseButton.NoButton)
    ok("中键拖动平移画布：视图位移 -40,-30，框坐标分毫不变",
       abs((edit._offset_x - off_before[0]) + 40) < 0.01
       and abs((edit._offset_y - off_before[1]) + 30) < 0.01
       and edit._boxes == boxes_before,
       f"Δoff=({edit._offset_x - off_before[0]:.2f},{edit._offset_y - off_before[1]:.2f})")

    # 空格 + 左键拖动：即使按在框上也平移，不动框
    key_space(QEvent.Type.KeyPress)
    ok("放大后按空格显示张开手（手形工具就绪）",
       edit._space_pan and edit.cursor().shape() == Qt.CursorShape.OpenHandCursor,
       f"space={edit._space_pan} cursor={edit.cursor().shape()}")
    off_before = offsets(edit)
    boxes_before = [list(b) for b in edit._boxes]
    start = QPointF(
        edit._offset_x + (boxes_before[0][0] + boxes_before[0][2]) / 2 * sx,
        edit._offset_y + (boxes_before[0][1] + boxes_before[0][3]) / 2 * sy,
    )
    drag(edit, start, 30, 20)
    ok("空格+左键在框上起拖＝平移画布（框不动，平移 +30,+20）",
       abs(edit._offset_x - off_before[0] - 30) < 0.01
       and abs(edit._offset_y - off_before[1] - 20) < 0.01
       and edit._boxes == boxes_before,
       f"Δoff=({edit._offset_x - off_before[0]:.2f},{edit._offset_y - off_before[1]:.2f})")
    key_space(QEvent.Type.KeyRelease)
    ok("松开空格退出空格手形", not edit._space_pan, "")

    # 滚轮在可编辑态照常缩放；宿主回写框（set_boxes）不重置视图
    zoom_before = edit.zoom
    send_wheel(edit, QPointF(400, 300), 120)
    ok("检测版框可编辑态滚轮照常缩放", edit.zoom > zoom_before,
       f"{zoom_before:.3f} → {edit.zoom:.3f}")
    zoom_wheeled = edit.zoom
    pan_saved = (edit._pan_x, edit._pan_y)
    edit.set_boxes([list(b) for b in edit._boxes], QSize(1000, 1400))
    ok("提交/回写框后缩放与平移保留（不弹回适应窗口）",
       abs(edit.zoom - zoom_wheeled) < 1e-9
       and abs(edit._pan_x - pan_saved[0]) < 1e-6
       and abs(edit._pan_y - pan_saved[1]) < 1e-6,
       f"zoom={edit.zoom} / {zoom_wheeled} pan={edit._pan_x},{edit._pan_y}")
    edit.reset_zoom()
    pump(app, times=2)
    ok("适应窗口复位后回到 100% 居中",
       abs(edit.zoom - MIN_ZOOM) < 1e-6 and edit._pan_x == 0.0 and edit._pan_y == 0.0,
       f"zoom={edit.zoom} pan={edit._pan_x},{edit._pan_y}")

    # 100% 时图片外空白左键拖动也能平移
    off_fit_blank = offsets(edit)
    boxes_fit_now = [list(b) for b in edit._boxes]
    drag(edit, QPointF(20, 300), 30, -15)
    ok("100% 时图片外空白左键拖动也能平移画布（框坐标不变）",
       abs(edit._offset_x - off_fit_blank[0] - 30) < 0.5
       and abs(edit._offset_y - off_fit_blank[1] + 15) < 0.5
       and edit._boxes == boxes_fit_now,
       f"Δoff=({edit._offset_x - off_fit_blank[0]:.2f},"
       f"{edit._offset_y - off_fit_blank[1]:.2f})")
    edit.reset_zoom()
    pump(app, times=2)
    # 放大到 150% 后图片外空白左键拖动同样是平移
    click(edit._zoom_bar.in_btn)
    click(edit._zoom_bar.in_btn)
    pump(app, times=2)
    assert abs(edit.zoom - 1.5) < 1e-6
    off_blank0 = offsets(edit)
    boxes_blank0 = [list(b) for b in edit._boxes]
    drag(edit, QPointF(20, 300), 30, -15)
    ok("放大后图片外空白左键拖动＝平移画布（框坐标不变）",
       abs(edit._offset_x - off_blank0[0] - 30) < 0.5
       and abs(edit._offset_y - off_blank0[1] + 15) < 0.5
       and edit._boxes == boxes_blank0,
       f"Δoff=({edit._offset_x - off_blank0[0]:.2f},{edit._offset_y - off_blank0[1]:.2f})")
    edit.close()
    edit.deleteLater()

    # ---------------------------------------------------------------- 7c 拖框到边缘自动平移
    auto = ImageView("无预览", zoomable=True)
    auto.resize(800, 600)
    auto.show()
    pump(app, times=3)
    auto.set_image(make_image())
    auto.set_boxes([], QSize(1000, 1400))
    auto.set_boxes_editable(True)
    pump(app, times=2)
    click(auto._zoom_bar.in_btn)
    click(auto._zoom_bar.in_btn)
    click(auto._zoom_bar.in_btn)          # 200%
    pump(app, times=2)
    assert abs(auto.zoom - 2.0) < 1e-6
    ok("自动平移方向：边缘带内左/上给正增量、右/下给负增量、中间不移动",
       auto._autopan_axis(10, 800) > 0
       and auto._autopan_axis(790, 800) < 0
       and auto._autopan_axis(400, 800) == 0
       and auto._autopan_axis(5, 600) > 0
       and auto._autopan_axis(595, 600) < 0,
       f"{auto._autopan_axis(10, 800)}, {auto._autopan_axis(790, 800)}")
    send_mouse(auto, QEvent.Type.MouseButtonPress, QPointF(400, 300),
               Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton)
    send_mouse(auto, QEvent.Type.MouseMove, QPointF(790, 560),
               Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton)
    timer = auto._auto_pan_timer
    assert timer is not None
    ok("画新框拖到右边缘：进入 new 模式并启动自动平移定时器",
       auto._mode == "new" and timer.isActive(),
       f"mode={auto._mode} timer={timer}")
    timer.stop()                           # 避免真实计时器竞态，手动驱动一拍
    ghost_before = list(auto._ghost_box or [])
    off_before = offsets(auto)
    auto._on_autopan_tick()
    ghost_after = auto._ghost_box
    assert ghost_after is not None
    ok("自动平移一拍：视口右移露出右侧（图片左移），橡皮筋终点跟着延伸",
       auto._offset_x < off_before[0] - 1
       and ghost_after[2] > ghost_before[2] + 1
       and ghost_after[0] == ghost_before[0],
       f"off_x {off_before[0]:.1f}→{auto._offset_x:.1f} "
       f"ghost x2 {ghost_before[2]}→{ghost_after[2]}")
    # 两个方向都不同边界：自动平移不再因「平移到头」停止（自由平移），
    # 而是鼠标离开边缘带 / 松手才停
    auto._update_autopan(QPointF(790, 560))
    ok("贴边仍会重新拉起自动平移定时器", timer.isActive(), "")
    auto._update_autopan(QPointF(400, 300))
    ok("鼠标离开边缘带后自动平移停止",
       not timer.isActive(), "")
    auto._update_autopan(QPointF(790, 560))   # 回到边缘继续自动平移
    send_mouse(auto, QEvent.Type.MouseButtonRelease, QPointF(790, 560),
               Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton)
    ok("松手结束画框：定时器停止、状态清干净、框已按扩展后的位置提交",
       not timer.isActive() and auto._mode is None
       and auto._drag_mouse_pos is None and len(auto._boxes) == 1
       and auto._boxes[0][2] > ghost_before[2],
       f"boxes={auto._boxes}")
    auto.close()
    auto.deleteLater()

    # ---------------------------------------------------------------- 8 宿主开关口径
    from desktop.components.viewers import ImageViewerWidget
    from desktop.components.viewers.pdf_viewer import PdfViewerWidget
    from desktop.components.viewers.rembg_viewer import RembgPreviewWidget
    from desktop.components.viewers.print_preview import PrintPreviewWidget

    detect_viewer = ImageViewerWidget(show_boxes=True)
    image_viewer = ImageViewerWidget(show_boxes=False)
    pdf_viewer = PdfViewerWidget()
    rembg_viewer = RembgPreviewWidget(image_editable=False)
    print_viewer = PrintPreviewWidget()
    ok("检测版框查看器也启用缩放，且框仍可编辑（左键语义保留给框）",
       detect_viewer.view._zoomable and detect_viewer.view._boxes_editable,
       f"zoomable={detect_viewer.view._zoomable} editable={detect_viewer.view._boxes_editable}")
    ok("图片查看器（提取/打印独立页等只读预览）启用缩放",
       image_viewer.view._zoomable, "")
    ok("提取步骤（PDF 页预览）启用缩放", pdf_viewer.view._zoomable, "")
    ok("去底色步骤启用缩放", rembg_viewer.view._zoomable, "")
    ok("打印步骤的原图/打印效果预览启用缩放", print_viewer.view._zoomable, "")
    for widget in (detect_viewer, image_viewer, pdf_viewer, rembg_viewer, print_viewer):
        widget.close()
        widget.deleteLater()
    pump(app, times=2)
