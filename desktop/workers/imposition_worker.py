# -*- coding: utf-8 -*-
"""后台把图片拼版文档合成为成品页图（写 ``stages/imposition``）。

为什么要后台：版面拖动/删除会频繁触发重合成，而一页拼版要打开两张原图、
缩放、旋转、alpha 合成再编 PNG——几十页叠起来在主线程做就是明显卡顿。
合成只用 PIL，不碰 Qt，也没有共享可变状态，天然适合放线程里。

⚠️ 入参 ``doc`` 是**构造时的快照**（调用方先落盘再把文档交进来），worker 期间
用户又改版面不会写坏文件——最多是这一批略旧，下一批（防抖到期后再跑一轮）
会覆盖成最新。
"""

from __future__ import annotations

# ⚠️ QImage 在 QtGui 不在 QtCore——放错的话模块一被 import 就
# ImportError（护栏 2026-09-30 抓到过：双击空白预览一触发即崩）。
from PySide6.QtCore import QObject, Signal, Slot
from PySide6.QtGui import QImage


class ImpositionComposeWorker(QObject):
    """把整份拼版文档落成一页一张的成品图（后台线程里跑）。"""

    #: (输出目录, 写出的页数)
    finished = Signal(str, int)
    failed = Signal(str)
    #: (0 基页号, 该页内容签名)：**每成功写出一页就发一次**。
    #: 宿主据此立刻落侧车签名，整轮被关程序/崩溃打断时已写页不必重跑
    #: （用户 2026-12-03：很早拼过的书，新会话改一页却把整本重算）。
    page_written = Signal(int, str)
    #: (已处理页数, 本轮总页数)：**每处理完一页就发一次**（含合成/写盘失败的
    #: 那页——它也被处理过了，只是没写出文件）。
    #: 宿主拿它显示"后台合成 37/105"（用户 2026-12-12：选完拼版，页面上已经有
    #: 拼版图，后台还在慢慢生成，看不见还要多久）。为什么不用 ``page_written``
    #: 数数：一页写盘失败就永远数不到，进度会停在中间让人以为卡住。
    page_progress = Signal(int, int)

    def __init__(self, doc: dict, out_dir, suffix_for=None, only=None,
                 background=None):
        """doc 为拼版文档；out_dir 为目标目录（stages/imposition）。

        ``suffix_for``：可选 ``(page) -> ".png" | ".jpg"``——**成品后缀随该页源图
        走**（用户 2026-10-17：输入 png 出 png、输入 jpg 出 jpg）。任务流程传
        ``services.imposition.page_product_suffix``；不传 ⇒ 一律 PNG。

        ``only``：只重合成这几页（0 基页序下标）；``None`` = 全量。用户
        2026-10-18：「只存储当前拼版的图片页」——版面只动了一页时不该把整本
        重写一遍（一页要开两张原图 + 缩放 + 旋转 + alpha + 编码，几十页就是
        好几秒，而用户盯着的是刚改的那一页）。

        ``background``：成品画布底色；``None`` = 白底（2026-12-16 用户：拼版
        成品不再透明，写盘用白底；页面操作仍看得到底下那张图的透明叠加效果）。
        """
        super().__init__()
        self.doc = doc
        self.out_dir = out_dir
        self.suffix_for = suffix_for
        self.only = None if only is None else list(only)
        self.background = background
        self._cancelled = False

    def cancel(self) -> None:
        """请求中止：**当前这页**做完就收手（关窗/退出时由宿主调用）。

        ``WorkerHost.shutdown_workers`` 会先给每个 worker 调 ``cancel()`` 再
        ``quit()+wait()``；没有这个方法时，整本合成跑多久就得等多久，等不到
        线程会被摘出，退出时仍可能在跑 → Qt 在析构 QThread 时 abort。
        """
        self._cancelled = True

    def _on_page_written(self, index: int, page: dict) -> None:
        """compose_doc 每写完一页的回调：带签名发回主线程（不在这里碰磁盘）。"""
        from desktop.components.imposition.page_thumb import page_signature

        self.page_written.emit(int(index), page_signature(page) or "")

    def _on_progress(self, done: int, total: int) -> None:
        """compose_doc 的逐页进度回调：原样发回主线程（见 :attr:`page_progress`）。

        ⚠️ 回调在 ``compose_doc`` 的合成锁**内**被调（每页一次，秒级间隔），
            这里只发信号，不许做别的（重入合成会死锁）。
        """
        self.page_progress.emit(int(done), int(total))

    @Slot()
    def run(self) -> None:
        """合成给定的拼版页；失败只报 failed，由宿主提示并落日志。"""
        try:
            from desktop.services.imposition import WHITE_BACKGROUND, compose_doc

            written = compose_doc(
                self.doc, self.out_dir, suffix_for=self.suffix_for,
                background=(
                    WHITE_BACKGROUND if self.background is None
                    else self.background
                ),
                only=self.only, should_stop=lambda: self._cancelled,
                on_written=self._on_page_written,
                report=self._on_progress,
            )
            self.finished.emit(str(self.out_dir), len(written))
        except Exception as exc:  # noqa: BLE001 - 兜底：别让线程静默死掉
            self.failed.emit(str(exc))


class ImpositionPagePreviewWorker(QObject):
    """把**一页拼版**合成内存预览图（后台线程里跑，不落盘）。

    给画布双击空白处的「左右组合预览」弹窗用：``page`` 是构造时的**快照**，
    弹窗开着的时候用户继续拖版面不影响已经打开的这一张。信号口径与
    ``PreviewWorker`` 一致（``finished(int, QImage, str)`` / ``failed(int, str)``），
    ``ImageZoomDialog`` 的接线原样可用。
    """

    finished = Signal(int, QImage, str)
    failed = Signal(int, str)

    def __init__(self, page: dict, longest_edge: int = 1600, background=None):
        """``longest_edge`` 是预览密度上限；**传 0 = 不缩**（全分辨率，
        右键空白处「编辑图片」用：编辑器要的是与落盘成品同一分辨率的图）。

        ``background``：合成画布底色（RGBA 四元组），语义与
        ``services.imposition.compose_page`` 一致；**None = 白底**（2026-12-16
        起任务流程默认，成品不透明）。独立拼图页/任务流程预览也传白底——
        与落盘成品口径一致（所见即所得）；透明底仅保留给低层兼容。
        """
        super().__init__()
        self.page = page
        self.longest_edge = int(longest_edge) or 0
        self.background = background

    @Slot()
    def run(self) -> None:
        """PIL 合成（services.imposition.compose_page）→ QImage → 缩到边长。"""
        try:
            image = _compose_to_qimage(self.page, self.longest_edge, self.background)
            self.finished.emit(0, image, "imposition-preview")
        except Exception as exc:  # noqa: BLE001 - 兜底：别让线程静默死掉
            self.failed.emit(0, str(exc))


def _compose_to_qimage(page: dict, longest_edge: int, background=None) -> QImage:
    """一页拼版 → PIL 合成 → 按最长边缩 → QImage（深拷贝脱离源缓冲）。

    ⚠️ ``background=None`` 必须**在这里解析成透明底**再调 ``compose_page``：
    显式传 ``None`` 不会触发它的默认参数，``tuple(None)`` 直接 TypeError
    （2026-10-13 自测抓到：任务流程组合预览 worker 因此产出空 QImage）。
    """
    from PIL import Image

    from desktop.services.imposition import TRANSPARENT_BACKGROUND, compose_page

    pil_image = compose_page(
        page, TRANSPARENT_BACKGROUND if background is None else background
    ).convert("RGBA")
    if longest_edge:
        pil_image.thumbnail((longest_edge, longest_edge), Image.Resampling.LANCZOS)
    raw = pil_image.tobytes("raw", "RGBA")
    image = QImage(
        raw, pil_image.width, pil_image.height,
        pil_image.width * 4, QImage.Format.Format_RGBA8888,
    )
    # tobytes 的缓冲随局部变量回收，必须 copy 一份 QImage 自己持有的
    return image.copy()
