# -*- coding: utf-8 -*-
"""图片预览弹窗：**开窗不许叠在鼠标按下里，关窗不许把输入带走**。

用户口径（2026-12-01）：任务 0004 第三步，双击图片看大图、关掉之后，页面按钮
和元素全都点不动（进程还在、日志不报任何卡顿）。这类"整页点不动"在 Python
栈上什么也看不到，只能从**窗口/指针归属**上防：

1. 双击是在"第二下按下"的事件里发的。若当场 ``dialog.show()``，一扇新顶层
   窗口会在指针还按着的时候映射到光标底下——按下/抬起归谁由窗口系统决定，
   抬起一旦丢了，指针抓取就留在那扇新窗上，窗一关没人释放，整页再收不到
   鼠标。所以开窗必须推迟到本轮事件之后（``singleShot(0)``）。
2. 关窗时必须把**残留在本弹窗上的鼠标抓取**放掉，并把激活状态还给宿主。

本模块钉住这两条，顺带确认关窗后页面还能继续派发实时预览。
"""

NAME = "rembg_zoom_popup"
DEPENDS: list[str] = ["detect"]
TITLE = "去底色页图片弹窗的开关窗"

import time
from pathlib import Path


def _pump_until(app, cond, timeout: float):
    deadline = time.time() + timeout
    while time.time() < deadline:
        app.processEvents()
        if cond():
            return True
        time.sleep(0.02)
    return cond()


def run(ctx) -> None:
    from tests.selftests._context import ok, pump, wait_worker

    app, d, repo = ctx.app, ctx.d, ctx.repo
    tid = ctx.tid

    d.set_task(tid)
    scope = d._node_scope(d.node_of_stage("detect"))
    for page in d._manifest_paths():
        size = d._image_size_for(str(page)) or (0, 0)
        repo.save_detect_boxes(
            tid, page.stem,
            [[0, 0, int(size[0]), int(size[1])]], origin="manual", **scope,
        )
    d.detect_cache.clear()
    d._select_stage(1)
    d.run_detect_submit()
    wait_worker(d, app, timeout=300)
    d._select_stage(2)
    pump(app, times=8)

    viewer = d.rembg_viewer
    ok("（前置）第三步有当前页", viewer.current_entry_path() is not None,
       str(viewer.current_entry_path()))

    # ---- 把面包屑收进列表（只影响本用例）----
    from utils import crash_log as cl

    crumbs: list[str] = []
    real_crumb = cl.breadcrumb
    cl.breadcrumb = lambda text: (crumbs.append(str(text)), None)[1]
    try:
        # ---- 双击：这一拍**不许**开窗，下一拍才开 ----
        viewer.view.double_clicked.emit()
        ok("双击当拍不开窗（不在鼠标按下的事件里建顶层窗）",
           viewer._zoom_dialog is None or not viewer._zoom_dialog.isVisible())
        ok("下一拍把弹窗开出来",
           _pump_until(app, lambda: viewer._zoom_dialog is not None
                       and viewer._zoom_dialog.isVisible(), 5),
           str(viewer._zoom_dialog))
        ok("开窗留了面包屑", any("[zoom] 打开" in c for c in crumbs), str(crumbs[-3:]))

        # ---- 渲染密度：不许把 1500px 的产物放大到 4000px 再上屏 ----
        # （放大到 4000 = 46MB 一张，软件渲染下白占内存也白让合成器背大纹理）
        target = viewer._zoom_dialog._target
        cap = getattr(target, "cap", None)
        ok("弹窗目标带上了原图原生边长上限 cap", bool(cap), str(cap))
        if cap:
            ok("弹窗实际渲染边长被 cap 夹住（不再无脑 4000）",
               viewer._zoom_dialog._render_edge() <= int(cap),
               f"edge={viewer._zoom_dialog._render_edge()} cap={cap}")

        # ---- 关窗：留痕 + 0.6s 后回访 ----
        dialog = viewer._zoom_dialog
        crumbs.clear()
        dialog.close()
        ok("关窗后弹窗不可见", not dialog.isVisible())
        ok("关窗留了「已关闭」面包屑",
           any("[zoom] 已关闭" in c for c in crumbs), str(crumbs))
        ok("关窗 0.6s 后有输入归属回访（出问题时唯一的现场）",
           _pump_until(app, lambda: any("[zoom] 关闭后" in c for c in crumbs), 3),
           str(crumbs))
        ok("关窗后没有残留的鼠标抓取",
           __import__("PySide6.QtWidgets", fromlist=["QWidget"]).QWidget
           .mouseGrabber() is None,
           str(__import__("PySide6.QtWidgets", fromlist=["QWidget"]).QWidget
               .mouseGrabber()))

        # ---- Esc 那条关窗路：QDialog 走 reject()，**根本不发 closeEvent** ----
        # 用户关预览最顺手的键，而它原本一条清理都不做（2026-12-01 实测：
        # closeEvent 调用次数 0、画布仍攥着整图、无任何 [zoom] 日志）。
        # ⚠️ 离屏没有真实激活窗口，QTest 的 Esc 送不进 QDialog 的按键处理，
        #    所以直接调它最终落到的那一格（``reject()``，Qt 里 Esc = reject）。
        viewer._open_zoom_popup()
        ok("（Esc 前置）弹窗又被打开",
           _pump_until(app, lambda: viewer._zoom_dialog is not None
                       and viewer._zoom_dialog.isVisible(), 5))
        dialog = viewer._zoom_dialog
        ok("（Esc 前置）画布装上了图",
           _pump_until(app, lambda: dialog.canvas._image is not None, 15))
        crumbs.clear()
        dialog.reject()
        ok("Esc 关窗：弹窗隐藏", _pump_until(app, lambda: not dialog.isVisible(), 3))
        ok("Esc 关窗也做了清理（整图被放掉，不再挂在隐藏画布上）",
           dialog.canvas._image is None, f"image={dialog.canvas._image}")
        ok("Esc 关窗也留了痕（否则现场一片空白）",
           any("[zoom] 关窗（Esc" in c for c in crumbs), str(crumbs))
    finally:
        cl.breadcrumb = real_crumb

    # ---- 关窗后页面还能不能干活：改参数必须继续派发实时预览 ----
    panel = d.control_stack.widget(2)
    dispatched: list[float] = []
    real_dispatch = d._start_live_job

    def counted(*args, **kwargs):
        dispatched.append(time.time())
        return real_dispatch(*args, **kwargs)

    d._start_live_job = counted
    try:
        panel.offset.setValue(panel.offset.value() + 7)
        d._live_timer.stop()
        d._maybe_run_live_preview()
        ok("关窗后改参数仍会派发实时预览（页面没被冻住）",
           len(dispatched) == 1, str(len(dispatched)))
        _pump_until(app, lambda: d._live_busy is False, 25)
        ok("那一单正常算完", d._live_busy is False)
        out = d.store.rembg_preview_dir(tid, d.node_of_stage("rembg"))
        ok("草稿目录里有产物", any(Path(out).glob("*.png")) if Path(out).exists() else False,
           out)
    finally:
        d._start_live_job = real_dispatch
