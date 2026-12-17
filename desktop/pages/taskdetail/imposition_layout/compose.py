# -*- coding: utf-8 -*-
"""模块二「拼版操作」的**后台合成**分片：防抖排期、增量合成、签名记录。"""

from __future__ import annotations

import os
import time
from pathlib import Path
from typing import TYPE_CHECKING, cast

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QWidget

from desktop.pages.taskdetail.imposition_layout.compose_sigs import (
    _read_composed_sigs, _write_composed_sigs,
)
from desktop.pages.taskdetail.imposition_layout.constants import (
    COMPOSED_SIGS_SUFFIX, COMPOSE_DEBOUNCE_MS, COMPOSE_YIELD_MAX_MS,
    COMPOSE_YIELD_MIN_PAGES, COMPOSE_YIELD_TO_THUMBS_MS,
    EDIT_COMMIT_DEBOUNCE_MS, PRINT_WAIT_POLL_MS, PRINT_WAIT_TIMEOUT_MS,
    THUMB_REFRESH_DEBOUNCE_MS,
)
from desktop.services.imposition import (
    WHITE_BACKGROUND, is_product_file, page_product_suffix, product_path,
)
from desktop.workers.imposition_compose_host import compose_service_enabled

if TYPE_CHECKING:
    from desktop.pages.taskdetail.imposition_layout._host import (
        ImpositionLayoutHost,
    )
else:
    ImpositionLayoutHost = object


def _png_has_alpha(path: Path) -> bool:
    """成品 PNG 是否带透明（Alpha 色彩类型或 tRNS 块）；非 PNG/读不到返回 False。

    只读 PNG 块头到 IDAT 为止（不算像素），页级判据很便宜。用途：2026-12-16
    起任务流程拼版成品**写白底**（不透明），旧版透明底成品即使页签名一致也要
    重合成；而 jpg / 坏文件返回 False（保持既有新鲜度行为，不误判）。
    """
    import struct

    try:
        with open(path, "rb") as handle:
            if handle.read(8) != b"\x89PNG\r\n\x1a\n":
                return False
            while True:
                head = handle.read(8)
                if len(head) < 8:
                    return False
                length, chunk = struct.unpack(">I4s", head)
                if chunk == b"IHDR":
                    ihdr = handle.read(length)
                    handle.read(4)
                    if len(ihdr) < 10:
                        return False
                    if ihdr[9] in (4, 6):       # LA / RGBA
                        return True
                    continue
                if chunk == b"tRNS":
                    return True
                if chunk in (b"IDAT", b"IEND"):
                    return False
                handle.seek(length + 4, 1)
    except (OSError, ValueError, struct.error):
        return False


class ComposeMixin(ImpositionLayoutHost):
    """拼版成品合成：防抖排期、单飞/补轮、增量签名与打印源通知。"""

    # ------------------------------------------------------------- 合成落盘
    def _schedule_imposition_page_thumb(self, index: int) -> None:
        """版面改动 → 防抖后**只重合成这一页**的左列缩略图（用户 2026-10-09）。

        拖动/缩放/旋转/复位落盘后，左列那条缩略图还是旧版面——攒下页号、
        停手 :data:`THUMB_REFRESH_DEBOUNCE_MS` 后单页重合成（memo 判据：
        版面没真变就原样回缓存里的同一张，不白跑）。页数增删/排序走
        ``_save_imposition_pages`` → ``_refresh_imposition_page_thumbs``
        的整列刷新，不经这里。
        """
        dirty = getattr(self, "_imposition_thumb_dirty", None)
        if dirty is None:
            dirty = self._imposition_thumb_dirty = set()
        dirty.add(int(index))
        timer = getattr(self, "_imposition_thumb_timer", None)
        if timer is not None:
            timer.start()

    def _refresh_imposition_dirty_page_thumbs(self) -> None:
        """防抖到期：把攒下的那几页**单页**重生成缩略图实体并贴回左列。"""
        view = getattr(self, "imposition_view", None)
        dirty = getattr(self, "_imposition_thumb_dirty", None)
        if view is None or not dirty:
            return
        self._imposition_thumb_dirty = set()
        pages = self._imposition_pages()
        manager = self._imposition_page_thumb_manager()
        if manager is not None:
            manager.invalidate(sorted(dirty), pages)

    def _schedule_imposition_compose(self) -> None:
        """版面/页数变化 → 防抖后**后台**把拼版页重写到 stages/imposition。"""
        if not getattr(self, "task_id", None):
            return
        self._imposition_dirty = True
        timer = getattr(self, "_imposition_timer", None)
        if timer is not None:
            # ⚠️ 间隔**显式给**：让路那条路径会把它临时改成 250ms（见
            # ``_defer_compose_for_thumbs``），不重设的话之后每轮防抖都被拖慢。
            timer.start(COMPOSE_DEBOUNCE_MS)
        else:
            # 定时器还没建（视图未初始化）：直接同步兜底，别让改动悬着
            self._compose_imposition_now()

    def _init_imposition_compose(self) -> None:
        """建防抖定时器（页面构造期一次）。"""
        self._imposition_dirty = False
        self._imposition_composing = False
        #: 这一轮在跑的合成 worker（右栏进度条旁的终止按钮据此调 ``cancel()``；
        #: 每轮收尾 / 失败 / 切任务时摘掉）。
        self._imposition_compose_worker = None
        #: 用户点了「终止拼版合成」：收尾时不自动补轮、清掉待合成标记。
        self._imposition_cancel_requested = False
        #: **页号 → 上次落盘时的内容签名**（``page_thumb.page_signature``）。
        #: 版面只动一页时靠它算出"只有这一页要重合成"（用户 2026-10-18：
        #: 「不是所有图片都重新存储一份，只存储当前拼版的图片页」）。真正的基线
        #: 存在**侧车文件**里（见 ``_composed_sigs``，跨会话有效）；这个属性只是
        #: "当前节点那一份"的引用，供自测/排查观察。
        self._imposition_page_sigs: dict[int, str] = {}
        #: 侧车签名表的**按路径缓存**（``{侧车文件路径: {页号: 签名}}``）：切节点/
        #: 切任务只换 key，不重读盘。
        self._composed_sigs_cache: dict[str, dict[int, str]] = {}
        #: 本轮合成用的是**哪份文档快照 / 哪张目录 / 哪份记录 / 正在写哪几页**
        #: （收尾时据此记签名、算"这次重存了哪几张图片"并通知第四步）
        self._imposition_compose_doc: dict | None = None
        self._imposition_compose_out_dir: Path | None = None
        self._imposition_compose_sigs_path: Path | None = None
        self._imposition_compose_doc_path: Path | None = None
        self._imposition_compose_doc_mtime: float | None = None
        self._imposition_composed_pages: list[int] = []
        #: 本轮**真正写出成品**的页号（0 基）：``_record_composed_pages`` 只认
        #: 这些页——被终止/中途停手时计划里剩下没写的页不能算"已重存"
        #: （否则会把过期页的签名记成最新，下次再也不补）。
        self._imposition_written_pages: set[int] = set()
        #: 本轮后台合成的进度 ``(已处理页, 总页数)``；None = 没在合成。
        #: 只喂两处显示（用户 2026-12-12：与「图片去底色」同一套口径）——
        #: 顶部流程条那个节点的「执行中 · 37/105」+ 右栏底部那根细进度条。
        #: ⚠️ 只在**主线程**里读写。
        self._imposition_compose_progress: tuple[int, int] | None = None
        #: 这一轮在给**哪个拼版节点**合成（round 开始时快照）。
        #: 流程条的进度就贴在这一格上——合成跑着用户切到另一个拼版节点时，
        #: 那一格不该顶着别人的进度（见 ``_sync_imposition_compose_bar``）。
        self._imposition_compose_node: str | None = None
        #: 点「生成PDF」前那段同步等待的 **owner 任务号**（None = 没在等）。
        #: 等的时候状态行归这段等待所有：每页把"合成到第几页"写进去，别让用户
        #: 盯着"正在合成…"猜还要几分钟。见 :meth:`_compose_imposition_now`。
        self._imposition_wait_owner: str | None = None
        #: 本轮合成为了给**可见页缩略图**让路，从什么时候开始往后挪的
        #: （``time.monotonic()``；None = 没在让）。见 ``_defer_compose_for_thumbs``。
        self._imposition_compose_deferred_at: float | None = None
        # ⚠️ Mixin 本体是普通类，类型检查器看不到宿主（TaskDetailPage）是 QWidget，
        #    故把 self 收窄成 QWidget 再当 QTimer 的 parent 用；运行时是恒等。
        self._imposition_timer = QTimer(cast(QWidget, self))
        self._imposition_timer.setSingleShot(True)
        self._imposition_timer.setInterval(COMPOSE_DEBOUNCE_MS)
        self._imposition_timer.timeout.connect(self._compose_imposition_async)
        # 旋转组件的停顿提交计时器（滑块连续吐增量期间只转画布，停手才落盘）
        self._imposition_edit_timer = QTimer(cast(QWidget, self))
        self._imposition_edit_timer.setSingleShot(True)
        self._imposition_edit_timer.setInterval(EDIT_COMMIT_DEBOUNCE_MS)
        self._imposition_edit_timer.timeout.connect(self._commit_imposition_edit)
        # 左列单页缩略图的重合成计时器（版面停手后几秒内跟上页面效果）
        self._imposition_thumb_dirty: set[int] = set()
        self._imposition_thumb_timer = QTimer(cast(QWidget, self))
        self._imposition_thumb_timer.setSingleShot(True)
        self._imposition_thumb_timer.setInterval(THUMB_REFRESH_DEBOUNCE_MS)
        self._imposition_thumb_timer.timeout.connect(
            self._refresh_imposition_dirty_page_thumbs
        )

    def _composed_sigs_path(self) -> Path | None:
        """当前拼版节点的「已落盘签名」侧车文件路径（与版面草稿同目录同作用域）。"""
        if not self.task_id:
            return None
        doc = self.store.imposition_doc_path(self.task_id, **self._imposition_scope())
        return doc.with_name(doc.stem + COMPOSED_SIGS_SUFFIX)

    def _composed_sigs(self, path: Path | None = None) -> dict[int, str]:
        """**某个**侧车文件的签名表（缺省 = 当前节点）；按路径缓存，切节点自动换一份。

        ⚠️ 缓存是必须的：本方法在"每次版面改动判过期"路上被调，每调一次读盘
        （几十 KB JSON）就白搭了；而**按路径**缓存又让同一步骤的多个拼版节点
        各拿各的记录（互不串味）。
        """
        target = self._composed_sigs_path() if path is None else path
        if target is None:
            return {}
        cache = getattr(self, "_composed_sigs_cache", None)
        if cache is None:
            cache = self._composed_sigs_cache = {}
        key = str(target)
        mapping = cache.get(key)
        if mapping is None:
            mapping = _read_composed_sigs(Path(target))
            cache[key] = mapping
        # 顺手暴露给自测/排查（"当前节点记了哪些页"）
        self._imposition_page_sigs = mapping
        return mapping

    def _stale_imposition_pages(self) -> list[int]:
        """本次**要重合成的页号**（0 基）：与上次落盘时的内容签名逐页比对。

        签名规则复用缩略图实体那一套（``components.imposition.page_thumb
        .page_signature``：版面 rect/rotation + 每张源图的 (大小, mtime)），所以
        "源图被覆盖"同样会被算成一页要重合成。

        基线来自**侧车文件**（:meth:`_composed_sigs`），因此跨会话也有效——
        这是用户 2026-10-18「不应该是只改变一张图片吗」的关键：内存基线一重启
        就没了，只能整本全量重合成。没有记录的页仍算过期（首次/换任务/记录被清）。

        ⚠️ **除签名外还看成品文件在不在**（用户 2026-12-16 现场：清空拼版再
        重新「选择拼版」同一批图后，``stages/imposition`` 只剩一张 0022.png）：
        「清空全部拼版」触发的那一轮合成会 ``_sweep_stale(dest, 0)`` 把成品删光，
        但侧车签名还在原下标上；重选后同一批图签名逐页一致，若只比签名会把
        121 页全判成"已合成"→ 一张都不生成。成品缺失的页必须算过期重写。
        """
        from desktop.components.imposition.page_thumb import page_signature

        pages = self._imposition_pages()
        recorded = self._composed_sigs()
        out_dir = self._imposition_output_dir()
        stale: list[int] = []
        for index, page in enumerate(pages):
            # ⚠️ ``page_signature`` 对**空页**返回 None：统一折成空串再比，
            #    免得"没签名"与"签名是 None"两种都算过期、反复重合成同一页。
            if (page_signature(page) or "") != recorded.get(index, ""):
                stale.append(index)
                continue
            # 签名一致只说明"算过"，盘上成品得真在，且是当前口径的**不透明
            # 白底**（旧版透明底成品要重合成，2026-12-16 用户改白底写盘）。
            try:
                product = product_path(out_dir, index, page)
                stale_product = not product.is_file() or _png_has_alpha(product)
            except (OSError, TypeError, ValueError):
                stale_product = True
            if stale_product:
                stale.append(index)
        return stale

    def _seed_composed_sigs_from_disk(self) -> None:
        """侧车签名缺失时按盘上成品回填，避免「基线没了就把整本重算」。

        判据（逐页独立）：成品文件存在，且它的 mtime **不早于**版面文档与该页
        任何源图——说明这一页写出来之后，版面与源图都没再变过，成品就是当前
        内容。只回填**没有记录**的页，不覆盖已有签名。

        ⚠️ 这是**恢复**手段，不替代逐页签名记录：版面一改，文档 mtime 会新过
        所有旧成品，这里自然什么都不回填，下次仍只重合成真变了的那几页。
        ⚠️ 调用时机必须在**用户动手改版面之前**（进拼版详情时），否则文档
        mtime 已经更新，回填判据必然落空。
        """
        if not self.task_id:
            return
        sigs_path = self._composed_sigs_path()
        if sigs_path is None:
            return
        pages = self._imposition_pages()
        if not pages:
            return
        recorded = self._composed_sigs(sigs_path)
        if len(recorded) >= len(pages):
            return
        try:
            doc_mtime = self.store.imposition_doc_path(
                self.task_id, **self._imposition_scope()
            ).stat().st_mtime_ns
        except OSError:
            return
        from desktop.components.imposition.page_thumb import page_signature

        out_dir = self._imposition_output_dir()
        filled = False
        for index, page in enumerate(pages):
            if index in recorded:
                continue
            try:
                product = product_path(out_dir, index, page)
                product_mtime = product.stat().st_mtime_ns
            except (OSError, TypeError, ValueError):
                continue
            if product_mtime < doc_mtime or _png_has_alpha(product):
                continue
            fresh = True
            for item in page.get("items") or []:
                try:
                    source_mtime = os.stat(
                        str(item.get("file") or "")
                    ).st_mtime_ns
                except OSError:
                    fresh = False
                    break
                if source_mtime > product_mtime:
                    fresh = False
                    break
            if not fresh:
                continue
            recorded[index] = page_signature(page) or ""
            filled = True
        if filled:
            _write_composed_sigs(Path(sigs_path), recorded)

    def _defer_compose_for_thumbs(self) -> bool:
        """可见页缩略图**批量**生成中 → 把这一轮合成往后挪，返回 True（已让路）。

        两个 worker 同在一个进程里，成品合成每页约 0.5s 且 PIL 编码期间攥着
        GIL——实测把缩略图从 24ms/页 拖到 4~7 秒/页（用户 2026-11-21 报
        "拼版页 5 分钟没图"）。缩略图那一批小（只含可见页，十几页），让完
        立刻轮到合成，总时长几乎不变，但用户是"一进去就有图"。

        ⚠️ **只让批量批次**（:data:`COMPOSE_YIELD_MIN_PAGES`）：拖版面后单页
           重生成那一笔很快，而"松手 1 秒内看到成品更新"是用户定的硬指标，
           让单页批次插队会把它顶穿。
        ⚠️ **force_full 不走这里**（点「生成PDF」前那条要的是"磁盘一定最新"，
           用户已经在等结果，不能再往后挪）。
        ⚠️ 有上限（:data:`COMPOSE_YIELD_MAX_MS`）：用户一直滚，缩略图就一直
           有活，合成不能无限期饿着。
        """
        manager = getattr(self, "_page_thumb_mgr", None)
        batch = getattr(manager, "window_batch_size", 0) if manager else 0
        if batch < COMPOSE_YIELD_MIN_PAGES:
            self._imposition_compose_deferred_at = None
            return False
        now = time.monotonic()
        since = getattr(self, "_imposition_compose_deferred_at", None)
        if since is None:
            since = now
            self._imposition_compose_deferred_at = since
        elif (now - since) * 1000.0 >= COMPOSE_YIELD_MAX_MS:
            # 让够了：照常合成（否则用户一直滚，第四步永远拿不到新成品）
            self._imposition_compose_deferred_at = None
            return False
        # 改动还挂着：下一拍再看一眼（单飞/补轮机制原样保留）
        self._imposition_dirty = True
        timer = getattr(self, "_imposition_timer", None)
        if timer is not None:
            timer.start(COMPOSE_YIELD_TO_THUMBS_MS)
        else:
            QTimer.singleShot(
                COMPOSE_YIELD_TO_THUMBS_MS, self._compose_imposition_async
            )
        return True

    def _ensure_imposition_compose_process(self):
        """懒建**常驻合成子进程**并接好信号（每次调用返回同一实例）。

        信号口径与线程 worker（``ImpositionComposeWorker``）完全一致；宿主侧
        的状态机（进度、签名侧车、单飞/补轮）一行不用改。转发带**身份守卫**：
        合成跑着时切任务（``_reset_imposition_state`` 把 ``_imposition_compose_
        worker`` 置 None）之后到达的旧信号一律丢弃，不污染新任务的进度/签名。
        """
        from desktop.workers.imposition_compose_host import (
            ImpositionComposeProcess,
        )

        process = getattr(self, "_imposition_compose_proc", None)
        if process is not None:
            return process
        process = ImpositionComposeProcess(self)
        self._imposition_compose_proc = process

        def _mine(method):
            def forward(*args):
                # 只认当前这一轮的 worker（切任务/被终止后旧信号忽略）
                if self._imposition_compose_worker is process:
                    method(*args)
            return forward

        process.page_written.connect(_mine(self._on_imposition_page_written))
        process.page_progress.connect(_mine(self._on_imposition_page_progress))
        process.finished.connect(_mine(self._on_imposition_composed))
        process.failed.connect(_mine(self._on_imposition_compose_failed))
        return process

    def _compose_imposition_async(self, force_full: bool = False) -> None:
        """后台合成（不阻塞界面）：拖动版面时会被反复触发。

        ``force_full=True``：无视签名记录整本重合成（点「生成PDF」前的兜底用
        ——那边要的是"磁盘一定与落盘版面一致"，不必省这几秒）。
        默认走**增量**：只重写"内容签名变了"的那几页（用户 2026-10-18：
        「不是所有图片都重新存储一份，只存储当前拼版的图片页」）。

        跑起来就把"0/共几页"写上屏，之后由 worker 的 ``page_progress`` 逐页
        刷新（用户 2026-12-12：整本书几十上百页、一页 ~2s，没有进度就是干等）。
        """
        if not self.task_id:
            return
        if self._imposition_composing:
            return  # 上一批还在跑；跑完会看 _imposition_dirty 再补一次
        # 首屏优先：可见页缩略图没出完就先别抢 GIL（见 _defer_compose_for_thumbs）
        if not force_full and self._defer_compose_for_thumbs():
            return
        self._imposition_compose_deferred_at = None
        doc = self._imposition_doc()
        out_dir = self._imposition_output_dir()
        only = None if force_full else self._stale_imposition_pages()
        # ⚠️ **``only=[]``（一页都没变）也要真跑一轮**：它一页都不重合成，但
        #    ``compose_doc`` 收尾的**清扫**（删掉多出来的页号 / 别的后缀）必须执行
        #    ——"用户清空拼版页、删掉后面几页"时，若因为"没有页要重写"就整个跳过，
        #    上一轮的成品会留在盘上，第四步照旧把旧图打进 PDF。这一轮的代价只是
        #    一次目录清扫，零次图片合成。
        page_count = len(doc.get("pages") or [])
        try:
            from utils.crash_log import breadcrumb

            todo = page_count if (force_full or only is None) else len(only)
            breadcrumb(f"开始合成拼版：共 {page_count} 页，本轮 {todo} 页，"
                       f"{'整本' if force_full else '增量'}")
        except Exception:  # noqa: BLE001 - 取证绝不该影响合成
            pass
        if force_full or only is None:
            order = list(range(page_count))
        else:
            order = sorted(only)
        # ⚠️ 把**用户正看着的那一页排在最前**（用户 2026-10-18：「移动图片松鼠标，
        #    1s 内将当前图片更新到实体图片上」）：全量那一轮（首次还没有"已落盘
        #    记录"时）也是先写他改的那页，不必等整本跑完。
        view = getattr(self, "imposition_view", None)
        current = view.current_index() if view is not None else -1
        if 0 <= current < page_count and current in order and order[0] != current:
            order.remove(current)
            order.insert(0, current)
        self._imposition_dirty = False
        self._imposition_cancel_requested = False
        self._imposition_composing = True
        self._imposition_compose_doc = doc
        # ⚠️ **连"这次是哪张目录/哪份记录/哪份快照"一起记下**：合成在后台跑，期间
        #    用户可能切到同一步骤的另一个拼版节点去了——收尾时若现查当前节点，会把
        #    记录与确认写进**别人**的目录/侧车文件（成品落点也就跟着错了）。
        self._imposition_compose_out_dir = out_dir
        self._imposition_compose_sigs_path = self._composed_sigs_path()
        self._imposition_compose_doc_path = self.store.imposition_doc_path(
            self.task_id, **self._imposition_scope()
        )
        # ⚠️ 记的是**这次合成所用快照**对应的文档 mtime，而不是收尾那一刻的实时
        #    mtime：合成跑着用户又改一版时，文档 mtime 会往前跳，拿它当基准会把
        #    已经写好的前几页误判成"没写成功"→ 再排一轮重写（用户 2026-10-18 实测：
        #    先重存了 77 页、紧接着又重存 8 页，那一轮白跑还让他等更久）。
        try:
            self._imposition_compose_doc_mtime = (
                self._imposition_compose_doc_path.stat().st_mtime
            )
        except OSError:
            self._imposition_compose_doc_mtime = None
        self._imposition_composed_pages = list(order)
        self._imposition_written_pages = set()
        # 流程条上的进度贴给**这一轮真正在写产物**的那个节点（详见
        # ``_sync_imposition_compose_bar``：合成跑着时用户可能切节点）
        self._imposition_compose_node = self.node_of_stage("imposition")

        # 开跑就把"0/共几页"写上屏：第一页要 2s 左右才回进度，先让用户看到
        # "后台确实在跑、总共多少页"，否则点了开始拼版会有一段没任何反馈的静默。
        # ⚠️ ``order`` 为空（这轮只是清扫、没有页要写）时不显示：挂一条
        #    "0/0" 的进度纯属噪音。
        if order:
            self._set_imposition_compose_progress(0, len(order))

        if compose_service_enabled():
            # ---- 子进程服务（默认；2026-12-17 用户：拼版不要影响前端渲染）----
            # PIL 缩放/编码攥 GIL，进程内线程会让 GUI 主线程抢不到执行权，
            # 切步骤/建列表全在卡。合成整体挪进独立常驻子进程（GIL 隔离），
            # 信号口径与线程 worker 完全一致，下面这套状态机原样复用。
            process = self._ensure_imposition_compose_process()
            self._imposition_compose_worker = process
            process.start(doc, str(out_dir), only=only, background=WHITE_BACKGROUND)
            return

        from desktop.workers import ImpositionComposeWorker, connect_queued

        def _make_worker():
            # 成品后缀随**该页源图**走（用户 2026-10-17）：输入 png 出 png、
            # 输入 jpg 出 jpg（同一目录里两种后缀可以并存）
            worker = ImpositionComposeWorker(
                doc, out_dir, suffix_for=page_product_suffix, only=only,
                background=WHITE_BACKGROUND,
            )
            # 记下本轮 worker：终止按钮据此调 ``cancel()``（跨线程只置一个
            # Python 标记，compose_doc 每页开始前查一次）
            self._imposition_compose_worker = worker
            return worker

        def _wire(worker, thread):
            """接线；只认**当前这一轮**的 worker（切任务/被终止后旧信号忽略）。"""
            def guarded(method):
                def forward(*args):
                    if self._imposition_compose_worker is worker:
                        method(*args)
                return forward

            return (
                connect_queued(
                    self, worker.finished,
                    guarded(self._on_imposition_composed), thread,
                ),
                connect_queued(
                    self, worker.failed,
                    guarded(self._on_imposition_compose_failed), thread,
                ),
                connect_queued(
                    self, worker.page_written,
                    guarded(self._on_imposition_page_written), thread,
                ),
                connect_queued(
                    self, worker.page_progress,
                    guarded(self._on_imposition_page_progress), thread,
                ),
                worker.finished.connect(thread.quit),
                worker.failed.connect(thread.quit),
            )

        self.run_worker(_make_worker, _wire)

    def cancel_imposition_compose(self) -> None:
        """终止正在进行的后台拼版合成（右栏进度条右侧的图标按钮）。

        子进程模式（默认）：kill 合成服务——已写出的页是**原子落盘**、签名也
        逐页记下了，下次只补剩下没合成的页；进程内线程模式（自测）：置取消
        标记 → ``worker.cancel()``，当前页做完就停。两种模式收尾统一走
        ``_on_imposition_composed``：那边看到取消标记就不再自动补轮。
        """
        if not getattr(self, "_imposition_composing", False):
            return
        if getattr(self, "_imposition_cancel_requested", False):
            return
        self._imposition_cancel_requested = True
        # 还没起跑的那一轮排期也作废（否则 worker 停下后防抖又会起一轮）
        timer = getattr(self, "_imposition_timer", None)
        if timer is not None:
            timer.stop()
        self._imposition_dirty = False
        worker = getattr(self, "_imposition_compose_worker", None)
        cancel = getattr(worker, "cancel", None)
        if callable(cancel):
            try:
                cancel()
            except Exception:  # noqa: BLE001 - 终止尽力而为
                pass
        self.log_view.append("已请求终止拼版合成（已写页保留，未写页下次补上）…")
        # 状态行改「正在终止」并立即收起终止按钮（防连点）；进度条等
        # worker 收尾时由 _clear_imposition_compose_progress 清
        self._sync_imposition_status()

    def _on_imposition_page_progress(self, done: int, total: int) -> None:
        """后台每处理完一页：刷新流程条 + 右栏底部进度条（主线程槽）。"""
        self._set_imposition_compose_progress(done, total)

    def _set_imposition_compose_progress(self, done: int, total: int) -> None:
        """把"后台合成到第几页"写上屏——**只动显示**，不碰渲染与合成。

        两个落点（用户 2026-12-12：跟「图片去底色」一样）：

        - **顶部流程条**那个拼版节点：「执行中 · 37/105」+ 主色实心圆
          （``_sync_imposition_compose_bar``）；
        - **右栏底部那根细进度条**（``_sync_imposition_status``）——与
          去底色执行时用的是**同一个** ``stage_progress`` 控件，所以"进度条在
          右栏底部"这件事只有一份实现。

        ⚠️ 这是纯旁路显示：合成本身仍在 worker 线程里跑，写这几下不重排、不重新
           合成、也不动缩略图队列——用户能一边看进度一边翻页/拖版面。
        ⚠️ 「生成PDF」前那段等待额外把页数写进**状态行**：那段路执行权还在
           ``run_stage`` 手里、按钮已置灰，用户能看的只有状态行。
        """
        self._imposition_compose_progress = (int(done), int(total))
        self._sync_imposition_compose_bar()
        self._sync_imposition_status()
        owner = getattr(self, "_imposition_wait_owner", None)
        if owner is not None and owner == self.task_id:
            self._set_stage_status(
                f"正在合成最新拼版页 {int(done)}/{int(total)}…（界面不阻塞）"
            )

    def _clear_imposition_compose_progress(self) -> None:
        """收起合成进度（整轮收尾 / 失败 / 切任务）。

        ⚠️ 只在**真的没有下一轮**时调：``_on_imposition_composed`` 里若
           ``_imposition_dirty`` 还有改动，紧接着会补一轮，这时收起再显示只是
           白闪一下。
        """
        self._imposition_compose_progress = None
        self._imposition_compose_node = None
        self._sync_imposition_compose_bar()
        self._sync_imposition_status()

    def _on_imposition_page_written(self, index: int, signature: str) -> None:
        """后台**每写完一页**就落该页签名：整轮被关程序/崩溃打断也不丢。

        为什么必须逐页写（用户 2026-12-03「很早拼过的页这次又全量重算」）：
        原来只在整轮 ``finished`` 时统一记签名，而整本合成要几十秒、又常被
        关程序/崩溃打断——一次都没记上，下次改一页就又把整本判成过期。
        """
        sigs_path = getattr(self, "_imposition_compose_sigs_path", None)
        if sigs_path is None:
            return
        self._imposition_written_pages.add(int(index))
        sigs = self._composed_sigs(Path(sigs_path))
        if sigs.get(int(index)) == signature:
            return
        sigs[int(index)] = signature
        _write_composed_sigs(Path(sigs_path), sigs)

    def _record_composed_pages(self) -> None:
        """合成收尾：记下"这次重存了哪几页"、更新签名、通知第四步。

        - **签名**（``_imposition_page_sigs``）：下次只重合成又变了的那几页；
        - **记录**：日志写明重存了哪几页（用户 2026-10-18："那张图片变更，就重新
          存储哪个图片，同时通知下一步要变更的图片"）；
        - **通知下游**：只刷那几页在第四步的条目（见 ``_refresh_print_source``）。

        ⚠️ 每页再核一次"成品确实比版面文档新"才记签名：写盘失败/进程被杀的那页
        不记 —— 下次它还会被算成过期而重试（自愈），不会悄悄留着旧图。
        """
        sigs_path = getattr(self, "_imposition_compose_sigs_path", None)
        out_dir = getattr(self, "_imposition_compose_out_dir", None)
        pages = (self._imposition_compose_doc or {}).get("pages") or []
        written = set(getattr(self, "_imposition_written_pages", None) or ())
        indexes = [
            index for index in (getattr(self, "_imposition_composed_pages", None) or [])
            if index in written
        ]
        self._imposition_composed_pages = []
        self._imposition_written_pages = set()
        if not indexes or sigs_path is None or out_dir is None:
            return
        try:
            doc_mtime = getattr(self, "_imposition_compose_doc_mtime", None)
        except AttributeError:
            doc_mtime = None
        from desktop.components.imposition.page_thumb import page_signature
        from desktop.services.imposition import product_path

        sigs = self._composed_sigs(sigs_path)
        changed: list[int] = []
        for index in indexes:
            if not 0 <= index < len(pages):
                continue
            page = pages[index]
            if doc_mtime is not None:
                try:
                    if product_path(out_dir, index, page).stat().st_mtime < doc_mtime:
                        continue  # 这一页这次没写成功 → 不记签名，下轮重试
                except OSError:
                    continue
            sigs[index] = page_signature(page) or ""
            changed.append(index)
        if not changed:
            return
        _write_composed_sigs(Path(sigs_path), sigs)
        labels = "、".join(f"第 {i + 1} 页" for i in changed[:6])
        if len(changed) > 6:
            labels += f" 等 {len(changed)} 页"
        self.log_view.append(
            f"拼版成品已重存 {len(changed)} 页（{labels}），"
            "这几张图在第四步会按当前排版参数重新排版。"
        )
        self._refresh_print_source([
            str(product_path(out_dir, index, pages[index])) for index in changed
        ])

    def _on_imposition_composed(self, _out_dir: str, _count: int) -> None:
        """后台合成完成（主线程）：解除忙标记，记签名/通知下游，必要时补一轮。"""
        self._imposition_composing = False
        self._imposition_compose_worker = None
        # 这一轮已结束：终止按钮立刻收起（有补轮的话下一轮开跑会再亮）
        self._sync_imposition_stop_button()
        cancelled = bool(getattr(self, "_imposition_cancel_requested", False))
        self._record_composed_pages()
        if cancelled:
            # 用户点过终止：不自动补轮（防抖定时器也停掉），回到默认状态
            self._imposition_cancel_requested = False
            self._imposition_dirty = False
            timer = getattr(self, "_imposition_timer", None)
            if timer is not None:
                timer.stop()
            self.log_view.append(
                "拼版合成已终止；未合成的页下次改动版面时会继续补上。"
            )
            self._clear_imposition_compose_progress()
            self._refresh_print_source()
            return
        if self._imposition_dirty:
            # 间隔显式给（让路路径改过它，见 _schedule_imposition_compose）
            self._imposition_timer.start(COMPOSE_DEBOUNCE_MS)
            return
        self._clear_imposition_compose_progress()
        self._refresh_print_source()

    def _on_imposition_compose_failed(self, message: str) -> None:
        self._imposition_composing = False
        self._imposition_compose_worker = None
        self._imposition_cancel_requested = False
        self._clear_imposition_compose_progress()
        self.log_view.append(f"拼版合成失败：{message}")
        self._toast("error", "拼版合成失败", message)

    def _imposition_products_fresh(self) -> bool:
        """stages/imposition 的成品是否已覆盖**落盘版面**（页数 + 逐页签名，不解码）。

        「点生成PDF先同步合成」的**快路径判据**（2026-10-12，用户报障
        「点生成PDF后界面立刻冻结」）：用便宜的磁盘事实回答"还要不要合成"，
        避免每次点击都全量重合成——

        - **页数**：``NNNN.png`` 的个数 == 文档页数（compose_doc 收尾会清掉
          多余编号；页数不符 = 有增删还没合出来）；
        - **逐页内容签名**（:meth:`_stale_imposition_pages`）：rect/rotation +
          每张源图的 (大小, mtime)，持久在侧车文件里；外加成品文件在不在、
          是不是当前口径的**白底**。

        ⚠️ 2026-12-16 起**不再比较整批 mtime**（旧判据"最旧成品 mtime ≥ 文档
        mtime"退役）：签名严格覆盖"版面改过没有"；而整批 mtime 有两类误伤
        （用户 2026-12-16 报「每次生成PDF都整本重合成 121 页」）——
        1. 文档被**原样重存**（内容没变、mtime 新了）→ 整本判旧、整本重算；
        2. 增量轮只重写过期的几页，其余成品保持旧 mtime → 永远追不上文档，
           「生成PDF」前的增量路线根本走不通。
        ⚠️ 只回答**磁盘**问题，刻意不看 `_imposition_dirty` /
        `_imposition_composing` 这两个内存态：跨会话的陈旧（上次编辑后进程
        被杀、防抖合成没跑成——那页签名没记上）只有磁盘对比能兜住——快路径
        靠它兜底，后续改动别把"无条件全量合成"加回来。
        """
        if not self.task_id:
            return True
        pages = self._imposition_pages()
        if not pages:
            return True
        out_dir = self._imposition_output_dir()
        if not out_dir.is_dir():
            return False
        products = [
            entry for entry in out_dir.iterdir() if is_product_file(entry)
        ]
        if len(products) != len(pages):
            return False
        # ⚠️ 比对的是**本节点**的版面文档派生的逐页签名（B 方案）：比错了
        #    节点会让"成品是否最新"永远说不准（一个节点改版面、另一个节点
        #    误判新鲜）。签名含每张源图的指纹——源图被上游重跑覆盖（用户
        #    2026-11-04「检查所有的步骤」）也逃不掉。
        return not self._stale_imposition_pages()

    def _compose_imposition_now(self) -> None:
        """点「生成PDF」前保证 stages/imposition 是**最新版面**。

        2026-10-12 改造（用户报障「点生成PDF后界面立刻冻结」，拼版生效时）：
        旧版在这里**无条件**把全部拼版页同步重合成一遍（加载原图→缩放→
        旋转→alpha 合成→整页 PNG 编码，全在 GUI 主线程），几百页的书每次
        点击都冻结几十秒——而绝大多数点击时版面根本没改过。现在分三层：

        1. **磁盘新鲜度快路径**（`_imposition_products_fresh`）：成品已覆盖
           落盘版面 → 一个字节都不碰，立即返回（常见情形，零开销）；
        2. 拼版未生效 → 直接返回（第四步根本不读拼版目录，合成了也白合；
           重新启用时 `_set_imposition_checked` 会重新调度合成）；
        3. 真要合成 → **后台线程**合成（复用 `_compose_imposition_async` 的
           单飞/补轮机制），主线程用 QEventLoop 等收敛——界面保持响应
           （能看日志、滚动界面），执行权仍在 run_stage 手里（按钮已置灰，
           不会重入）。等待期间状态行逐页显示"正在合成最新拼版页 37/105…"
           （用户 2026-12-12：整本一页 2s，只写"正在合成…"没法判断还要多久）。
           ⚠️ 2026-12-16 起**两段式**：先走**增量**（只补签名过期的那几页——
           常见情形就是用户刚拖的那一两页，几秒收敛；与拖版面的防抖那条同
           语义），收敛后按磁盘新鲜度复核，仍不新鲜才**整本重合成兜底**。
           保底语义与旧版 force_full 相同（磁盘一定与落盘版面一致），只是从
           "每次点击都全量"降级为"增量补不齐才全量"（用户 2026-12-16 报
           「每次生成PDF都整本重算 121 页」，整本一页 2s 就是干等几分钟）。

        ⚠️ 前置条件含 `imposition_has_pages()`：一页都没拼时没有版面可合成
        （真正的拦路在第四步：列表为空 → 点「生成PDF」会明确提示去拼版）。
        ⚠️ 等待期间用户再改版面：`_on_imposition_composed` 的补轮机制会再排
        一轮，本循环等到"无在飞、无待合成"才放行；等待期间切走任务则立即
        放手（磁盘与内存状态由 `_reset_imposition_state` 复位）。
        ⚠️ 合成失败不拦住后续（与旧版同口径）：`_on_imposition_compose_failed`
        会弹 toast，这里把"PDF 按现有成品继续"说进日志。
        """
        if not self.task_id or not self.imposition_has_pages():
            return
        if not self.imposition_effective():
            return
        if self._imposition_products_fresh():
            self._imposition_dirty = False
            return
        owner_task = self.task_id
        # 等的时候状态行归这段等待所有：逐页把"合成到第几页"写进去（用户
        # 2026-12-12：整本 105 页一页 2s，光写"正在合成…"要干等几分钟）。
        self._imposition_wait_owner = owner_task
        self.log_view.append(
            "拼版版面有更新：正在后台合成（界面不阻塞），完成后继续生成PDF…"
        )
        try:
            self._set_stage_status("正在合成最新拼版页…")
        except Exception:  # noqa: BLE001 - 状态行只是提示，不该拖垮流程
            pass
        timer = getattr(self, "_imposition_timer", None)
        if timer is not None:
            # 防抖别再插队：改动已落盘，直接走单飞的异步合成
            timer.stop()
        from PySide6.QtCore import QEventLoop, QTimer

        # 兜底：后台合成若因任何原因不返回，等待循环会**永远转下去**——
        # 主线程在转（心跳/探活/定时器都正常），执行权却卡在 run_stage 手里、
        # 按钮已置灰，用户看到的就是"点什么都没反应，日志一个字没有"。
        # 到点就放手（见 PRINT_WAIT_TIMEOUT_MS 的说明）。整段等待共用一个
        # 时限：增量轮快、全量兜底轮也吃同一张表，不叠加。
        deadline = QTimer(cast(QWidget, self))
        deadline.setSingleShot(True)
        timed_out = {"yes": False}

        def _give_up() -> None:
            timed_out["yes"] = True
            try:
                from utils.crash_log import dump_stacks, log

                log(f"[imposition] 等后台合成超过 {PRINT_WAIT_TIMEOUT_MS}ms 仍未收敛"
                    f"（在飞={self._imposition_composing}"
                    f", 待合成={self._imposition_dirty}）→ 不再等，按现有成品继续")
                dump_stacks("[imposition] 等合成超时的线程栈")
            except Exception:  # noqa: BLE001 - 取证不该影响放行
                pass
            loop = getattr(self, "_imposition_wait_loop", None)
            if loop is not None:
                loop.quit()

        deadline.timeout.connect(_give_up)
        deadline.start(PRINT_WAIT_TIMEOUT_MS)

        def _wait_round(force_full: bool) -> None:
            """起一轮合成并等它收敛（QEventLoop 不冻结界面；见方法 docstring 3）。"""
            loop = QEventLoop()
            self._imposition_wait_loop = loop
            poll = QTimer(cast(QWidget, self))
            poll.setInterval(PRINT_WAIT_POLL_MS)

            def _settled() -> None:
                """收敛判据：没有在飞合成、没有待合成的改动（或任务已切走）。"""
                if timed_out["yes"] or self.task_id != owner_task or (
                    not self._imposition_composing and not self._imposition_dirty
                ):
                    loop.quit()

            poll.timeout.connect(_settled)
            poll.start()
            try:
                self._compose_imposition_async(force_full=force_full)
                # ⚠️ 事件循环里界面照常收事件（这正是"不冻结"的实现方式）；
                #    期间用户改版面 → 补轮机制再排合成 → 下一轮收敛才放行。
                loop.exec()
            finally:
                poll.stop()
                self._imposition_wait_loop = None

        try:
            # 两段式：第一段增量补齐（绝大多数点击走这里，只合真正过期的几页）；
            # 复核仍不新鲜（签名侧车失真等异常）才第二段整本重合成兜底——
            # 保底语义与旧版 force_full 一致。
            for _attempt in range(2):
                if timed_out["yes"] or self.task_id != owner_task:
                    break
                if self._imposition_products_fresh():
                    break
                _wait_round(force_full=_attempt > 0)
        finally:
            deadline.stop()
            # 等待结束（含超时/切任务）：状态行不再归这段等待所有
            self._imposition_wait_owner = None
        if self.task_id != owner_task:
            # 等待期间切了任务：内存态已被 _reset_imposition_state 复位，
            # 旧任务的合成自会收尾，这里什么都不补。
            return
        self._imposition_dirty = False
        if timed_out["yes"]:
            self.log_view.append(
                f"⚠️ 后台合成等待超时（{max(1, PRINT_WAIT_TIMEOUT_MS // 1000)} 秒）仍未完成，"
                "不再等：PDF 按现有成品继续（线程栈已写进 logs/crash.log）。"
            )
            self._toast("warning", "拼版合成超时",
                        "已按现有成品继续生成 PDF，详见日志")
        elif not self._imposition_products_fresh():
            self.log_view.append("⚠️ 拼版合成未完成，PDF 将按现有成品页继续。")
