# -*- coding: utf-8 -*-
"""PDF 渲染后端：用 pypdfium2 提供最小的 fitz 风格接口。

生产代码不再依赖 PyMuPDF。本模块只包裹 ``pypdfium2``，把现有提取/预览逻辑
需要的几个动作（页尺寸、旋转、裁切框、注释、可见文字、矢量绘制、整页渲染、
内嵌图抽取）映射到 PDFium 的公开 API：

- 页尺寸 / 裁切框 / 旋转：``PdfPage.get_size/get_cropbox/get_mediabox/get_rotation``
  （与 MuPDF 的 ``page.rect/cropbox/mediabox/rotation`` 口径一致，旋转页的宽高
  已交换）；
- 整页渲染：``PdfPage.render``（``rev_byteorder`` 得到 RGB，白底、含注释）；
- 内嵌图：``PdfImage.get_data/get_filters/get_bitmap``。JPEG/JPX 直接返回码流
  字节，其余简单压缩流经 PDFium 解码成 PNG；
- 可见文字 / 矢量绘制 / 注释：遍历 pageobject + 少量 raw API。

⚠️ 所有对外对象都只是**轻量包装**：``Document`` 持有 ``PdfDocument``，``Page``
持有 ``PdfPage``。请在使用完 ``Page`` 后调用 ``page.close()``（PDFium 的页
对象不会随文档关闭自动回收全部解码缓冲）。

⚠️ ``pypdfium2`` 在函数内惰性导入：``utils.pdf_extract`` 被 CLI/GUI 启动路径
间接导入，不希望为了「导入一个包」就加载 pdfium.dll。
"""

from __future__ import annotations

import math

#: PDF 简单过滤器（ASCIIHex/ASCII85/RunLength/Flate/LZW）：PDFium 可无损解码。
_SIMPLE_FILTERS = frozenset({
    "ASCIIHexDecode",
    "ASCII85Decode",
    "RunLengthDecode",
    "FlateDecode",
    "LZWDecode",
})

#: 非简单过滤器 → 与 MuPDF ``extract_image`` 对齐的扩展名。
_FILTER_EXTS = {
    "DCTDecode": "jpeg",
    "JPXDecode": "jpx",
    "CCITTFaxDecode": "ccitt",
    "JBIG2Decode": "jbig2",
}


class Rect:
    """与 ``fitz.Rect`` 对齐的最小矩形（左上/右下或 PDF 的左下/右上皆可）。"""

    __slots__ = ("x0", "y0", "x1", "y1")

    def __init__(self, x0=0.0, y0=0.0, x1=0.0, y1=0.0):
        self.x0 = float(x0)
        self.y0 = float(y0)
        self.x1 = float(x1)
        self.y1 = float(y1)

    @property
    def width(self) -> float:
        return self.x1 - self.x0

    @property
    def height(self) -> float:
        return self.y1 - self.y0

    def __repr__(self) -> str:  # pragma: no cover - 调试用
        return f"Rect({self.x0}, {self.y0}, {self.x1}, {self.y1})"


class Matrix:
    """与 ``fitz.Matrix`` 对齐的最小缩放矩阵（只用 a/d）。"""

    __slots__ = ("a", "b", "c", "d", "e", "f")

    def __init__(self, a=1.0, b=0.0, c=0.0, d=1.0, e=0.0, f=0.0):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)
        self.d = float(d)
        self.e = float(e)
        self.f = float(f)


class Pixmap:
    """整页渲染结果：RGB 紧凑字节 + 宽高（可再编码成 jpg/png）。"""

    __slots__ = ("width", "height", "samples", "mode")

    def __init__(self, width: int, height: int, samples: bytes, mode: str = "RGB"):
        self.width = int(width)
        self.height = int(height)
        self.samples = samples
        self.mode = mode

    def to_pil(self):
        from PIL import Image

        return Image.frombytes(self.mode, (self.width, self.height), self.samples)

    def tobytes(self, fmt: str = "png", jpg_quality: int = 95) -> bytes:
        """按格式编码成字节（与 MuPDF ``Pixmap.tobytes`` 用法一致）。"""
        import io

        image = self.to_pil()
        buffer = io.BytesIO()
        if fmt.lower() in ("jpg", "jpeg"):
            image.save(buffer, "JPEG", quality=int(jpg_quality))
        else:
            image.save(buffer, fmt.upper())
        return buffer.getvalue()


class ImageRef:
    """内嵌图引用：包住 PDFium 的 ``PdfImage``，供 ``Document.extract_image`` 使用。"""

    __slots__ = ("_image",)

    def __init__(self, image):
        self._image = image


class _Annot:
    """注释的最小包装：``type`` 与 MuPDF 一样是 ``(子类型, 名称)``。"""

    __slots__ = ("type",)

    def __init__(self, subtype: int, name: str):
        self.type = (int(subtype), name)


class Page:
    """一页 PDF（包装 ``pypdfium2.PdfPage``）。"""

    __slots__ = ("_doc", "_page", "_index", "_images_cache")

    def __init__(self, doc: "Document", index: int):
        self._doc = doc
        self._index = int(index)
        self._page = doc._pdf[self._index]
        self._images_cache = None

    # ------------------------------------------------------------ 几何信息
    @property
    def rect(self) -> Rect:
        width, height = self._page.get_size()
        return Rect(0.0, 0.0, width, height)

    @property
    def rotation(self) -> int:
        return int(self._page.get_rotation())

    @property
    def cropbox(self) -> Rect:
        left, bottom, right, top = self._page.get_cropbox()
        return Rect(left, bottom, right, top)

    @property
    def mediabox(self) -> Rect:
        left, bottom, right, top = self._page.get_mediabox()
        return Rect(left, bottom, right, top)

    # ------------------------------------------------------------ 渲染
    def get_pixmap(self, matrix: Matrix | None = None, alpha: bool = False) -> Pixmap:
        """整页渲染成 RGB。``alpha`` 仅为对齐旧调用签名，恒输出白底 RGB。"""
        overrides = {
            # RGB 顺序（PDFium 默认 BGR），并预填白色背景：
            "rev_byteorder": True,
            "fill_color": (255, 255, 255, 255),
            # 与 MuPDF 默认行为一致：注释也画进结果
            "draw_annots": True,
        }
        scale = float(matrix.a) if matrix is not None else 1.0
        if scale <= 0:
            scale = 1.0
        bitmap = self._page.render(scale=scale, **overrides)
        try:
            width, height = int(bitmap.width), int(bitmap.height)
            mode = str(bitmap.mode)
            if mode != "RGB":
                # 极少见（灰度页 / 格式被改写）：借 PIL 统一成 RGB
                image = bitmap.to_pil().convert("RGB")
                return Pixmap(width, height, image.tobytes(), "RGB")
            stride = int(bitmap.stride)
            row = width * int(bitmap.n_channels)
            raw = bytes(bitmap.buffer)
            if stride == row:
                samples = raw
            else:
                samples = b"".join(
                    raw[y * stride : y * stride + row] for y in range(height)
                )
        finally:
            bitmap.close()
        return Pixmap(width, height, samples, "RGB")

    # ------------------------------------------------------------ 内容探测
    def _objects(self):
        """遍历 pageobject（含 Form XObject 内部，最多 15 层）。"""
        return self._page.get_objects(max_depth=15)

    def get_images(self, full: bool = False):
        """内嵌图列表，形状对齐 ``fitz.Page.get_images(full=True)``。

        每项为 ``(ImageRef, smask, width, height, bpc, colorspace, alt, name,
        filter, referencer)``；现有调用只用到 ``[0]``（引用）与 ``[1]``（SMask）。
        PDFium 不暴露 SMask，且现有 quick 判定**并未使用**该位，这里恒为 0。
        """
        if self._images_cache is not None:
            return self._images_cache
        import pypdfium2 as pdfium

        items = []
        for obj in self._objects():
            if not isinstance(obj, pdfium.PdfImage):
                continue
            try:
                width, height = obj.get_px_size()
                filters = obj.get_filters() or []
            except Exception:  # noqa: BLE001 - 单张图读不出属性不该拖垮整页
                width, height, filters = 0, 0, []
            items.append((
                ImageRef(obj), 0, int(width), int(height), 8, "", "",
                f"Im{len(items)}", (filters[0] if filters else ""), 0,
            ))
        self._images_cache = items
        return items

    def get_texttrace(self):
        """可见/不可见文字对象；``type==3`` 表示不可见（不产生像素）。

        PDFium 的文字渲染模式：3（不填充不描边）与 7（仅裁剪）都不产生像素，
        其余一律按可见文字处理（宁可回退整页渲染，也别漏掉可见内容）。
        """
        from pypdfium2 import raw

        spans = []
        for obj in self._objects():
            if obj.type != raw.FPDF_PAGEOBJ_TEXT:
                continue
            try:
                mode = int(raw.FPDFTextObj_GetTextRenderMode(obj.raw))
            except Exception:  # noqa: BLE001 - 读不出就从严当作可见
                mode = 0
            spans.append({"type": 3 if mode in (3, 7) else 0})
        return spans

    def get_drawings(self):
        """页面上的矢量绘制（路径/渐变）。非空即视为"有可见内容"。"""
        from pypdfium2 import raw

        drawings = []
        for obj in self._objects():
            if obj.type in (raw.FPDF_PAGEOBJ_PATH, raw.FPDF_PAGEOBJ_SHADING):
                drawings.append(obj)
        return drawings

    def annots(self):
        """页面注释（``/Link`` 无外观，可被 quick 忽略）。"""
        from pypdfium2 import raw

        count = int(raw.FPDFPage_GetAnnotCount(self._page.raw))
        if count < 0:
            raise RuntimeError("无法读取注释数量")
        result = []
        for i in range(count):
            handle = raw.FPDFPage_GetAnnot(self._page.raw, i)
            if not handle:
                raise RuntimeError("无法读取注释")
            try:
                subtype = int(raw.FPDFAnnot_GetSubtype(handle))
            finally:
                raw.FPDFPage_CloseAnnot(handle)
            name = "Link" if subtype == raw.FPDF_ANNOT_LINK else "Other"
            result.append(_Annot(subtype, name))
        return result

    # ------------------------------------------------------------ 生命周期
    def close(self) -> None:
        if self._page is not None:
            try:
                self._page.close()
            finally:
                self._page = None
                self._images_cache = None


class Document:
    """一个 PDF 文档（包装 ``pypdfium2.PdfDocument``）。"""

    __slots__ = ("_pdf", "_path", "_closed")

    def __init__(self, path):
        import pypdfium2 as pdfium

        self._path = str(path)
        self._pdf = pdfium.PdfDocument(self._path)
        self._closed = False

    @property
    def page_count(self) -> int:
        return int(len(self._pdf))

    def __len__(self) -> int:
        return self.page_count

    def load_page(self, index: int) -> Page:
        return Page(self, int(index))

    # ------------------------------------------------------------ 内嵌图
    def extract_image(self, ref: ImageRef) -> dict:
        """抽出一张内嵌图，返回 ``{"ext", "width", "height", "image"}``。

        与 MuPDF ``Document.extract_image`` 的口径对齐：

        - JPEG（DCTDecode）/ JPX（JPXDecode）返回**原始码流字节**，不做重编码；
        - 只经过简单压缩（Flate/LZW/...）的图由 PDFium 解码成 PNG；
        - CCITT / JBIG2 等 PDFium 能画但 PIL 未必能解的格式，报出扩展名但
          ``image`` 为空——调用方（quick）会因「非 jpg/png」回退整页渲染。
        """
        image = ref._image
        width, height = (int(v) for v in image.get_px_size())
        filters = [str(f) for f in (image.get_filters() or [])]
        effective = [f for f in filters if f not in _SIMPLE_FILTERS]

        if effective == ["DCTDecode"] or effective == ["JPXDecode"]:
            return {
                "ext": _FILTER_EXTS[effective[0]],
                "width": width,
                "height": height,
                "image": bytes(image.get_data(decode_simple=True)),
            }

        if not effective:
            # 纯 Flate/LZW 等：PDFium 解码成位图，再编成 PNG
            import io

            bitmap = image.get_bitmap(render=False)
            try:
                pil = bitmap.to_pil()
                buffer = io.BytesIO()
                pil.save(buffer, "PNG")
            finally:
                bitmap.close()
            return {
                "ext": "png",
                "width": width,
                "height": height,
                "image": buffer.getvalue(),
            }

        ext = _FILTER_EXTS.get(effective[0], effective[0].lower())
        return {"ext": ext, "width": width, "height": height, "image": b""}

    # ------------------------------------------------------------ 生命周期
    def close(self) -> None:
        if not self._closed:
            self._closed = True
            try:
                self._pdf.close()
            except Exception:  # noqa: BLE001 - 关不掉就交给进程退出回收
                pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


def is_available() -> bool:
    """本机是否装了 pypdfium2（自测/排障用）。"""
    try:
        import pypdfium2  # noqa: F401
    except ImportError:
        return False
    return True


__all__ = [
    "Document",
    "ImageRef",
    "Matrix",
    "Page",
    "Pixmap",
    "Rect",
    "is_available",
]
