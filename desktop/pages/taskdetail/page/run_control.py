# -*- coding: utf-8 -*-
"""任务详情页的执行控制：执行权占用、防抖、按钮状态。"""

from __future__ import annotations

import time
from desktop.ui.widgets import bold_button
from ._qt import QProcess
from typing import TYPE_CHECKING, Any


class RunControlMixin:
    """执行权占用与执行按钮状态。"""

    if TYPE_CHECKING:
        # 宿主页面/同级 Mixin 提供的成员（类型检查专用，运行期无副作用）
        _is_aggregate_input_node: Any
        _progress_belongs_here: Any
        _regenerate_notice: Any
        _rembg_stage_completed: Any
        _toast: Any
        _update_submit_button: Any
        cancel_stage: Any
        current_stage: Any
        detect_process: Any
        process: Any
        run_button: Any
        run_stage: Any
        run_submit: Any
        running_stage: Any

    #: 执行按钮的防抖窗口(ms)：连击/双击在窗口内的第二次直接**静默**吞掉
    #: （不弹提示——手快的人否则会看到一串"任务进行中"）。取 400ms：够盖住
    #: 鼠标双击间隔（通常 ≤250ms），又不至于让人感觉"点了没反应"。
    RUN_DEBOUNCE_MS = 400

    #: 「已经成功执行过 → 按钮加前缀」的步骤（阶段 key → 前缀）。
    #: 目前只有去底色：它是**一步覆盖式**产出（没有提交动作），跑完再点就是
    #: 整批覆盖，用「更新」这个词把"会覆盖"提前说出来（用户 2026-12-12）。
    RENAME_WHEN_COMPLETED = {"rembg": "更新"}

    def _busy_label(self) -> str | None:
        """当前有执行在跑就返回它的名字，空闲返回 None（按钮状态的唯一判据）。

        ⚠️ 只看 ``self.process`` 会有两个盲区，所以这里分两步判断：

        1. **先看进程实况**（硬事实）：步骤子进程、单页检测进程任一在跑就是在忙。
        2. **再看受理标记**，且**只在还没有任何进程对象时**才算数：
           - 受理窗口期（点下去了，进程还没 start）→ 拦住，这正是漏点；
           - 进程刚结束、``finished`` 尚未派发完的瞬间 → 此时 ``self.process``
             已存在，直接放行——否则"中断后续跑"这类连招会像点了没反应。
        """
        for attr, label in (("process", "步骤"), ("detect_process", "单页检测")):
            proc = getattr(self, attr, None)
            if proc is not None and proc.state() != QProcess.ProcessState.NotRunning:
                return label
        if self._run_claim and self.process is None and self.detect_process is None:
            return self._run_claim
        return None

    def _acquire_run(self, what: str, *, replace: tuple = ()) -> bool:
        """领取执行权；拿不到返回 False，调用方直接 ``return``。

        三种拒绝情形：

        - 已有别的执行在跑 → 提示后拒绝（这是"不要二次执行"的正题）；
        - ``replace`` 里列出的执行在跑 → **允许顶替**。单页检测换一页重检就是
          这样：旧进程由 ``_start_detect`` 先断信号再杀，始终只有一个在跑；
        - 距上次受理不足 :data:`RUN_DEBOUNCE_MS` → 静默拒绝（连击的第二下）。
        """
        busy = self._busy_label()
        if busy and busy not in replace:
            self._toast(
                "warning", "任务进行中", f"{busy}正在执行，请等待完成后再试。"
            )
            return False
        now = time.monotonic()
        if (now - self._run_launched_at) * 1000 < self.RUN_DEBOUNCE_MS:
            return False
        self._run_claim = what
        # 立刻把按钮置灰：别等 proc.start() 之后那次 _refresh_stage_views
        self._refresh_run_buttons()
        return True

    def _mark_run_launched(self) -> None:
        """记下"进程真的起来了"——防抖窗口从这里开始计时（见 `_run_launched_at`）。

        在 ``QProcess.start()`` 之后调用。放在这里而不是受理处，是为了让
        "没能跑起来的受理"完全不占用防抖预算。
        """
        self._run_launched_at = time.monotonic()

    def _release_run(self) -> None:
        """释放执行权（进程结束 / 被中断 / 启动失败都要调）。"""
        self._run_claim = None
        self._refresh_run_buttons()

    def _refresh_run_buttons(self) -> None:
        """执行权变化后重刷按钮（不额外读盘）。"""
        self._update_run_buttons()

    def _running_here_stage(self) -> str | None:
        """当前显示的这一步里正在跑的阶段；没在跑 / 跑的是别的步骤返回 None。

        ⚠️ 判归属走 :meth:`_progress_belongs_here`（与进度条/状态文案同一判据）：
        第三步在跑、用户切到第四步时，第四步的按钮绝不能变成「终止图片去底色」。
        """
        stage = getattr(self, "running_stage", None)
        if not stage or not self._progress_belongs_here(stage):
            return None
        return stage

    def _run_button_is_cancel(self) -> bool:
        """主按钮此刻是否该当「终止」按钮用（本步骤的主执行在跑）。

        第二步的「分割图片」（``detect_submit``）归次按钮，不算在主按钮头上：
        那会儿主按钮仍是「检测版框」、只是灰着，终止得按「终止分割图片」。
        """
        stage = self._running_here_stage()
        return stage is not None and stage != "detect_submit"

    def _submit_button_is_cancel(self) -> bool:
        """次按钮「分割图片」此刻是否该当「终止分割图片」用。"""
        return self._running_here_stage() == "detect_submit"

    def _on_run_button_clicked(self, *_args) -> None:
        """主按钮点击：本步骤主执行在跑 ⇒ 终止它；否则照常起这一步。"""
        if self._run_button_is_cancel():
            self.cancel_stage()
            return
        self.run_stage(resume=False)

    def _on_submit_button_clicked(self, *_args) -> None:
        """次按钮点击：分割图片在跑 ⇒ 终止它；否则照常提交。"""
        if self._submit_button_is_cancel():
            self.cancel_stage()
            return
        self.run_submit()

    def _apply_run_button_text(self, stage: str, completed: bool) -> None:
        """主按钮文案（三种形态按优先级）：

        1. **本步骤正在执行** ⇒ 「终止X」（执行中的按钮就是终止按钮，用户
           2026-12-16：「启动按钮自动在执行的时候变成终止按钮」）；
        2. **跑成功过**的步骤改说「更新…」（用户 2026-12-12）；
        3. 其余用 ``spec.run_button_text``（唯一事实来源）。

        ⚠️ 文案本体仍取 ``spec.run_button_text``，这里只拼前缀：把"终止检测版框"
        整串写死在这里，加一步/改文案时两处就会分叉。
        """
        from desktop.steps import ports

        spec = ports.spec_for_stage(stage)
        base = spec.run_button_text if spec else "执行本步骤"
        if self._run_button_is_cancel():
            text = f"终止{base}"
        else:
            prefix = self.RENAME_WHEN_COMPLETED.get(stage) if completed else None
            text = f"{prefix}{base}" if prefix else base
        # 只在真变了才 setText：本方法在运行期每 ≤200ms 会被拉一次
        if self.run_button.text() != text:
            self.run_button.setText(text)

    def _sync_run_button_text(self) -> None:
        """按当前步骤 + 运行状态重刷主按钮文案（含「更新」前缀与「终止」态）。"""
        stage = self.current_stage()
        completed = False
        if stage == "rembg":
            completed = bool(self._rembg_stage_completed())
        self._apply_run_button_text(stage, completed)

    def _update_run_buttons(self) -> None:
        running = self._busy_label() is not None
        # ⚠️ 聚合任务的**输入节点**（起点、产物由子任务汇集）没有可执行的东西：
        #    没有源 PDF 可提、也没有上游输入可处理。按钮留着可点只会让人以为
        #    "点了就能提取"，结果是一句找不到源文件（用户 2026-11-18 任务 0025）。
        input_node = self._input_node_mode()
        # 运行中本步骤的主按钮改当「终止」用：**必须保持可点**（点了就终止当前
        # 执行）；跑的是别的步骤 / 只持有受理标记时仍灰着，避免误点。
        canceling = self._run_button_is_cancel()
        self.run_button.setEnabled(not input_node and (canceling or not running))
        if input_node:
            tip = "这一步是聚合任务的输入节点：图片由子任务汇集而来，不需要执行"
        elif canceling:
            tip = "点击终止正在执行的任务"
        else:
            tip = ""
        self.run_button.setToolTip(tip)
        # 运行状态变了文案要跟着换（「终止X」↔「X」）。_refresh_stage_views
        # 里每 ≤200ms 也会刷一次，这里补上 _acquire_run 只走 _refresh_run_buttons
        # 那条入口（不补的话按钮已可点、文案还停在旧值）。
        self._sync_run_button_text()
        self._apply_regenerate_highlight()
        self._update_submit_button(running)

    def _input_node_mode(self) -> bool:
        """当前步骤是不是聚合任务的输入节点（判据见 manifest 同名方法）。

        ⚠️ 缓存一次（``_input_node_cached``）：``_update_run_buttons`` 在运行期
        是热路径（每 ≤200ms 一次），而判据要读任务索引 + 流程图。缓存由
        :meth:`_refresh_stage_views` 与 :meth:`set_task` 刷新。
        """
        cached = getattr(self, "_input_node_cached", None)
        if cached is not None:
            return cached
        try:
            value = bool(self._is_aggregate_input_node())
        except Exception:  # noqa: BLE001 - 判据读坏了按普通步骤处理
            value = False
        self._input_node_cached = value
        return value

    def _apply_regenerate_highlight(self) -> None:
        """本步产物过期（改了版面 / 上游又跑过）时把主按钮加粗高亮。

        与第三步「分割图片」待重新提交时的视觉语言一致：**用加粗**点明
        该动作，但**不阻止**用户先干别的——只提示，不自动重跑。
        """
        pending = (
            not self._run_button_is_cancel()
            and self._regenerate_notice(self.current_stage()) is not None
        )
        # ⚠️ 加粗走 setFont，别用 setStyleSheet("…{font-weight:bold}") —— 那会把
        # qfluent 按钮的整套 qss（含 hasIcon=true 的 36px 左边距）整串抹掉，
        # 图标就画到文字上了（见 desktop.ui.widgets.bold_button）
        bold_button(self.run_button, pending)
