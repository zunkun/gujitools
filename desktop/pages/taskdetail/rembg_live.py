# -*- coding: utf-8 -*-
"""第三步「图片去底色」的**实时调整**控制器（单页、算完立刻替换这一页）。

用户改 offset / type / 印章等参数或翻页时，**只重算当前页**并立刻上屏，不必等
「图片去底色」全量任务。

⚠️ 2026-12-12 语义再定（用户口径，取代 2026-11-04 那版）。分界是**本步跑成功
过没有**，因为下游只有两种状态：还没输入、或者已经有成品。

1. **本步已经成功执行过**（``stages/rembg`` 里有全量成品）⇒ 单张调整就是
   "更新这一页的成品"：直接覆盖 ``stages/rembg[~节点]/<页名>.png``，顺手刷新
   第四步缩略图与 ``rembg_methods`` 侧车。切到下一步/拼版**看到的就是新图**
   （2026-12-12 用户报障：以前只写草稿，下游仍是旧成品）。此时
   ``preview/rembg`` 不再参与显示。
2. **还没跑成功过** ⇒ 仍旧只写草稿 ``tasks/<任务号>/preview/rembg[~节点]/``
   （见 ``store.rembg_preview_dir``）：那时下游本来就没有输入，不该冒出半套
   "没人执行过"的图，也不能让预览覆盖上一轮成品（上一轮不存在，但规则统一）。

落点判据唯一实现在 :meth:`RembgLiveMixin._live_output_dir`，查看器的
``preview_dir`` 入参也用同一判据（``page_preview``），两处不许各写一套。

与「图片去底色 / 更新图片去底色」的分工：那个是全量，开始前会清空预览草稿与
单页台账（:meth:`RembgLiveMixin._drop_live_results`）；这里只算**当前这一页**。

「这份参数算过了没有」有**两份台账**（缺一不可）：

- ``_live_done``：本会话内存表，收单即记；
- ``rembg_live_params[~节点].json``（:mod:`desktop.store`）：跨会话的那份。

翻页时先查这两份，再退到"上次全量执行的参数"（``_formal_snapshot_for``）；
只有都对不上、或盘上根本没有这一页的结果，才真的重算——**参数没变就不该二次
去底色**（用户 2026-12-12：切图时中间那块不许再闪、也不许白等一遍）。
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable, cast

from PySide6.QtCore import QObject, QProcess, QTimer

from desktop.workers import RembgLiveWorker, connect_queued
from desktop.services.rembg_live import REMBG_PREVIEW_PARAM_KEYS
from utils.rembg_algorithms import REMBG_DEFAULT_ALGORITHM

if TYPE_CHECKING:
    from desktop.components.viewers import RembgPreviewWidget
    from desktop.store.store import TaskStore


class RembgLiveMixin:
    """依赖宿主页面提供：store / task_id / process / rembg_viewer /
    current_stage() / current_node() / node_of_stage() / run_worker /
    _latest_success_run() / panel_host_of_step() / imposition_effective() /
    _rembg_stage_completed() / _refresh_stale_notices()。"""

    if TYPE_CHECKING:
        store: TaskStore
        task_id: str | None
        process: QProcess | None
        rembg_viewer: "RembgPreviewWidget"
        log_view: Any
        run_worker: Callable[..., Any]
        current_stage: Callable[[], str]
        current_node: Callable[[], str | None]
        node_of_stage: Callable[[str], str | None]
        _latest_success_run: Callable[..., Any]
        panel_host_of_step: Callable[[str], Any]
        _node_scope: Callable[..., dict]
        imposition_effective: Callable[[], bool]
        _rembg_stage_completed: Callable[[], bool]
        _refresh_stale_notices: Callable[[], None]

    #: 参数连发时的防抖窗口（拖一次滑块会发几十次 valueChanged）
    LIVE_DEBOUNCE_MS = 350

    #: **翻页**用的短防抖（毫秒）：翻页是离散动作，参数早已定下来，等满 350ms
    #: 只会让"点缩略图 → 看到这一页的去底色效果"之间出现明显空窗。留一点点
    #: 是为了把连按方向键的连发收敛成一次（每单只算一张图，重复派发纯浪费）。
    LIVE_SWITCH_DEBOUNCE_MS = 80

    #: 单页实时计算的**兜底超时**（毫秒）。2026-11-30：用户报「多次点击高斯
    #: 羽化后页面卡死」——现场日志显示主线程一直在转（3s 卡顿看门狗一条没报、
    #: 输入探针也正常），但实时预览链路**从此没有任何任务线程**：要么这一单
    #: 的 finished 没回来（线程卡在解码/写盘），要么派发中途抛异常把
    #: ``_live_busy`` 留成 True。两种都会让后续每次改参数都只是"记一笔待算"
    #: 然后静默返回，页面永远停在上一张图、说明行永远写着"正在按新参数去底色…"，
    #: 用户看到的就是卡死。超时后清掉忙标记、留下线程栈、允许再算一次。
    LIVE_JOB_TIMEOUT_MS = 20000

    #: 影响去底色结果的参数（与正式执行共用一份口径）。
    #: ⚠️ 取自 ``services.rembg_live`` 的唯一一份——独立功能页的实时预览用的是
    #: 同一个常量，两边一起改才不会出现"一边认这个参数、一边不认"。
    PREVIEW_PARAM_KEYS = REMBG_PREVIEW_PARAM_KEYS

    # ---------------------------------------------------------------- 初始化
    def _init_rembg_live(self) -> None:
        """装好实时调整状态与触发点（在 _init_ui 之后调用）。"""
        #: stem → 该页**盘上成品**当前是按哪份参数算出来的。
        #: 没有条目的页 ⇒ 盘上还是「执行去底色」全量那一轮的产物。
        self._live_done: dict[str, dict] = {}
        #: 盘上那份台账（``rembg_live_params[~节点].json``）的缓存：
        #: 键是 ``(task_id, node_id)``，切任务/整批执行/切节点都会被换掉。
        #: 它记的是**跨会话**的"这页成品是按哪份参数算的"——``_live_done`` 只活到
        #: 进程结束，重启后不认账就会把单张调过的页各白算一遍（用户 2026-12-12）。
        self._live_disk: dict[str, dict] | None = None
        self._live_disk_for: tuple | None = None
        #: 这一单算的是哪张**源图**（收单时按它只刷那一页，别去动当前页）
        self._live_image_path: str | None = None
        self._live_token: object | None = None
        self._live_pending: dict | None = None
        #: 是否有一单正在算；算的过程中只记"待补算"，结束时用最新参数补一次。
        #: 预处理吃 CPU，多单叠着跑会让页面明显卡顿（用户 2026-11-30）。
        self._live_busy = False
        self._live_restart = False
        #: 在飞的那一单是不是写正式成品（见 :meth:`_live_output_dir`）
        self._live_formal = False
        #: 待落盘的逐张 offset：(task_id, stem, value, node_id, primary_id)
        self._offset_pending: tuple | None = None
        #: 待落盘的逐张算法：(task_id, stem, algorithm, node_id, primary_id)
        self._algorithm_pending: tuple | None = None
        #: 取样倍率**锁定**态（用户 2026-12-01 口径）：上游「提取图片」
        #: zoom >= 2 时图已放大过，取样倍率固定为 1、面板不可再设置。
        #: 判据唯一来源 ``store.upstream_extract_zoom``，见
        #: :meth:`_refresh_rembg_sample_lock`。
        self._rembg_sample_locked = False

        # ⚠️ Mixin 本体是普通类，类型检查器看不到宿主是 QObject，故收窄后当
        #    QTimer 的 parent 用（运行时是恒等）。
        self._live_timer = QTimer(cast(QObject, self))
        self._live_timer.setSingleShot(True)
        self._live_timer.setInterval(self.LIVE_DEBOUNCE_MS)
        self._live_timer.timeout.connect(self._maybe_run_live_preview)

        self._offset_save_timer = QTimer(cast(QObject, self))
        self._offset_save_timer.setSingleShot(True)
        self._offset_save_timer.setInterval(self.LIVE_DEBOUNCE_MS)
        self._offset_save_timer.timeout.connect(self._flush_pending_offset)

        # 兜底超时（见 LIVE_JOB_TIMEOUT_MS）：这一单没有回报就自愈 + 留证据。
        self._live_job_timer = QTimer(cast(QObject, self))
        self._live_job_timer.setSingleShot(True)
        self._live_job_timer.setInterval(self.LIVE_JOB_TIMEOUT_MS)
        self._live_job_timer.timeout.connect(self._on_live_job_timeout)
        #: 同一张图连续超时几次就放弃自动重试（避免把卡住的那张反复算）
        self._live_timeouts: dict[str, int] = {}

        # 两个触发点：面板参数被改 → 实时算当前页并记录该图 offset；
        # 翻页 → 加载该图自己的 offset，并按当前参数**补算**（已是最新则跳过，
        # 没有成品时必算——用户 2026-10-23 报「切图中间没有去底色效果」）。
        # ⚠️ 面板是惰性的：挂 created 回调，等它真被建好再接。
        rembg_host = self.panel_host_of_step("rembg")
        if rembg_host is not None:
            add_hook = getattr(rembg_host, "add_created_hook", None)

            def _on_rembg_panel_created(panel) -> None:
                panel.param_edited.connect(self._on_live_trigger)
                panel.algorithm_edited.connect(self._on_algorithm_edited)
                # 面板是惰性建的：构造完成那一刻按当前任务的上游倍率定锁定态
                panel.set_sample_locked(self._rembg_sample_locked)

            if callable(add_hook):
                add_hook(_on_rembg_panel_created)
            else:
                rembg_host.param_edited.connect(self._on_live_trigger)
                rembg_host.algorithm_edited.connect(self._on_algorithm_edited)
        self.rembg_viewer.current_changed.connect(self._on_image_changed)

    # ---------------------------------------------------------------- 触发
    def _rembg_sample_locked_now(self) -> bool:
        """按当前任务/节点算取样倍率是否**锁定**（上游提取 zoom >= 2）。"""
        task_id = self.task_id
        if not task_id:
            return False
        try:
            zoom = self.store.upstream_extract_zoom(
                task_id, self.node_of_stage("rembg"),
                self.imposition_effective(),
            )
        except Exception:  # noqa: BLE001 - 判不出按"没放大过"处理
            return False
        return zoom is not None and float(zoom) >= 2.0

    def _refresh_rembg_sample_lock(self) -> None:
        """刷新面板的取样倍率锁定态（切任务 / 切到第三步时调）。

        只负责**显示**；正式执行（``stage_exec``）与预览派发还会按 store
        各自兜底覆盖一次 ``sample=1``，面板刷新滞后也不会让产物跑错。
        面板还没建时先挂住状态：创建钩子（``_init_rembg_live``）会按它初始化。
        """
        locked = self._rembg_sample_locked_now()
        if locked == self._rembg_sample_locked:
            return
        self._rembg_sample_locked = locked
        host = self.panel_host_of_step("rembg")
        if host is None:
            return
        peek = getattr(host, "peek", None)
        inner = peek() if callable(peek) else None
        if inner is not None:
            try:
                inner.set_sample_locked(locked)
            except Exception:  # noqa: BLE001 - 刷新失败不拖垮切页
                pass

    def _on_live_trigger(self, *_args) -> None:
        """用户改了面板参数 → 记录该图 offset 并起实时计算防抖。"""
        if self.current_stage() != "rembg":
            return
        self._note_offset_pending()
        # ⚠️ 显式给长间隔：QTimer.start(msec) 会**永久改掉**这个定时器的间隔，
        #    翻页用过 80ms 之后若不写回去，拖滑块就会变成每 80ms 算一单。
        self._live_timer.start(self.LIVE_DEBOUNCE_MS)

    def _on_algorithm_edited(self) -> None:
        """用户**改了算法下拉**：只把当前这张图的算法记进逐张表。

        ⚠️ 不能挂在 ``param_edited`` 上：改 offset/type 也会触发那个信号，那样
        每张调过 offset 的图都会被钉死当时的算法，之后换全局算法时它们不再跟随。
        """
        if self.current_stage() != "rembg":
            return
        task_id = self.task_id
        entry_path = self.rembg_viewer.current_entry_path()
        if not task_id or not entry_path:
            return
        panel = self.panel_host_of_step("rembg")
        if panel is None:
            return
        try:
            args = panel.get_args()
        except ValueError:
            return
        scope = self._node_scope(self.current_node())
        self._algorithm_pending = (
            task_id, Path(entry_path).stem,
            str(args.get("algorithm") or "otsu"),
            scope.get("node_id"), scope.get("primary_id"),
        )
        self._offset_save_timer.start()

    def _note_offset_pending(self) -> None:
        """记下"当前这张图 + 面板 offset"，防抖后落进逐张偏移表。"""
        task_id = self.task_id
        entry_path = self.rembg_viewer.current_entry_path()
        if not task_id or not entry_path:
            return
        panel = self.panel_host_of_step("rembg")
        if panel is None:
            return
        try:
            args = panel.get_args()
        except ValueError:
            return
        scope = self._node_scope(self.current_node())
        self._offset_pending = (
            task_id, Path(entry_path).stem, int(args.get("offset") or 0),
            scope.get("node_id"), scope.get("primary_id"),
        )
        self._offset_save_timer.start()

    def _flush_pending_offset(self) -> None:
        """把待写的逐张 offset / 算法落盘（切图/切任务/执行前都要调）。"""
        if self._offset_save_timer.isActive():
            self._offset_save_timer.stop()
        offset_pending, self._offset_pending = self._offset_pending, None
        algorithm_pending, self._algorithm_pending = self._algorithm_pending, None
        try:
            if offset_pending:
                task_id, stem, value, node_id, primary_id = offset_pending
                self.store.save_rembg_offset(
                    task_id, stem, value, node_id=node_id, primary_id=primary_id
                )
            if algorithm_pending:
                task_id, stem, algorithm, node_id, primary_id = algorithm_pending
                self.store.save_rembg_algorithm(
                    task_id, stem, algorithm,
                    node_id=node_id, primary_id=primary_id,
                )
        except Exception:  # noqa: BLE001 - 逐张记录失败不该拖垮实时调整
            pass

    def _on_image_changed(self, *_args) -> None:
        """翻页：回填该图自己的 offset / 算法，并**按当前参数实时补算**。

        用户 2026-10-23：「切换左侧缩略图，中间图片没有实时去底色效果」——
        切到的那张可能还没成品（新提交的占位图、上游重跑换了页名），
        也可能成品是按旧参数算的。这里起一次防抖：与盘上成品一致时
        :meth:`_maybe_run_live_preview` 会**直接返回**（不白算），不一致
        或成品缺失才重算当前页。

        ⚠️ 这里**不重载大图**（2026-12-12）：查看器挑哪张图显示只看"区域 +
        盘上有没有结果"，与面板参数无关；换行本身已经让它加载过一次，回填
        参数再刷一次就是同一张图渲两遍（用户看到"点一下缩略图，图闪两下"）。
        参数变了该重算的是**图**，由下面的防抖交给实时任务。
        """
        if self.current_stage() != "rembg":
            return
        self._flush_pending_offset()
        self._apply_current_image_offset()
        # 翻页是**离散**动作（不是拖滑块），不必等满 350ms：等太久会让
        # "点缩略图 → 看到去底色效果"之间有明显空窗。留一点点防抖只是为了
        # 把连按方向键的连发收敛成一次。
        self._live_timer.start(self.LIVE_SWITCH_DEBOUNCE_MS)

    def _formal_default_algorithm(self) -> str:
        """最近一次**成功**全量执行所用的默认算法（没跑过 = Otsu）。

        逐张算法表只记用户单独改过的页；没记录的页要回到"全量的默认算法"，
        而不是把上一页的临时选择带过去。
        """
        record = self._latest_success_run("rembg")
        if not record:
            return REMBG_DEFAULT_ALGORITHM
        params = record.get("parameters") or {}
        return str(params.get("algorithm") or REMBG_DEFAULT_ALGORITHM)

    def _apply_current_image_offset(self) -> bool:
        """把当前图片记录的 offset / 算法回填到面板（程序化，不算用户改动）。

        算法：有逐张记录用它，没有则回落到最近一次全量执行的默认算法
        （与 offset 的"没记录 = 0"对称）；这样从单独调过算法的页切到普通页时，
        面板不会把上一页的临时选择带过去。

        返回**是否真的改了面板值**。⚠️ 调用方**不要**拿它去重载大图
        （2026-12-12）：换页本身已经让查看器加载过一次，再刷一次就是同一张图
        渲两遍；参数变了该重算的是"图"，交给实时任务。返回值留作调试/自测用。
        """
        task_id = self.task_id
        entry_path = self.rembg_viewer.current_entry_path()
        if not task_id or not entry_path:
            return False
        panel = self.panel_host_of_step("rembg")
        if panel is None:
            return False
        stem = Path(entry_path).stem
        try:
            scope = self._node_scope(self.current_node())
            offset = self.store.rembg_offset(task_id, stem, **scope)
            algorithm = str(
                self.store.load_rembg_algorithms(task_id, **scope).get(
                    stem, self._formal_default_algorithm()
                )
            )
            args = panel.get_args()
        except Exception:  # noqa: BLE001 - 读不到/面板未填好：保持原值
            return False
        changed = False
        if int(args.get("offset") or 0) != int(offset):
            args["offset"] = int(offset)
            changed = True
        if str(args.get("algorithm") or "") != str(algorithm):
            args["algorithm"] = str(algorithm)
            changed = True
        if changed:
            panel.apply_args(args)
        return changed

    def _live_snapshot(self, args: dict) -> dict:
        """只取「影响去底色结果」的那几个键做快照。"""
        return {key: args.get(key) for key in self.PREVIEW_PARAM_KEYS}

    def _live_ledger(self) -> dict[str, dict]:
        """盘上的单页参数台账（懒加载，按任务+节点换缓存）。

        读不到/文件坏 ⇒ 空表（最坏结果是这一页白算一次，随后被新快照覆盖）。
        """
        task_id = self.task_id
        if not task_id:
            return {}
        key = (task_id, self.node_of_stage("rembg"))
        if self._live_disk is not None and self._live_disk_for == key:
            return self._live_disk
        try:
            data = dict(self.store.load_rembg_live_params(
                task_id, **self._node_scope(self.node_of_stage("rembg"))
            ))
        except Exception:  # noqa: BLE001 - 台账读不到只是白算一次
            data = {}
        self._live_disk, self._live_disk_for = data, key
        return data

    def _persisted_snapshot(self, stem: str) -> dict | None:
        """这一页**盘上成品**是按哪份参数算的（没有记录 ⇒ ``None``）。

        ⚠️ 只保留 ``PREVIEW_PARAM_KEYS`` 里的键，与 :meth:`_live_snapshot` 同形：
        侧车里要是留着旧版本多出来的键（或新版新增了键），按同形裁剪后比较，
        缺的键为 ``None`` ⇒ 与面板值不等 ⇒ 最多白算一次（随后覆盖），不会算出
        与预览不一致的图。
        """
        raw = self._live_ledger().get(str(stem))
        if not isinstance(raw, dict):
            return None
        return {key: raw.get(key) for key in self.PREVIEW_PARAM_KEYS}

    def _live_output_dir(self) -> tuple[Path, bool]:
        """单张实时结果的落点 → ``(目录, 是否写正式成品目录)``。

        ⚠️ **唯一判据**（2026-12-12 用户口径）：本步在这个节点上**成功执行过**
        就直接覆盖正式成品，下游（拼版 / 第四步）立刻能看到；没成功过才写草稿。
        查看器挑显示源（``page_preview``）、派发 worker、以及"要不要按新参数
        补算"的存在性判断，都必须问这一个方法——三处各写一套必然分叉。
        """
        task_id = self.task_id
        if not task_id:
            # 实时调整只在任务详情里有意义；没有任务上下文就没有"落点"可言，
            # 直接说清而不是退回 ``Path("")``（那是 "."，会被当成真目录）。
            raise RuntimeError("实时去底色需要在任务上下文中运行")
        node = self.node_of_stage("rembg")
        if self._rembg_stage_completed():
            return (
                Path(self.store.node_or_stage_output(task_id, node, "rembg")),
                True,
            )
        return Path(self.store.rembg_preview_dir(task_id, node)), False

    def _formal_snapshot_for(self, stem: str) -> dict | None:
        """某张图片最近一次**全量执行**所用的参数（含它自己的 offset）。"""
        record = self._latest_success_run("rembg")
        if not record:
            return None
        params = record.get("parameters") or {}
        snapshot = {key: params.get(key) for key in self.PREVIEW_PARAM_KEYS}
        try:
            if "offsets" in params:
                # GUI 执行：逐张表是唯一口径，没记录的图就是 0
                snapshot["offset"] = int((params.get("offsets") or {}).get(stem, 0))
            else:
                snapshot["offset"] = int(params.get("offset", 0))
        except (TypeError, ValueError):
            snapshot["offset"] = params.get("offset", 0)
        try:
            # 算法：逐张表里有的页用它自己的值，否则用那轮全量执行的默认算法。
            fallback = str(params.get("algorithm") or REMBG_DEFAULT_ALGORITHM)
            if "algorithms" in params:
                snapshot["algorithm"] = str(
                    (params.get("algorithms") or {}).get(stem, fallback)
                )
            else:
                snapshot["algorithm"] = fallback
        except (TypeError, ValueError):
            snapshot["algorithm"] = REMBG_DEFAULT_ALGORITHM
        return snapshot

    # ---------------------------------------------------------------- 执行
    def _maybe_run_live_preview(self) -> None:
        """防抖到期：当前页的预览结果与面板参数不一致才重算。"""
        if self.current_stage() != "rembg" or not self.task_id:
            return
        # 取样倍率锁定态先刷新一次（流程/上游提取倍数可能在停留期间变了）
        self._refresh_rembg_sample_lock()
        # 上一单还在算：等它结束再按最新参数补算，避免多单叠着抢 CPU。
        if self._live_busy:
            # ⚠️ 2026-11-30（用户报「多点几次羽化就卡死」）：忙标记如果**没有**
            #    对应的看门狗，就说明上一单"人间蒸发"了（线程没了 / 结果信号
            #    丢了），它不是"正在算"而是残值。留着它，此后每次改参数都只是
            #    记一笔待算然后静默返回——页面永远停在旧图、一句日志都没有。
            #    这是唯一能解释"主线程不卡、却没任何任务线程"的现场，直接自愈。
            if not self._live_job_timer.isActive():
                self._live_busy = False
                self._live_pending = None
                self._live_token = None
            else:
                self._live_restart = True
                return
        # 全量任务正在跑时不要插队（worker 槽位是同一个 QProcess）。
        # ⚠️ 这里**必须**记待算：以前是直接 return，全量跑完不会有人再叫一次
        #    实时预览，页面就停在全量执行前的样子（用户以为卡死）。
        if self.process and self.process.state() != QProcess.ProcessState.NotRunning:
            self._live_restart = True
            self._live_timer.start(1000)
            return
        panel = self.panel_host_of_step("rembg")
        if panel is None:
            return
        try:
            args = panel.get_args()
        except ValueError:
            # 参数填了一半（如 k 非法）：等用户填完再算。
            return
        entry_path = self.rembg_viewer.current_entry_path()
        if not entry_path:
            return
        stem = Path(entry_path).stem
        snapshot = self._live_snapshot(args)
        applied = self._live_done.get(stem)
        if applied is None:
            # 内存台账没有（刚进这一步 / 重启过程序）：退到盘上那份——
            # 本会话算过的页在这里也有记录，参数没变就不该再算一遍。
            applied = self._persisted_snapshot(stem)
        # 落点唯一判据（见 _live_output_dir）：本步跑成功过就认正式成品，
        # 否则认草稿。存在性也按它问——两边混着问会"以为算过了"而不重算。
        target_dir, _formal = self._live_output_dir()
        has_result = (Path(target_dir) / f"{stem}.png").exists()
        if has_result:
            if applied == snapshot:
                return  # 这个落点上已经是这份参数算出来的
            if applied is None and snapshot == self._formal_snapshot_for(stem):
                # 还没在本会话算过、盘上却已存在：它是"上一次全量执行的参数"
                # 算出来的（刚跑完 / 刚进这一步），这一页显示就是它，不必重算。
                return
        self._start_live_job(entry_path, args)

    def _start_live_job(self, image_path: str, args: dict) -> None:
        """派发单页任务到后台线程：去底色 → 写**当前落点**（见下）。

        ⚠️ 落点由 :meth:`_live_output_dir` 决定：
        - 本步已成功执行过 ⇒ 覆盖 ``stages/rembg`` 的同名页 + 第四步缩略图 +
          ``rembg_methods`` 侧车——**这是"更新这一页"**，下游马上看到（用户
          2026-12-12：以前只写草稿，下游仍是旧成品）；
        - 还没成功执行过 ⇒ 只写 ``preview/rembg`` 草稿，不碰正式产物、不写
          缩略图/侧车（下游此时本来就没有输入）。

        ⚠️ 整段包 try：``_live_busy`` 一旦在派发中途抛异常时留成 True，页面就
        再也不算预览了（用户看到的是"卡死"）。宁可打日志、把忙标记放回去。
        """
        task_id = self.task_id
        if not task_id:
            return
        try:
            self._dispatch_live_job(task_id, image_path, args)
        except Exception as exc:  # noqa: BLE001 - 派发失败不能拖垮页面
            self._live_busy = False
            self._live_pending = None
            self._live_job_timer.stop()
            detail = f"{type(exc).__name__}: {exc}"
            try:
                self.log_view.append(f"实时去底色派发失败：{detail}")
            except Exception:  # noqa: BLE001
                pass

    def _dispatch_live_job(self, task_id: str, image_path: str,
                           args: dict) -> None:
        """:meth:`_start_live_job` 的实际派发（异常由调用方兜住）。"""
        self._live_busy = True
        node = self.node_of_stage("rembg")
        out_dir, formal = self._live_output_dir()
        # ⚠️ 写正式成品时必须顺手刷新第四步缩略条（``thumbnails/print``）：
        #    它按"mtime 不旧于成品图"判缓存有效，不刷新就会一直贴旧缩略图。
        #    草稿阶段不写（那是下游数据，草稿不算执行过）。
        thumb_dir = (
            str(self.store.rembg_thumbnails_dir(task_id, node)) if formal else None
        )
        token = object()
        # 上一单还在飞就先取消（token 守卫只丢结果，省算力）
        previous = getattr(self, "_live_worker", None)
        if previous is not None and hasattr(previous, "cancel"):
            try:
                previous.cancel()
            except Exception:  # noqa: BLE001
                pass
        self._live_token = token
        self._live_pending = self._live_snapshot(args)
        #: 这一单算的是哪张源图（收单时按它定位要刷新的那一条）
        self._live_image_path = str(image_path)
        #: 这一单写的是不是**正式成品**（回来时要按它决定是否通知下游）
        self._live_formal = formal
        # 同页左右裁图共享阈值的上下文：最近上游 detect 的 boxes.json + 逐张
        # 算法表（占位标记与"用哪种算法"都从这两处来，不靠文件名猜）。
        live_args = dict(args)
        boxes_path = self.store.nearest_boxes_path(
            task_id, node, self.imposition_effective()
        )
        if boxes_path is not None:
            live_args["_boxes_path"] = str(boxes_path)
        live_args["algorithms"] = self.store.load_rembg_algorithms(
            task_id, **self._node_scope(node)
        )
        # ⚠️ 只在**说明行**提示，**不动大图**：页面要优先显示。
        self.rembg_viewer.show_live_pending()
        worker = RembgLiveWorker(
            str(image_path), live_args, str(out_dir), thumb_dir, token
        )
        self._live_worker = worker
        self.run_worker(
            lambda: worker,
            lambda worker_, thread: (
                connect_queued(self, worker_.finished, self._on_live_done, thread),
                connect_queued(self, worker_.failed, self._on_live_failed, thread),
                worker_.finished.connect(thread.quit),
                worker_.failed.connect(thread.quit),
            ),
        )
        # 兜底超时：这一单没回报就自愈（见 LIVE_JOB_TIMEOUT_MS）
        self._live_job_timer.start()

    # ------------------------------------------------------------ 结果回调
    def _on_live_done(self, token, out_path: str) -> None:
        """单页结果回来：过期则丢弃，否则记账并刷新本步显示。

        ⚠️ **写的是正式成品时才算"下游真的变了"**（用户 2026-12-12）：这一单
        覆盖了 ``stages/rembg`` 的同名页 ⇒ 已生成的 PDF / 拼版缩略条都成了旧
        数据，得重算一次过期提示缓存（``_refresh_stale_notices``，只在落正式
        成品的这一单做，草稿阶段不做）。草稿阶段仍旧不通知下游（用户
        2026-11-04：没执行的预览不该混进下游）。
        """
        if token is not self._live_token:
            return
        self._live_busy = False
        self._live_job_timer.stop()
        self._live_timeouts.clear()
        if not out_path:
            self._restart_live_if_pending()
            return  # 被取消的那单（空路径，见 RembgLiveWorker.run）
        snapshot, self._live_pending = self._live_pending, None
        stem = Path(out_path).stem
        if snapshot is not None:
            self._live_done[stem] = snapshot
            # 落盘（跨会话口径）：重启过程序后这一页也不会再白算一遍
            self._record_live_snapshot(stem, snapshot)
        try:
            # ⚠️ 只刷**这一单算的那一页**（用户 2026-12-12：切着图看的时候，
            #    上一页的任务回来会把当前这页重新加载一遍 —— 又是一次闪）。
            #    目标页不是当前页时，``refresh_page`` 只重合成它自己的缩略图，
            #    大图一动不动。
            self._refresh_live_page(out_path)
        except Exception:  # noqa: BLE001 - 刷新失败不能让台账说谎
            # ⚠️ 台账已经记了"这份参数算过了"：刷新失败还留着它，后续改回同一份
            #    参数会 early-return（不重算），而屏幕上是旧图——用户看到的就是
            #    "改了没反应"。所以失败必须把这一条撤掉（含盘上那条），下次还能再算。
            self._live_done.pop(stem, None)
            self._forget_live_snapshot(stem)
        # 落正式成品 ⇒ 下游数据真的变了：重算「已生成的 PDF 还是不是当前取图
        # 目录的产物」这份缓存（判据要读盘，只在收单这一刻算一次）。
        if self._live_formal:
            try:
                self._refresh_stale_notices()
            except Exception:  # noqa: BLE001 - 缓存没刷好不该拖垮实时调整
                pass
        self._restart_live_if_pending()

    def _record_live_snapshot(self, stem: str, snapshot: dict) -> None:
        """记下"这一页成品是按 ``snapshot`` 算的"（内存 + 任务目录的台账）。

        内存那条给本会话用；盘上那条给**重启之后**用——否则切回这张图会拿
        "上次全量执行的参数"来比，对不上就白算一遍（用户 2026-12-12）。
        写盘失败只影响下次启动的恢复，静默。
        """
        ledger = self._live_ledger()
        ledger[str(stem)] = dict(snapshot)
        task_id = self.task_id
        if not task_id:
            return
        try:
            self.store.save_rembg_live_param(
                task_id, stem, snapshot,
                **self._node_scope(self.node_of_stage("rembg")),
            )
        except Exception:  # noqa: BLE001 - 台账不是主流程
            pass

    def _forget_live_snapshot(self, stem: str) -> None:
        """撤掉某页的台账（结果没能上屏时用：留着它，下一份同样的参数不会重算）。"""
        ledger = self._live_ledger()
        ledger.pop(str(stem), None)
        task_id = self.task_id
        if not task_id:
            return
        try:
            self.store.drop_rembg_live_param(
                task_id, stem, **self._node_scope(self.node_of_stage("rembg"))
            )
        except Exception:  # noqa: BLE001
            pass

    def _refresh_live_page(self, out_path: str) -> None:
        """收单后只刷**这一单算的那一页**，不碰用户当前正看着的别的页。

        ⚠️ 以前是 ``refresh_display()``（整条重装 + 重载当前大图）：用户切着图
        看的时候，上一页的任务回来会把当前页重新加载一遍——又是一次白闪
        （用户 2026-12-12）。``refresh_page`` 按**源图路径**定位条目：目标页
        就是当前页 ⇒ 大图按新文件重载；不是 ⇒ 只更新它自己的缩略图。
        """
        target = self._live_image_path or out_path
        self.rembg_viewer.refresh_page(str(target))

    def _on_live_failed(self, token, message: str) -> None:
        if token is not self._live_token:
            return
        self._live_busy = False
        self._live_pending = None
        self._live_job_timer.stop()
        self.log_view.append(f"实时去底色失败：{message}")
        self._restart_live_if_pending()

    def _on_live_job_timeout(self) -> None:
        """这一单超时没回报：清忙标记、按最新参数再算一次。

        2026-11-30（用户报「多次点击羽化后页面卡死」）：兜底用。真正的原因
        还没有现场——主线程 3s 卡顿看门狗一条没报、事件循环照转，只是实时
        预览从此不再派发任何任务。这里保证"再也不会静默停住"。
        """
        if not self._live_busy:
            return
        stem = ""
        entry_path = self.rembg_viewer.current_entry_path()
        if entry_path:
            stem = Path(entry_path).stem
        self._live_busy = False
        self._live_pending = None
        # 作废旧令牌：卡住那一单哪怕回来了也不再上屏
        self._live_token = None
        count = self._live_timeouts.get(stem, 0) + 1
        self._live_timeouts[stem] = count
        if count >= 2:
            # 这张图连续超时：不再自动重试（否则就是"算了又卡"的死循环），
            # 但界面要给出人话，别让用户对着"正在按新参数去底色…"干等。
            try:
                self.rembg_viewer.show_live_failed(
                    "这一页的实时预览连续超时，已停止重算；"
                    "可以改参数再试，或直接点上面的去底色按钮"
                )
            except Exception:  # noqa: BLE001
                pass
            return
        self._live_restart = True
        self._restart_live_if_pending()

    def _restart_live_if_pending(self) -> None:
        """算的过程中又改过参数：用最新参数再算一轮（仍走防抖）。"""
        if not self._live_restart:
            return
        self._live_restart = False
        self._live_timer.start(self.LIVE_DEBOUNCE_MS)

    # ---------------------------------------------------------------- 清理
    def _drop_live_results(self) -> None:
        """丢弃实时预览草稿（全量「图片去底色 / 更新图片去底色」开始前调用）。

        ⚠️ 这里必须**删草稿文件**：草稿目录只服务"还没执行过的那段时间"，正式
        执行会重写全部页并产出正式成品；草稿留着只会让查看器继续显示过期预览
        （已执行过的任务查看器不再认草稿，但草稿文件本身也不该留着占地方）。
        正式成品目录不动。
        """
        self._flush_pending_offset()
        self._live_token = None
        self._live_pending = None
        self._live_busy = False
        self._live_restart = False
        self._live_formal = False
        self._live_job_timer.stop()
        self._live_timeouts.clear()
        self._live_done.clear()
        self._live_image_path = None
        task_id = self.task_id
        if task_id:
            node = self.node_of_stage("rembg")
            self.store.clear_rembg_preview(task_id, node)
            # 整批重算会把每一页都按面板参数重写 ⇒ 单页台账整表作废
            # （留着它会让"这页是按旧参数算的"继续生效，切页时不重算）。
            try:
                self.store.clear_rembg_live_params(
                    task_id, **self._node_scope(node)
                )
            except Exception:  # noqa: BLE001 - 清台账失败不该挡住执行
                pass
        self._live_disk, self._live_disk_for = None, None

    def _reset_rembg_live(self) -> None:
        """切换任务时复位实时调整状态（台账与在飞令牌一并清掉）。"""
        self._flush_pending_offset()
        self._live_timer.stop()
        self._offset_save_timer.stop()
        self._live_job_timer.stop()
        self._live_timeouts.clear()
        self._algorithm_pending = None
        self._live_done.clear()
        # 盘上台账的缓存属于**上一个任务**：跟着一起丢（文件本身不动）
        self._live_disk, self._live_disk_for = None, None
        self._live_image_path = None
        self._live_token = None
        self._live_pending = None
        self._live_busy = False
        self._live_restart = False
        self._live_formal = False
