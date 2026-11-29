# -*- coding: utf-8 -*-
"""print 预览 Mixin：**缩略图与排序**。

缩略图路径/批量加载/条目排序缓存同步。（从 ``print_preview.py`` 拆出，2026-10-07；方法体逐字未改）。
"""
from __future__ import annotations

from pathlib import Path
from typing import cast
from PySide6.QtCore import Qt
from desktop.workers import ImageListWorker
from desktop.services.imposition import page_label
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._host import PrintPreviewHost
else:
    PrintPreviewHost = object


class PrintThumbsMixin(PrintPreviewHost):
    """缩略图路径/批量加载/条目排序缓存同步。"""

    @staticmethod
    def _page_label(row: int) -> str:
        """缩略图下方的页码文字 = **列表当前位置**（「第1页」「第12页」）。

        ⚠️ 不能用条目的 ``label``（= 源文件名）：那是**取图时**的名字，删除/
        拖动之后它跟 PDF 的页序就对不上了（用户 2026-11-01 报「删除当前图片
        后剩下的页面页码没有重新排序」）。页码只在视觉顺序里成立，所以由行号
        算；异步缩略图到达、拖动重排、删除之后都要按行重写一遍。

        用户 2026-11-02：写法与「图片拼版」/「管理图片」统一；
        2026-11-29 起统一成阿拉伯数字页码（``services.imposition.page_label``
        是唯一来源）。
        """
        return page_label(row)

    def _thumb_path_for(self, entry: dict) -> Path:
        """条目缩略图来源：条目自带 thumb → provider → 条目图片本身。"""
        spec = entry.get("thumb")
        if isinstance(spec, dict) and spec.get("path"):
            return Path(spec["path"])
        if spec:
            # thumb 合法形态是 dict（已处理）或路径类（str/Path）
            return Path(cast("str | Path", spec))
        file_text = str(entry["file"])
        if self._thumb_provider is not None:
            try:
                provided = self._thumb_provider(file_text)
            except Exception:
                provided = None
            if isinstance(provided, dict) and provided.get("path"):
                return Path(provided["path"])
            if provided:
                return Path(cast("str | Path", provided))
        return Path(file_text)


    def _load_page_thumbs(self) -> None:
        """加载左侧缩略图（缩放解码 = 现算小图，不落盘）。

        名字带 page 是为了与 ThumbsMixin 的 ``_load_thumbs(strip, paths)``
        区分——后者签名不同，两者互不覆盖。

        ⚠️ 走基类 ``_load_thumbs_chunked`` 分批：页面多时一次性解码会把
        一个核打满（风扇起转），分批后首批立刻可见、其余按间隙补齐。

        ⚠️⚠️ **路径解析也必须跟着窗口走**（2026-11-21 用户报「任务 0032 进详情
        有些慢」）：旧实现先把**全部**条目的缩略图路径算好塞进 ``pending``，
        再交给分批装载——一本 343 页的书就是 343 次"查缓存文件在哪"（每页
        2 次 ``book_key``＋若干 ``stat``，实测 ~470ms），而真正要解码的只有
        视口那十几条。现在把解析挪进 ``make_worker``：分批装载**只对视口
        窗口**调 ``make_worker``（见 ``ThumbsMixin._dispatch_visible_thumbs``），
        于是解析次数 ≈ 可见条目数。与「检测/去底色」的查看器同一套口径。

        ⚠️ 分批派发的是**条目身份令牌**而不是下标：批次跑完之前用户可能已经
        删除/拖动过条目，行号会变（详见 :meth:`_apply_page_thumb`）。
        ⚠️ 路径要按**派发时刻的清单快照**解析（``pairs``），不能现读
        ``_entries_cache``：用户拖动后缓存顺序会变，现读会让"路径属于第 i 条"
        与"令牌属于第 i 条"错位，缩略图就贴到别的页上。
        """
        entries = self._entries_cache
        if not entries:
            return
        # 快照只拷引用（不碰文件系统）：路径留到真正派发那一拍再解析
        pairs = list(zip(self._entry_keys, entries))
        keys = [key for key, _ in pairs]
        edge = self._decode_edge(self.THUMB_EDGE)

        def path_at(index: int) -> Path:
            """第 ``index`` 条要解码的图。解析失败回落到条目自己的文件。

            ⚠️ 解析已经从 ``set_entries``（调用方栈里）挪进了**定时器槽**
            （分批装载），异常在这里抛出去就没人接了——一条坏路径不该让整条
            缩略图条停摆，回落原图与旧行为一致。
            """
            try:
                return self._thumb_path_for(pairs[index][1])
            except Exception:  # noqa: BLE001 - 单条解析失败不影响整条清单
                return Path(str(pairs[index][1].get("file") or ""))

        self._load_thumbs_chunked(
            len(pairs),
            make_worker=lambda start, end: ImageListWorker(
                [path_at(i) for i in range(start, min(end, len(pairs)))],
                edge=edge,
            ),
            sink=lambda index, image, _path, keys=keys: (
                self._apply_page_thumb(keys[index], image)
                if 0 <= index < len(keys) else None
            ),
            strip=self.strip,
        )

    def refresh_paths(self, paths) -> None:
        """**只重解这几张**待打印图的缩略图 + 当前页显示（不整列重建）。

        上游（图片拼版）重存了某几页成品后会点名告诉这里"哪几张变了"（用户
        2026-10-18：「那张图片变更……同时通知下一步要变更的图片」）。整列
        ``set_entries`` 会把列表清空重建、把当前页翻回第一页，而这里只动那几条
        （按**条目身份令牌**回填，行号变了也不会写错行，见 ``_apply_page_thumb``）。

        当前显示的就是其中一张时，顺带按新文件重载右侧（版面/效果/原图三种
        模式都走 ``_load_display``）。
        """
        wanted = {str(path) for path in paths or ()}
        if not wanted or not self._entries_cache:
            return
        pending = [
            (row, key, self._thumb_path_for(entry))
            for row, (key, entry) in enumerate(
                zip(self._entry_keys, self._entries_cache)
            )
            if str(entry.get("file")) in wanted
        ]
        if pending:
            keys = [key for _, key, _ in pending]
            # 子集加载：可见性要按**真实行号**判（否则会把看不见的行也解掉）
            rows = [row for row, _, _ in pending]
            edge = self._decode_edge(self.THUMB_EDGE)
            # ⚠️ 子集刷新用 ``_load_thumbs_subset``（不动整条清单的窗口装载）：
            #    上游每次只改几张，拿子集去走"重新装载"会把其余行后续的滚动
            #    加载一并作废。
            self._load_thumbs_subset(
                len(pending),
                make_worker=lambda start, end: ImageListWorker(
                    [path for _, _, path in pending[start:end]], edge=edge
                ),
                sink=lambda index, image, _path, keys=keys: (
                    self._apply_page_thumb(keys[index], image)
                    if 0 <= index < len(keys) else None
                ),
                strip=self.strip,
                row_map=rows,
            )
        index = self._current_index()
        if 0 <= index < len(self._entries_cache) and str(
            self._entries_cache[index].get("file")
        ) in wanted:
            self._load_display()  # 正看着的那张被换掉了：按新文件重画


    def _apply_page_thumb(self, key, image) -> None:
        """某条目的缩略图就绪：**按身份**找回它当前所在的行再落值。

        ⚠️ 这里绝不能用"派发时的下标"。缩略图是分批异步装的（首批 10 张，
        之后每批 12 张、首轮还要等 2s），一本几百页的书尾部要好几秒才补齐；
        这期间用户删掉/拖动了条目，行号就整体前移了——按旧下标写会把
        「别的页的图 + 别的页的标签 + 别的页的路径」一并刷到这一行上。后果
        不只是看着乱：用户照着缩略图删页，删掉的是**数据层那一条**，跟屏幕
        上看到的页不是同一张（2026-09-23 用户报「缩略图跟真实图片映射乱了，
        我就删除了某些页」）。条目已被删除（令牌找不到）时直接丢弃。
        """
        try:
            row = self._entry_keys.index(key)
        except ValueError:
            return
        entry = self._entries_cache[row]
        self.strip.set_item_icon(
            row, image, str(entry["file"]), self._page_label(row)
        )


    def _on_strip_order_changed(self) -> None:
        self._sync_cache_order()
        self._emit_order_changed()


    def _sync_cache_order(self) -> None:
        """按当前视觉顺序重排富条目缓存，并重分配条目索引。"""
        order = []
        for row in range(self.strip.count()):
            index = self.strip.item(row).data(Qt.ItemDataRole.UserRole + 1)
            if index is not None and 0 <= index < len(self._entries_cache):
                order.append(int(index))
        # 删除后 order 会短于缓存——这正是"去掉被删条目"的效果，不能拦
        keys = self._entry_keys
        if len(keys) != len(self._entries_cache):
            # 正常不会走到（两个表只在 set_entries / 本方法里成对重建）；
            # 真错位也只重建令牌，绝不让 IndexError 把同步链路打断
            keys = [object() for _ in self._entries_cache]
        self._entries_cache = [self._entries_cache[i] for i in order]
        # 身份令牌必须与条目**同步换序**：_apply_page_thumb 靠它找回条目
        # 当前所在的行号，两者一旦错位就会把缩略图写到别的页上
        self._entry_keys = [keys[i] for i in order]
        for row in range(self.strip.count()):
            item = self.strip.item(row)
            item.setData(Qt.ItemDataRole.UserRole + 1, row)
            # 页码跟着**新的行号**走（删除/拖动之后剩下的页要重新排序）
            label = self._page_label(row)
            if item.text() != label:
                item.setText(label)


    def _emit_order_changed(self) -> None:
        if self._entries_cache:
            self.order_changed.emit()
