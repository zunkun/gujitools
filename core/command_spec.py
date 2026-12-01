"""
File: core/command_spec.py
命令规格：参数默认值、枚举取值与校验规则的**唯一事实来源**。

设计目标：
- cli 侧（`CommandArgs._build_args`）与 desktop 侧（`print_params.DEFAULT_PARAMS`）
  原先各维护一份默认值，改一处必漏另一处；本模块把这些定义收敛到一处；
- 枚举值（纸张、方向、输出类型等）与校验规则同理，避免「命令行拒绝、界面放过」；
- 本模块是纯数据 + 纯函数，不导入任何上层模块，也不做 I/O。

新增命令或参数时，只需在 `COMMAND_SPECS` 登记一次。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Tuple

from utils.color_utils import parse_color as _parse_color_impl
from utils.units import DEFAULT_RENDER_DPI
from utils.image_utils import (
    REMBG_BLUR_MAX,
    REMBG_DEFAULT_BLUR,
    REMBG_DEFAULT_ENABLE_SEAL,
    REMBG_DEFAULT_FEATHER,
    REMBG_DEFAULT_OFFSET,
    REMBG_DEFAULT_SEAL_AREA,
    REMBG_DEFAULT_SEAL_COLOR,
    REMBG_DEFAULT_SEAL_MIN_SAT,
    REMBG_DEFAULT_SAMPLE,
    REMBG_DEFAULT_TYPE,
    REMBG_FEATHER_MAX,
    REMBG_SAMPLE_MAX,
)
from utils.rembg_algorithms import (
    ALGORITHM_KEYS,
    REMBG_DEFAULT_ALGORITHM,
    REMBG_DEFAULT_K,
    REMBG_DEFAULT_WINDOW,
)
from utils.margin_utils import (
    DEFAULT_PAGE_MARGINS as _DEFAULT_PAGE_MARGINS,
    normalize_margin as _normalize_margin_impl,
)
from utils.page_layout import (
    DEFAULT_PAGE_NUMBER_FORMAT as _DEFAULT_NUMBER_FORMAT,
    DEFAULT_PAGE_NUMBER_PREFIX as _DEFAULT_NUMBER_PREFIX,
    DEFAULT_PAGE_NUMBER_SUFFIX as _DEFAULT_NUMBER_SUFFIX,
)

# ---------------------------------------------------------------- 通用枚举

PAPER_SIZES: Tuple[str, ...] = ("A3", "A4", "A5", "B5")
ORIENTATIONS: Tuple[str, ...] = ("landscape", "portrait")
POSITIONS: Tuple[str, ...] = ("top", "bottom")
TEXT_ORIENTATIONS: Tuple[str, ...] = ("vertical", "horizontal")
#: 页码样式枚举（与 utils/string_utils.format_page_number 认得的样式一致）；
#: 不校验的话拼错的值会被 format_page_number **静默回落中文数字**（审计 #14）
PAGE_NUMBER_FORMATS: Tuple[str, ...] = ("chinese", "arabic", "ganzhi")
TITLE_SIDES: Tuple[str, ...] = ("left", "right", "both")
#: 命令能**写出**的图片格式。
#: ⚠️ 名字不能叫 IMAGE_EXTS（2026-09-26 审计）：`utils/file_utils.IMAGE_EXTS`
#: 是"**能读进来**的输入格式"（8 种），两者含义完全不同却同名，极易误用。
#: 这里是输出侧，且必须与 `cli/cli_args.py` 里 argparse 的 choices 完全一致
#: （以前 argparse 宣传 tiff、校验器只允许 jpg/png，用户按 --help 操作反而失败）。
OUTPUT_IMAGE_EXTS: Tuple[str, ...] = ("jpg", "png", "tiff")
REMBG_TYPES: Tuple[int, ...] = (1, 2, 3)
#: 去底色阈值算法枚举（唯一定义处：``utils.rembg_algorithms.ALGORITHMS``）。
REMBG_ALGORITHMS: Tuple[str, ...] = ALGORITHM_KEYS

# 边距默认值（print）
DEFAULT_PAGE_MARGINS: List[int] = [int(v) for v in _DEFAULT_PAGE_MARGINS]

#: 通用页边距的取值区间（mm）。**唯一定义处**：校验器
#: （`_validate_print`）与桌面表单（`panels/print_params.parse_margin4`）都读它，
#: 免得界面放行 -300 而校验只接受到 -100（用户点「生成PDF」才看到报错）。
#:
#: - 上界 100：边距太大会把可排版区域挤成负数（`avail_h = page_h - mt - mb`），
#:   图片框算出负宽高传给 `pdf.image()`；
#: - 下界 -100（用户 2026-11-21 要求「设 0 还不合适就继续往负值设」）：负边距让
#:   图片顶出纸边、超出部分被裁掉，等于按纸宽放大再裁边；再往负走，可用区宽高
#:   会成倍膨胀，`print.py` 按它 × 300dpi 算 `max_w_px/max_h_px`，会把内存吃光。
PRINT_MARGIN_LIMIT_MM: int = 100
PRINT_MARGIN_MIN_MM: int = -PRINT_MARGIN_LIMIT_MM


# ---------------------------------------------------------------- CSS 简写


def normalize_margin(
    value: Any, default: Optional[List[float]] = None
) -> Optional[List[float]]:
    """把 CSS 风格的 margin 简写标准化为 [上, 右, 下, 左]。

    实现委托 utils.margin_utils.normalize_margin（最低层），使命令行、
    GUI 表单与 PDF 生成三方共用同一份规则，不再各自实现。
    """
    return _normalize_margin_impl(value, default=default)


def validate_border(border: Any) -> None:
    """校验 border 参数；支持 None / "30" / "20,30" / "20,30,25" / "20,30,20,25"。"""
    if border is None:
        return
    parts = str(border).strip().split(",")
    if len(parts) not in (1, 2, 3, 4):
        raise ValueError(
            f"border 格式错误，支持1/2/3/4个数字；示例：30｜20,30｜20,30,25｜20,30,20,25；输入:{border}"
        )
    try:
        nums = [int(p) for p in parts]
    except ValueError as exc:
        # 显式 from exc：保留原始异常链（pylint raise-missing-from），
        # 排查时能看到到底是哪一个 token 转不出整数
        raise ValueError(f"border 必须为数字，输入:{border}") from exc
    # ⚠️ 边距要有上界（2026-09-26 第二轮审计）：`border 2000`（mm）会换算成
    #    ~23622px 的四周留白，画布 (宽+47244)×(高+47244)×3 字节 ≈ 数 GB/张，
    #    ×并发线程数直接 OOM——与 page_margins 的 100mm 上界同一口径。
    _BORDER_MAX_MM = 100
    for n in nums:
        if n < 0:
            raise ValueError(f"border 边距不能为负数，输入值 {n}")
        if n > _BORDER_MAX_MM:
            raise ValueError(
                f"border 单边不能超过 {_BORDER_MAX_MM}mm，当前={n}"
                "（边距太大会把输出画布撑爆内存）"
            )


#: ``pdf_name`` 的黑名单字符与 Windows 保留设备名（2026-09-26 第二轮审计）：
#: 用户输入会直接拼成输出文件名，不加校验时
#: - 含 ``<>:"|?*`` 或路径分隔符 → OSError / 在任务目录外建目录；
#: - 叫 ``con.pdf``/``nul.pdf`` 等 → **写进设备**，阶段报成功但磁盘无文件；
#: - 结尾空格/点被 Windows 静默剥离；超长（长书名 stem + ``[重制].pdf``）超
#:   NTFS 255 上限直接失败。
_PDF_NAME_ILLEGAL = set('<>:"|?*/\\')
_PDF_NAME_RESERVED = frozenset(
    {"CON", "PRN", "AUX", "NUL",
     *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}
)
_PDF_NAME_MAX = 200  # NTFS 单文件名上限 255，给「stem+[重制].pdf」和临时名留余量


def validate_pdf_name(name: Any) -> None:
    """校验 print 的输出 PDF 文件名；None/空白 = 用默认名，放行。"""
    if name is None:
        return
    if not isinstance(name, str):
        raise ValueError("pdf_name 必须为字符串")
    value = name.strip()
    if not value:
        return
    if len(value) > _PDF_NAME_MAX:
        raise ValueError(f"pdf_name 过长（>{_PDF_NAME_MAX} 字符），当前 {len(value)}")
    bad = sorted({ch for ch in value if ch in _PDF_NAME_ILLEGAL})
    if bad:
        raise ValueError(
            f"pdf_name 不能包含 {''.join(bad)} 这些字符：{value!r}"
        )
    stem = value[:-4] if value.lower().endswith(".pdf") else value
    if stem.rstrip(" .").upper() in _PDF_NAME_RESERVED:
        raise ValueError(
            f"pdf_name 不能使用 Windows 保留设备名（CON/NUL/COM1…）：{value!r}"
        )


def parse_color(value: Any) -> Tuple[int, int, int]:
    """解析颜色为 (r, g, b) 整数元组，取值域 [0,255]。

    实现委托 utils.color_utils.parse_color（最低层），命令行与 GUI 共用，
    非法输入抛 ValueError，不做静默降级。
    """
    return _parse_color_impl(value)


def validate_color_fields(args) -> None:
    """校验 print 命令中的颜色参数（title_color / page_number_color）。"""
    for key in ("title_color", "page_number_color"):
        value = args.get(key)
        if value is not None:
            parse_color(value)


def _check_choice(value: Any, allowed: Tuple, label: str) -> None:
    """通用枚举校验。"""
    if value not in allowed:
        raise ValueError(f"{label} 仅允许 {'/'.join(map(str, allowed))}，当前={value}")


# ---------------------------------------------------------------- 规格描述


@dataclass(frozen=True)
class CommandSpec:
    """单个命令的参数规格。

    属性:
        name: 命令名。
        defaults: 参数名 → 默认值。用户未显式提供时注入。
        validators: 校验函数列表，每个函数接收 ArgsProvider 并可能抛 ValueError。
        ui_groups: GUI 表单分组（可选），供 desktop 面板生成表单时参考。
    """

    name: str
    defaults: Dict[str, Any] = field(default_factory=dict)
    validators: Tuple[Callable[[Any], None], ...] = ()


# ---------------------------------------------------------------- 各命令校验器


def _validate_extract(args) -> None:
    if args.get("zoom") < 1:
        raise ValueError(f"zoom 缩放因子必须 >=1，当前={args.get('zoom')}")
    dpi = args.get("dpi")
    if dpi is not None and not (72 <= float(dpi) <= 1200):
        raise ValueError(f"dpi 必须在 72~1200 之间，当前={dpi}")
    if args.get("batch_size") < 1:
        raise ValueError(f"batch‑size 必须 >=1，当前={args.get('batch_size')}")
    _check_choice(args.get("ext"), OUTPUT_IMAGE_EXTS, "ext")
    start, end = args.get("start"), args.get("end")
    if start is not None and start < 1:
        raise ValueError(f"start 页码必须 >=1，当前={start}")
    if end is not None and end < 1:
        raise ValueError(f"end 页码必须 >=1，当前={end}")
    if start is not None and end is not None and start > end:
        raise ValueError(f"start({start}) 不能大于 end({end})")
    pages = args.get("pages")
    if pages is not None:
        allowed = set("0123456789,-")
        if any(ch not in allowed for ch in str(pages)):
            raise ValueError(f"pages 包含非法字符，示例：1,2,5‑7；输入:{pages}")


def _validate_crop(args) -> None:
    _check_choice(args.get("ext"), OUTPUT_IMAGE_EXTS, "ext")
    validate_border(args.get("border"))


def _validate_rembg(args) -> None:
    # ⚠️ 2026-10-22 起 rembg **不再有 area / border**：去底色就是整张图去底色，
    #    按检测框裁图挪到了「检测文本框」的「提交本次任务」（见 detect/submit）。
    _check_choice(args.get("type"), REMBG_TYPES, "type")
    _check_choice(args.get("algorithm"), REMBG_ALGORITHMS, "algorithm")
    if args.get("sealarea") < 1:
        raise ValueError(f"sealarea 印章面积阈值必须 >=1，当前={args.get('sealarea')}")
    sat = args.get("sealmin_sat")
    if not (0 <= sat <= 255):
        raise ValueError(f"sealmin_sat 取值范围0‑255，当前={sat}")
    window = args.get("window")
    if window is not None and int(window) < 3:
        raise ValueError(f"window 局部窗口边长必须 >=3，当前={window}")
    k = args.get("k")
    if k is not None and not (0 <= float(k) <= 1):
        raise ValueError(f"k 局部算法灵敏度取值范围0‑1，当前={k}")
    blur = args.get("blur")
    if blur is not None and not (0 <= int(blur) <= REMBG_BLUR_MAX):
        raise ValueError(
            f"blur 高斯模糊半径取值范围0‑{REMBG_BLUR_MAX}，当前={blur}"
        )
    feather = args.get("feather")
    if feather is not None and not (0 <= int(feather) <= REMBG_FEATHER_MAX):
        raise ValueError(
            f"feather 高斯羽化半径取值范围0‑{REMBG_FEATHER_MAX}，当前={feather}"
        )
    sample = args.get("sample")
    if sample is not None and not (1 <= int(sample) <= REMBG_SAMPLE_MAX):
        raise ValueError(
            f"sample 取样倍数取值范围1‑{REMBG_SAMPLE_MAX}（1=不取样），"
            f"当前={sample}"
        )


def _validate_cropremove(args) -> None:
    _check_choice(args.get("type"), REMBG_TYPES, "type")
    if args.get("sealarea") < 1:
        raise ValueError(f"sealarea 印章面积阈值必须 >=1，当前={args.get('sealarea')}")
    sat = args.get("sealmin_sat")
    if not (0 <= sat <= 255):
        raise ValueError(f"sealmin_sat 取值范围0‑255，当前={sat}")
    validate_border(args.get("border"))


def _validate_detect(args) -> None:
    """校验 detect 参数。

    **只校验取值范围，不强制 `--save`。**

    为什么不在校验层拒绝「不带 `--save`」：`CommandArgs.validate()` 是 CLI
    与 GUI **共用**的。GUI 的 detect 阶段本来就不落盘（坐标经事件通道交给
    界面画框），若在此处强制 save，会把 GUI 一并拦死。

    「命令行空跑」的拒绝放在 CLI 入口（`cli.__main__._reject_dry_run`），
    因为只有命令行语境下「不落盘」才等于「白算一趟」；作为代码调用
    （`functions.detect.DetectFunction` / `detect_page_boxes`）当中间步骤
    使用时必须保持可用。
    """
    _check_choice(
        str(args.get("ext") or "png").lower().lstrip("."),
        OUTPUT_IMAGE_EXTS, "ext"
    )


def _validate_print(args) -> None:
    paper = args.get("paper_size")
    if not isinstance(paper, str) or paper.strip().upper() not in PAPER_SIZES:
        raise ValueError(f"paper_size 仅支持 {'、'.join(PAPER_SIZES)}，当前={paper}")
    _check_choice(args.get("orientation"), ORIENTATIONS, "orientation")

    pdf_name = args.get("pdf_name")
    validate_pdf_name(pdf_name)

    # ⚠️ 边距要有**上界**（2026-09-26 审计）：只校验"非负"时，
    #    `page_margins: [200,0,200,0]`（A4 高 297mm）会让排版里
    #    `avail_h = page_h - mt - mb` 变成负数 → 图片框算出**负宽高**传给
    #    `pdf.image()`，产出畸形 PDF 或直接报错。上界按"纸上还得放得下东西"取，
    #    不按纸张尺寸算（这里不知道纸张），给一个宽松但安全的值：100mm。
    #
    # ⚠️ **允许负值**（用户 2026-11-21）：「设成 0 还不合适，可以继续往负值设」。
    #    负边距 = 让图片**顶出纸边**（超出部分被纸张裁掉），等于按纸宽放大再裁边，
    #    古籍影印常用来切掉扫描件自带的白边。下界取对称的 -100mm：可用区宽高会
    #    随负值成倍膨胀（`print.py` 按可用区 × 300dpi 定 `max_w_px/max_h_px`），
    #    再放开就变成"每页多算出上亿像素"，逐个 worker 加载直接吃光内存。
    for key in ("page_margins", "left_page_margins", "right_page_margins"):
        val = args.get(key)
        if val is not None:
            if not isinstance(val, list) or len(val) != 4:
                raise ValueError(f"{key} 应为四元素列表")
            if any(
                not isinstance(v, (int, float))
                or v != v  # NaN
                for v in val
            ):
                raise ValueError(f"{key} 中的值必须为数字")
            if any(v < PRINT_MARGIN_MIN_MM or v > PRINT_MARGIN_LIMIT_MM for v in val):
                raise ValueError(
                    f"{key} 中的值不能超过 {PRINT_MARGIN_LIMIT_MM}mm"
                    f"、也不能低于 {PRINT_MARGIN_MIN_MM}mm，当前={val}"
                    "（正值 = 留白；负值 = 图片顶出纸边、超出部分被裁掉）"
                )

    _check_choice(args.get("title_position"), POSITIONS, "title_position")
    _check_choice(args.get("page_number_position"), POSITIONS, "page_number_position")
    for key in ("title_orientation", "page_number_orientation"):
        _check_choice(args.get(key), TEXT_ORIENTATIONS, key)
    # 页码样式必须显式校验（2026-09-26 审计 #14）：不校验时拼错的值
    # （如 roman）会被 format_page_number 静默回落成中文数字
    _check_choice(
        args.get("page_number_format"),
        PAGE_NUMBER_FORMATS, "page_number_format",
    )

    # 标题/页码「距页边」：与 page_margins 同一套上界，但**仍要求非负**——
    # 通用边距为负是「图片顶出纸边」，而文字距页边为负等于把标题/页码画到纸外
    # （用户看不见，只会以为没生效）；真要隐藏文字，请关掉对应的打印开关。
    for key in ("title_margins", "page_number_margins"):
        val = args.get(key)
        if val is None or (isinstance(val, str) and not val.strip()):
            continue
        parsed = normalize_margin(val, default=None)
        if parsed is None:
            raise ValueError(f"{key} 应为 1/2/3/4 个数字（mm），当前={val}")
        if any(v < 0 for v in parsed):
            raise ValueError(f"{key} 中的值不能为负数")
        if any(v > PRINT_MARGIN_LIMIT_MM for v in parsed):
            raise ValueError(
                f"{key} 中的值不能超过 {PRINT_MARGIN_LIMIT_MM}mm，当前={val}"
            )

    start, end = args.get("page_number_start_page"), args.get("page_number_end_page")
    if start is not None and (not isinstance(start, int) or start < 1):
        raise ValueError(f"page_number_start_page 必须为 >=1 的整数，当前={start}")
    if end is not None and (not isinstance(end, int) or end < 1):
        raise ValueError(f"page_number_end_page 必须为 >=1 的整数，当前={end}")
    if start is not None and end is not None and start > end:
        raise ValueError(f"start({start}) 不能大于 end({end})")

    # ⚠️ 字号与页码基数也要校验（2026-09-26 审计）：原实现不校验，
    #    负字号会让 `char_h_mm` 为负、文字落点算到纸外；`page_number_base`
    #    写成非数字则直接在 `int()` 处抛**未捕获**异常（用户看到 traceback）。
    for key in ("title_font_size", "page_number_font_size"):
        val = args.get(key)
        if val is None:
            continue
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            raise ValueError(f"{key} 必须为数字（pt），当前={val!r}")
        if not 1 <= float(val) <= 500:
            raise ValueError(f"{key} 必须在 1~500 之间（pt），当前={val}")
    base = args.get("page_number_base")
    if base is not None:
        if isinstance(base, bool) or not isinstance(base, int):
            raise ValueError(f"page_number_base 必须为整数（页码基数），当前={base!r}")
        if not -100000 <= base <= 100000:
            raise ValueError(f"page_number_base 超出合理范围，当前={base}")

    nodes = args.get("title_switch_nodes")
    if nodes is not None:
        if not isinstance(nodes, list):
            raise ValueError("title_switch_nodes 必须为列表")
        for item in nodes:
            if not isinstance(item, (list, tuple)) or len(item) < 2:
                raise ValueError(
                    "title_switch_nodes 每项必须为 [页码, 标题] 或 [页码, 标题, side]"
                )
            try:
                int(item[0])
            except (ValueError, TypeError) as exc:
                raise ValueError("标题切换节点页码必须为整数") from exc
            if len(item) > 3:
                raise ValueError("每项最多3个元素")
            if len(item) == 3 and item[2] not in TITLE_SIDES:
                raise ValueError("side 仅允许 left/right/both")

    # 颜色必须合法：非法值若静默降级为黑色，用户只会看到一张黑字 PDF
    validate_color_fields(args)


# ---------------------------------------------------------------- print 默认值

# 标题/页码「距纸张边界」的默认值（mm，[上,右,下,左]）。
#
# 只有**两处**输入，别再散出第三个数字：
#   - 横向（左/右）：用户指定 10mm —— 不再跟页边距走除法（旧行为是左页
#     left/2、右页 right-6）。
#   - 纵向：跟随 `DEFAULT_PAGE_MARGINS` —— 标题的上边距 = page_margins[0]、页码的
#     下边距 = page_margins[2]，这样文字与图片**贴同一条边**（用户要求）。
#     缺席的那一侧填 0（标题不涉外边距、页码不涉上边距），底层读不到它。
#
# ⚠️ 改 `page_margins` 的默认值，这里的纵向会跟着变——这是刻意的，只有一份定义。
TEXT_SIDE_MARGIN_MM: float = 10.0

# 标题：上跟 page_margins[0]，左右各 TEXT_SIDE_MARGIN_MM，下缺席。
TITLE_MARGIN_DEFAULTS: List[float] = [
    float(_DEFAULT_PAGE_MARGINS[0]),
    TEXT_SIDE_MARGIN_MM,
    0.0,
    TEXT_SIDE_MARGIN_MM,
]

# 页码：下跟 page_margins[2]，左右同标题，上缺席。
PAGE_NUMBER_MARGIN_DEFAULTS: List[float] = [
    0.0,
    TEXT_SIDE_MARGIN_MM,
    float(_DEFAULT_PAGE_MARGINS[2]),
    TEXT_SIDE_MARGIN_MM,
]

def border_has_padding(border) -> bool:
    """上游 crop/rembg 的 border 是否真正加过留白（非 None/空/全 0）。

    用于 print 第四步的边距级联：上游已设真实留白时，第四步的通用边距
    默认回落为 0，避免「图片内留白 + 页面边距」双重留白。border 的取值
    形态同 ``validate_border``：``None`` / ``""`` / ``"30"`` / ``"20,30"`` /
    ``"20,30,25,35"``（逗号可用中文逗号）。
    """
    if border is None:
        return False
    text = str(border).strip()
    if not text:
        return False
    parts = [p for p in text.replace("，", ",").split(",") if p.strip()]
    if not parts:
        return False
    try:
        return any(float(p) > 0 for p in parts)
    except ValueError:
        return False


def effective_page_margin_default(upstream_border=None) -> List[float]:
    """print 第四步的通用边距默认值（受上游 border 级联）。

    - 上游 crop/rembg 已设真实留白（``border_has_padding`` 为真）→ 默认 ``[0,0,0,0]``；
    - 否则（第四步独立运行、CLI、或上游 border 为 None/0）→ 保持内置默认 20。

    ⚠️ 只决定「默认值」：用户在表单/CLI 显式给了 ``page_margins`` 时一律以
    用户值为准（见 ``functions/print.py`` 的 ``or`` 兜底）。
    """
    if border_has_padding(upstream_border):
        return [0.0, 0.0, 0.0, 0.0]
    return list(DEFAULT_PAGE_MARGINS)


# GUI 表单与命令行共用的 print 默认参数。
# 注意：pdf_name 与 store.print_output_pdf 的默认文件名保持一致。
PRINT_DEFAULTS: Dict[str, Any] = {
    "pdf_name": None,
    "paper_size": "A4",
    "orientation": "landscape",
    # 原比例缩放：True（默认）= 图片按原始宽高比缩放到纸面，不拉伸；
    # False = 图片**铺满**可用区域（受 page_margins 约束），且版面编辑器
    # 给出上/下/左/右四个边手柄，可自由拉伸改变比例。
    # ⚠️ 与「版面编辑器逐图 rect」的关系：rect 一旦存在就原样采用（所见即所得），
    # 本键只决定**自动排版**（没有 rect 的页）与画布的拖拽手感。
    "keep_ratio": True,
    "page_margins": list(DEFAULT_PAGE_MARGINS),
    "left_page_margins": None,
    "right_page_margins": None,
    "title_printing": False,
    "title_text": "",
    "title_font_size": 20,
    # 标题字体：字体显示名 / 文件路径 / 文件名（如 "仿宋"），
    # None = 自动（仿宋优先），缺字沿降级链顺延到宋体-ExtB 等补字字体。
    "title_font": None,
    "title_color": "0,0,0",
    "title_position": "top",
    "title_orientation": "vertical",
    # 标题/页码「距纸张边界」的距离（mm，[上,右,下,左]）。
    # 默认值见上方 TITLE_MARGIN_DEFAULTS / PAGE_NUMBER_MARGIN_DEFAULTS：
    # 横向 10mm，纵向跟随 page_margins（标题贴 top、页码贴 bottom）。
    # ⚠️ 显式写 `null` 才走旧行为分支（`utils.page_layout._text_anchor`
    # 的 `insets is None`），老配置若想保持原样就写 null。
    "title_margins": list(TITLE_MARGIN_DEFAULTS),
    "page_number_margins": list(PAGE_NUMBER_MARGIN_DEFAULTS),
    "title_switch_nodes": None,
    "page_number_printing": False,
    "page_number_start_page": 1,
    "page_number_end_page": None,
    "page_number_base": 0,
    "page_number_font_size": 20,
    # 页码字体：与 title_font 同规则，两者互不影响
    "page_number_font": None,
    # 页码样式与前后缀：默认「第X頁」（历史形态）。
    # chinese=中文数字 / arabic=阿拉伯数字 / ganzhi=干支（六十甲子）；
    # 前缀后缀原样拼接，想排「第 5 页」就把前缀写成 "第 "。
    "page_number_format": _DEFAULT_NUMBER_FORMAT,
    "page_number_prefix": _DEFAULT_NUMBER_PREFIX,
    "page_number_suffix": _DEFAULT_NUMBER_SUFFIX,
    "page_number_color": "0,0,0",
    "page_number_position": "bottom",
    "page_number_orientation": "vertical",
    "skip_pages": None,
    "files": None,
    # 运行时由 GUI runner 注入的上游（第三步 rembg/crop）border：用于 print
    # 第四步的通用边距级联默认（border 非 0 → 默认 0）。CLI 不传（默认 None），
    # 故 CLI 第四步普通边距保持内置默认 20。不出现在表单/模板里。
    "upstream_border": None,
    # 第四步「版面编辑器」逐图坐标覆盖：{页号(1-based): [x_mm, y_mm, w_mm, h_mm]}。
    # 由 GUI 从 print.json 的 pages[].rect 收集后注入；给定页直接用它作图片框，
    # 不再由 page_margins 推导。CLI 不传（默认 None）→ 全部走自动排版。
    "page_rects": None,
    # 逐图旋转覆盖：{页号(1-based): 角度}（float，顺时针为正，(-180, 180]）。
    # 与 page_rects 同源，由 GUI 从 pages[].rotate 收集；PDF 侧先把位图转正、
    # 再按旋转后的外接框贴进 page_rects 的框。
    "page_rotations": None,
}

# GUI 表单的初次默认值（面向用户，比 CLI 更「已开启」一些）
#
# 与 CLI 的差异**只有「开关类」**：标题/页码默认开启、给一个示例书名和文件名。
# 数值类参数（字号、边距等）一律**不在这里重复**——直接吃 `PRINT_DEFAULTS`，
# 改一处两边同时生效（用户要求：默认值只保留一份，三层保持一致）。
PRINT_FORM_DEFAULTS: Dict[str, Any] = {
    # 列表值单独拷一份：两个表不再共享同一个 list 对象，避免就地修改串味
    **{k: (list(v) if isinstance(v, list) else v) for k, v in PRINT_DEFAULTS.items()},
    "title_text": "古籍名称",
    "pdf_name": "print.pdf",
    "title_printing": True,
    "title_switch_nodes": [],
    "page_number_printing": True,
    "skip_pages": [],
}


# ---------------------------------------------------------------- 命令表

COMMAND_SPECS: Dict[str, CommandSpec] = {
    "extract": CommandSpec(
        name="extract",
        defaults={
            "zoom": 1,
            # 整页渲染的 DPI 下限。矢量 PDF（没有内嵌图）在 zoom=1 时只会
            # 渲染出 72 DPI，去底色后打回 PDF 必然发虚，因此默认补到 300。
            # 取内嵌图时按原图字节落盘，不受这个值影响。
            "dpi": DEFAULT_RENDER_DPI,
            "quick": True,
            "ext": "jpg",
            "pages": None,
            "start": None,
            "end": None,
            "batch_size": 4,
        },
        validators=(_validate_extract,),
    ),
    "crop": CommandSpec(
        name="crop",
        defaults={"border": None, "ext": "png"},
        validators=(_validate_crop,),
    ),
    "rembg": CommandSpec(
        name="rembg",
        defaults={
            # 值来自 utils/image_utils.py / utils/rembg_algorithms.py 的常量
            # （那里是唯一定义处）
            "offset": REMBG_DEFAULT_OFFSET,
            "algorithm": REMBG_DEFAULT_ALGORITHM,
            "window": REMBG_DEFAULT_WINDOW,
            "k": REMBG_DEFAULT_K,
            "type": REMBG_DEFAULT_TYPE,
            "seal": REMBG_DEFAULT_ENABLE_SEAL,
            "sealcolor": REMBG_DEFAULT_SEAL_COLOR,
            "sealarea": REMBG_DEFAULT_SEAL_AREA,
            "sealmin_sat": REMBG_DEFAULT_SEAL_MIN_SAT,
            # 阈值前的可选预处理：0 = 关闭（默认），保证历史产物不变。
            # （没有 sharpen：产物是二值/原灰度上色，锐化只挪掩码边界，见
            #   utils/image_utils.py::preprocess_gray 的说明。）
            "blur": REMBG_DEFAULT_BLUR,
            # 阈值后的可选高斯羽化：0 = 关闭（默认）。
            "feather": REMBG_DEFAULT_FEATHER,
            # 取样倍数（下拉只有 1/2/3/4 四档）：1 = 不取样（默认，历史产物
            # 不变）；N>=2 = 整页按 N 倍插值取样后去底、出口缩回原尺寸。倍数
            # 越大抗锯齿越强、越慢、体积越大。桌面面板勾选后才生效。
            "sample": REMBG_DEFAULT_SAMPLE,
        },
        # ⚠️ 2026-10-22 用户口径：**去掉 area / border**——「去底色直接输入图片
        #    是怎样的，直接整个图片去底色」。按框裁图不再是这一步的事，而是
        #    「检测文本框」的「提交本次任务」（area 参数随之搬到 detect）。
        #    留在这里等于留两个"界面能填、函数不读"的假参数。
        # 注意：这里**没有** ext。rembg 的输出格式固定为 PNG
        # （type=2 的 1bit 单色位图只有 PNG 能无损承载），
        # functions/rembg.py 里不读 ext，模板也不要提供该键。
        validators=(_validate_rembg,),
    ),
    "cropremove": CommandSpec(
        name="cropremove",
        defaults={
            # ⚠️ 与 rembg 段同样引用 utils/image_utils 的常量（唯一定义处）：
            #    手抄一份的话，改 rembg 默认值时这里必漏（2026-09-26 审计 #17）
            "offset": REMBG_DEFAULT_OFFSET,
            "type": REMBG_DEFAULT_TYPE,
            "seal": REMBG_DEFAULT_ENABLE_SEAL,
            "ext": "png",
            "sealcolor": REMBG_DEFAULT_SEAL_COLOR,
            "sealarea": REMBG_DEFAULT_SEAL_AREA,
            "sealmin_sat": REMBG_DEFAULT_SEAL_MIN_SAT,
            "border": None,
        },
        # cropremove 继承 TextRegionProcessor，输出后缀读 ext
        # （与 crop 同一处赋值），故必须有 ext 默认值。
        validators=(_validate_cropremove,),
    ),
    "print": CommandSpec(
        name="print",
        defaults=dict(PRINT_DEFAULTS),
        validators=(_validate_print,),
    ),
    # detect：检测内容框（半幅左右 / 整幅）并上报坐标。
    # 不带 save 时是**无产出的中间步骤**（仅代码调用有意义）；
    # 命令行下无 save 的空跑会被 CLI 入口直接拒绝（见 cli.__main__._reject_dry_run）。
    # 命令行用 --save 时不产出文件，故必须显式 --save 落地标注图，目录规则同 crop。
    "detect": CommandSpec(
        name="detect",
        defaults={"save": False, "ext": "png"},
        validators=(_validate_detect,),
    ),
}


def get_spec(command: Optional[str]) -> Optional[CommandSpec]:
    """按命令名取规格；未登记的命令返回 None。"""
    if command is None:
        return None
    return COMMAND_SPECS.get(command)


def supported_commands() -> Tuple[str, ...]:
    """返回所有已登记的命令名。"""
    return tuple(COMMAND_SPECS.keys())
