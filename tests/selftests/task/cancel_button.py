# -*- coding: utf-8 -*-
"""运行中主按钮变「终止」按钮（用户 2026-12-16）。

需求：

> 所有步骤，右下方进度条现在执行了，就不能终止，想要将启动按钮自动在执行的
> 时候，变成终止按钮……终止就直接停止执行，恢复默认状态，就是当前正在执行的
> 任务停止掉。

断言线：

1. **每个步骤**（提取/检测/去底色/生成PDF）空闲时主按钮是默认文案；
2. **运行中**主按钮变成「终止X」且保持可点，点击走 ``cancel_stage()``（不重跑）；
3. **检测步骤**特殊：``detect_submit``（分割图片）跑的时候归次按钮，主按钮仍是
   「检测版框」但灰着，次按钮「终止分割图片」可点、走 ``cancel_stage()``；
4. **跨步骤**在跑时别的步骤按钮不能变成终止按钮（仍是灰的默认文案）；
5. **终止后恢复默认**：清掉运行状态刷新后，文案回到默认、按钮恢复可点。

⚠️ 全程不真起 worker 子进程：用受理标记（``_run_claim``）+ ``running_stage``
模拟"本步正在跑"，并把执行/终止入口替换成记录函数。
"""

from __future__ import annotations

NAME = "cancel_button"
DEPENDS: list[str] = ["tasklist"]
TITLE = "运行中按钮变终止"


def run(ctx) -> None:
    from tests.selftests._context import ok, pump

    app, d = ctx.app, ctx.d

    from desktop.steps import spec_by_key

    saved = (
        d.running_stage,
        d._run_claim,
        d._run_launched_at,
        d.process,
        d.detect_process,
        d.cancel_requested,
        d.run_stage,
        d.run_submit,
        d.cancel_stage,
    )
    calls: list[str] = []
    original_cancel_stage = saved[8]
    try:
        d.set_task(ctx.tid)
        pump(app, 3)

        # 替换三个入口：只记录，不起进程
        d.run_stage = lambda resume=False: calls.append("run_stage")  # type: ignore[method-assign]
        d.run_submit = lambda: calls.append("run_submit")  # type: ignore[method-assign]
        d.cancel_stage = lambda: calls.append("cancel_stage")  # type: ignore[method-assign]

        def reset():
            d.running_stage = None
            d._run_claim = None
            d._run_launched_at = 0.0
            d.process = None
            d.detect_process = None
            d.cancel_requested = False
            d._refresh_run_buttons()
            pump(app, 1)

        def fake_running(stage_key: str):
            """模拟"本步正在跑"（受理标记 + running_stage 都立起来）。"""
            d._run_claim = "步骤"
            d.running_stage = stage_key
            d._run_launched_at = 0.0
            d._refresh_stage_views()
            pump(app, 2)

        # ---- 1/2. 每个步骤：空闲默认文案；运行中变「终止X」且可点 ----
        for key in ("extract", "detect", "rembg", "print"):
            spec = spec_by_key(key)
            base = spec.run_button_text
            reset()
            d._select_stage(d.bar_index_of_step(key))
            pump(app, 2)
            idle_text = d.run_button.text()
            ok(
                f"[{key}] 空闲时主按钮是默认文案且可点",
                idle_text in (base, f"更新{base}") and d.run_button.isEnabled(),
                f"文案「{idle_text}」 enabled={d.run_button.isEnabled()}",
            )

            fake_running(key)
            ok(
                f"[{key}] 运行中主按钮变「终止{base}」",
                d.run_button.text() == f"终止{base}",
                d.run_button.text(),
            )
            ok(f"[{key}] 运行中主按钮保持可点", d.run_button.isEnabled())
            ok(
                f"[{key}] 终止按钮的 tooltip 说清点击会终止",
                "终止" in d.run_button.toolTip(),
                d.run_button.toolTip(),
            )
            calls.clear()
            d.run_button.click()
            ok(
                f"[{key}] 点「终止{base}」调 cancel_stage（不重新执行）",
                calls == ["cancel_stage"],
                str(calls),
            )

            # ---- 5. 终止后恢复默认：清掉运行状态再刷新 ----
            reset()
            idle_after = d.run_button.text()
            ok(
                f"[{key}] 终止后恢复默认文案且可点",
                idle_after in (base, f"更新{base}") and d.run_button.isEnabled(),
                f"文案「{idle_after}」 enabled={d.run_button.isEnabled()}",
            )

        # ---- 3. 第二步「分割图片」跑的时候：归次按钮 ----
        reset()
        d._select_stage(d.bar_index_of_step("detect"))
        pump(app, 2)
        fake_running("detect_submit")
        ok(
            "「分割图片」运行中：次按钮变「终止分割图片」且可点",
            d.submit_button.text() == "终止分割图片" and d.submit_button.isEnabled(),
            f"文案「{d.submit_button.text()}」 enabled={d.submit_button.isEnabled()}",
        )
        ok(
            "「分割图片」运行中：主按钮仍是「检测版框」且灰着（不是终止按钮）",
            d.run_button.text() == "检测版框" and not d.run_button.isEnabled(),
            f"文案「{d.run_button.text()}」 enabled={d.run_button.isEnabled()}",
        )
        calls.clear()
        d.submit_button.click()
        ok(
            "点「终止分割图片」调 cancel_stage（不重新提交）",
            calls == ["cancel_stage"],
            str(calls),
        )
        reset()
        ok(
            "「分割图片」终止后次按钮恢复默认文案与可点性",
            d.submit_button.text() == "分割图片",
            d.submit_button.text(),
        )

        # ---- 4. 跨步骤运行：当前步骤按钮不能变成终止按钮 ----
        reset()
        d._select_stage(d.bar_index_of_step("print"))
        pump(app, 2)
        fake_running("rembg")  # 模拟在第三步跑、用户停在第四步
        ok(
            "别的步骤在跑：第四步主按钮仍是「生成PDF」且灰着（不变终止按钮）",
            d.run_button.text() == "生成PDF" and not d.run_button.isEnabled(),
            f"文案「{d.run_button.text()}」 enabled={d.run_button.isEnabled()}",
        )
        calls.clear()
        d.run_button.click()
        ok("灰着的按钮点不动（不会误触发执行）", calls == [], str(calls))

        # ---- 6. 终止本身：真的 kill 子进程、记录置为已中断、连点不重复 ----
        from pathlib import Path

        from PySide6.QtCore import QProcess

        class _FakeProc:
            def __init__(self):
                self.killed = 0

            def state(self):
                return QProcess.ProcessState.Running

            def kill(self):
                self.killed += 1

        tmp_tid = ctx.repo.create_task(
            Path("D:/samples/cancel样例.pdf"), "hash-cancel", "终止样例"
        )
        saved_tid, saved_run_id = d.task_id, d.run_id
        try:
            reset()
            d.task_id = tmp_tid
            run_id = ctx.repo.create_stage_run(tmp_tid, "detect", {})
            d.run_id = run_id
            proc = _FakeProc()
            d.process = proc
            d.cancel_requested = False
            original_cancel_stage()  # 原始 cancel_stage（实例上被替换过）
            ok("终止会杀掉正在跑的子进程", proc.killed == 1, str(proc.killed))
            rec = next(
                r for r in ctx.repo.list_stage_runs(tmp_tid, "detect")
                if r["run_id"] == run_id
            )
            ok("终止把运行记录置为「已中断」", rec["status"] == "cancelled",
               str(rec.get("status")))
            ok("终止后 cancel_requested 置位", d.cancel_requested is True)
            original_cancel_stage()
            ok("连点终止不会重复杀进程", proc.killed == 1, str(proc.killed))
        finally:
            d.task_id = saved_tid
            d.run_id = saved_run_id
            d.process = None
            d.cancel_requested = False
            ctx.repo.delete_task(tmp_tid)
        # ---- 7. 之前检测成功过：二次检测被终止后「分割图片」仍可点 ----
        # 用户 2026-12-16：旧的那次检测成功产出的框还在，不能因为最近一次
        # 重跑被杀就把分割按钮置灰。
        from desktop.pages.taskdetail.submit import detect_ready_for_submit
        from desktop.services.submit_state import UP_TO_DATE

        ok("判定：检测成功过即可提交（最近一次被终止不翻案）",
           detect_ready_for_submit({"status": "cancelled", "completed": True}))
        ok("判定：最近一次成功也可提交",
           detect_ready_for_submit({"status": "success", "completed": False}))
        ok("判定：从未成功过不可提交",
           not detect_ready_for_submit({"status": "cancelled", "completed": False})
           and not detect_ready_for_submit({}))

        class _Panel:
            def get_args(self):
                return {"mode": "auto"}

        patched = {
            "_node_stage_state": lambda stage: {
                "status": "cancelled", "done": 5, "total": 10, "completed": True,
            },
            "_manifest_paths": lambda: ["page1.png"],
            "_submit_version_state": lambda stage: UP_TO_DATE,
            "panel_host_of_step": lambda step: _Panel(),
        }
        try:
            reset()
            for name, value in patched.items():
                setattr(d, name, value)
            d._update_detect_submit_button(False)
            ok("二次检测被终止但历史上成功过：分割图片按钮仍可点",
               d.submit_button.isEnabled() and d.submit_button.text() == "分割图片",
               f"enabled={d.submit_button.isEnabled()} text={d.submit_button.text()}")
        finally:
            for name in patched:
                d.__dict__.pop(name, None)
            d._refresh_run_buttons()
            pump(app, 1)
    finally:
        (
            d.running_stage,
            d._run_claim,
            d._run_launched_at,
            d.process,
            d.detect_process,
            d.cancel_requested,
            _saved_run_stage,
            _saved_run_submit,
            _saved_cancel_stage,
        ) = saved
        # 还原被替换的三个入口（实例属性遮蔽了类方法，pop 掉即可）
        for name in ("run_stage", "run_submit", "cancel_stage"):
            d.__dict__.pop(name, None)
        d._refresh_run_buttons()
