# -*- coding: utf-8 -*-
"""quick 提取的自适应降级自测。

背景：quick 模式原本「只要有内嵌图就取」，三个问题：
1. 一页多图时产出 `1_1.jpg`/`1_2.jpg` 多个文件，而 detect/rembg/print 全部按
   「一页一图」工作，多出来的文件会变成孤儿页；
2. 内嵌图是 jp2/jbig2/CCITT 等格式时要解码再重编码，可能比整页渲染还慢
   （"quick" 名不副实），而且 PIL 缺解码器时整页直接失败；
3. 内嵌图比整页渲染尺寸还小时（低清缩略图/装饰图），取它只会更糊。

现在 `_embedded_page_image()` 只有在「单张内嵌图 + jpg/png + 像素不低于渲染
尺寸」时才返回可取，否则给出原因降级整页渲染。本模块守住这个契约，同时也
验证 GUI 与 CLI 共用同一份并发实现（`render_pages_parallel`）。
"""

import io

NAME = "extract_quick"
DEPENDS: list[str] = []
TITLE = "quick 自适应降级"


def _make_pdf(path, stream, pages=3, per_page=1):
    """每页贴 per_page 张同样的图。"""
    import pymupdf as fitz

    doc = fitz.open()
    for _ in range(pages):
        page = doc.new_page(width=595, height=842)
        if per_page == 1:
            page.insert_image(fitz.Rect(0, 0, 595, 842), stream=stream,
                              keep_proportion=False)
        else:
            half = 595 / per_page
            for i in range(per_page):
                page.insert_image(fitz.Rect(i * half, 0, (i + 1) * half, 842),
                                  stream=stream, keep_proportion=False)
    doc.save(str(path))
    doc.close()
    return str(path)


def _jpg_bytes(w=1600, h=2400):
    from PIL import Image

    buf = io.BytesIO()
    Image.new("RGB", (w, h), (240, 235, 225)).save(buf, "JPEG", quality=88)
    return buf.getvalue()


def _jp2_bytes(w=1600, h=2400):
    from PIL import Image

    buf = io.BytesIO()
    Image.new("RGB", (w, h), (240, 235, 225)).save(buf, "JPEG2000")
    return buf.getvalue()


def run(ctx) -> None:
    import tempfile
    from pathlib import Path

    from tests.selftests._context import ok
    from utils.pdf_extract.backend import Document
    from utils.pdf_utils import (
        QUICK_MIN_COVERAGE,
        _embedded_page_image,
        render_pages_parallel,
    )

    tmp = Path(tempfile.mkdtemp(prefix="guji_quick_"))
    jpg = _jpg_bytes()
    jp2 = _jp2_bytes()

    # ---- 1. 判定层：_embedded_page_image 的三种降级 ----
    single = _make_pdf(tmp / "single.pdf", jpg)
    doc = Document(single)
    page = doc.load_page(0)
    info, why = _embedded_page_image(doc, page, page.rect, "jpg", 1.0)
    ok("单张 jpg 内嵌图可取", info is not None, str(why))
    ok("可取时原因为空", why is None, str(why))
    page.close()
    doc.close()

    multi = _make_pdf(tmp / "multi.pdf", jpg, per_page=2)
    doc = Document(multi)
    page = doc.load_page(0)
    # 注意：断言详情别打印 info —— 它含整张图的字节，会让失败输出爆炸
    info, why = _embedded_page_image(doc, page, page.rect, "jpg", 1.0)
    ok("一页多图降级", info is None, f"info={'非空' if info else 'None'}")
    ok("多图降级原因说明张数", why is not None and "2 张图" in why, str(why))
    page.close()
    doc.close()

    jp2pdf = _make_pdf(tmp / "jp2.pdf", jp2)
    doc = Document(jp2pdf)
    page = doc.load_page(0)
    info, why = _embedded_page_image(doc, page, page.rect, "jpg", 1.0)
    ok("jp2/jpx 内嵌降级", info is None, f"info={'非空' if info else 'None'}")
    ok("非 jpg/png 原因点明格式", why is not None and "非 jpg/png" in why, str(why))
    page.close()
    doc.close()

    # 低清缩略图：120x90 远小于 595x842 的渲染尺寸
    thumb = _jpg_bytes(120, 90)
    lowres = _make_pdf(tmp / "lowres.pdf", thumb)
    doc = Document(lowres)
    page = doc.load_page(0)
    info, why = _embedded_page_image(doc, page, page.rect, "jpg", 1.0)
    ok("低清内嵌图降级", info is None, f"info={'非空' if info else 'None'}")
    ok("低清原因说明尺寸", why is not None and "小于渲染尺寸" in why, str(why))
    page.close()
    doc.close()

    # 覆盖率阈值必须落在 (0, 1]，否则判定会退化成"永远/永不降级"
    ok("覆盖率阈值在 (0,1]", 0 < QUICK_MIN_COVERAGE <= 1, str(QUICK_MIN_COVERAGE))

    # ---- 2. 行为层：不管走哪条路，每页都只产出一个文件 ----
    for name, pdf_path in [("单图", single), ("多图", multi),
                           ("jp2", jp2pdf), ("低清", lowres)]:
        out = tmp / f"out_{name}"
        out.mkdir()
        res = render_pages_parallel(pdf_path, [0, 1, 2], str(out), 1, "jpg",
                                    quick=True, workers=2, batch_size=2)
        files = sorted(out.glob("*.jpg"))
        ok(f"{name}：3 页全部成功", sum(res) == 3 and len(res) == 3, str(res))
        ok(f"{name}：一页一图（3 个文件）", len(files) == 3,
           f"实际 {len(files)}：{[f.name for f in files]}")

    # ---- 3. quick 直拷：产出字节 == PDF 内嵌原始字节（零解码零重编码）----
    out = tmp / "out_copy"
    out.mkdir()
    render_pages_parallel(single, [0], str(out), 1, "jpg", quick=True,
                          workers=1, batch_size=1)
    produced = sorted(out.glob("*.jpg"))[0].read_bytes()
    ok("jpg 直拷未重编码", produced == jpg,
       f"产出 {len(produced)}B vs 源 {len(jpg)}B")

    # ---- 3b. JPX 页：不再有独立解码快通道，统一走 PDFium 整页渲染 ----
    import threading

    from PIL import Image

    def _run(pdf_path, pages, out, **kwargs):
        progress = {"lock": threading.Lock(), "done": 0, "total": len(pages)}
        render_pages_parallel(pdf_path, pages, str(out), 1, "jpg",
                              quick=True, workers=1, batch_size=len(pages),
                              progress=progress, **kwargs)
        return progress

    out = tmp / "out_jpx"
    out.mkdir()
    # JPX 不在 QUICK_SOURCE_EXTS 里：quick 判定必然降级整页渲染
    progress = _run(jp2pdf, [0, 1, 2], out, dpi=72)
    ok("JPX：quick 不直拷（降级整页渲染）",
       progress.get("quick_direct") == 0 and progress.get("fallback") == 3,
       str(progress))
    with Image.open(out / "1.jpg") as image:
        jpx_size = image.size

    # 降级结果必须与显式 quick=False 渲染**逐尺寸一致**
    out_ref = tmp / "out_jpx_ref"
    out_ref.mkdir()
    render_pages_parallel(jp2pdf, [0], str(out_ref), 1, "jpg", quick=False,
                          workers=1, batch_size=1, dpi=72)
    with Image.open(out_ref / "1.jpg") as image:
        ref_size = image.size
    ok("JPX：输出尺寸与整页渲染一致", jpx_size == ref_size,
       f"{jpx_size} vs {ref_size}")

    # zoom 必须生效：dpi=72 时 zoom 说了算（595×842 → 1190×1684）
    out_zoom = tmp / "out_jpx_zoom"
    out_zoom.mkdir()
    render_pages_parallel(jp2pdf, [0], str(out_zoom), 2, "jpg", quick=True,
                          workers=1, batch_size=1, dpi=72)
    with Image.open(out_zoom / "1.jpg") as image:
        zoom_size = image.size
    ok("JPX：zoom 生效", abs(zoom_size[0] - 1190) <= 2
       and abs(zoom_size[1] - 1684) <= 2, str(zoom_size))

    # 旋转页：PDFium 渲染按旋转后的尺寸出图（842×595）
    import pymupdf as fitz

    rotated = tmp / "rotated.pdf"
    doc = fitz.open()
    page = doc.new_page(width=595, height=842)
    page.insert_image(fitz.Rect(0, 0, 595, 842), stream=jp2,
                      keep_proportion=False)
    page.set_rotation(90)
    doc.save(str(rotated))
    doc.close()
    out_rot = tmp / "out_jpx_rot"
    out_rot.mkdir()
    render_pages_parallel(rotated, [0], str(out_rot), 1, "jpg", quick=True,
                          workers=1, batch_size=1, dpi=72)
    with Image.open(out_rot / "1.jpg") as image:
        rot_size = image.size
    ok("JPX：旋转页按旋转后尺寸渲染", rot_size == (842, 595), str(rot_size))

    multi_jp2 = _make_pdf(tmp / "multi_jp2.pdf", jp2, per_page=2)
    out_multi = tmp / "out_jpx_multi"
    out_multi.mkdir()
    render_pages_parallel(multi_jp2, [0, 1, 2], str(out_multi), 1, "jpg",
                          quick=True, workers=1, batch_size=3, dpi=72)
    ok("JPX：一页多图同样出图（一页一图）",
       len(sorted(out_multi.glob("*.jpg"))) == 3,
       str([p.name for p in sorted(out_multi.glob("*.jpg"))]))

    # ---- 3c. 纯扫描页守卫：有可见内容就必须回退整页渲染 ----
    def _scan_page(name, *, text=False, invisible=False, highlight=False,
                   link=False, rotation=0):
        doc = fitz.open()
        page = doc.new_page(width=595, height=842)
        page.insert_image(fitz.Rect(0, 0, 595, 842), stream=jpg,
                          keep_proportion=False)
        if text:
            page.insert_text((50, 100), "Visible text", fontsize=20)
        if invisible:
            page.insert_text((50, 100), "OCR layer", fontsize=20, render_mode=3)
        if highlight:
            page.add_highlight_annot(fitz.Rect(50, 90, 300, 120))
        if link:
            page.insert_link({"kind": fitz.LINK_URI,
                              "from": fitz.Rect(10, 10, 100, 40),
                              "uri": "https://example.com"})
        if rotation:
            page.set_rotation(rotation)
        path = tmp / f"guard_{name}.pdf"
        doc.save(str(path))
        doc.close()
        return path

    def _copy_is_raw(pdf_path, name, zoom=1, dpi=300):
        out = tmp / f"out_guard_{name}"
        out.mkdir()
        render_pages_parallel(pdf_path, [0], str(out), zoom, "jpg", quick=True,
                              workers=1, batch_size=1, dpi=dpi)
        return sorted(out.glob("*.jpg"))[0].read_bytes() == jpg

    ok("守卫：纯扫描页仍直拷原图", _copy_is_raw(_scan_page("plain"), "plain"))
    ok("守卫：不可见 OCR 文字层不阻止直拷",
       _copy_is_raw(_scan_page("invisible", invisible=True), "invisible"))
    ok("守卫：/Link 链接注释不阻止直拷",
       _copy_is_raw(_scan_page("link", link=True), "link"))
    ok("守卫：可见文字回退整页渲染",
       not _copy_is_raw(_scan_page("text", text=True), "text"))
    ok("守卫：高亮注释回退整页渲染",
       not _copy_is_raw(_scan_page("highlight", highlight=True), "highlight"))
    ok("守卫：旋转页回退整页渲染",
       not _copy_is_raw(_scan_page("rot", rotation=90), "rot"))
    ok("守卫：zoom≠1 一律整页渲染",
       not _copy_is_raw(_scan_page("zoom2"), "zoom2", zoom=2))

    # ---- 4. EXIF 方向：quick 直拷**不许**把方向标签带给下游 ----
    # 背景（用户 2026-11-20 反馈「图片去底色后整本书全倒过来了」）：
    # 扫描 PDF 的内嵌 JPEG 常残留 EXIF 方向标签，而 **PDF 渲染不看 EXIF**——
    # 也就是说"PDF 里看到的方向"就是像素原样。quick 直拷把标签一起写到产物上，
    # 下游去底色（PIL）/检测（cv2）会**按标签再转一次**，Qt 预览却不转
    # （autoTransform 默认 False）⇒ 预览正、成品倒，且各步骤互相错位。
    # 契约：这两条路产出的图，下游读到的方向必须一致。
    def _oriented_jpg(orientation):
        from PIL import Image

        buf = io.BytesIO()
        arr = Image.new("RGB", (1600, 2400), (255, 255, 255))
        arr.paste((0, 0, 0), (0, 0, 1600, 700))  # 上方黑条：方向可辨
        exif = Image.Exif()
        exif[274] = orientation
        arr.save(buf, "JPEG", quality=88, exif=exif)
        return buf.getvalue()

    def _read_orientation(path):
        """按**下游口径**读图（PIL 会应用 EXIF）→ (顶部是否黑, 尺寸)。"""
        from PIL import Image, ImageOps

        with Image.open(path) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")
            small = image.resize((8, 12))
            top = sum(small.getpixel((x, 1))[0] for x in range(8)) / 8
            return top < 128, image.size

    for orientation in (3, 6):
        oriented = _make_pdf(tmp / f"exif{orientation}.pdf",
                             _oriented_jpg(orientation))
        sizes: dict = {}

        class _Cap:
            def event(self, name, **payload):
                if name == "page_size":
                    sizes[str(payload.get("image"))] = (
                        payload.get("width"), payload.get("height"))

            def progress(self, done, total):
                pass

        out_fast = tmp / f"out_exif{orientation}_fast"
        out_fast.mkdir()
        render_pages_parallel(oriented, [0], str(out_fast), 1, "jpg",
                              quick=True, workers=1, batch_size=1,
                              dpi=72, reporter=_Cap())
        out_ref = tmp / f"out_exif{orientation}_ref"
        out_ref.mkdir()
        render_pages_parallel(oriented, [0], str(out_ref), 1, "jpg",
                              quick=False, workers=1, batch_size=1, dpi=72)
        fast_file = sorted(out_fast.glob("*.jpg"))[0]
        ref_file = sorted(out_ref.glob("*.jpg"))[0]
        with Image.open(fast_file) as probe:
            tag = probe.getexif().get(274, 1)
        ok(f"EXIF{orientation}：quick 产物不带方向标签", tag == 1,
           f"EXIF274={tag}")
        fast_dark, fast_size = _read_orientation(fast_file)
        ref_dark, ref_size = _read_orientation(ref_file)
        ok(f"EXIF{orientation}：quick 与整页渲染方向一致", fast_dark == ref_dark,
           f"quick顶黑={fast_dark} 渲染顶黑={ref_dark}（{fast_file.name}）")
        # 直拷保留原始像素（分辨率比 dpi=72 的渲染高，这是 quick 的本意），
        # 但 **上报尺寸必须等于落盘像素尺寸**——sizes.json 是框坐标的基准。
        ok(f"EXIF{orientation}：上报尺寸 = 落盘像素尺寸",
           sizes.get("1") == fast_size, f"上报={sizes.get('1')} 落盘={fast_size}")
        ok(f"EXIF{orientation}：直拷保留原始像素（不被缩放）",
           fast_size != ref_size and max(fast_size) > max(ref_size),
           f"quick={fast_size} 渲染={ref_size}")

    # 剥标签原语本身的两条契约（quick 直拷的"零改动"就靠它们）
    from utils.exif_clean import read_orientation, strip_orientation

    ok("无方向标签时原样返回同一对象（零拷贝）", strip_orientation(jpg) is jpg)
    oriented_bytes = _oriented_jpg(3)
    ok("带方向标签时才改写", strip_orientation(oriented_bytes) is not oriented_bytes)

    png_buf = io.BytesIO()
    _png_marked = Image.new("RGB", (400, 600), (255, 255, 255))
    _png_exif = Image.Exif()
    _png_exif[274] = 3
    _png_marked.save(png_buf, "PNG", exif=_png_exif)
    png_bytes = png_buf.getvalue()
    if read_orientation(png_bytes) == 3:
        png_clean = strip_orientation(png_bytes)
        ok("PNG 的 eXIf 块同样被剥掉", read_orientation(png_clean) == 1)
        with Image.open(io.BytesIO(png_clean)) as _a, \
                Image.open(io.BytesIO(png_bytes)) as _b:
            same_pixels = _a.convert("RGB").tobytes() == _b.convert("RGB").tobytes()
        ok("剥 eXIf 只删块、像素逐位不变", same_pixels)
    else:
        ok("Pillow 未写入 PNG EXIF（跳过该分支）", True, "环境不支持写 eXIf")

    # ---- 5. 降级统计：多图时全部降级且原因被记录 ----
    out = tmp / "out_stat"
    out.mkdir()
    import threading

    progress = {"lock": threading.Lock(), "done": 0, "total": 3}
    render_pages_parallel(multi, [0, 1, 2], str(out), 1, "jpg", quick=True,
                          workers=1, batch_size=3, progress=progress)
    ok("降级页数被统计", progress.get("fallback") == 3, str(progress.get("fallback")))
    ok("降级原因被记录", bool(progress.get("reasons")), str(progress.get("reasons")))
