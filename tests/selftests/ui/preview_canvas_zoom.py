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
    from PySide6.QtCore import QEvent, QPoint, QPointF, Qt
    from PySide6.QtGui import (
        QColor, QImage, QMouseEvent, QPainter, QWheelEvent,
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
    off0 = offsets(view)
    drag(view, QPointF(400, 300), -60, -40)
    ok("适应窗口下左键拖动不平移（没有可拖余量）",
       offsets(view) == off0, f"{offsets(view)} vs {off0}")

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

    # 猛拖不会把图拖出视口
    drag(view, QPointF(400, 300), -5000, -5000)
    disp_w, disp_h = view._fit_disp_w * view.zoom, view._fit_disp_h * view.zoom
    off_x, off_y = offsets(view)
    def in_bounds(value, disp, viewport):
        low, high = sorted((0.0, viewport - disp))
        return low - 0.01 <= value <= high + 0.01
    ok("猛拖后图片仍完整留在视口内（不拖出画面）",
       in_bounds(off_x, disp_w, view.width())
       and in_bounds(off_y, disp_h, view.height()),
       f"off=({off_x:.1f},{off_y:.1f}) disp=({disp_w:.1f},{disp_h:.1f})")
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
    ok("窗口变化后平移量被重新钳制在合法范围",
       in_bounds(off_x, disp_w, view.width())
       and in_bounds(off_y, disp_h, view.height()),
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
    ok("检测版框查看器不启用缩放（本轮先不做）",
       not detect_viewer.view._zoomable, "")
    ok("图片查看器（提取/打印独立页等只读预览）启用缩放",
       image_viewer.view._zoomable, "")
    ok("提取步骤（PDF 页预览）启用缩放", pdf_viewer.view._zoomable, "")
    ok("去底色步骤启用缩放", rembg_viewer.view._zoomable, "")
    ok("打印步骤的原图/打印效果预览启用缩放", print_viewer.view._zoomable, "")
    for widget in (detect_viewer, image_viewer, pdf_viewer, rembg_viewer, print_viewer):
        widget.close()
        widget.deleteLater()
    pump(app, times=2)
