# -*- coding: utf-8 -*-
"""拼版合成：把版面页摆到底色上、紧裁落盘（PIL，无 Qt）。

从 ``desktop/services/imposition.py`` 拆出（2026-11-22）：``compose_page``
管单页、``compose_doc`` 管整轮（持锁 + 清扫）。
"""

from __future__ import annotations

import io
import math
import os
from pathlib import Path

from utils.binary_ink import HARDEN_THRESHOLD as _HARDEN_THRESHOLD
from utils.file_utils import write_bytes_atomic

from desktop.services.imposition.constants import (
    FILE_FMT,
    JPEG_QUALITY,
    TRANSPARENT_BACKGROUND,
    WHITE_BACKGROUND,
    _COMPOSE_LOCK,
    _JPG_SUFFIXES,
    _PRODUCT_SUFFIXES,
)
from desktop.services.imposition.document import (
    is_product_file, normalize_page, page_product_suffix, product_path,
)

# ------------------------------------------------------------------ 合成
#: 「这张源图是不是二值稿」的缓存，key = :func:`source_stamp` 的签名。
#:
#: ⚠️ 拼版合成会被**反复触发**（拖版面时的后台防抖 + 点「生成PDF」前的同步补
#: 一轮），每次都要读同一批源图。尺寸有 ``_SIZE_CACHE`` 同理；这里缓存的是
#: "只有「墨」和「透明」两种像素"这个判据——判一次要扫一遍 alpha，整本几十页
#: 每轮重扫就是白花的时间。签名带 mtime + 字节数，源图被编辑器覆盖后自动失效。
_BINARY_CACHE: dict[tuple[str, int, int], bool] = {}

#: 二值稿的 **alpha 阈值表**：插值出来的半透明边缘压回 0 / 255
#: （分界取 ``utils.binary_ink.HARDEN_THRESHOLD``，与编辑器那一刀同一条）。
_HARDEN_LUT = bytes(
    255 if value >= _HARDEN_THRESHOLD else 0 for value in range(256))


def source_stamp(path) -> tuple[str, int, int] | None:
    """源图的**新鲜度签名**（路径 + mtime_ns + 字节数）；读不到返回 None。"""
    try:
        stat = os.stat(str(path))
    except OSError:
        return None
    return (str(path), int(stat.st_mtime_ns), int(stat.st_size))


def _looks_binary(image) -> bool:
    """这张**已解码的 RGBA 图**是不是二值稿：alpha 只有 0 和 255 两种取值。

    "只有 0 和 255" 就是「有墨 / 无墨」——去底色产物（``rembg``）正是这个形态
    （调色板两项 + tRNS，逐像素是 ``(255,255,255,0)`` 与 ``(0,0,0,255)``）。
    全不透明的扫描件（只有 255）**不算**：它没有"无墨"这一态。

    ⚠️ 规则本体在 :func:`utils.binary_ink.ink_only_levels`（编辑器烘焙前用的是
    同一条，只是输入是 QImage）；这里只负责"用 getcolors 一趟拿到取值"。
    """
    from utils.binary_ink import ink_only_levels

    try:
        alpha = image.getchannel("A")
    except (ValueError, AttributeError):      # 灰度/L 图没有 alpha 通道
        return False
    colors = alpha.getcolors(maxcolors=2)
    if not colors:
        return False
    return ink_only_levels(color for _count, color in colors)


def is_binary_source(image, path) -> bool:
    """二值稿判据的**带缓存**版本（``image`` 是已经解码好的那张，省一次解码）。"""
    stamp = source_stamp(path)
    if stamp is not None:
        cached = _BINARY_CACHE.get(stamp)
        if cached is not None:
            return cached
    flag = _looks_binary(image)
    if stamp is not None:
        _BINARY_CACHE[stamp] = flag
    return flag


def _harden_alpha(image):
    """把**插值出来的半透明边缘**阈值化回二值（原地改 ``image`` 的 alpha）。

    为什么可以这么做（2026-11-15 体积排查，任务 0006）：

    - 源图是二值稿 ⇒ 成品里出现的中间 alpha **100% 是 resize/rotate 插值发明的**，
      不是原稿信息（实测第 60 页：35% 的墨像素被抹成平均灰度 64 的半透明边）；
    - 不阈值化的话，一张 88KB 的二值源图合成后变成 2MB：8bit RGBA 是 32 位/像素，
      而二值透明页只要 1 位/像素（见 ``utils.compact_png`` 的表）；
    - 阈值化**不动几何、不动位置、不动落点**：只是把"灰边"还原成"有墨/无墨"，
      笔画位置误差 ≤ 1 像素（打印 300DPI 看不出来）。

    代价只有一条：斜边/拉伸边会出现 1 像素台阶（原本是灰渐变的"软边"）。
    对黑白古籍稿来说这是"回到原稿的锐度"，不是降质。
    """
    image.putalpha(image.getchannel("A").point(_HARDEN_LUT))
    return image


def _open_rgba_detail(path: str):
    """解码成 RGBA，并告诉调用方**源图原本有没有透明通道**。

    有没有 alpha 决定后面能不能省步骤：没有透明通道 ⇒ 不用裁透明边、
    不用按 alpha 合成（``paste`` 快一个数量级），见 :func:`compose_page`。
    """
    from PIL import Image

    with Image.open(path) as raw:
        has_alpha = _has_alpha_channel(raw)
        return raw.convert("RGBA"), has_alpha


def _has_alpha_channel(image) -> bool:
    """这张 PIL 图是否带透明信息（RGBA/LA/PA，或带 tRNS 的调色板图）。"""
    mode = image.mode
    if mode in ("RGBA", "LA", "PA"):
        return True
    if mode == "P":
        return "transparency" in image.info
    return False


def _open_rgba(path: str):
    return _open_rgba_detail(path)[0]


def _trim_to_content(image):
    """裁掉四周**纯透明**的边，返回内容图（无透明边时原样返回）。

    ⚠️ 与 :func:`image_content_bounds` 配套：版面 ``rect`` 按**可见内容**记
    （见 :func:`refresh_rects_for_edited_source`），所以这里必须先把透明留白
    裁掉再 ``resize`` 进 rect——否则整张图（含留白）被硬塞进内容尺寸的框里，
    内容会被压扁变形（用户 2026-10-14 报障：「编辑保存后拼版页图片与虚线框
    错位」，修 rect 时若不同步裁图就会从"框偏大"变成"图被压扁"）。

    整幅不透明时 alpha 通道不透明、``getbbox`` 等于整张 ⇒ 直接返回原图，
    零拷贝、与旧行为完全一致。
    """
    try:
        box = image.getchannel("A").getbbox()
    except Exception:  # noqa: BLE001 - 取不到就按整张处理，不冒险裁内容
        return image
    if box is None:
        return image                        # 全透明：保留原图，不裁成空
    if box == (0, 0, image.width, image.height):
        return image                        # 四边都贴着内容：无需裁
    return image.crop(box)


def _item_box(item: dict) -> tuple[float, float, float, float]:
    """一项的**外接框**（旋转后），返回 (left, top, right, bottom)。

    旋转绕 ``rect`` 中心，所以外接框 = 以中心为准的旋转矩形。用 w/h 与角度
    直接推，不必真的转图。
    """
    x, y, w, h = item["rect"]
    center_x, center_y = x + w / 2.0, y + h / 2.0
    angle = math.radians(float(item.get("rotation") or 0.0))
    box_w = abs(w * math.cos(angle)) + abs(h * math.sin(angle))
    box_h = abs(w * math.sin(angle)) + abs(h * math.cos(angle))
    return (center_x - box_w / 2.0, center_y - box_h / 2.0,
            center_x + box_w / 2.0, center_y + box_h / 2.0)


def page_bounds(page: dict) -> tuple[float, float, float, float]:
    """一页的**内容范围**：所有图外接框的并集（用户说的「图片的四个区域」）。

    没有纸张概念之后，产出图就是这块范围的紧裁——所以用户把图挪远/拉大，
    产出就跟着变大，不会被裁掉。
    """
    boxes = [_item_box(item) for item in (page or {}).get("items") or []
             if item.get("rect")]
    if not boxes:
        return 0.0, 0.0, 0.0, 0.0
    return (
        min(b[0] for b in boxes), min(b[1] for b in boxes),
        max(b[2] for b in boxes), max(b[3] for b in boxes),
    )


def _black_binary_alpha_lut(raw) -> bytes | None:
    """P + tRNS 的源图若为**纯黑二值墨**形态，返回 ``索引 -> alpha`` 查找表。

    判据（全部满足才返回；宁可不走快速路径，也不猜错形态）：
    - ``raw.mode == "P"`` 且带 ``transparency`` 表；
    - 每个调色板项的有效 alpha 只有 0 / 255（有软边的一律不走）；
    - 不透明项（alpha = 255）的 RGB 恒为黑 ``(0, 0, 0)``——旧路径把它
      ``alpha_composite`` 到透明黑底，成品里也就只有黑墨一种颜色。透明项的
      RGB 不参与成品（alpha = 0 的源像素不会改动透明画布）。
    """
    if getattr(raw, "mode", None) != "P":
        return None
    info = getattr(raw, "info", {}) or {}
    transparency = info.get("transparency")
    if transparency is None:
        return None
    palette = raw.getpalette() or []
    entries = len(palette) // 3
    if entries <= 0 or entries > 256:
        return None
    if isinstance(transparency, int):
        if not 0 <= transparency < entries:
            return None
        alphas = [255] * entries
        alphas[transparency] = 0
    elif isinstance(transparency, (bytes, bytearray)):
        if len(transparency) > entries:
            return None
        alphas = list(transparency) + [255] * (entries - len(transparency))
    else:
        return None
    for index, alpha in enumerate(alphas):
        if alpha not in (0, 255):
            return None
        if alpha == 255 and tuple(palette[index * 3:index * 3 + 3]) != (0, 0, 0):
            return None
    table = bytearray([255] * 256)
    table[:entries] = bytes(alphas)
    return bytes(table)


def _open_black_alpha(path: str, lut: bytes | None = None):
    """把一张纯黑二值墨源图直接解成 ``L`` alpha 蒙版；不是该形态/读不到返回 None。

    ⚠️ 走 ``P`` 模式的索引字节 ``translate`` 出 alpha，**不**经 ``convert("RGBA")``：
    30MP 页的 RGBA 缓冲 120MB，而这里只有 30MB，且后续缩放/旋转只算一条通道
    （与旧路径逐像素一致：黑墨的 RGB 恒为 0，只有 alpha 带信息）。
    ⚠️ ``Image.frombuffer`` 直接包装 ``translate`` 出来的只读缓冲（不另拷一份 L
    图）：每张 42MP 源省 42MB 峰值与 ~8ms；蒙版只当只读裁剪/缩放/粘贴掩码用。
    """
    from PIL import Image

    try:
        raw = Image.open(path)
    except Exception:  # noqa: BLE001 - 坏图交回旧路径逐页兜底（跳过该图）
        return None
    try:
        if lut is None:
            lut = _black_binary_alpha_lut(raw)
            if lut is None:
                return None
        raw.load()
        data = raw.tobytes().translate(lut)
        if len(data) != raw.width * raw.height:
            return None
        return Image.frombuffer("L", raw.size, data, "raw", "L", 0, 1)
    except Exception:  # noqa: BLE001 - 解不开就回退旧路径
        return None
    finally:
        try:
            raw.close()
        except Exception:  # noqa: BLE001 - 关闭失败不影响回退
            pass


def _probe_black_alpha_lut(path: str) -> bytes | None:
    """只读图头校验源图是否为纯黑二值墨 P+tRNS（不解码整图）；通过返回 LUT。"""
    from PIL import Image

    try:
        with Image.open(path) as raw:
            return _black_binary_alpha_lut(raw)
    except Exception:  # noqa: BLE001 - 读不到交回旧路径
        return None


def _compose_alpha_canvas(page: dict, background=TRANSPARENT_BACKGROUND):
    """拼版的**只算墨** 快速路径：透明底/白底 + 纯黑二值墨源 ⇒ ``L`` 墨蒙版。

    返回的 ``L`` 图是**墨的蒙版**（255 = 黑墨，0 = 无墨）；底色只影响之后怎么
    展开（透明底 :func:`_alpha_to_rgba` / 白底反相成不透明灰阶），合成本身
    与底色无关。与旧 RGBA 路径逐像素一致：

    - 去底色源图（``rembg`` 产物，P + tRNS）只有「黑墨 / 透明」两态，旧路径把
      4 通道 RGBA 整个拿去 LANCZOS 缩放、BICUBIC 旋转、阈值化、alpha 合成，
      真正有信息的只有 alpha 一条通道——实测 42MP 双页合成 1.5s，改后 ~0.5s；
    - 缩放/旋转后的阈值化口径不变（先变换再按 :data:`_HARDEN_LUT` 压回 0/255）；
      只有**源图确实同时用了 0 与 255 两态**（``is_binary_source`` 同口径）才压，
      与旧路径的 ``binary`` 判据一致；
    - 二进制透明层叠加到透明黑底 = alpha 取并集，``paste(255, pos, alpha)`` 与
      ``alpha_composite`` 等价（重合处墨色一致，底只影响无墨处）。

    适用底色：:data:`TRANSPARENT_BACKGROUND`（透明底）或
    :data:`WHITE_BACKGROUND`（白底成品，2026-12-16 起任务流程默认写白底）。
    不适用（别的底色、非 P 源图、带软边、非黑墨、空页等）返回 None，调用方
    回退旧路径，保证任何形态下输出逐像素不变。
    """
    from PIL import Image

    if tuple(background) not in (
        tuple(TRANSPARENT_BACKGROUND), tuple(WHITE_BACKGROUND)
    ):
        return None
    raw_items = (page or {}).get("items") or []
    if not raw_items:
        return None
    prepared = []
    for item in raw_items:
        try:
            x, y, w, h = item["rect"]
            w = float(w)
            h = float(h)
            rotation = float(item.get("rotation") or 0.0)
        except (KeyError, TypeError, ValueError):
            return None
        if w <= 0 or h <= 0:
            continue                      # 旧路径同样跳过无效项
        path = str(item.get("file") or "")
        lut = _probe_black_alpha_lut(path)
        if lut is None:
            return None
        prepared.append((float(x), float(y), w, h, rotation, path, lut))
    if not prepared:
        return None                       # 空页/全无效：交回旧路径保持原行为
    left, top, right, bottom = page_bounds(page)
    width = max(1, int(round(right - left)))
    height = max(1, int(round(bottom - top)))
    canvas = Image.new("L", (width, height), 0)
    for x, y, w, h, rotation, path, lut in prepared:
        # 逐项解码→变换→粘贴，用完即丢：不把两张源蒙版同时攥在内存里
        alpha = _open_black_alpha(path, lut)
        if alpha is None:
            return None
        box = alpha.getbbox()
        if box is not None and box != (0, 0, alpha.width, alpha.height):
            alpha = alpha.crop(box)
        target = (max(1, int(round(w))), max(1, int(round(h))))
        resizing = alpha.size != target
        # 与旧路径逐像素一致：只有真发生几何变换时才判/压二值；
        # 判据是**源图**是否同时含 0 与 255（与 is_binary_source 一致）。
        harden = False
        if resizing or rotation:
            low, high = alpha.getextrema()
            harden = low == 0 and high == 255
        if resizing:
            alpha = alpha.resize(target, Image.Resampling.LANCZOS)
        if rotation:
            alpha = alpha.rotate(
                -rotation, expand=True, resample=Image.Resampling.BICUBIC)
        if harden:
            alpha = alpha.point(_HARDEN_LUT)
        center_x = x + w / 2.0 - left
        center_y = y + h / 2.0 - top
        position = (
            int(round(center_x - alpha.width / 2.0)),
            int(round(center_y - alpha.height / 2.0)),
        )
        # PIL 的 paste 与 alpha_composite 对越界/负坐标同样按画布裁剪，无需特判
        canvas.paste(255, position, alpha)
        del alpha
    return canvas


def _alpha_to_rgba(alpha, background=TRANSPARENT_BACKGROUND):
    """``L`` 墨蒙版 → RGBA 图（与旧 ``compose_page`` 对应底色成品逐像素一致）。

    透明底 → ``(0,0,0,alpha)``（无墨处透明黑）；白底 → 不透明 ``(灰度,255)``
    （墨黑 0、纸白 255；与旧白底路径 ``alpha_composite`` 到白画布逐像素一致）。
    """
    from PIL import Image

    if tuple(background) == tuple(WHITE_BACKGROUND):
        # alpha 255(墨) → 灰 0(黑)；alpha 0(无墨) → 灰 255(白)；L→RGBA 补 alpha=255
        inverted = alpha.point(bytes(255 - value for value in range(256)))
        return inverted.convert("RGBA")
    image = Image.new("RGBA", alpha.size, (0, 0, 0, 0))
    image.putalpha(alpha)
    return image


def _encode_alpha_page_bytes(alpha, target: Path,
                             background=TRANSPARENT_BACKGROUND) -> bytes:
    """纯黑二值墨的 ``L`` 墨蒙版 → 成品字节（PNG / JPEG，按底色展开）。"""
    if Path(target).suffix.lower() in _JPG_SUFFIXES:
        return _encode_page_bytes(_alpha_to_rgba(alpha, background), target)
    from utils.compact_png import encode_binary_ink_png

    data, _info = encode_binary_ink_png(
        alpha,
        white_background=tuple(background) == tuple(WHITE_BACKGROUND),
    )
    return data


def _save_alpha_page_atomic(alpha, target: Path,
                            background=TRANSPARENT_BACKGROUND) -> None:
    """把纯黑二值墨的 ``L`` 墨蒙版原子落成紧凑 PNG（与旧落盘逐字节一致）。"""
    write_bytes_atomic(
        target, _encode_alpha_page_bytes(alpha, target, background))


def compose_page(page: dict, background=TRANSPARENT_BACKGROUND):
    """一页拼版 → PIL **RGBA** 图：所有图外接框的紧裁。

    ⚠️ 旋转方向必须与画布一致：``rotation`` 按 **Qt 顺时针**口径存，
    PIL ``rotate`` 是**逆时针**，所以这里取负。两边口径写反的话，画布上
    转 90°、落盘却反向 90°，用户会看到"生成的 PDF 和图里不一样"。

    ⚠️ **底默认是透明的，不铺白**（用户 2026-10-10：白底烙进成品页图后，编辑器
    里统一变换/裁剪全带着白底走，去底图白拼了）。消费方各自处理 alpha：
    PDF 侧 ``functions/print._load_image`` 压平到白纸；编辑器/预览按 RGBA
    显示。⚠️ 返回 **RGBA**，调用方别再 ``convert("RGB")``（透明处会变黑）。
    要**不透明**成品（独立拼图页「导出成品」，2026-10-13 用户）就显式传
    :data:`WHITE_BACKGROUND`——任务流程的默认值不变。

    ⚠️ 只做**真正需要的步骤**（用户 2026-12-03「一次只执行该执行的步骤」）：
    尺寸没变就不做 LANCZOS 缩放、角度为 0 就不旋转、没发生几何变换就不做
    二值阈值化（源图 alpha 本来就只有 0/255），没有透明通道的源图不裁透明边、
    也不走 alpha 合成（直接 ``paste``）。输出与逐步全做**逐像素一致**。

    ⚠️ 去底色源图（P + tRNS 的纯黑二值墨）走**单通道墨蒙版**快速路径
    （:func:`_compose_alpha_canvas`，2026-12-16 提速）：透明底/白底都与旧 RGBA
    路径逐像素一致，只是不再让 4 通道整幅缩放/旋转/合成。

    参数:
        page: 版面页字典（``normalize_page`` 过的口径）。
        background: 画布底色 RGBA 四元组；透明底 :data:`TRANSPARENT_BACKGROUND`
            （默认，低层兼容）或白底 :data:`WHITE_BACKGROUND`（任务流程/独立
            导出成品现在都用它，2026-12-16 用户：写盘白底）。
    """
    alpha = _compose_alpha_canvas(page, background)
    if alpha is not None:
        return _alpha_to_rgba(alpha, background)
    return _compose_page_legacy(page, background)


def _compose_page_legacy(page: dict, background=TRANSPARENT_BACKGROUND):
    """旧 RGBA 路径（通用形态 / 白底 / 带软边 / 非纯黑墨）；语义见 :func:`compose_page`。"""
    from PIL import Image

    left, top, right, bottom = page_bounds(page)
    width = max(1, int(round(right - left)))
    height = max(1, int(round(bottom - top)))
    canvas = Image.new("RGBA", (width, height), tuple(background))
    for item in page.get("items") or []:
        x, y, w, h = item["rect"]
        if w <= 0 or h <= 0:
            continue
        file_text = str(item["file"])
        try:
            source, has_alpha = _open_rgba_detail(file_text)
        except Exception:  # noqa: BLE001 - 单张坏图不该毁掉整页
            continue
        # 没有透明通道 ⇒ 不可能有透明留白，裁边是白扫一遍 alpha
        image = _trim_to_content(source) if has_alpha else source
        target = (max(1, int(round(w))), max(1, int(round(h))))
        rotation = float(item.get("rotation") or 0.0)
        resizing = image.size != target
        # ⚠️ 判据必须拿**变换前**的源图算（"源图是不是二值稿"和缩放/旋转无关），
        #    阈值化则必须放在 resize/rotate **之后**——灰边正是那两步造出来的。
        #    没有几何变换时 alpha 本来就是 0/255，这一步纯属白做。
        binary = (
            is_binary_source(source, file_text) if (resizing or rotation) else False
        )
        # 源图只用于判二值/裁边：判完立刻放掉，别让它和后续 resize 副本一起占内存
        del source
        # ⚠️ 先裁掉透明留白再 resize：``rect`` 按**可见内容**记（见
        #    ``refresh_rects_for_edited_source``），不裁的话整张图会被硬塞
        #    进内容尺寸的框里 ⇒ 内容压扁。
        if resizing:
            image = image.resize(target, Image.Resampling.LANCZOS)
        if rotation:
            image = image.rotate(
                -rotation, expand=True, resample=Image.Resampling.BICUBIC)
        if binary:
            image = _harden_alpha(image)
        center_x = x + w / 2.0 - left
        center_y = y + h / 2.0 - top
        position = (
            int(round(center_x - image.width / 2.0)),
            int(round(center_y - image.height / 2.0)),
        )
        # 全不透明且没旋转（旋转会凭空造出透明角）：直接贴，比 alpha 合成快一个
        # 数量级（实测 2010×3253：paste 8ms vs alpha_composite 76ms）。
        if has_alpha or rotation:
            canvas.alpha_composite(image, position)
        else:
            canvas.paste(image, position)
        del image                         # 下一项解码前先放掉这一项的临时图
    return canvas


def _encode_page_bytes(image, target: Path) -> bytes:
    """按目标后缀把一页成品编码成字节（落盘与页级并行共用同一口径）。

    ⚠️ **编码按目标后缀选**（用户 2026-10-17）：``.png`` 走**紧凑编码**
    （:func:`utils.compact_png.encode_png_compact`，与去底色/编辑器写回同一口径）；
    ``.jpg`` 必须**先白底压平**（JPEG 没有 alpha 通道，透明处不压白会被固化成
    黑色——与 ``thumb_cache_worker.flatten_on_white`` 同一个坑）。

    ⚠️ PNG 为什么必须是紧凑编码（2026-11-15 用户报「拼版后图片大 7 倍」）：
    拼版成品绝大多数是**二值透明页**（源图只有「墨 / 透明」两态），而
    ``image.save(format="PNG")`` 一律按 8bit RGBA（32 位/像素）写，
    1 位/像素的最省形态被丢掉。实测任务 0006 第 60 页 2015KB → 194KB（10.4x），
    整本 91 页 109.8MB → 15.7MB（7.0x；没到 10x 是因为个别页的源图带白纸底、
    不是纯二值，只吃到编码这一层）。
    """
    if Path(target).suffix.lower() in _JPG_SUFFIXES:
        buf = io.BytesIO()
        _flatten_white(image).save(
            buf, format="JPEG", quality=JPEG_QUALITY, subsampling=0,
        )
        return buf.getvalue()
    # 调色板/1 位等模式先收敛成 RGB(A)：``encode_png_compact`` 只认像素数组，
    # 直接 ``np.array(P 图)`` 会把调色板索引当灰度值（会画出乱码）。
    if image.mode not in ("RGB", "RGBA", "L"):
        image = image.convert("RGBA")
    import numpy as np

    from utils.compact_png import encode_png_compact

    data, _info = encode_png_compact(np.array(image))
    return data


def _save_page_atomic(image, target: Path) -> None:
    """把一页合成图**原子**写进 ``target``（编码口径见 :func:`_encode_page_bytes`）。

    ⚠️ 这是**第二道防线**，别以为有 :data:`_COMPOSE_LOCK` 就够了（实测两者
    各挡一类故障，缺一不可）：

    1. **锁挡的是"线程间打架"**：两个线程同时 ``image.save()`` 同一个
       ``0003.png``，Windows 上后者会撞上前者正开着的文件句柄直接抛
       ``PermissionError``（实测 8 线程并发，老实现必炸）；``_sweep_stale``
       还会在另一线程写到一半时把它 unlink 掉。
    2. **原子写挡的是"进程内也躲不过的"**：写到一半失败/被杀/断电留下的
       **半张 PNG**，mtime 是新的、体积也不为零 —— 第四步「PDF排版」照单
       全收，读出来就是半张图或直接抛解码错。锁救不了这种情况（同一个线程
       自己也会中途挂）。

    做法与项目既有的 JSON / 缩略图缓存一致：同目录临时文件 + ``os.replace``
    （Windows 上还要短暂重试，目标正被 PDF 渲染器打开时会 ``PermissionError``）。
    """
    write_bytes_atomic(target, _encode_page_bytes(image, target))


def _flatten_white(image):
    """把带 alpha 的成品页压到**白底**（返回 RGB）；无 alpha 的图原样返回。

    透明处的语义就是**纸色（白）**——与 PDF 侧 ``functions/print._load_image``
    的压平口径一致，所以 jpg 成品与 png 成品的打印效果相同，只是丢了透明底。
    """
    from PIL import Image

    if image.mode == "RGB":
        return image
    canvas = image if image.mode == "RGBA" else image.convert("RGBA")
    white = Image.new("RGBA", canvas.size, (255, 255, 255, 255))
    white.alpha_composite(canvas)
    return white.convert("RGB")


def flatten_onto_background(source, target, background=WHITE_BACKGROUND) -> None:
    """把一张图片（可能带透明）压到指定底色上，原子写出 PNG 到 ``target``。

    用途：独立拼图页「导出成品」时，**手工修饰过的整页组合**（存在
    ``singletask/拼图/edited/`` 的手改缓存，编辑器写出的是 RGBA）不走
    ``compose_page`` 重新合成、而是整张盖回成品——那张图也要与导出口径
    同底色，否则手改页透明、合成页白底，一批成品两种底。

    参数:
        source: 源图片路径（任意 PIL 可读格式）。
        target: 输出 PNG 路径（原子写，见 :func:`_save_page_atomic`）。
        background: 底色 RGBA 四元组，与 :func:`compose_page` 同一口径。
    """
    from PIL import Image

    with Image.open(source) as im:
        im.load()
        rgba = im.convert("RGBA")
    canvas = Image.new("RGBA", rgba.size, tuple(background))
    canvas.alpha_composite(rgba)
    # 不透明底直接落 RGB：体积更小，消费方（PDF/看图）也少一层 alpha 分支
    image = canvas if background[3] < 255 else canvas.convert("RGB")
    _save_page_atomic(image, Path(target))


#: 页级合成线程数上限。实测（12 页 42MP 二值双页）：4 线程约 2.2x、6 线程
#: 2.2~2.3x 基本到顶（PIL/zlib 仍持 GIL）；再高只增内存/GIL 抖动。
_COMPOSE_MAX_WORKERS = 4


def _compose_worker_count(page_count: int) -> int:
    """这一轮拼版合成的页级并发线程数；1 = 走原串行路径。"""
    if page_count <= 1:
        return 1
    try:
        from core.args import default_workers

        budget = max(1, int(default_workers(page_count)))
    except Exception:  # noqa: BLE001 - 拿不到并发预算就保守串行
        return 1
    return max(1, min(_COMPOSE_MAX_WORKERS, budget, int(page_count)))


def _prepare_page_bytes(page: dict, target: Path, background) -> bytes | None:
    """工作线程里完成一页的**合成 + 编码**，返回落盘字节（不改目录、不回调）。

    返回 None = 该页合成失败（旧路径的 ``compose_page`` 抛错、跳过该页）。
    OSError / 编码异常照旧抛给调用方，由收尾线程按原口径决定"跳过这页"还是失败。
    """
    alpha = None
    try:
        alpha = _compose_alpha_canvas(page, background)
    except Exception:  # noqa: BLE001 - 快速路径异常回退旧路径
        alpha = None
    if alpha is not None:
        if target.suffix.lower() in _JPG_SUFFIXES:
            image = _alpha_to_rgba(alpha, background)
        else:
            return _encode_alpha_page_bytes(alpha, target, background)
    else:
        try:
            image = _compose_page_legacy(page, background)
        except Exception:  # noqa: BLE001 - 单页失败不影响其余页
            return None
    return _encode_page_bytes(image, target)


def compose_doc(doc: dict, dest_dir, report=None,
                background=TRANSPARENT_BACKGROUND, suffix_for=None,
                only=None, should_stop=None, on_written=None) -> list[Path]:
    """把拼版文档落成 ``dest_dir/0001.png`` …（列表顺序即页序）。

    ``suffix_for``：可选 ``(page) -> ".png" | ".jpg"``——**成品后缀随该页源图走**
    （用户 2026-10-17：「输入是 png 就输出 png，输入是 jpg 就输出 jpg」），任务
    流程传 :func:`page_product_suffix`；**不传则一律 ``.png``**（独立拼图页
    「导出成品」的既有口径：白底 PNG 就是交付物）。

    ``should_stop``（可选）：``() -> bool``；每页开始前问一次，True 就**停手**
    （仍会做收尾清扫）。要解决的是关窗/退出：拼版合成一页要 ~0.5s，不能中断的话
    ``QThread.wait()`` 必然超时、线程被摘出后带着进程一起被析构 → Qt abort
    （2026-12-03 用户报「拼版时程序崩了」的那份日志里的
    ``QThread: Destroyed while thread is still running``）。已写出的页都是原子写，
    下一轮按签名会自愈，所以中途停手不留坏数据。

    ``only``（可选）：**只重合成这几页**（0 基页序下标集合，**迭代顺序即写入顺序**）。
    用户 2026-10-18：「不是所有图片都重新存储一份，只存储当前拼版的图片页」——一页
    合成要开两张原图 + 缩放 + 旋转 + alpha + 编码，整本 85 页叠起来就是好几秒，而
    用户刚拖的往往只是其中一页。给 ``None``（默认）= 按文档顺序全量，语义与改造前
    **逐字节一致**。
    ⚠️ 只写给定的页，**清扫照做**（多出来的页号/别的后缀仍要删）——删页/换格式
    这类操作若只写一页却不清理，第四步会把残留的旧页也打进 PDF。
    ⚠️ 顺序有意义：调用方把"用户正看着的那一页"排在前面，全量那一轮也能**先**把
    他改的那页写出来（不必等整本跑完）。

    返回写出的文件列表（顺序与页序一致）。**多余的旧文件会被清掉**——否则
    用户删掉一页后，上一轮多出来的 ``0007.png`` 还会被第四步当成一页打进 PDF。
    只清理本函数自己命名形态的文件（``\\d{4}.png`` / ``\\d{4}.jpg``），
    不碰目录里的别的东西。

    单页合成失败时跳过该页（不写文件），其余页照常。任务目录不存在时
    （任务被删）直接返回空列表。

    ⚠️ 整轮**持 :data:`_COMPOSE_LOCK`**：后台防抖合成与点「生成PDF」前的同步合成
    会打到同一个目录，不串行化就会出现"一个线程在写、另一个在清"——详见该锁
    的注释。

    ``report``：可选的进度回调 ``(done, total)``，每处理完一页调一次（**含
    失败的那页**——它也被处理过了，只是不写文件）。独立拼图页靠它显示进度
    （任务流程里后台防抖那条路不传，用户不需要看）。
    ⚠️ 回调在 :data:`_COMPOSE_LOCK` **内**调用，所以它只许发信号、不许做
    可能重入本模块的事（例如再调一次 ``compose_doc`` 会死锁）。

    ``background``：成品页画布底色，语义与 :func:`compose_page` 一致——
    默认透明底（低层兼容：PDF 侧压平白纸）；独立拼图页「导出成品」显式传
    :data:`WHITE_BACKGROUND`，2026-12-16 起任务流程 `ImpositionComposeWorker`
    也显式传白底（成品不再透明）。

    ``on_written``（可选）：``(index, page) -> None``，**每成功写出一页就调一次**。
    任务流程拿它把该页的内容签名立刻记进侧车文件：整轮若被关程序/崩溃打断，
    已写出的页下次不必重跑（2026-12-03 用户报「很早拼过的页这次又全部重算」）。
    ⚠️ 与 ``report`` 一样在 :data:`_COMPOSE_LOCK` 内调用：只许发信号/写小文件，
        不许重入本模块（再调 ``compose_doc`` 会死锁）。

    ⚠️ 多页时走**页级线程池**（:func:`_compose_worker_count`，最多
    :data:`_COMPOSE_MAX_WORKERS` = 4 线程）：每页的合成 + PNG/JPEG 编码在工作
    线程里并行完成（实测再快 2~2.6 倍），落盘、清扫、``report`` / ``on_written``
    仍在调用线程按 ``order`` 顺序执行——进度单调递增、签名按页序记录，与串行
    路径逐字节一致。``should_stop`` 在**提交每一页前**问一次；已经提交在飞的页
    会写完再停（最多 workers 页）。单页或单核机器仍走原串行路径。
    """
    dest = Path(dest_dir)
    pages = [
        page for page in (
            normalize_page(raw) for raw in (doc or {}).get("pages") or []
        ) if page is not None
    ]
    wanted = None if only is None else [int(index) for index in only]
    written: list[Path] = []
    with _COMPOSE_LOCK:
        if not pages:
            _sweep_stale(dest, 0)
            return written
        dest.mkdir(parents=True, exist_ok=True)
        total = len(pages)
        # ⚠️ 迭代顺序 = ``only`` 给的顺序（全量时是文档顺序）：调用方把"用户正看着
        #    的那一页"排前面，先写它。
        order = (
            range(total) if wanted is None
            else [index for index in wanted if 0 <= index < total]
        )
        def _target_for(index: int, page: dict) -> Path:
            return (
                dest / FILE_FMT.format(index + 1)
                if suffix_for is None
                else product_path(dest, index, page)
            )

        workers = _compose_worker_count(len(order))
        if workers <= 1:
            for index in order:
                # 退出收尾：每页开始前问一次（见 ``should_stop`` 的说明）。
                if should_stop is not None:
                    try:
                        if should_stop():
                            break
                    except Exception:  # noqa: BLE001 - 判停失败按"继续"处理
                        pass
                page = pages[index]
                target = _target_for(index, page)
                # 快速路径：透明底/白底 + 纯黑二值墨 P 源（去底色产物的常态形态）
                # 直接算墨蒙版并按底色写紧凑调色板 PNG；与旧路径逐像素、逐字节一致
                # （见 ``_compose_alpha_canvas`` / ``_save_alpha_page_atomic``）。
                # JPEG 成品需要白底压平，仍转回 RGBA 交给 _save_page_atomic（合成段同样受益）。
                alpha = None
                try:
                    alpha = _compose_alpha_canvas(page, background)
                except Exception:  # noqa: BLE001 - 快速路径异常回退旧路径
                    alpha = None
                try:
                    if alpha is None:
                        image = _compose_page_legacy(page, background)
                    elif target.suffix.lower() in _JPG_SUFFIXES:
                        image = _alpha_to_rgba(alpha, background)
                    else:
                        image = None
                except Exception:  # noqa: BLE001 - 单页失败不影响其余页
                    _report_page(report, index + 1, total)
                    continue
                # 同一页号、**别的后缀**的旧成品要先删：格式随源图一变（png↔jpg）
                # 旧文件会留下，第四步把它当成同一页的**第二页**打进 PDF。
                _drop_other_format(dest, index + 1, target.suffix.lower())
                try:
                    if image is None:
                        _save_alpha_page_atomic(alpha, target, background)
                    else:
                        _save_page_atomic(image, target)
                except OSError as exc:
                    # 合成本身没问题、只是写不下去（PDF 正被外部程序打开等）：
                    # 记一笔继续下一页，别让整轮拼版白跑。
                    print(f"[imposition] 第 {index + 1} 页写盘失败：{exc}")
                    _report_page(report, index + 1, total)
                    continue
                written.append(target)
                _notify_written(on_written, index, page)
                _report_page(report, index + 1, total)
        else:
            from concurrent.futures import ThreadPoolExecutor

            with ThreadPoolExecutor(max_workers=workers) as executor:
                pending: dict[int, object] = {}
                next_submit = 0
                stop_requested = False

                def _ask_stop() -> bool:
                    nonlocal stop_requested
                    if stop_requested:
                        return True
                    if should_stop is None:
                        return False
                    try:
                        if should_stop():
                            stop_requested = True
                    except Exception:  # noqa: BLE001 - 判停失败按"继续"处理
                        pass
                    return stop_requested

                def _fill() -> None:
                    nonlocal next_submit
                    while (not stop_requested and next_submit < len(order)
                           and len(pending) < workers):
                        if _ask_stop():
                            break
                        pos = next_submit
                        next_submit += 1
                        index = order[pos]
                        page = pages[index]
                        target = _target_for(index, page)
                        pending[pos] = executor.submit(
                            _prepare_page_bytes, page, target, background
                        )

                pos = 0
                _fill()
                while pos in pending:
                    future = pending.pop(pos)
                    index = order[pos]
                    page = pages[index]
                    target = _target_for(index, page)
                    pos += 1
                    try:
                        data = future.result()
                    except OSError as exc:
                        print(f"[imposition] 第 {index + 1} 页写盘失败：{exc}")
                        _report_page(report, index + 1, total)
                        _fill()
                        continue
                    if data is None:
                        _report_page(report, index + 1, total)
                        _fill()
                        continue
                    # 同一页号、**别的后缀**的旧成品要先删：格式随源图一变（png↔jpg）
                    # 旧文件会留下，第四步把它当成同一页的**第二页**打进 PDF。
                    _drop_other_format(dest, index + 1, target.suffix.lower())
                    try:
                        write_bytes_atomic(target, data)
                    except OSError as exc:
                        print(f"[imposition] 第 {index + 1} 页写盘失败：{exc}")
                        _report_page(report, index + 1, total)
                        _fill()
                        continue
                    written.append(target)
                    _notify_written(on_written, index, page)
                    _report_page(report, index + 1, total)
                    _fill()
        # ⚠️ 清理基准是**页数**而不是"写成功的文件数"：文件名按页序下标取，
        # 中间某一页合成失败会留下编号空洞（0001 / 0003），按写成功数（2）去清
        # 会**误删 0003**——把一页好内容清掉比留个空洞严重得多。
        # ⚠️ 增量合成（``only``）也要清：删页/换格式留下的残留同样得扫掉。
        _sweep_stale(dest, len(pages))
    return written


def _notify_written(on_written, index: int, page: dict) -> None:
    """把「第 index 页已成功写盘」告诉可选回调（见 ``compose_doc`` 的说明）。

    ⚠️ 回调抛异常必须吞掉：签名记录是**旁路**，绝不能因此中断整轮合成。
    """
    if on_written is None:
        return
    try:
        on_written(index, page)
    except Exception:  # noqa: BLE001 - 回写签名失败只影响下次增量，不影响成品
        pass


def _report_page(report, done: int, total: int) -> None:
    """把"第 done / total 页处理完了"报给可选回调。

    ⚠️ 回调自身抛异常必须吞掉：它是纯旁路（进度显示），带崩合成才是真事故。
    """
    if report is None:
        return
    try:
        report(done, total)
    except Exception:  # noqa: BLE001 - 进度汇报失败绝不能中断合成
        pass


def _sweep_stale(dest: Path, keep: int) -> None:
    """删掉 ``dest`` 里序号大于 ``keep`` 的成品页（``数字.png`` / ``数字.jpg``）。

    ⚠️ 后缀认**两种**（见 :func:`is_product_file`）：格式从 png 切到 jpg（或反之）
    时上一轮多出来的页会**留在盘上**，第四步会把它们当成页打进 PDF。
    """
    if not dest.exists():
        return
    for candidate in dest.iterdir():
        if not is_product_file(candidate):
            continue
        if int(candidate.stem) > keep:
            try:
                candidate.unlink()
            except OSError:
                pass


def _drop_other_format(dest: Path, page_number: int, keep_suffix: str) -> None:
    """删掉**同一页号、别的后缀**的旧成品（``0001.jpg`` 对 ``0001.png``）。

    ⚠️ 这一条与 :func:`_sweep_stale` 分工不同、缺一不可：那个按**页数**清"多出来
    的页"，只管页号 > keep；而"同一页换了格式"（源图从 png 换成 jpg，或反之）
    留下的是**同页号、不同后缀**的文件——第四步会把同一页当成两页打进 PDF。
    """
    for suffix in _PRODUCT_SUFFIXES:
        if suffix == keep_suffix:
            continue
        stale = dest / f"{page_number:04d}{suffix}"
        if stale.is_file():
            try:
                stale.unlink()
            except OSError:
                pass
