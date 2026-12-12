# -*- coding: utf-8 -*-
"""第三步「实时去底色」**卡住要能自愈**（2026-11-30 用户报障的护栏）。

用户口径：多次点击「高斯羽化」、反复调参数，几次之后页面就"卡死"——大图
不更新、说明行一直写着「正在按新参数去底色…」，再点什么都不动。

现场日志（``crash.log``）说明**不是算死了**：主线程 3s 卡顿看门狗一条没报、
输入探针照常，但实时预览从此不再派发任何任务线程。能造成这个场面的只有
「上一单的 finished 永远没回来」——``_live_busy`` 于是永久为 True，此后每次
改参数都只是"记一笔待算"然后静默返回。

本模块钉住兜底：单页任务超时（``LIVE_JOB_TIMEOUT_MS``）后必须

1. 把忙标记放回去（后续改参数还能再算）；
2. 把「正在算…」换成给用户看的失败原因（不是永远停在"正在算"）；
3. 连续超时就停止重算，不许变成"算了又卡"的死循环。
"""

NAME = "rembg_live_timeout"
DEPENDS: list[str] = ["detect"]
TITLE = "去底色实时调整超时自愈"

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
    from desktop.services import rembg_live as svc
    from tests.selftests._context import ok, pump, wait_worker

    app, d, repo = ctx.app, ctx.d, ctx.repo
    tid = ctx.tid

    d.set_task(tid)
    # 去底色的输入 = 检测提交后的裁图（与 rembg / rembg_live 两个模块同一套准备）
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
    runs = repo.list_stage_runs(tid, "detect_submit")
    ok("（前置）检测提交成功", bool(runs) and runs[0].get("status") == "success",
       str(runs[:1]))

    d._select_stage(2)
    pump(app, times=6)
    panel = d.control_stack.widget(2)
    entry_path = d.rembg_viewer.current_entry_path()
    ok("（前置）第三步有可调整的当前页", entry_path is not None, str(entry_path))
    if not entry_path:
        return
    # ⚠️ 进这一步时**可能已经起了一单**（换页/面板参数与盘上成品不一致 → 实时
    #    补算）：不等它落定，下面 `setValue` 只会被记成"待补算"，派发计数为 0
    #    （HEAD 上这条断言就偶发失败，与本模块要测的超时无关）。
    _pump_until(app, lambda: d._live_busy is False, timeout=30)
    d._live_timer.stop()

    # ---- 让这一单"永远不回来"：render_page 卡住（远超我们压短的超时）----
    # 用 Event 卡住而不是 sleep：收尾一 set 就立刻放行，不给退出留活线程
    # （"QThread: Destroyed while thread is still running" 那种噪音）。
    import threading

    release = threading.Event()
    real_render = svc.render_page
    dispatched: list[float] = []
    real_dispatch = d._start_live_job

    def dispatched_rec(*args, **kwargs):
        dispatched.append(time.time())
        return real_dispatch(*args, **kwargs)

    def stuck_render(*args, **kwargs):
        release.wait(60)
        raise RuntimeError("卡住的那一单（自测模拟）")

    svc.render_page = stuck_render
    d._start_live_job = dispatched_rec
    # 超时压到 300ms：真跑 20s 的用例没人愿意等
    d._live_job_timer.setInterval(300)
    try:
        d._live_timer.stop()
        panel.offset.setValue(panel.offset.value() + 11)
        d._live_timer.stop()
        d._maybe_run_live_preview()
        ok("改参数后派发了实时计算", len(dispatched) == 1, str(len(dispatched)))
        ok("派发后忙标记置位", d._live_busy is True)

        # 超时（300ms）→ 自愈
        got = _pump_until(app, lambda: d._live_busy is False, timeout=6)
        ok("超时后忙标记自动放回（不会永久卡住）", got and d._live_busy is False)

        # 第一次超时会自动补算一次（用户改过的参数还没生效）
        ok("超时后自动补算一次", _pump_until(app, lambda: len(dispatched) >= 2, 6),
           str(len(dispatched)))
        # 第二次又超时 → 停止重算，并把说明行换成原因（不再停在"正在算"）
        ok("连续超时后不再无脑重算",
           _pump_until(app, lambda: "超时" in d.rembg_viewer.toggle_caption.text(), 6),
           d.rembg_viewer.toggle_caption.text())
        _pump_until(app, lambda: False, 1.5)
        ok("连续超时后停止派发（不会算了又卡）", len(dispatched) == 2,
           str(len(dispatched)))
        ok("说明行给出人话原因（不是永远『正在按新参数去底色…』）",
           "正在按新参数去底色" not in d.rembg_viewer.toggle_caption.text(),
           d.rembg_viewer.toggle_caption.text())

        # ---- 残值：忙标记为 True，却没有对应的看门狗（上一单结果信号丢了）----
        # 这正是现场日志的形状：主线程不卡、却再也不派发任何任务。必须自愈。
        d._live_busy = True
        d._live_job_timer.stop()
        panel.offset.setValue(panel.offset.value() + 3)
        d._live_timer.stop()
        d._maybe_run_live_preview()
        ok("无对应任务的忙标记按残值复位并照常派发",
           len(dispatched) == 3 and d._live_busy is True, str(len(dispatched)))
    finally:
        release.set()
        svc.render_page = real_render
        d._start_live_job = real_dispatch
        d._live_job_timer.setInterval(type(d).LIVE_JOB_TIMEOUT_MS)
        d._live_done.clear()
        d._live_timeouts.clear()
        d._live_busy = False
        d._live_token = None
    # 收尾：真算一遍，别把"卡住"状态留给后面的模块
    d._live_timer.stop()
    d._maybe_run_live_preview()
    _pump_until(app, lambda: d._live_busy is False, 25)
    ok("恢复真实现后还能正常出预览", d._live_busy is False)
