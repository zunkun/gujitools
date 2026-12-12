# -*- coding: utf-8 -*-
"""15. 后台合成进度（用户 2026-12-12）：反馈到顶部流程条那个节点（执行中 · 37/105）、进度条落在右栏底部（与去底色同一根），且不抢别的步骤"""

from typing import Any


def run(st: Any) -> None:
    from desktop.components.imposition.panel import ImpositionPanel
    from desktop.store import IMPOSITION_STAGE
    from desktop.workers.imposition_worker import ImpositionComposeWorker
    from tests.selftests._context import ok, pump

    from ._helpers import GREEN, RED, _bar_of, _mk

    page = st.page
    assert page is not None and page.task_id is not None

    # ------------------------------------------- 面板里不许再塞进度（用户口径）
    # 2026-12-12 第一版在面板状态行下面加了一行文字 + 一根进度条；用户要求改成
    # 「反馈到顶部流程图 + 右栏底部那根条」。这里钉住"别回潮"：拼版面板只留
    # 「当前页 / 选中槽位 / 生效与否」那一行。
    panel = ImpositionPanel()
    ok(
        "拼版面板里没有第二条进度（进度只上流程条 + 右栏底部那根条）",
        not hasattr(panel, "compose_progress")
        and not hasattr(panel, "compose_progress_label")
        and not hasattr(panel, "set_compose_progress"),
    )
    panel.deleteLater()
    pump(st.ctx.app, times=2)

    # --------------------------------------- 顶部流程条：执行中 · 37/105
    bar_index = _bar_of(page, IMPOSITION_STAGE)
    page._select_stage(bar_index)
    pump(st.ctx.app, times=6)
    node = page.step_bar.imposition_node
    page._set_imposition_compose_progress(0, 105)
    pump(st.ctx.app, times=4)
    ok(
        "流程条的拼版节点：合成开始就是「执行中 · 0/105」（不用等第一页）",
        node.progress() == (0, 105)
        and "执行中" in node.detail_label.text()
        and "0/105" in node.detail_label.text(),
        f"progress={node.progress()} detail={node.detail_label.text()}",
    )
    ok(
        "附带：徽标转主色实心圆（running），不再顶着「＋」或绿勾",
        node.badge._status == "running",
        f"badge={node.badge._status}",
    )
    page._set_imposition_compose_progress(37, 105)
    pump(st.ctx.app, times=2)
    ok(
        "逐页推进 → 节点副标题跟着走（37/105）",
        "37/105" in node.detail_label.text(),
        node.detail_label.text(),
    )

    # ---------------------------------- 右栏底部那根进度条（与去底色同一个）
    # ⚠️ 判据必须是**共享的那一根**（stage_progress）：用户要的是"去底色执行时
    #    那根条"，不是拼版专属的第二根。
    prog = page.stage_progress
    ok(
        "右栏底部进度条：range/值 = 37/105（与去底色共用同一个控件）",
        prog.maximum() == 105 and prog.value() == 37,
        f"max={prog.maximum()} value={prog.value()}",
    )
    ok(
        "状态行同时说清「执行中」（页数在流程条与进度条上，不再另起一行）",
        "执行中" in page.stage_status.text()
        and "图片拼版" in page.stage_status.text(),
        page.stage_status.text(),
    )

    # ------------------------------------------------ 收尾：回到已选择/绿勾
    page._imposition_dirty = False
    page._on_imposition_composed("", 0)
    pump(st.ctx.app, times=4)
    ok(
        "收尾 → 节点进度清空、副标题回到「已选择 / 未选择」",
        node.progress() is None
        and node.detail_label.text() in ("已选择", "未选择"),
        f"progress={node.progress()} detail={node.detail_label.text()}",
    )
    ok(
        "收尾 → 徽标回到绿勾/灰「＋」（按这一格处理过没有）",
        node.badge._status in ("success", "pending"),
        node.badge._status,
    )
    ok(
        "收尾 → 右栏底部进度条归零（0/1、值 0，与其它步骤的「没进度」同口径）",
        prog.maximum() == 1 and prog.value() == 0,
        f"max={prog.maximum()} value={prog.value()}",
    )
    ok(
        "收尾 → 状态行回到「可选节点」说明",
        "可选节点" in page.stage_status.text(),
        page.stage_status.text(),
    )

    # ------------------------------------ 不在拼版这一格：一个像素都不许动
    # 那根进度条与状态行是全页面共享的一份，正在跑别的步骤时归那一步所有。
    print_bar = _bar_of(page, "print")
    page._select_stage(print_bar)
    pump(st.ctx.app, times=6)
    prog.setRange(0, 7)
    prog.setValue(3)
    before_status = page.stage_status.text()
    page._set_imposition_compose_progress(42, 105)
    pump(st.ctx.app, times=2)
    ok(
        "停在别的步骤时：拼版进度不抢那根进度条",
        prog.maximum() == 7 and prog.value() == 3,
        f"max={prog.maximum()} value={prog.value()}",
    )
    ok(
        "停在别的步骤时：拼版进度不改写步骤状态行",
        page.stage_status.text() == before_status,
        f"{before_status!r} → {page.stage_status.text()!r}",
    )
    ok(
        "（但流程条上那一格照旧显示执行中——它属于任务级状态）",
        page.step_bar.imposition_node.progress() == (42, 105),
        str(page.step_bar.imposition_node.progress()),
    )

    # -------------------------------- 「生成PDF」前的等待：状态行带页数
    page._imposition_wait_owner = page.task_id
    page._set_imposition_compose_progress(42, 105)
    ok(
        "生成PDF前的等待：状态行显示「正在合成最新拼版页 42/105」",
        "42/105" in page.stage_status.text()
        and "合成" in page.stage_status.text(),
        page.stage_status.text(),
    )
    page._imposition_wait_owner = None

    # ------------------------------------------- worker 的逐页报数（不回归）
    a = _mk(st.tmp / "prog-a.png", RED, (400, 600))
    b = _mk(st.tmp / "prog-b.png", GREEN, (400, 600))
    doc = {
        "pages": [
            {"items": [{"file": str(f), "rect": [0.0, 0.0, 400.0, 600.0],
                        "rotation": 0}]}
            for f in (a, b)
        ]
    }
    worker = ImpositionComposeWorker(doc, st.tmp / "progress_out")
    seen: list[tuple[int, int]] = []
    worker.page_progress.connect(lambda done, total: seen.append((done, total)))
    worker.run()   # 同线程同步跑：信号直连，跑完就收全
    ok(
        "worker 每处理完一页就报 (done, total)，最后一页 == 总数",
        seen == [(1, 2), (2, 2)],
        str(seen),
    )

    page._clear_imposition_compose_progress()
    page._imposition_timer.stop()
    pump(st.ctx.app, times=2)
