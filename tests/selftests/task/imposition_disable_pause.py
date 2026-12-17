# -*- coding: utf-8 -*-
"""拼版合成进行中取消「在流程中启用图片拼版」→ 先问要不要暂停（用户 2026-12-17）。

需求：

> 执行拼版过程中，比如是一个长任务，此时如果取消「在流程中启用图片拼版」
> 操作，应该同时设置一个弹窗：图片拼版正在执行，是否暂停图片拼版。
> 选项有：暂停拼版，继续执行。

断言线：

1. 没在合成时取消启用 → **不**弹窗（保持既有行为：落盘 + toast）；
2. 合成进行中（``_imposition_composing``）取消启用 → 弹 :class:`ConfirmDialog`
   （真窗口模态底座），文案「图片拼版正在执行，是否暂停图片拼版？」，
   两颗按钮「暂停拼版 / 继续执行」；
3. 选「继续执行」→ **不**终止合成，取消启用照常落盘（``enabled=False``）；
4. 选「暂停拼版」→ 调 ``cancel_imposition_compose()``（已写页保留的既有
   终止语义），取消启用本身照常落盘；
5. 已经在终止中（``_imposition_cancel_requested``，终止按钮点过）→ 不二次弹窗。

⚠️ 不起真实合成线程、不弹真模态框：直接摆状态 + 替身 ConfirmDialog
（按"使用方模块"的命名打补丁——``state.py`` 是函数内延迟导入
``desktop.ui.confirm_dialog.ConfirmDialog``，patch 模块属性在调用时才解析，
所以替身能生效）。替身的 ``exec()`` 从**预设队列**里取答案：确认框是在
取消启用的调用链里同步 ``exec()`` 的，答案必须先入队。
"""

from __future__ import annotations

NAME = "imposition_disable_pause"
DEPENDS: list[str] = ["tasklist"]
TITLE = "拼版执行中取消启用先确认"


def run(ctx) -> None:
    import desktop.ui.confirm_dialog as confirm_module
    from desktop.store import IMPOSITION_STAGE
    from tests.selftests._context import ok, pump

    app, d = ctx.app, ctx.d

    # 保存现场（用例结束后原样还原，不影响后续模块）
    attrs = (
        "_imposition_composing",
        "_imposition_cancel_requested",
        "_imposition_compose_worker",
        "_imposition_dirty",
        "running_stage",
        "_run_claim",
        "process",
        "detect_process",
    )
    saved = {name: getattr(d, name, None) for name in attrs}
    flag_scope = d._imposition_flag_scope()
    original_doc = d.store.load_imposition_doc(ctx.tid, **flag_scope)

    # ---- 替身确认框：记下构造参数；exec 从预设队列取答案（True=暂停拼版）----
    real_confirm = confirm_module.ConfirmDialog
    shown: list = []
    pending_choices: list[bool] = []

    class _FakeDialog:
        def __init__(self, title, content, parent=None, **kwargs):
            self.title = title
            self.content = content
            self.kwargs = kwargs
            shown.append(self)

        def exec(self) -> bool:
            choice = pending_choices.pop(0) if pending_choices else False
            return choice

    # ---- 替身终止：记调用（不打进真 worker）----
    cancel_calls: list[str] = []

    def _quiet_toggle(on: bool) -> None:
        """取消启用会排防抖合成；用例不起真 worker，收掉定时器与脏标记。"""
        d._on_imposition_enabled_toggled(on)
        d._imposition_timer.stop()
        d._imposition_dirty = False

    try:
        d.cancel_imposition_compose = lambda: cancel_calls.append("cancel")
        confirm_module.ConfirmDialog = _FakeDialog

        d.set_task(ctx.tid)
        pump(app, 3)
        d.running_stage = None
        d._run_claim = None
        d.process = None
        d.detect_process = None
        d._select_stage(d.bar_index_of_step(IMPOSITION_STAGE))
        pump(app, 4)

        # ---- 1. 没在合成：取消启用不弹窗 ----
        d._imposition_composing = False
        d._imposition_cancel_requested = False
        _quiet_toggle(False)
        pump(app, 2)
        ok("没在合成时取消启用：不弹确认框", not shown, str(len(shown)))
        ok("没在合成时取消启用：开关照常落盘为 False",
           d.store.load_imposition_doc(ctx.tid, **flag_scope).get("enabled") is False)
        # 还原成启用，供下一段用
        _quiet_toggle(True)
        pump(app, 2)

        # ---- 2. 合成进行中：取消启用弹确认框，文案与选项齐全 ----
        d._imposition_composing = True
        d._imposition_cancel_requested = False
        _quiet_toggle(False)
        pump(app, 2)
        ok("合成进行中取消启用：弹出确认框", len(shown) == 1, str(len(shown)))
        dialog = shown[0]
        ok("确认框文案含「图片拼版正在执行」",
           "图片拼版正在执行" in dialog.content, dialog.content)
        ok("确认框文案含「是否暂停图片拼版」",
           "是否暂停图片拼版" in dialog.content, dialog.content)
        ok("确认按钮是「暂停拼版」",
           dialog.kwargs.get("yes_text") == "暂停拼版", str(dialog.kwargs))
        ok("取消按钮是「继续执行」",
           dialog.kwargs.get("cancel_text") == "继续执行", str(dialog.kwargs))

        # ---- 3. 选「继续执行」（队列空 = 默认 reject）：不终止合成 ----
        ok("选「继续执行」：不调 cancel_imposition_compose",
           cancel_calls == [], str(cancel_calls))
        ok("选「继续执行」：开关仍落盘为 False",
           d.store.load_imposition_doc(ctx.tid, **flag_scope).get("enabled") is False)

        # ---- 4. 选「暂停拼版」（先入队 accept）：调既有终止入口 ----
        d._imposition_composing = True
        d._imposition_cancel_requested = False
        pending_choices.append(True)
        _quiet_toggle(False)
        pump(app, 2)
        ok("合成进行中再次取消启用：又弹一次确认框", len(shown) == 2,
           str(len(shown)))
        ok("选「暂停拼版」：调 cancel_imposition_compose",
           cancel_calls == ["cancel"], str(cancel_calls))
        ok("选「暂停拼版」：开关仍落盘为 False",
           d.store.load_imposition_doc(ctx.tid, **flag_scope).get("enabled") is False)

        # ---- 5. 已在终止中：不二次弹窗 ----
        d._imposition_composing = True
        d._imposition_cancel_requested = True
        _quiet_toggle(False)
        pump(app, 2)
        ok("已在终止中再取消启用：不二次弹窗", len(shown) == 2, str(len(shown)))
        ok("已在终止中再取消启用：不重复调 cancel",
           cancel_calls == ["cancel"], str(cancel_calls))
    finally:
        for name, value in saved.items():
            setattr(d, name, value)
        d.__dict__.pop("cancel_imposition_compose", None)
        confirm_module.ConfirmDialog = real_confirm
        d._imposition_timer.stop()
        d._imposition_dirty = False
        # 恢复任务原本的拼版文档（含 enabled），不污染后续模块
        d.store.save_imposition_doc(ctx.tid, original_doc, **flag_scope)
        try:
            d._select_stage(0)
            d._refresh_stage_views()
        except Exception:
            pass
        pump(app, 2)
