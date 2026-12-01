# -*- coding: utf-8 -*-
"""第三步「图片去底色」的**实时调整**控制器（单页、只写草稿目录）。

用户改 offset / type / 印章等参数或翻页时，**只重算当前页**并立刻上屏，不必等
「执行去底色」全量任务。

⚠️ 2026-11-04 语义再定（用户口径，取代 2026-10-22 那版）：
1. 上一步执行，下一步才有数据；
2. 检测版框要「检测 + 提交」两步都执行，下游才有数据；
3. 去底色只是切缩略图/改参数时算出的图**只属于这一步的预览**——落
   ``tasks/<任务号>/preview/rembg[~节点]/``（见 ``store.rembg_preview_dir``），
   **绝不写进 ``stages/rembg``**。用户没点「执行去底色」之前，拼版 / 第四步
   看不到它（它们只认正式成品目录），也不会覆盖上一轮全量执行的成品。

与「执行去底色」的分工：那个是全量，开始前会清空预览草稿（
:meth:`RembgLiveMixin._drop_live_results`）；这里只算**当前这一页**。
参数与该页已有结果所用的取值一致时不再重算。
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
    _latest_success_run() / panel_host_of_step() / imposition_effective()。"""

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
        self._live_token: object | None = None
        self._live_pending: dict | None = None
        #: 是否有一单正在算；算的过程中只记"待补算"，结束时用最新参数补一次。
        #: 预处理吃 CPU，多单叠着跑会让页面明显卡顿（用户 2026-11-30）。
        self._live_busy = False
        self._live_restart = False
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
        """翻页：回填该图自己的 offset、刷新显示，并**按当前参数实时补算**。

        用户 2026-10-23：「切换左侧缩略图，中间图片没有实时去底色效果」——
        切到的那张可能还没成品（新提交的占位图、上游重跑换了页名），
        也可能成品是按旧参数算的。这里起一次防抖：与盘上成品一致时
        :meth:`_maybe_run_live_preview` 会**直接返回**（不白算），不一致
        或成品缺失才重算当前页。
        """
        if self.current_stage() != "rembg":
            return
        self._flush_pending_offset()
        changed = self._apply_current_image_offset()
        # ⚠️ 只有**真的换了参数**才需要重建条目 + 重载大图：换行本身已经让
        #    查看器重载过一次（``current_changed`` 之前），这里再刷一次就是
        #    同一张图渲两遍——用户看到的是"点一下缩略图，图闪两下、卡一下"
        #    （2026-12-01 报障）。参数没变时直接省掉这一遍。
        if changed:
            self.rembg_viewer.refresh_display()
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

        返回**是否真的改了面板值**：调用方据此决定要不要重载大图——没改却
        重载，等于同一张图渲两遍（换行已经渲过一次），用户看到的是闪两下。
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
        preview_dir = self.store.rembg_preview_dir(
            self.task_id, self.node_of_stage("rembg")
        )
        has_preview = (Path(preview_dir) / f"{stem}.png").exists()
        if has_preview:
            if applied == snapshot:
                return  # 草稿已经是这份参数算出来的
        elif applied is None:
            # 还没有草稿：正式成品与当前参数一致 ⇒ 这一步显示就是正式成品，
            # 无需补算（补算只在"正式成品缺失 / 参数已经不一致"时发生）。
            formal_dir = self.store.node_or_stage_output(
                self.task_id, self.node_of_stage("rembg"), "rembg"
            )
            if (Path(formal_dir) / f"{stem}.png").exists():
                if snapshot == self._formal_snapshot_for(stem):
                    return
        self._start_live_job(entry_path, args)

    def _start_live_job(self, image_path: str, args: dict) -> None:
        """派发单页任务到后台线程：去底色 → **只写预览草稿**（不碰正式产物）。

        ⚠️ 草稿目录在 ``tasks/<任务号>/preview/rembg`` 下，不是 ``stages/rembg``：
        下游（拼版 / 第四步）按阶段产物目录取图，天然看不到它；``rembg_methods``
        侧车也不会被写（那个只认 ``stages/`` 下的目录）。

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
        out_dir = self.store.rembg_preview_dir(task_id, node)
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
        # ⚠️ thumb_dir 传 None：预览不得写第四步的缩略图缓存（那是下游数据）。
        worker = RembgLiveWorker(
            str(image_path), live_args, str(out_dir), None, token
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

        ⚠️ **不通知下游**（用户 2026-11-04）：草稿还没"执行"，拼版 / 第四步
        取图仍旧是正式成品目录，这里刷新它们只会把预览混进下游。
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
        try:
            self.rembg_viewer.refresh_display()
        except Exception:  # noqa: BLE001 - 刷新失败不能让台账说谎
            # ⚠️ 台账已经记了"这份参数算过了"：刷新失败还留着它，后续改回同一份
            #    参数会 early-return（不重算），而屏幕上是旧图——用户看到的就是
            #    "改了没反应"。所以失败必须把这一条撤掉，下次还能再算。
            self._live_done.pop(stem, None)
        self._restart_live_if_pending()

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
                    "可以改参数再试，或直接「执行去底色」"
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
        """丢弃实时预览草稿（全量「执行去底色」开始前调用）。

        ⚠️ 这里必须**删草稿文件**（用户 2026-11-04）：草稿目录只服务"执行前
        在这一步里看"，正式执行会按逐张偏移表重写全部页并产出正式成品；
        草稿留着只会让这一步继续显示过期预览。正式成品目录不动。
        """
        self._flush_pending_offset()
        self._live_token = None
        self._live_pending = None
        self._live_busy = False
        self._live_restart = False
        self._live_job_timer.stop()
        self._live_timeouts.clear()
        self._live_done.clear()
        task_id = self.task_id
        if task_id:
            self.store.clear_rembg_preview(task_id, self.node_of_stage("rembg"))

    def _reset_rembg_live(self) -> None:
        """切换任务时复位实时调整状态（台账与在飞令牌一并清掉）。"""
        self._flush_pending_offset()
        self._live_timer.stop()
        self._offset_save_timer.stop()
        self._live_job_timer.stop()
        self._live_timeouts.clear()
        self._algorithm_pending = None
        self._live_done.clear()
        self._live_token = None
        self._live_pending = None
        self._live_busy = False
        self._live_restart = False
