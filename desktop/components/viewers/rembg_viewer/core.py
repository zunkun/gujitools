# -*- coding: utf-8 -*-
"""``RembgPreviewWidget``：**装配点 + 基座 + 展示主路径**。

从 ``rembg_viewer.py`` 拆出（2026-10-07）。本文件放类头（信号/类属性）、
``__init__``、源切换与当前页展示、宿主协议（``_zoom_*``）；条目构建与缩略图
缓存在兄弟模块的 Mixin 里。方法体逐字未改。
"""
from __future__ import annotations

from pathlib import Path
from PySide6.QtCore import QSize, Signal
from PySide6.QtGui import QImageReader
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget
from qfluentwidgets import CaptionLabel
from desktop.workers import PreviewWorker, connect_queued
from desktop.components.page_nav import PageNav, bind_strip_navigation
from desktop.components.viewers.image_view import ImageView
from desktop.components.viewers.image_zoom_dialog import ZoomPopupMixin, ZoomTarget
from desktop.components.viewers.thumb_strip import ThumbStrip
from desktop.components.viewers.thumbs_loader import ThumbsMixin
from desktop.ui.widgets import SegmentedToggle

from .entries import EntriesMixin
from .thumbs import ThumbsCacheMixin


class RembgPreviewWidget(
    EntriesMixin,
    ThumbsCacheMixin,
    QWidget,
    ThumbsMixin,
    ZoomPopupMixin,
):
    """去底色预览：左侧输出条目列表 + 右侧单视图（去底色结果 / 原图切换）。"""

    current_changed = Signal(int, str)
    #: 编辑器在放大弹窗里覆盖了某个文件 ``image_saved(path, edited)``：
    #: 宿主据此刷新尺寸记录/缩略图/各处显示（真实文件才可能发出）
    image_saved = Signal(str, object)

    def __init__(
        self,
        empty_hint: str = "暂无图片",
        image_editable: bool = True,
        parent=None,
    ):
        """构建缩略图条与「去底色结果 / 原图」切换行，默认显示去底色结果。

        ``image_editable``：**是否可以编辑图片**（对外接口参数，2026-10-09
        用户）。False 时本控件只许预览——预览区右键不给「编辑图片」、放大
        弹窗不给「编辑」按钮（图片去底色阶段两处入口都传 False）。
        """
        super().__init__(parent)
        self._init_thumbs()
        self._paths: list[Path] = []
        self._entries: list[dict] = []  # [{label, path, box}]; box=None 表示整页规则
        self._rembg_dir: Path | None = None
        #: 实时调整的草稿目录（见 set_images 的 preview_dir；优先级高于正式成品）
        self._preview_dir: Path | None = None
        self._boxes_provider = None  # (path_text) -> list[检测框]
        self._border_provider = None  # () -> border
        self._single_column_book = False  # 整本书是否单栏书（见 set_images）
        self._page_width_provider = None  # (path_text) -> 页宽像素
        self._side_for = None  # (path_text) -> 用户指定左右
        self._thumb_provider = None  # (path_text) -> Path | None
        #: 宿主渲好的**整页缓存小图**：真实图路径 → 缓存路径。优先级高于
        #: ``_thumb_provider``（见 :meth:`set_cached_thumbs`）。
        self._cached_thumbs: dict[str, str] = {}
        self._mode = "result"  # result / original
        self._load_token = None  # 请求令牌：仅最新一次加载生效
        #: 大图**当前上屏的是哪份像素**：``(源路径, mtime_ns, 大小, 区域指纹, 形态)``。
        #: 与请求的这组值相等 ⇒ 屏幕上已经就是它，不必再解码一次（再解一次就是
        #: 用户看到的"切张图，图闪一下"）。见 :meth:`_identity_of`。
        self._display_identity: tuple | None = None
        #: 在飞那一单的上屏身份 + 说明行文案（解码回来时落地）
        self._pending_identity: tuple | None = None
        self._pending_caption: str | None = None
        #: 是否有一单已经在解（同一份像素不重复解码：换页 + 参数回填会各叫一次
        #: ``_load_display``，两次都真去解就是"点一下缩略图渲两遍"）
        self._load_inflight = False
        #: 离开步骤时被 :meth:`release_buffers` 清过位图（回来整条重装）
        self._buffers_released = False
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        left_col = QVBoxLayout()
        self.strip = ThumbStrip()
        self.strip.current_path_changed.connect(self._select_image)
        left_col.addWidget(self.strip, 1)
        layout.addLayout(left_col)

        right = QVBoxLayout()
        toggle_row = QHBoxLayout()
        self.toggle = SegmentedToggle(
            [("result", "去底色结果"), ("original", "原图")]
        )
        self.toggle.current_changed.connect(self._set_mode)
        toggle_row.addWidget(self.toggle)
        toggle_row.addStretch()
        right.addLayout(toggle_row)
        self.toggle_caption = CaptionLabel("")
        right.addWidget(self.toggle_caption)
        self.view = ImageView(empty_hint, zoomable=True)
        # 去底色成品是**透明底**，与浅色画布几乎同色：给大图勾一圈虚线，
        # 用户才看得出页面边界（用户 2026-10-23）。
        self.view.set_edge_dashed(True)
        right.addWidget(self.view, 1)
        # 右下角「上一页 / 下一页」：与图片拼版同一个 PageNav 组件
        nav_row = QHBoxLayout()
        nav_row.setContentsMargins(0, 0, 0, 0)
        nav_row.addStretch(1)
        self.page_nav = PageNav()
        nav_row.addWidget(self.page_nav)
        right.addLayout(nav_row)
        layout.addLayout(right, 1)
        bind_strip_navigation(
            self.page_nav, self.strip, lambda: len(self._entries)
        )
        # 双击大图 → 图片预览弹窗（与主预览同一份区域规则，见 _resolve_source）
        self._init_zoom_popup(self.view, editable=image_editable)
        self._sync_toggle(False)


    # ------------------------------------------------------------------ API
    def set_images(
        self,
        paths: list[Path | str],
        rembg_dir: Path | None,
        boxes_provider=None,
        border_provider=None,
        thumb_provider=None,
        single_column_book: bool = False,
        page_width_provider=None,
        side_for=None,
        force: bool = False,
        preview_dir: Path | None = None,
    ) -> None:
        """设置图片清单与去底色目录，重建输出条目并加载显示。

        ``paths`` 为源图，元素允许是 ``str``（统一转 ``Path``，同
        :meth:`desktop.components.viewers.ImageViewerWidget.set_images`）；
        ``rembg_dir`` 为去底色结果目录（存在才显示结果）；
        各 provider 给出检测框 / 边距 / 缩略图来源。

        ``preview_dir``：**实时调整的草稿目录**。里面的同名文件优先级高于
        ``rembg_dir`` 的正式成品。宿只在**本步还没跑成功过**时传它（那段
        时间下游本来就没有输入）；跑成功过之后单张调整直接覆盖正式成品，
        草稿目录退休（见 ``store.rembg_preview_dir`` / ``page_preview``）。

        ``single_column_book``＋``page_width_provider``：整本书是否已判定为
        **单栏书**（``utils.book_layout``）。为真时「单个宽框」的半幅页要按
        整幅走（不拆 ``-l``/``-r``）——**必须与提交派生用同一个判据**，
        否则预览显示 ``0007-l``、成品却是 ``0007.png``。

        ``side_for``：``(path) -> "left"|"right"|None``，用户在**半幅页**上指定
        的左右。给了指定就不做单栏归一化（那是在说"这页其实是某一边"）。

        ``force``：清单与参数都没变时也把条目**整条重装**（重解缩略图、按最新
        参数重合成）——上游产物被同名覆盖后条目图标会一直停在旧图上，由宿主按
        "内容指纹变了没有"（``desktop.utils.files.dir_content_signature``）
        决定要不要传（不是每次刷新都强制）。
        """
        self._boxes_provider = boxes_provider  # (path_text) -> list[检测框]
        self._border_provider = border_provider  # () -> border
        # ⚠️ 按整本判定的入参：由宿主**一次性**算好后传进来（不要在逐页
        #    循环里现算 profile/读尺寸，那是 O(n²)）。
        self._single_column_book = bool(single_column_book)
        self._page_width_provider = page_width_provider  # (path_text) -> 页宽
        self._side_for = side_for  # (path_text) -> "left"/"right"/None
        self._border_mm = None
        self._thumb_provider = thumb_provider
        self._rembg_dir = rembg_dir
        self._preview_dir = Path(preview_dir) if preview_dir else None
        resolved = [Path(p) for p in paths]
        paths_changed = resolved != self._paths
        self._paths = resolved
        # 释放过就整条重装（force_strip）：否则条目 icon 停在占位图、
        # 大图停在空白（清单没变的常规刷新本来就该早退）。
        released, self._buffers_released = self._buffers_released, False
        self._rebuild_entries(force_strip=paths_changed or force or released)
        if not self._entries:
            self._clear_display("暂无图片")
            self.toggle_caption.setText("")
            return
        if paths_changed or self.strip.currentRow() < 0:
            self._select_entry(0)
        else:
            self._load_display()  # 检测框/参数可能已更新，按最新区域重载


    def refresh_display(self) -> None:
        """检测框/边距变化后，重建输出条目并按新区域重新加载。"""
        self._rebuild_entries()
        self._load_display()

    def release_buffers(self) -> None:
        """离开本步骤：丢掉大图与整条缩略图位图（条目/当前行原地保留）。

        去底色的缩略图是**现场合成**的（源图 + 效果），比普通缩略图更贵；
        这些位图离开后没人用，回来由 ``set_images`` 按释放标记整条重装。
        """
        self._buffers_released = True
        self._clear_display("")
        self.strip.release_icons()

    def restore_buffers(self) -> None:
        """回来：按内存里的清单整条重装（图标 + 当前页大图）。"""
        if not self._buffers_released:
            return
        self._buffers_released = False
        self._rebuild_entries(force_strip=True)
        self._load_display()


    def navigate(self, forward: bool) -> None:
        """方向键翻页（详情页 ←/→ 调用；联动预览刷新，见 ThumbStrip.navigate）。"""
        self.strip.navigate(forward)


    def current_entry_path(self) -> str | None:
        """当前选中条目的源图路径（无条目时为 None）。"""
        entry = self._current_entry()
        return entry["path"] if entry else None

    def current_display_path(self) -> str | None:
        """当前**大图正在显示**的文件：结果态给结果图，原图态给源图。

        「编辑 → 下载/打印图片」按用户此刻看到的形态取图（``_resolve_source``
        与主预览共用同一份判定，不另写一套）。
        """
        entry = self._current_entry()
        if not entry:
            return None
        source, _effect, _has_result, _error = self._resolve_source(entry)
        return str(source) if source is not None else None


    def show_live_pending(self) -> None:
        """实时去底色正在计算：只在**下方说明行**给个反馈，**不动大图**。

        ⚠️ 算完宿主调 :meth:`refresh_display`：本步跑成功过时结果**就是**正式
        成品（覆盖同名页，下游同步可见），没跑过时才是草稿（``preview_dir``）。
        """
        self.toggle_caption.setText("正在按新参数去底色…")

    def show_live_failed(self, message: str) -> None:
        """实时去底色**放弃**了（超时/连续失败）：说明行换成原因。

        2026-11-30：实时链路有了兜底超时，超时后必须把"正在按新参数去底色…"
        换掉——否则页面永远停在"正在算"，用户以为程序死了。
        """
        self.toggle_caption.setText(message or "实时去底色失败")


    def _current_entry(self) -> dict | None:
        row = self.strip.currentRow()
        if 0 <= row < len(self._entries):
            return self._entries[row]
        return self._entries[0] if self._entries else None


    # ------------------------------------------------------------------ 加载
    def _select_image(self, index: int, _path: str) -> None:
        if not self._entries or index >= len(self._entries):
            return
        self.strip.setCurrentRow(index)
        # ⚠️ 顺序是"先回填参数、再加载大图"（用户 2026-12-12：切一张图中间那块
        #    闪一下）：宿主收到 ``current_changed`` 会把这一页自己的阈值偏移 /
        #    算法写回面板，这一步**不碰大图**；随后这里只加载一次。反过来（先
        #    ``_load_display`` 再发信号）就是同一张图渲两遍的旧写法。
        self.current_changed.emit(index, self._entries[index]["path"])
        self._load_display()


    def _select_entry(self, index: int) -> None:
        if not self._entries or index >= len(self._entries):
            return
        self.strip.setCurrentRow(index)
        self._load_display()


    def _set_mode(self, mode: str) -> None:
        """用户切换显示形态（分段开关回调，仅在点击时到达）。"""
        if self._mode != mode:
            self._mode = mode
            self.close_zoom_popup()  # 弹窗里那页是切换前的形态
            self._load_display()


    def _identity_of(self, source, effect) -> tuple:
        """一份**上屏身份**：源文件 + 它的时间戳/大小 + 区域指纹 + 形态。

        用途只有一个——判断"屏幕上这张图是不是已经就是它"。文件被同名覆盖过
        （单页实时去底色、上游重跑）时间戳必变 ⇒ 该重载；只是切回来时一切没变
        ⇒ 直接复用屏幕上的像素，不重解码、更不清画布（那一刷就是用户看到的
        "切张图，中间那块闪一下"）。

        ⚠️ 不用 ``exists()``/``id()`` 这类当身份：前者分不清新旧内容，后者会被
        对象回收后复用（同一个 id 撞上不同像素）。
        """
        try:
            stat = Path(source).stat()
            stamp = (int(stat.st_mtime_ns), int(stat.st_size))
        except OSError:
            stamp = (0, 0)
        return (str(source), stamp[0], stamp[1], repr(effect), self._mode)

    def _clear_display(self, text: str) -> None:
        """清空大图（占位文案）并**作废上屏身份**：下次一定重新解码。

        离开步骤（``release_buffers``）、清单为空、加载失败都走这里。只清
        ``view`` 而留着身份的话，"释放过位图"的查看器回来时会误以为屏幕上还有
        图（``_load_display`` 早退），用户看到的是一片空白。
        """
        self._display_identity = None
        self._pending_identity = None
        self._pending_caption = None
        self._load_inflight = False
        self._load_token = None
        self.view.clear_image(text)

    def _load_display(self) -> None:
        entry = self._current_entry()
        if not entry:
            self._clear_display("暂无图片")
            return
        source, effect, has_result, error = self._resolve_source(entry)
        if source is None:
            self._clear_display(error)
            return
        show_result = self._mode == "result" and has_result
        caption = (
            "去底色结果" if show_result
            else ("原图（尚未执行去底色）" if not has_result else "原图")
        )
        self._sync_toggle(has_result)
        identity = self._identity_of(source, effect)
        if identity == self._display_identity and self.view.has_image:
            # 屏幕上已经就是这份像素：只把说明行对齐，绝不重解码
            self.toggle_caption.setText(caption)
            return
        if self._load_inflight and identity == self._pending_identity:
            # 同一份像素已经有一单在解（换页与参数回填会各叫一次）：别重复解码。
            # 在飞那一单回来会自己上屏，并把这个说明行文案写回去。
            return
        self._pending_caption = caption
        if self.view.has_image:
            # ⚠️ **换图不清画布**（用户 2026-12-12）：旧图留到新图解码完再一次性
            #    替换。``clear_image`` 会先把画布刷成占位文字，异步解码回来才上图
            #    ——那一刷就是用户看到的"闪一下"。
            self.toggle_caption.setText("正在加载…")
        else:
            # 本来就没图（首屏 / 刚释放过位图）：给个占位文字，别留空白
            self.toggle_caption.setText(caption)
            self.view.clear_image("正在加载…")
        token = self._load_token = object()
        self._pending_identity = identity
        self._load_inflight = True
        # ⚠️ 渲染密度在 GUI 线程先算好（worker 线程不得碰 QWidget）
        edge = self.view.preview_edge()
        self.run_worker(
            lambda: PreviewWorker(source, longest_edge=edge, effect=effect),
            lambda worker, thread: (
                connect_queued(
                    self,
                    worker.finished,
                    lambda _p, image, _s, t=token: self._display(t, image),
                    thread,
                ),
                connect_queued(
                    self,
                    worker.failed,
                    lambda _p, msg, t=token: self._load_failed(t, msg),
                    thread,
                ),
                worker.finished.connect(thread.quit),
                worker.failed.connect(thread.quit),
            ),
        )


    def _load_failed(self, token, msg: str) -> None:
        if token is not self._load_token:
            return
        self._clear_display(f"加载失败：{msg}")


    def _display(self, token, image) -> None:
        if token is not self._load_token:
            return
        self._load_inflight = False
        # 像素真的上屏了，才记下"屏幕上是这份身份"（失败/过期都不记）
        self._display_identity = self._pending_identity
        caption, self._pending_caption = self._pending_caption, None
        if caption is not None:
            self.toggle_caption.setText(caption)
        self.view.set_image(image, image_size=image.size())

    def _sync_toggle(self, has_result: bool) -> None:
        """刷新分段开关：无去底色结果时禁用「去底色结果」项并停在「原图」。

        ``_mode`` 只记用户偏好，不因缺少结果被改写——所以结果一生成，
        开关会自动回到用户原来选的那一项。
        """
        self.toggle.set_item_enabled("result", has_result)
        self.toggle.set_current(
            self._mode if (self._mode == "original" or has_result) else "original"
        )


    def refresh_page(self, path_text: str) -> None:
        """某文件被覆盖后刷新本查看器：受影响条目图标 + 当前大图。

        由宿主在缩略图重生成完毕后调用；路径与本查看器无关时是空操作。
        """
        rows = [
            i for i, entry in enumerate(self._entries)
            if entry["path"] == path_text
        ]
        entry = self._current_entry()
        if entry is not None and (
            entry["path"] == path_text
            or str(self._result_full_image(entry) or "") == str(
                Path(path_text)
            )
        ):
            self._load_display()  # 大图按新文件重载（异步、令牌保护）
        if rows:
            self._load_page_thumbs(
                [self._entries[i] for i in rows], rows=rows
            )


    @property
    def result_dir(self) -> Path | None:
        """当前生效的去底色结果目录（未设置为 None）。"""
        return self._rembg_dir


    def set_result_dir(self, path: Path | None) -> None:
        """执行**开始前**先把结果目录告诉查看器（边跑边出结果）。

        与 :meth:`set_images` 的差别：不重建条目/不重装缩略图条，只换结果来源
        并重载当前大图。去底色每页产物一落盘，宿主就能调
        :meth:`refresh_running_results` 把该页刷成"去底色结果"。
        """
        self._rembg_dir = Path(path) if path else None
        # 正式执行期间只认正式产物（草稿按约定已在执行前清空；
        # 万一清空失败，也不能让草稿盖住刚写出的成品）。
        self._preview_dir = None
        self._load_display()

    def set_preview_dir(self, path: Path | None) -> None:
        """只换**实时预览草稿**的来源（不重建条目、不动正式结果目录）。

        独立功能页用：它的草稿落在 ``singletask/<功能>/preview/<源>/``，
        换源才换目录；既没有任务号，也不该把草稿当成 ``rembg_dir``（那会让
        「原图/去底色结果」的分段开关误以为这一页已经执行过）。

        与 :meth:`set_result_dir` 相反：这里**不碰** ``_rembg_dir``，
        只把 ``_preview_dir`` 换上并重载当前页。
        """
        target = Path(path) if path else None
        if target == self._preview_dir:
            return
        self._preview_dir = target
        self._load_display()

    def clear_preview_dir(self) -> None:
        """摘掉草稿来源（正式产物重新变成唯一来源）。"""
        self.set_preview_dir(None)


    def refresh_running_results(self, changed: set[str]) -> None:
        """执行期间：某几页结果刚落盘 → 只刷**看得见**的那几条 + 当前大图。

        用户 2026-10-21：「去底色步骤分批处理，能阶段反馈效果，不卡顿」。

        ⚠️ **不做 ``set_images`` 整条重建**：那样每次刷新都会重建整条缩略图条、
        把当前页翻回第一条，千页时还会重解一遍窗口——比刷新本身还贵。
        这里只点名叫停那几张（宿主按 ``page_done`` 事件攒批后传路径集合），
        看不见的行等用户滚过去时由窗口装载器按最新结果现合成（收尾时宿主
        还会整条重装一次，兜住一切漏刷）。
        """
        if not changed or not self._entries:
            return
        wanted = {str(path) for path in changed}
        entry = self._current_entry()
        if entry is not None and str(entry["path"]) in wanted:
            self._load_display()  # 正看着的那页出结果了：换成去底色结果
        rows = [
            row for row, item in enumerate(self._entries)
            if str(item["path"]) in wanted and self.strip.is_row_visible(row)
        ]
        if rows:
            self._load_page_thumbs(
                [self._entries[row] for row in rows], rows=rows
            )

    # -------------------------------------------------------------- 图片预览
    def _zoom_index(self) -> int:
        """放大弹窗当前条目 = 缩略图条的当前行（条目与行号 1:1）。"""
        return max(self.strip.currentRow(), 0)


    def _zoom_target(self, index: int) -> ZoomTarget | None:
        """第 index 条的图片预览来源；与主预览共用 :meth:`_resolve_source`。

        ``save_path`` 只在 ``effect is None``（显示内容就是这个文件的全部
        像素）时给：区域合成（裁一块、拼画布）是虚拟图，把它写回会把整张文件
        覆盖成一小块。

        ``edit_path`` 是**编辑要回写的真实文件**（用户 2026-10-01：编辑要串起
        各步、最终落到 PDF）：
        - 「原图」形态 → 源图文件（上游产出）；
        - 「去底色结果」形态 → 结果文件（``stages/rembg``，第四步读的就是它）。
        """
        if not (0 <= index < len(self._entries)):
            return None
        entry = self._entries[index]
        source, effect, _has_result, _error = self._resolve_source(entry)
        if source is None:
            return None
        source_path = Path(str(entry["path"]))
        edit_path = None
        if Path(source) == source_path:
            edit_path = source_path
        else:
            formal = self._result_full_image(entry)
            if formal is not None and Path(source) == formal:
                edit_path = formal
        # ⚠️ ``cap`` = 这张图的**原生**长边，用来夹住弹窗的渲染密度
        # （``_render_edge`` 最后一步）。不设时就按 4000px 渲染，而第三步的产物
        # 只有 ~1100×1500——等于把 6MB 的图放大成 46MB 再上屏，白占内存也白让
        # 合成器背一张超大的纹理（这台机器是软件渲染 llvmpipe，重的就是它）。
        # 其余查看器早就是这么做的（``extract_viewer`` / ``image_viewer`` 同名写法）。
        original = self._native_size(source)
        cap = max(original.width(), original.height()) if original else None
        return ZoomTarget(
            render=lambda edge: PreviewWorker(
                source, longest_edge=edge, effect=effect
            ),
            note=f"第 {index + 1}/{len(self._entries)} 条 · {source.name}",
            stem=source.stem,
            count=len(self._entries),
            original=original,
            cap=cap,
            save_path=source if effect is None else None,
            edit_path=edit_path,
        )

    @staticmethod
    def _native_size(path) -> QSize | None:
        """文件的原生像素尺寸（只读文件头，不解码整张图）。读不到就返回 None。"""
        try:
            size = QImageReader(str(path)).size()
        except Exception:  # noqa: BLE001 - 读不到就退回"不设上限"
            return None
        return size if size.isValid() and not size.isEmpty() else None


    def _on_zoom_image_saved(self, path_text: str, image=None) -> None:
        """弹窗里覆盖了文件：转发给宿主（同步尺寸/缩略图并刷新显示）。"""
        self.image_saved.emit(path_text, image)
