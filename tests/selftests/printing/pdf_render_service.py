# -*- coding: utf-8 -*-
"""PDF 渲染**出进程**自测（2026-10-21 用户报「创建任务/切缩略图卡」的回归护栏）。

背景（量化见 ``desktop/workers/pdf_render_service.py`` 的模块说明）：扫描古籍
常见内嵌格式是 **JPX（JPEG2000）**，MuPDF 解码一页 4285×5736 要 ~850ms，且
**整段持 GIL**——GUI 线程在这 850ms 里拿不到一次时间片。于是：

- 导入后整本缩略图 = 28 个 0.85 秒的卡顿块（"创建任务卡"）；
- 进详情页要与导入线程抢同一把渲染锁（实测进页面 11.5s，界面冻 10.7s）；
- 点一下缩略图触发的单页提取 = 一次 1.3s 的整屏冻结（"切缩略图卡"）。

断言线：

1. **语义不变**：出进程渲出来的 JPEG 与"进程内同一后端渲染"**逐字节相同**
   （缩略图/大图/提取三处的参数口径没有被改动）；
2. **真的出进程**：默认模式下 ``mode == "proc"`` 且 ``fallbacks == 0``；
3. **单页失败不炸整批**：越界页返回空字节，同批其它页照常；
4. **两处降级都能兜住**：``GUJI_PDF_RENDER=inproc``、以及池不可用（打桩
   ``_pool_or_none`` 返回 None）时，渲染结果仍然正确（宁可慢，不能不出图）；
5. **单页提取可用**：``extract_page`` 落盘并回报尺寸；
6. **护栏（源码级）**：GUI 侧三个宿主（``preview_worker`` /
   ``source_thumbnails_worker`` / ``extract_viewer``）里**不许再出现**
   ``get_pixmap`` / ``extract_single_page``——那是把渲染搬回 GUI 进程的入口，
   一搬回去就重新冻界面（本用例存在的全部意义）。
"""

from __future__ import annotations

from pathlib import Path

NAME = "pdf_render_service"
DEPENDS: list[str] = []
TITLE = "PDF 渲染出进程（GUI 不被冻）"


def _inproc_render(pdf: Path, page: int, edge: int, quality: int) -> bytes:
    """**进程内**渲染口径（与子进程同一后端、同一参数），用来对齐字节。

    出进程只改变执行位置，不该改变像素与编码参数——两边逐字节一致才算
    "语义没有变化"。
    """
    from utils.pdf_extract.backend import Document, Matrix

    document = Document(str(pdf))
    try:
        loaded = document.load_page(page)
        try:
            rect = loaded.rect
            scale = edge / max(rect.width, rect.height)
            pixmap = loaded.get_pixmap(matrix=Matrix(scale, scale), alpha=False)
        finally:
            loaded.close()
        return pixmap.tobytes("jpg", jpg_quality=quality)
    finally:
        document.close()


def run(ctx) -> None:
    import os

    from PySide6.QtGui import QImage

    from desktop.workers import pdf_render_service as svc
    from tests.selftests._context import make_pdf, ok, wait_until

    repo = Path(__file__).resolve().parents[3]

    def code_of(rel: str) -> str:
        """只取**真代码**（AST 反解析：注释与文档字符串都不算）。

        ⚠️ 这几个模块的文档字符串里大段在解释"为什么曾经用 get_pixmap"，
        按纯文本匹配会当场误报（本次就是这么发现的第一版写法）。
        """
        import ast

        tree = ast.parse((repo / rel).read_text(encoding="utf-8"))
        # 去掉各处文档字符串（ast.unparse 会把它们原样吐回来，说明文字里
        # 提到 "get_pixmap" 会误伤——注释由 unparse 自然丢弃）
        for node in ast.walk(tree):
            body = getattr(node, "body", None)
            if not isinstance(body, list) or not body:
                continue
            head = body[0]
            if (
                isinstance(head, ast.Expr)
                and isinstance(head.value, ast.Constant)
                and isinstance(head.value.value, str)
            ):
                node.body = body[1:]
        return ast.unparse(tree)

    tmp = ctx.tmp / "pdf_render_service"
    tmp.mkdir(parents=True, exist_ok=True)
    pdf = make_pdf(tmp / "书.pdf", 4)
    # ⚠️ 「按窗口补图」需要一个**页数明显多于窗口**的书：窗口按
    #    ``FALLBACK_VISIBLE(16) + FILL_WINDOW_MARGIN(12)`` 兜底，4 页的书
    #    一旦首屏跑得够快就会全量到位，那条断言会变成时序赛跑（跑在别的
    #    模块之后、池已预热时必挂）。
    thick = make_pdf(tmp / "大部头.pdf", 30)

    # ---- 1. 页数 + 单页渲染 ----
    ok("渲染服务：页数正确", svc.page_count(pdf) == 4, str(svc.page_count(pdf)))
    data = svc.render_jpeg(pdf, 1, 256, 70)
    image = QImage.fromData(data)
    ok("渲染服务：缩略图能解码且最长边 = 256",
       (not image.isNull()) and max(image.width(), image.height()) == 256,
       f"{image.width()}x{image.height()}")

    # ---- 2. 语义不变（与旧实现逐字节相同）----
    old = _inproc_render(pdf, 1, 256, 70)
    ok("渲染服务：与进程内渲染的 JPEG 逐字节一致", data == old,
       f"new={len(data)}B old={len(old)}B")

    # ---- 3. 真的出进程 ----
    stats = svc.stats()
    ok("渲染服务：默认走子进程（mode=proc）", stats["mode"] == "proc", str(stats))
    ok("渲染服务：没有静默降级（fallbacks=0）", stats["fallbacks"] == 0, str(stats))
    ok("渲染服务：至少 1 个子进程", stats["workers"] >= 1, str(stats["workers"]))
    # ⚠️ 2026-11-28（用户：hupper 无法中断 / 不打印重启 / 窗口消失）：Linux 上
    #    ``ProcessPoolExecutor`` 默认 fork，子进程会连调用方的 fd 一起抄走——
    #    hupper 的 IPC 管道被这些孤儿池进程攥着，monitor 的读线程永远等不到
    #    EOF，``close()`` 里 join 死锁（futex），于是 Ctrl+C 没反应、不重启、
    #    也没日志。必须显式 spawn（详见 ``pool._mp_context``）。
    ok("渲染服务：子进程用 spawn 启动（Linux 的 fork 会卡死 hupper）",
       stats.get("start_method") == "spawn", str(stats.get("start_method")))

    # ---- 4. 批量：越界页不炸整批 ----
    datas = svc.render_jpegs(pdf, [0, 2, 99], 256, 70)
    ok("批量渲染：按入参顺序返回 3 条", len(datas) == 3, str(len(datas)))
    ok("批量渲染：正常页有字节", bool(datas[0]) and bool(datas[1]),
       f"{len(datas[0])}/{len(datas[1])}")
    ok("批量渲染：越界页只让那一页空着（不抛整批）", datas[2] == b"",
       str(len(datas[2])))

    # ---- 5. 池不可用 → 进程内兜底仍然出图 ----
    before = svc.stats()["fallbacks"]
    # ⚠️ 2026-11-22 起服务是子包：打桩必须落在**定义处** ``pool._pool_or_none``
    #    （``_call`` 在 pool 的 globals 里查这个名字；打包级属性是假绿）。
    from desktop.workers.pdf_render_service import pool as _svc_pool

    real_pool = _svc_pool._pool_or_none
    _svc_pool._pool_or_none = lambda kind="render": None  # 打桩：假装子进程起不来
    try:
        fallback = svc.render_jpeg(pdf, 1, 256, 70)
        fell = svc.stats()["fallbacks"]
    finally:
        _svc_pool._pool_or_none = real_pool
    ok("兜底：池不可用时仍能渲出同一张图", fallback == old, f"{len(fallback)}B")
    ok("兜底：记了一次 fallback（可观测）", fell == before + 1, f"{before}→{fell}")

    # ---- 6. 环境变量强制进程内 ----
    saved = os.environ.get(svc.ENV_MODE)
    os.environ[svc.ENV_MODE] = "inproc"
    try:
        ok("inproc 模式：offloaded() 为假", svc.offloaded() is False)
        inproc = svc.render_jpeg(pdf, 1, 256, 70)
        ok("inproc 模式：结果与子进程一致", inproc == old, f"{len(inproc)}B")
        # ⚠️ 批量/流式通道的 spec 是 6 元组；兜底函数少收 pages_dir 时整批 TypeError
        #    （见 ``_inproc_render_jpeg``）——降级那一刻缩略图会整片不出来。
        batch_inproc = svc.render_jpegs(pdf, [1, 2], 256, 70)
        ok("inproc 批量兜底：两页都出图（spec 参数齐全）",
           len(batch_inproc) == 2 and all(batch_inproc),
           str([len(b) for b in batch_inproc]))
        streamed: list[tuple[int, bytes]] = []
        svc.render_stream(pdf, [1, 2], 256, 70,
                          on_page=lambda p, b: streamed.append((p, b)))
        ok("inproc 流式兜底：两页都交付",
           len(streamed) == 2 and all(bool(b) for _p, b in streamed),
           str([len(b) for _p, b in streamed]))
    finally:
        if saved is None:
            os.environ.pop(svc.ENV_MODE, None)
        else:
            os.environ[svc.ENV_MODE] = saved
    ok("恢复默认：又回到出进程", svc.stats()["mode"] == "proc")

    # ---- 7. 单页提取 ----
    out_dir = tmp / "extract"
    result = svc.extract_page(pdf, 0, out_dir, zoom=1, ext="jpg", quick=True, dpi=300)
    target = Path(str(result.get("path") or ""))
    ok("单页提取：报告成功", bool(result.get("ok")), str(result))
    ok("单页提取：产物真的落盘且不为空",
       target.is_file() and target.stat().st_size > 0, str(target))
    ok("单页提取：回报的尺寸与实际图一致",
       (not QImage(str(target)).isNull())
       and QImage(str(target)).width() == int(result.get("w") or -1),
       f"{result.get('w')}x{result.get('h')}")
    # ⚠️ 提取池必须独立：共用池时连点几页会排在缩略图批次后面 = "一直转圈"
    ok("单页提取：走独立的提取池（不与缩略图共用）",
       svc.EXTRACT_WORKERS >= 1
       and svc._pool_or_none("extract") is not svc._pool_or_none("render"),
       str(svc.stats()))

    # ---- 8. 源码护栏：GUI 侧不许自己渲染 ----
    hosts = {
        "缩略图预览 worker": "desktop/workers/preview_worker/worker.py",
        "导入缩略图 worker": "desktop/workers/source_thumbnails_worker.py",
        "提取预览控件": "desktop/components/viewers/extract_viewer.py",
    }
    for label, rel in hosts.items():
        text = code_of(rel)
        ok(f"护栏：{label} 不再自己 get_pixmap（渲染必须出进程）",
           ".get_pixmap(" not in text, rel)
    extract_text = code_of("desktop/components/viewers/extract_viewer.py")
    ok("护栏：提取预览控件不再直接调 extract_single_page",
       "extract_single_page(" not in extract_text, "应走 pdf_render_service")

    service_text = code_of(
        "desktop/workers/pdf_render_service/pool.py"
    ) + code_of("desktop/workers/pdf_render_service/inproc.py")
    ok("护栏：渲染服务用的是进程池（ProcessPoolExecutor）",
       "ProcessPoolExecutor" in service_text)
    ok("护栏：渲染服务的进程内兜底持单飞锁",
       "single_flight" in service_text)

    # ---- 8b. 已提取的页：从产物 jpg 缩（21ms），不回 PDF 解 JPX（850ms）----
    from desktop.utils.files import task_extract_pages_dir

    task_dir = tmp / "task"
    (task_dir / "stages" / "extract").mkdir(parents=True, exist_ok=True)
    copy_pdf = task_dir / "书.pdf"
    copy_pdf.write_bytes(pdf.read_bytes())
    plain = svc.render_jpegs(pdf, [0], 256, 70)[0]
    pages_dir = task_extract_pages_dir(copy_pdf)
    ok("已提取页：能从任务目录认出 stages/extract", pages_dir is not None,
       str(pages_dir))
    ok("已提取页：非任务目录（用户原始 PDF）不认（行为不变）",
       task_extract_pages_dir(pdf) is None)
    # 造一张纯红整页图当"提取产物"：命中它出来的缩略图必然也是红的
    from PySide6.QtGui import QColor, QImage as _QImage

    product = task_dir / "stages" / "extract" / "1.jpg"
    red = _QImage(600, 800, _QImage.Format.Format_RGB32)
    red.fill(QColor(220, 20, 20))
    red.save(str(product), "JPEG")
    from_pages = svc.render_jpegs(
        copy_pdf, [0], 256, 70, pages_dir=pages_dir
    )[0]
    pixel = QImage.fromData(from_pages)
    ok("已提取页：缩略图来自产物（不再回 PDF 渲）",
       bool(from_pages) and from_pages != plain, f"{len(from_pages)}B")
    center = pixel.pixelColor(pixel.width() // 2, pixel.height() // 2)
    ok("已提取页：缩略图内容与产物一致（红色）",
       center.red() > 150 and center.green() < 90,
       f"rgb=({center.red()},{center.green()},{center.blue()})")

    # ---- 8c. JPX（JPEG2000）页：PDFium 直接整页渲染（无 OpenJPEG 子进程）----
    import io as _io

    from PIL import Image, ImageDraw

    jpx_pdf = tmp / "扫描.pdf"
    canvas = Image.new("RGB", (1200, 1600), (232, 224, 205))
    pen = ImageDraw.Draw(canvas)
    for y in range(120, 1500, 90):
        pen.line([(120, y), (1080, y + 20)], fill=(40, 40, 40), width=7)
    jpx_buf = _io.BytesIO()
    canvas.save(jpx_buf, "JPEG2000", quality_mode="rates", quality_layers=[20])
    import pymupdf as _fitz

    _doc = _fitz.open()
    _page = _doc.new_page(width=432, height=576)
    _page.insert_image(_page.rect, stream=jpx_buf.getvalue())
    _doc.save(str(jpx_pdf))
    _doc.close()

    from utils.pdf_extract.backend import Document as _BackendDocument

    _probe = _BackendDocument(str(jpx_pdf))
    _images = _probe.load_page(0).get_images(full=True)
    _filter = _images[0][8] if _images else ""
    _probe.close()
    ok("JPX 用例夹具：内嵌图确实是 JPXDecode（没被重编码）",
       _filter == "JPXDecode", _filter)
    ok("JPX：页数可读", svc.page_count(jpx_pdf) == 1, str(svc.page_count(jpx_pdf)))

    fast = svc.render_jpeg(jpx_pdf, 0, 256, 70)
    fast_image = QImage.fromData(fast)
    ok("JPX：缩略图出图且最长边 = 256",
       bool(fast) and max(fast_image.width(), fast_image.height()) == 256,
       f"{fast_image.width()}x{fast_image.height()}")
    # 画的是横线：缩下来仍应是"有内容"的图，不是全白/全黑
    mid = fast_image.pixelColor(fast_image.width() // 2,
                                fast_image.height() // 2)
    ok("JPX：画面有内容（不是空白图）", mid.value() < 250, f"value={mid.value()}")
    ok("JPX：出进程与进程内渲染逐字节一致",
       fast == _inproc_render(jpx_pdf, 0, 256, 70),
       f"{len(fast)}B")

    # quick 提取遇到 JPX 必须降级整页渲染（JPX 不在直拷白名单里），但产物仍完整
    jpx_out = tmp / "extract_jpx"
    result = svc.extract_page(jpx_pdf, 0, jpx_out, zoom=1, ext="jpg",
                              quick=True, dpi=72)
    target = Path(str(result.get("path") or ""))
    ok("JPX：quick 提取仍然出图（降级整页渲染）",
       bool(result.get("ok")) and target.is_file() and target.stat().st_size > 0,
       str(result))
    ok("JPX：提取尺寸与整页渲染口径一致（432×576）",
       (int(result.get("w") or 0), int(result.get("h") or 0)) == (432, 576),
       f"{result.get('w')}x{result.get('h')}")

    # ---- 9. 「正在填缓存」的在场标记：查看器不重复渲整本 ----
    from desktop.components.viewers.pdf_viewer import PdfViewerWidget
    from desktop.utils.files import PRODUCING_MARKER

    cache = tmp / "thumbs"
    cache.mkdir(parents=True, exist_ok=True)
    (cache / PRODUCING_MARKER).write_bytes(b"1")
    viewer = PdfViewerWidget()
    viewer.set_pdf(pdf, cache_dir=cache)
    ok("在场标记：查看器判定「有人在填这个缓存」", viewer._watching is True)
    ok("在场标记：这一轮只读缓存，不自己补渲（避免两边各渲一遍）",
       viewer._pass_kind == "read", viewer._pass_kind)
    viewer.shutdown_workers()

    (cache / PRODUCING_MARKER).unlink()
    # ⚠️ 用一个**全新的空目录**：read 那一轮会顺手写 ``.meta``（缓存边长提示），
    #    留在同一目录里会让 mtime 判据以为"刚有人在填"，把本条断言测成假绿。
    cache2 = tmp / "thumbs_idle"
    cache2.mkdir(parents=True, exist_ok=True)
    app = ctx.app
    viewer2 = PdfViewerWidget()
    viewer2.set_pdf(thick, cache_dir=cache2)
    ok("没有标记且目录是旧的：不进入「等别人填」状态", viewer2._watching is False)
    # ⚠️ 2026-10-21 起不再"整本补渲"：第一轮只读（拿页数），随后
    #    ``_fill_window`` 只补**可见窗口**。所以这里断言"窗口内真的被补上"，
    #    而不是断言"整本 fill 通道"（那个通道按设计已经不再整本跑）。
    ok("没有标记且无人填：查看器自己补上窗口内的缩略图",
       wait_until(app, lambda: bool(viewer2._thumb_received), timeout=20.0),
       str(sorted(viewer2._thumb_received)))
    ok("补图是**按窗口**的：总量远小于总页数",
       len(viewer2._thumb_received) <= 13, str(sorted(viewer2._thumb_received)))
    viewer2.shutdown_workers()

    from desktop.workers.source_thumbnails_worker import SourceThumbnailsWorker

    marker_dir = tmp / "thumbs_marker"
    worker = SourceThumbnailsWorker(pdf, marker_dir)
    worker._mark_producing(True)
    ok("生产者：渲染期间写下在场标记",
       (marker_dir / PRODUCING_MARKER).is_file())
    worker._mark_producing(False)
    ok("生产者：渲染结束撤掉在场标记",
       not (marker_dir / PRODUCING_MARKER).exists())

    # ---- 10. 池失败可恢复：一次失败不许把整机永久退回进程内 ----
    # ⚠️ 旧实现任何一次超时/池崩溃就 ``_disabled=True`` 永久降级；此后每页
    #    渲染都在 GUI 线程里 get_pixmap（持 GIL ~1s）= 用户报的"每点一页都卡死"。
    svc._drop_pool("render", RuntimeError("模拟子进程崩溃"))
    recovered = svc.render_jpeg(pdf, 1, 256, 70)
    after = svc.stats()
    ok("单次池失败后仍走子进程（会自动重建池）",
       after["mode"] == "proc" and bool(recovered) and after["pool_failures"] == 0,
       str(after))

    svc.shutdown()
    # ⚠️ 本用例是**唯一**会显式收池的地方：收完必须把"正在关闭"复位，否则
    #    后续用例全都会退回进程内渲染（慢，而且"出进程"的语义被悄悄破坏）。
    from desktop.workers.pdf_render_service import pool as _svc_pool

    _svc_pool._closing = False
