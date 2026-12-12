# -*- coding: utf-8 -*-
"""图片预览弹窗：**关窗必须把这一页的资源真的放掉**。

背景：``QDialog`` 的 Esc 走 ``reject()``，**根本不发** ``closeEvent``——用户
关预览最顺手的那个键原本一条清理都不做（画布仍攥着整图、渲染线程不 quit、
迟到的结果还会往隐藏画布上装图）。所以清理抽成幂等的 ``_teardown()``，
``closeEvent`` 与 ``reject()`` 都调。

本模块钉住：双击能开窗、渲染密度被 ``cap`` 夹住（不把 1500px 的产物放大到
4000px）、X 与 Esc 两条关窗路都做了清理、关窗后页面还能继续派发实时预览。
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

    # ---- 双击开窗 ----
    viewer.view.double_clicked.emit()
    ok("双击把弹窗开出来",
       _pump_until(app, lambda: viewer._zoom_dialog is not None
                   and viewer._zoom_dialog.isVisible(), 5),
       str(viewer._zoom_dialog))

    # ---- 渲染密度：不许把 1500px 的产物放大到 4000px 再上屏 ----
    # （放大到 4000 = 46MB 一张，软件渲染下白占内存也白让合成器背大纹理）
    target = viewer._zoom_dialog._target
    cap = getattr(target, "cap", None)
    ok("弹窗目标带上了原图原生边长上限 cap", bool(cap), str(cap))
    if cap:
        ok("弹窗实际渲染边长被 cap 夹住（不再无脑 4000）",
           viewer._zoom_dialog._render_edge() <= int(cap),
           f"edge={viewer._zoom_dialog._render_edge()} cap={cap}")

    # ---- X 按钮那条关窗路 ----
    dialog = viewer._zoom_dialog
    dialog.close()
    ok("关窗后弹窗不可见", not dialog.isVisible())
    ok("关窗后没有残留的鼠标抓取",
       __import__("PySide6.QtWidgets", fromlist=["QWidget"]).QWidget
       .mouseGrabber() is None,
       str(__import__("PySide6.QtWidgets", fromlist=["QWidget"]).QWidget
           .mouseGrabber()))

    # ---- Esc 那条关窗路：QDialog 走 reject()，**根本不发 closeEvent** ----
    # 用户关预览最顺手的键，而它原本一条清理都不做（实测：closeEvent
    # 调用次数 0、画布仍攥着整图）。
    # ⚠️ 离屏没有真实激活窗口，QTest 的 Esc 送不进 QDialog 的按键处理，
    #    所以直接调它最终落到的那一格（``reject()``，Qt 里 Esc = reject）。
    viewer._open_zoom_popup()
    ok("（Esc 前置）弹窗又被打开",
       _pump_until(app, lambda: viewer._zoom_dialog is not None
                   and viewer._zoom_dialog.isVisible(), 5))
    dialog = viewer._zoom_dialog
    ok("（Esc 前置）画布装上了图",
       _pump_until(app, lambda: dialog.canvas._image is not None, 15))
    dialog.reject()
    ok("Esc 关窗：弹窗隐藏", _pump_until(app, lambda: not dialog.isVisible(), 3))
    ok("Esc 关窗也做了清理（整图被放掉，不再挂在隐藏画布上）",
       dialog.canvas._image is None, f"image={dialog.canvas._image}")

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
        # 落点按唯一判据问（跑成功过 ⇒ 正式成品目录；否则草稿）——本模块可能被
        # 单独运行（那时去底色还没执行过），断言写死任一侧都会假失败。
        _entry = d.rembg_viewer.current_entry_path()
        _target_dir, _formal = d._live_output_dir()
        _out = (Path(_target_dir) / f"{Path(_entry).stem}.png") if _entry else None
        ok("那一单的产物落在判据给的落点（不是空算）",
           _out is not None and _out.is_file(),
           f"out={_out} formal={_formal}")
    finally:
        d._start_live_job = real_dispatch
