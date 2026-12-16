# -*- coding: utf-8 -*-
"""拼版后台合成可终止（用户 2026-12-16）。

需求：

> 拼版步骤，如果已经选择好了图片，但是拼版正在继续……此时也可以终止拼版；
> 可以在进度条右侧显示终止按钮，按钮用图标显示，不用文字。

断言线：

1. 右栏底部进度条右侧有一颗**只显示图标、不带文字**的终止按钮，平时隐藏；
2. 拼版后台合成进行中（当前停在拼版步骤）→ 按钮露出、状态行是「执行中」；
3. 停在别的步骤时不露出（共享进度条归那一步，不能把终止按钮留在别处）；
4. 点击按钮 → 调 ``cancel_imposition_compose()``；
5. 终止动作：给 worker 发 ``cancel()``、停防抖定时器、清待合成标记、按钮立即
   收起、状态行改「正在终止…」；连点不重复；
6. worker 收尾（``_on_imposition_composed``）后恢复默认：进度清空、按钮隐藏、
   状态行回到「可选节点」说明、不再自动补轮；
7. 只有本轮**真正写出**的页才记签名/通知下游（中途停止不会把没写的页记成最新）。

⚠️ 不起真实合成线程：用替身 worker（``cancel()`` 记数）+ 直接摆状态。
"""

from __future__ import annotations

NAME = "imposition_cancel"
DEPENDS: list[str] = ["tasklist"]
TITLE = "拼版合成终止"


def run(ctx) -> None:
    from desktop.store import IMPOSITION_STAGE
    from tests.selftests._context import ok, pump

    app, d = ctx.app, ctx.d

    # 保存现场（用例结束后原样还原，不影响后续模块）
    attrs = (
        "_imposition_composing",
        "_imposition_compose_progress",
        "_imposition_compose_node",
        "_imposition_cancel_requested",
        "_imposition_compose_worker",
        "_imposition_dirty",
        "_imposition_written_pages",
        "_imposition_composed_pages",
        "_imposition_compose_doc",
        "running_stage",
        "_run_claim",
        "process",
        "detect_process",
    )
    saved = {name: getattr(d, name, None) for name in attrs}
    original_cancel = d.cancel_imposition_compose
    original_composed = d._on_imposition_composed
    calls: list[str] = []
    try:
        d.set_task(ctx.tid)
        pump(app, 3)
        d.running_stage = None
        d._run_claim = None
        d.process = None
        d.detect_process = None
        d._select_stage(d.bar_index_of_step(IMPOSITION_STAGE))
        pump(app, 4)

        stop = d.imposition_stop_button
        ok("进度条右侧有终止拼版按钮", stop is not None)
        ok("终止按钮只显示图标、不带文字", stop.text() == "", repr(stop.text()))
        ok("终止按钮有中文 tooltip 说明",
           "终止" in stop.toolTip(), stop.toolTip())
        ok("空闲时终止按钮隐藏", stop.isHidden())

        # ---- 合成进行中：按钮露出、状态行「执行中」 ----
        d._imposition_composing = True
        d._imposition_cancel_requested = False
        d._imposition_dirty = False
        d._imposition_composed_pages = []
        d._imposition_written_pages = set()
        d._set_imposition_compose_progress(3, 10)   # 内部会同步状态行与按钮
        pump(app, 2)
        ok("合成进行中：终止按钮显示", not stop.isHidden())
        ok("合成进行中：状态行说「执行中」",
           "执行中" in d.stage_status.text(), d.stage_status.text())

        # ---- 点击按钮走 cancel_imposition_compose ----
        d.cancel_imposition_compose = lambda: calls.append("cancel")
        stop.click()
        d.__dict__.pop("cancel_imposition_compose", None)
        ok("点击图标按钮调 cancel_imposition_compose",
           calls == ["cancel"], str(calls))

        # ---- 终止动作本身 ----
        class _FakeWorker:
            def __init__(self):
                self.cancelled = 0

            def cancel(self):
                self.cancelled += 1

        worker = _FakeWorker()
        d._imposition_compose_worker = worker
        d._imposition_composing = True
        d._imposition_cancel_requested = False
        d._imposition_dirty = True
        d._imposition_compose_progress = (3, 10)
        d._imposition_timer.start(99999)
        pump(app, 1)
        original_cancel()
        pump(app, 1)
        ok("终止动作给 worker 发 cancel()", worker.cancelled == 1,
           str(worker.cancelled))
        ok("终止动作清掉待合成标记", d._imposition_dirty is False)
        ok("终止动作停掉防抖定时器", not d._imposition_timer.isActive())
        ok("终止按钮立刻收起（防连点）", stop.isHidden())
        ok("状态行改「正在终止」",
           "正在终止" in d.stage_status.text(), d.stage_status.text())
        original_cancel()
        ok("连点终止不会重复发 cancel()", worker.cancelled == 1,
           str(worker.cancelled))

        # ---- worker 收尾：恢复默认状态、不自动补轮 ----
        d._imposition_timer.start(99999)
        original_composed("", 0)
        pump(app, 2)
        ok("合成收尾后不再处于执行中", d._imposition_composing is False)
        ok("合成收尾后取消标记复位", d._imposition_cancel_requested is False)
        ok("合成收尾后进度清空", d._imposition_compose_progress is None)
        ok("合成收尾后不再自动补轮（定时器停掉）",
           not d._imposition_timer.isActive())
        ok("合成收尾后按钮隐藏", stop.isHidden())
        ok("合成收尾后状态行回到「可选节点」说明",
           "可选节点" in d.stage_status.text(), d.stage_status.text())

        # ---- 停在别的步骤：按钮不露出（共享进度条归那一步） ----
        d._select_stage(d.bar_index_of_step("print"))
        pump(app, 3)
        d._imposition_composing = True
        d._imposition_cancel_requested = False
        d._imposition_compose_progress = (4, 10)
        d._sync_imposition_status()
        pump(app, 1)
        ok("停在别的步骤时：终止按钮保持隐藏", stop.isHidden())
        ok("停在别的步骤时：拼版进度不抢步骤状态行",
           "图片拼版" not in d.stage_status.text(), d.stage_status.text())

        # ---- 只认真正写出的页（中途停止不把计划页全记上） ----
        d._imposition_compose_doc = None
        d._imposition_composed_pages = [0, 1, 2]
        d._imposition_written_pages = {0}
        d._record_composed_pages()
        ok("中途停止后：计划页与已写页集合都清空（下轮只补没写的）",
           d._imposition_written_pages == set()
           and d._imposition_composed_pages == [],
           f"written={d._imposition_written_pages} planned={d._imposition_composed_pages}")

        # ---- 8. 成品文件缺失：签名一致也必须算过期（清空重选后自愈） ----
        # 用户 2026-12-16 现场：清空拼版再重选同一批图，stages/imposition 只
        # 剩 0022.png —— 清空那轮把成品扫光，侧车签名还在，只比签名会把重选
        # 的 121 页全判成"已合成"而不生成。
        import numpy as np

        import utils as _utils
        from desktop.components.imposition.page_thumb import page_signature
        from desktop.services.imposition import product_path

        stale_dir = ctx.tmp / "imposition_cancel_stale"
        out_dir = stale_dir / "out"
        out_dir.mkdir(parents=True, exist_ok=True)
        src = stale_dir / "src.png"
        if not src.is_file():
            _utils.imwrite(src, np.full((20, 30, 3), 200, dtype="uint8"))
        page = {"items": [{
            "file": str(src), "rect": [0.0, 0.0, 30.0, 20.0], "rotation": 0,
        }]}
        patched_stale = {
            "_imposition_pages": lambda: [page],
            "_composed_sigs": lambda path=None: {0: page_signature(page) or ""},
            "_imposition_output_dir": lambda: out_dir,
        }
        product = product_path(out_dir, 0, page)
        try:
            for name, value in patched_stale.items():
                setattr(d, name, value)
            ok("成品文件缺失：签名一致也判为过期（清空重选后会重新生成）",
               d._stale_imposition_pages() == [0],
               str(d._stale_imposition_pages()))
            product.write_bytes(b"x")
            ok("成品文件存在且签名一致：判为最新（不白重算）",
               d._stale_imposition_pages() == [],
               str(d._stale_imposition_pages()))
        finally:
            for name in patched_stale:
                d.__dict__.pop(name, None)
            try:
                product.unlink()
            except Exception:
                pass
    finally:
        for name, value in saved.items():
            setattr(d, name, value)
        d._imposition_timer.stop()
        d.__dict__.pop("cancel_imposition_compose", None)
        try:
            d._select_stage(0)
            d._refresh_stage_views()
        except Exception:
            pass
        pump(app, 2)
