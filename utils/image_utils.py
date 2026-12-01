"""图像处理核心工具：Otsu 阈值计算、红色印章提取、区域/整图去底、border 参数解析。

此模块是去底色（rembg / cropremove）功能的核心算法层，提供以下能力：

1. **阈值计算** (`calculate_auto_threshold`)
   手写实现的大津法（Otsu），遍历 0~255 所有可能阈值，找到使前景/背景类间方差最大的阈值。

2. **红色印章提取** (`extract_red_seal`)
   基于 HSV 色域双区间匹配红色像素（H∈[0,10]∪[162,180]），经形态学清理和连通域过滤后，
   返回红色掩码和是否存在"合格印章"的标志。印章合格性由面积、纵横比、填充率三个指标判定。

3. **区域/整图去底** (`apply_otsu_to_region` / `apply_otsu_whole`)
   对给定阈值将灰度图分为文本（< threshold）和背景（≥ threshold）两类，生成白底黑字输出。
   支持 3 种输出类型：二值图(type=1)、1bit 单色位图(type=2)、灰度图(type=3)。
   当启用 seal_color 且存在印章时，输出 RGB 彩色图，保留印章原色。

4. **border 参数解析** (`parse_border` / `parse_border_mm`)
   将 CSS 风格的 1~4 值边距写法展开为 [top, right, bottom, left] 四元组。
   `parse_border_mm` 额外按 DPI 将毫米转换为像素。
"""

import numpy as np
import cv2
from typing import Optional, List, Tuple, cast

from utils.rembg_algorithms import (
    LOCAL_ALGORITHM_KEYS,
    REMBG_DEFAULT_ALGORITHM,
    REMBG_DEFAULT_K,
    REMBG_DEFAULT_WINDOW,
    get_algorithm,
)


# ---------- 阈值计算 ----------
def otsu_threshold_from_hist(hist: np.ndarray, total: int) -> int:
    """从**直方图**算 Otsu 阈值（``calculate_auto_threshold`` 的内核）。

    单独抽出来是为了让「同页左右裁图合并计算阈值」可以直接把多张图的
    非白像素直方图相加，而不必先把像素拼成一个大数组（省一份整页内存）。

    参数:
        hist: 长度 256 的计数直方图（``np.bincount``/``np.histogram`` 均可）。
        total: 直方图覆盖的像素总数。

    返回:
        0~255 范围内的整数阈值（与逐像素版本逐位一致）。
    """
    sum_total = np.dot(np.arange(256), hist)  # 所有像素灰度值之和
    sum_b = 0      # 前景像素灰度值累计和
    w_b = 0        # 前景像素数
    max_var = 0
    best_t = 128   # 默认阈值
    for t in range(256):
        w_b += hist[t]             # 将灰度值 t 归入前景类
        if w_b == 0:
            continue
        w_f = total - w_b          # 背景像素数
        if w_f == 0:
            break                  # 前景已包含所有像素
        sum_b += t * hist[t]       # 前景灰度值累计
        m_b = sum_b / w_b          # 前景平均灰度
        m_f = (sum_total - sum_b) / w_f  # 背景平均灰度
        var_between = w_b * w_f * (m_b - m_f) ** 2  # 类间方差
        if var_between > max_var:
            max_var = var_between
            best_t = t
    return best_t


def calculate_auto_threshold(pixels: np.ndarray) -> int:
    """大津法（Otsu）计算最佳阈值。

    算法原理：遍历所有可能阈值 t (0~255)，将像素分为前景(≤t)和背景(>t)两类，
    计算类间方差 σ² = w_b·w_f·(m_b - m_f)²，使 σ² 最大的 t 即为最佳阈值。

    参数:
        pixels: 一维 uint8 像素数组（通常为非白像素子集）。

    返回:
        0~255 范围内的整数阈值。

    实现细节:
    - 使用直方图代替逐像素遍历，复杂度 O(256) 而非 O(N)；
    - sum_total 预算所有像素值之和，避免重复求和；
    - 当前景或背景像素数为 0 时跳过该阈值。
    """
    hist, _ = np.histogram(pixels, bins=256, range=(0, 256))
    return otsu_threshold_from_hist(hist, int(pixels.size))


# ---------- 红色印章提取 ----------
def extract_red_seal(rgb_img: np.ndarray, min_seal_area: int, min_saturation: int) -> Tuple[np.ndarray, bool]:
    """从 RGB 图像中提取红色印章掩码。

    算法流程:
    1. RGB → HSV 色域转换；
    2. 双区间 inRange 匹配红色像素（HSV 中红色分布在色环两端）；
    3. 形态学开运算去孤立噪点，膨胀修补断裂；
    4. findContours 提取连通域，逐个做面积/纵横比/填充率过滤；
    5. 分离出 red_mask（所有红色像素）和 valid_seal_mask（仅合格印章）。

    参数:
        rgb_img: RGB 格式图像数组 (H, W, 3)。
        min_seal_area: 印章最小连通域像素面积，低于此值的红色区域不视为印章。
        min_saturation: HSV 中 S 通道下限，过滤浅红色噪声（默认 50）。

    返回:
        (red_mask, has_valid_seal):
        - red_mask: bool 数组 (H, W)，True = 红色像素（用于去底时排除）；
        - has_valid_seal: bool，是否存在合格印章（用于决定是否输出彩色图）。
    """
    hsv = cv2.cvtColor(rgb_img, cv2.COLOR_RGB2HSV)

    # HSV 红色分布在色环两端：低区间 [0,10]，高区间 [162,180]
    # V 下限 55 过滤过暗像素，S 下限由 min_saturation 控制
    lower_red1 = np.array([0, min_saturation, 55])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([162, min_saturation, 55])
    upper_red2 = np.array([180, 255, 255])
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    red_raw = mask1 + mask2

    # 形态学清理：先开运算去孤立点，再膨胀修补断裂
    kernel_clean = np.ones((2, 2), np.uint8)
    red_clean = cv2.morphologyEx(cast("np.ndarray", red_raw), cv2.MORPH_OPEN, kernel_clean, iterations=1)
    kernel_dilate = np.ones((1, 1), np.uint8)
    red_clean = cv2.morphologyEx(red_clean, cv2.MORPH_DILATE, kernel_dilate, iterations=1)

    contours, _ = cv2.findContours(red_clean, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    red_mask = np.zeros_like(red_clean, dtype=np.uint8)       # 所有红色像素
    valid_seal_mask = np.zeros_like(red_clean, dtype=np.uint8)  # 仅合格印章

    # 连通域过滤参数
    min_noise_area = 25          # 低于此面积的连通域视为噪声，不写入 red_mask
    max_aspect_ratio = 2.8       # 印章纵横比上限（排除细长条状噪声）
    min_solidity = 0.35          # 填充率下限：连通域面积 / 外接矩形面积
    valid_seal_cnt = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < min_noise_area:
            continue
        # 写入 red_mask（用于去底时排除所有红色像素，防止印章被误判为文字）
        cv2.drawContours(red_mask, [cnt], -1, 255, -1)

        # 判断是否为合格印章（面积 + 纵横比 + 填充率三重判定）
        x, y, w, h = cv2.boundingRect(cnt)
        aspect = max(w, h) / min(w, h) if min(w, h) > 0 else 0
        rect_area = w * h
        solidity = area / rect_area if rect_area > 0 else 0
        if area >= min_seal_area and aspect <= max_aspect_ratio and solidity >= min_solidity:
            cv2.drawContours(valid_seal_mask, [cnt], -1, 255, -1)
            valid_seal_cnt += 1

    return (red_mask > 0), (valid_seal_cnt > 0)


# ---------- 区域去底 ----------
def _mask_to_u8(mask: np.ndarray) -> np.ndarray:
    """bool 掩码 → 0/255 的 uint8（形态学运算的输入）。

    ⚠️ **不许写成 ``(mask * 255).astype(np.uint8)``**：NumPy 会先把 bool 升成
    int64 再相乘，一张 22.6Mpx（5000×4400）的页就是 **181MB** 的瞬时数组——
    比整张 RGB 位图（68MB）还大，还乘以并发线程数。分两步走结果逐位相同
    （bool→uint8 得 0/1，再乘 255 得 0/255），峰值少一份 181MB。
    """
    out = mask.astype(np.uint8)
    out *= 255
    return out


def apply_otsu_to_region(
    img_rgb: np.ndarray,
    gray: np.ndarray,
    roi_box: tuple,
    threshold: int,
    enable_seal: bool,
    seal_color: bool,
    red_mask: Optional[np.ndarray],
    img_type: int = 1
) -> np.ndarray:
    """对图像中指定矩形区域执行去底色处理，返回 ROI 大小的结果数组。

    参数:
        img_rgb: 全图 RGB 数组 (H, W, 3)。
        gray: 全图灰度数组 (H, W)。
        roi_box: (x1, y1, x2, y2) 区域坐标。
        threshold: 二值化阈值（由 calculate_auto_threshold 计算）。
        enable_seal: 是否启用了印章检测（影响 red_mask 的使用）。
        seal_color: 是否要求彩色印章输出。
        red_mask: 全图红色印章掩码（None 表示未检测印章）。
        img_type: 输出类型 1=二值 / 2=1bit / 3=灰度。

    返回:
        ROI 大小的数组：
        - seal_color 模式且存在印章 → (h, w, 3) RGB，白底 + 红色印章原色 + 黑色文字；
        - 其他 → (h, w) 单通道，type=3 保留原灰度值，type=1/2 文字为 0（黑）背景为 255（白）。
    """
    x1, y1, x2, y2 = roi_box
    # 裁剪到图像边界内，防止越界
    x1 = max(0, x1); y1 = max(0, y1); x2 = min(gray.shape[1], x2); y2 = min(gray.shape[0], y2)
    roi_rgb = img_rgb[y1:y2, x1:x2]
    roi_gray = gray[y1:y2, x1:x2]

    # 裁剪红色掩码到当前 ROI
    red_mask_roi = None
    has_seal = False
    if enable_seal and red_mask is not None:
        red_mask_roi = red_mask[y1:y2, x1:x2]
        has_seal = np.any(red_mask_roi)

    # 文本掩码：灰度低于阈值的像素 = 文字
    text_mask = roi_gray < threshold
    if red_mask_roi is not None:
        # 从文本掩码中排除红色印章像素，防止印章被误判为文字
        text_mask = text_mask & (~red_mask_roi)

    # 形态学去噪：开运算去除孤立噪点，闭运算填充文字内部孔洞
    mask_u8 = _mask_to_u8(text_mask)
    kernel = np.ones((1, 1), np.uint8)
    mask_opened = cv2.morphologyEx(mask_u8, cv2.MORPH_OPEN, kernel, iterations=1)
    mask_closed = cv2.morphologyEx(mask_opened, cv2.MORPH_CLOSE, kernel, iterations=1)
    final_text_mask = mask_closed > 0

    if enable_seal and seal_color and has_seal:
        # 彩色输出模式：白底 + 红色印章原色 + 黑色文字
        roi_out = np.full((y2 - y1, x2 - x1, 3), 255, dtype=np.uint8)
        roi_out[red_mask_roi] = roi_rgb[red_mask_roi]     # 保留印章原色
        roi_out[final_text_mask] = 0                       # 文字置黑
    else:
        # 单通道输出：白底 + 文字（黑或灰）
        roi_out = np.full((y2 - y1, x2 - x1), 255, dtype=np.uint8)
        if img_type == 3:
            # 灰度模式：文字保留原灰度值（层次更丰富）
            roi_out[final_text_mask] = roi_gray[final_text_mask]
        else:
            # 二值模式：文字置黑
            roi_out[final_text_mask] = 0
    return roi_out


# ---------- 整图去底 ----------
def apply_otsu_whole(
    img_rgb: np.ndarray,
    gray: np.ndarray,
    threshold: int,
    red_mask: Optional[np.ndarray],
    seal_color: bool,
    img_type: int = 1
) -> np.ndarray:
    """对整张图执行去底色处理，返回与输入同尺寸的结果数组。

    与 `apply_otsu_to_region` 逻辑一致，但作用于整图而非局部 ROI，
    用于未检测到文本框时的 fallback 路径（整图 Otsu）。

    参数:
        img_rgb: RGB 图像数组 (H, W, 3)。
        gray: 灰度数组 (H, W)。
        threshold: 二值化阈值。
        red_mask: 红色印章掩码（None = 无印章）。
        seal_color: 是否输出彩色印章。
        img_type: 1=二值 / 2=1bit / 3=灰度。

    返回:
        (H, W, 3) 彩色 或 (H, W) 单通道数组。
    """
    return _render_text_mask(
        img_rgb, gray, gray < threshold, red_mask, seal_color, img_type
    )


def _render_text_mask(
    img_rgb: np.ndarray,
    gray: np.ndarray,
    text_mask: np.ndarray,
    red_mask: Optional[np.ndarray],
    seal_color: bool,
    img_type: int = 1,
    feather: int = 0,
) -> np.ndarray:
    """**统一的去底收尾**：文本掩码 → 排除印章 → 形态学去噪 → 输出数组。

    这是 ``apply_otsu_whole``（旧的阈值入参形态）与 ``rembg_page``（算法族形态）
    共用的最后一步；把算法算出的掩码交给这里，四种输出类型的行为只有一份实现。

    ``feather`` 是最后一步**可选后处理**（羽化半径，像素；0 = 关闭），本质是
    **抗锯齿**：把二值掩码高斯模糊成软 alpha（σ = 半径/3，边界过渡带约
    ±半径 px），再按 alpha 把前景混合到白底上。只有掩码**边界一圈**得到中间
    灰阶——笔画内部 alpha 饱和为 1（二值=纯黑、灰度=原灰度、彩色=原色），
    背景 alpha=0 保持纯白。type=1/2/3 都会生效（1bit 存盘时仍会被重新二值化，
    羽化在 1bit 上等于白做）。
    """
    H, W = gray.shape
    if red_mask is not None:
        # 排除印章区域，防止红色被误判为文字
        text_mask = text_mask & (~red_mask)

    # 形态学去噪
    mask_u8 = _mask_to_u8(text_mask)
    kernel = np.ones((1, 1), np.uint8)
    mask_opened = cv2.morphologyEx(mask_u8, cv2.MORPH_OPEN, kernel, iterations=1)
    mask_closed = cv2.morphologyEx(mask_opened, cv2.MORPH_CLOSE, kernel, iterations=1)
    final_text_mask = mask_closed > 0

    has_seal = red_mask is not None and np.any(red_mask) if red_mask is not None else False
    color_out = bool(seal_color and has_seal and red_mask is not None)

    if color_out:
        # 彩色输出：白底 + 印章原色 + 黑色文字
        out_arr = np.full((H, W, 3), 255, dtype=np.uint8)
        out_arr[red_mask] = img_rgb[red_mask]
        out_arr[final_text_mask] = 0
    else:
        # 单通道输出
        out_arr = np.full((H, W), 255, dtype=np.uint8)
        if img_type == 3:
            out_arr[final_text_mask] = gray[final_text_mask]
        else:
            out_arr[final_text_mask] = 0

    # 后处理（高斯羽化）＝**抗锯齿**：羽化对象是掩码边界，不是整张结果。
    # 旧实现直接对最终输出做整幅 GaussianBlur，笔画内部与边缘被同等糊掉
    # （看起来就是"整页糊了"），2026-12-01 改为：把二值掩码高斯模糊成软
    # alpha，再按 alpha 把前景混到白底上——笔画内部 alpha 饱和为 1（保持
    # 实心），背景 alpha=0（保持纯白），只有边界一圈出现中间灰阶。
    # σ 取 radius/3（2026-12-01 第二次口径：σ 直接用半径时 radius=2 的过渡
    # 带就有 ±6~8px，细笔画中心 alpha 掉到 0.5~0.7 整体变灰，页面发糊）。
    # 现在半径 ≈ 边界过渡带的半宽：1 ≈ 经典 1px 抗锯齿，越大越柔。
    feather = max(0, int(feather))
    if feather > 0:
        sigma = float(feather) / 3.0
        if color_out:
            # 彩色输出：前景 = 文字(黑) ∪ 印章(原色)，alpha 用联合掩码。
            fg_mask = _mask_to_u8(final_text_mask | red_mask)
            alpha = cv2.GaussianBlur(
                fg_mask, (0, 0), sigma
            ).astype(np.float32) / 255.0
            # 边界带上的前景色取原图 RGB（文字边缘本来就是文字/纸的过渡色）。
            fg = np.where(final_text_mask[..., None], 0, img_rgb).astype(np.float32)
            out_arr = np.round(
                fg * alpha[..., None] + 255.0 * (1.0 - alpha[..., None])
            ).astype(np.uint8)
        else:
            alpha = cv2.GaussianBlur(
                mask_u8, (0, 0), sigma
            ).astype(np.float32) / 255.0
            if img_type == 3:
                # 灰度输出：内部 alpha=1 → 原灰度原样保留；边界用原图灰度混合。
                fg = gray.astype(np.float32)
            else:
                # 二值输出：前景就是纯黑，out = 255*(1-alpha)。
                fg = np.zeros((H, W), dtype=np.float32)
            out_arr = np.round(fg * alpha + 255.0 * (1.0 - alpha)).astype(np.uint8)
    return out_arr


# ---------- 整页去底（CLI 与 GUI 共用的唯一实现）----------
#: `rembg_page` 的默认参数值 —— **唯一定义处**（2026-09-26 审计）。
#: `core/command_spec.py` 里 rembg 的默认值直接引用这几个常量，避免"同一套
#: 默认值在 utils 与 core 各写一份、改一处漏一处"（依赖方向允许：core → utils）。
REMBG_DEFAULT_OFFSET = 0
REMBG_DEFAULT_TYPE = 1
REMBG_DEFAULT_ENABLE_SEAL = False
REMBG_DEFAULT_SEAL_COLOR = False
REMBG_DEFAULT_SEAL_AREA = 80
REMBG_DEFAULT_SEAL_MIN_SAT = 50
#: 阈值前的可选预处理：0 = 关闭（默认），保证历史产物逐像素不变。
#: ``blur`` 是高斯模糊半径（像素）。**没有 sharpen**——见 ``preprocess_gray``。
REMBG_DEFAULT_BLUR = 0
#: 最后一步的可选后处理：羽化半径（像素，0 = 关闭）。羽化的是**掩码边界**
#: （抗锯齿，σ = 半径/3，过渡带约 ±半径 px）：笔画内部保持实心、背景保持
#: 纯白，只有边界一圈出现中间灰阶；默认 0 保证历史产物逐像素不变。
REMBG_DEFAULT_FEATHER = 0
#: **取样倍数**（用户 2026-12-01 口径）：默认 1 = 不取样，保证历史产物逐像素
#: 不变。N>=2 时整页先按 N·w×N·h 插值放大再做阈值/掩码计算（保留更多细节、
#: 抗锯齿），最后把输出缩回原尺寸 w×h 保存。倍数越大抗锯齿能力越强、速度越慢、
#: 产物体积越大（面板「预处理 → 取样倍数」，下拉只有 1/2/3/4 四档）。
REMBG_DEFAULT_SAMPLE = 1
#: 取样倍数上界（命令行校验与桌面面板共用同一份）。
REMBG_SAMPLE_MAX = 4
#: 预处理/后处理参数上界（命令行校验与桌面滑块共用同一份）。
REMBG_BLUR_MAX = 10
REMBG_FEATHER_MAX = 10


def preprocess_gray(
    gray: np.ndarray,
    blur: int = REMBG_DEFAULT_BLUR,
) -> np.ndarray:
    """阈值算法之前的**可选灰度预处理**：只有一项去噪高斯模糊。

    只处理灰度数组（阈值算法唯一的输入），**不碰原图 RGB**——印章检测与
    彩色印章输出读的是 RGB，模糊它会软化印章边缘；而且单通道的成本只有
    三通道的三分之一。

    ⚠️ 这里曾有一个 ``sharpen``（反锐化掩模强度）参数，2026-12-01 删除，
    **不要加回来**：去底的产物像素只有 0/255（``type=3`` 取原灰度、印章彩色
    取原 RGB），锐化后的细节从不落地，它唯一能留下的是"把掩码边界向外推"——
    也就是笔画变粗 + 污渍/纸纹被放大（旧纸带水渍的合成页实测：``sharpen=100``
    水渍误判 4751→17502，``200`` → 24728；干净页则几乎无变化），还要额外付
    一张全页高斯 + 一次加权（22MP 约 31ms/页）。要"字更实"请调 ``offset``
    或换局部算法，这两个只改掩码、不引入 halo。

    参数:
        gray: (H, W) uint8 灰度数组。
        blur: 高斯模糊半径（像素，0 = 关闭）。

    返回:
        与 ``gray`` 同尺寸的 uint8 数组；关闭时**原样返回**（不复制、不做任何
        计算），历史任务的产物因此逐像素不变。
    """
    blur = max(0, int(blur))
    if blur == 0:
        return gray
    return cv2.GaussianBlur(gray, (0, 0), float(blur))


def rembg_page(
    img_rgb: np.ndarray,
    gray: np.ndarray,
    *,
    algorithm: str = REMBG_DEFAULT_ALGORITHM,
    offset: int = REMBG_DEFAULT_OFFSET,
    window: int = REMBG_DEFAULT_WINDOW,
    k: float = REMBG_DEFAULT_K,
    threshold: Optional[int] = None,
    img_type: int = REMBG_DEFAULT_TYPE,
    enable_seal: bool = REMBG_DEFAULT_ENABLE_SEAL,
    seal_color: bool = REMBG_DEFAULT_SEAL_COLOR,
    seal_area: int = REMBG_DEFAULT_SEAL_AREA,
    seal_min_sat: int = REMBG_DEFAULT_SEAL_MIN_SAT,
    blur: int = REMBG_DEFAULT_BLUR,
    feather: int = REMBG_DEFAULT_FEATHER,
    sampling: int = REMBG_DEFAULT_SAMPLE,
) -> np.ndarray:
    """整页去底色的**唯一实现**：算法算掩码 → 统一收尾。

    CLI（``functions.rembg``）、桌面端第三步的全量执行与「实时预览」都调这里，
    保证界面所见与最终产物逐像素一致——两处各写一份组装逻辑迟早会漂移。

    参数:
        img_rgb / gray: RGB 数组与灰度数组（同尺寸，H×W）。
        algorithm: 阈值算法 key（见 ``utils.rembg_algorithms.ALGORITHMS``）；
            默认 ``otsu``，与历史产物逐像素一致。
        offset: 阈值偏移（-100~100）。正数阈值更高 → 文字更粗更深；
            **只对全局算法生效**，局部算法是逐像素阈值，忽略 offset。
        window / k: 局部算法的窗口边长与灵敏度；全局算法忽略。
        threshold: 预计算的全局阈值（同页左右裁图共享时由调用方传入）；
            为 ``None`` 时按本图自行计算。局部算法忽略该参数。
        img_type: 1=二值 / 2=1bit / 3=灰度（1bit 的转换由保存方负责）。
        enable_seal / seal_color / seal_area / seal_min_sat: 印章相关参数。
        blur: 阈值前的可选去噪模糊（半径像素，0 = 关闭）。只作用于**判定
            掩码**用的灰度图；``img_type=3`` 的文字灰度仍取原图，不改明暗。
        feather: 最后一步的可选羽化（半径像素，0 = 关闭），本质是抗锯齿：
            把二值掩码模糊成软 alpha（σ = 半径/3，边界过渡带约 ±半径 px）
            后按 alpha 混合到白底——只有掩码边界一圈出现中间灰阶，笔画内部
            与背景保持原样（1bit 存盘时会被重新二值化，羽化在 1bit 上等于
            白做）。1 ≈ 经典抗锯齿，越大边界越柔。
        sampling: **取样倍数**（1~4，默认 1 = 不取样）。N>=2 时把 img_rgb /
            gray 先插值放大到 N·w×N·h（INTER_CUBIC）再做阈值/掩码计算——
            掩码判定落在原像素的 N² 个子采样点上，细节保留更多、抗锯齿更强；
            最后把输出缩回原尺寸 w×h（INTER_AREA，等效超采样：二值掩码边界
            得到抗锯齿灰阶）。倍数越大抗锯齿能力越强、速度越慢、产物体积越大。
            ⚠️ 像素计参同步缩放以保持**物理语义**不变：window/blur/feather
            ×N（覆盖同样的物理范围）、seal_area ×N²（同样的物理面积）——
            否则"window=25"在 N 倍图上只盖住原图 1/N 的范围。

    返回:
        与**输入**同尺寸的去底结果数组：(H, W, 3) 彩色（保留印章原色）
        或 (H, W) 单通道——sampling>1 时内部按 N 倍计算、出口缩回 H×W。
    """
    H_in, W_in = gray.shape
    sample_n = max(1, min(REMBG_SAMPLE_MAX, int(sampling)))
    if sample_n > 1:
        # 取样入口：整页插值放大（用户 2026-12-01 口径）。cubic 对文字
        # 边缘的重建比 area/linear 更接近原扫描的连续面，超采样判定更稳。
        img_rgb = cv2.resize(
            img_rgb, (W_in * sample_n, H_in * sample_n),
            interpolation=cv2.INTER_CUBIC,
        )
        gray = cv2.resize(
            gray, (W_in * sample_n, H_in * sample_n),
            interpolation=cv2.INTER_CUBIC,
        )
        # 像素计参 ×N / 面积计参 ×N²：参数保持**物理语义**（覆盖同样的
        # 原图范围），而不是在 N 倍图上取 1/N 的范围。
        window = int(window) * sample_n
        blur = int(blur) * sample_n
        feather = int(feather) * sample_n
        seal_area = int(seal_area) * sample_n * sample_n
    red_mask = None
    if enable_seal:
        red_mask, _ = extract_red_seal(img_rgb, seal_area, seal_min_sat)

    # 预处理只喂给阈值算法：印章检测与彩色输出继续用原图/原灰度。
    mask_gray = preprocess_gray(gray, blur)

    # 阈值算法族（唯一实现）：入口灰度图，出口文本掩码（True=文字）。
    algo = get_algorithm(algorithm)
    if threshold is not None and algo.key not in LOCAL_ALGORITHM_KEYS:
        # 同页左右裁图共享的阈值：直接按它出掩码，不再按本图重算。
        text_mask = mask_gray < int(threshold)
    else:
        # 局部算法逐像素定阈值：再叠一个全局常量偏移没有意义（用户 2026-10-24
        # 口径），所有入口一律忽略；GUI 里选局部算法时 offset 控件也会置灰。
        effective_offset = 0 if algo.key in LOCAL_ALGORITHM_KEYS else int(offset)
        text_mask = algo.text_mask(
            mask_gray, offset=effective_offset, window=int(window), k=float(k)
        )
    out = _render_text_mask(
        img_rgb, gray, text_mask, red_mask, seal_color, img_type, feather
    )
    if sample_n > 1:
        # 出口缩回原尺寸（用户口径：保存还是 w,h）。INTER_AREA 是缩小的
        # 标准口径：N 倍掩码的 N² 个子采样点按面积加权 → 等效超采样抗锯齿，
        # 二值边界的灰阶就是这次采样的收益所在。
        out = cv2.resize(out, (W_in, H_in), interpolation=cv2.INTER_AREA)
    return out


# ---------- border 参数解析 ----------
def parse_border(border_value) -> Optional[List[int]]:
    """解析 border 参数（像素单位），支持 CSS 风格 1~4 值写法。

    写法规则（与 CSS margin 一致）:
    - 单值 30       → [30, 30, 30, 30]  (上右下左)
    - 两值 20,30    → [20, 30, 20, 30]  (上下, 左右)
    - 三值 20,30,25 → [20, 30, 25, 30]  (上, 左右, 下)
    - 四值 10,20,30,40 → [10, 20, 30, 40]  (上, 右, 下, 左)

    参数:
        border_value: None / int / 逗号分隔字符串。

    返回:
        [top, right, bottom, left] 像素列表，或 None。
    """
    if border_value is None:
        return None
    if isinstance(border_value, int):
        return [border_value] * 4
    if isinstance(border_value, str):
        parts = [part.strip() for part in border_value.split(",") if part.strip() != ""]
        values = [int(part) for part in parts]
        if len(values) == 1:
            return [values[0]] * 4
        if len(values) == 2:
            return [values[0], values[1], values[0], values[1]]
        if len(values) == 3:
            return [values[0], values[1], values[2], values[1]]
        if len(values) == 4:
            return values
    raise ValueError("border 参数格式不正确，支持 1~4 个英文逗号分隔整数")


def parse_border_mm(border_value, dpi: int = 300) -> Optional[List[int]]:
    """解析 border 参数（毫米单位），按 DPI 转换为像素。

    实现已迁移到 `utils.box_geometry.parse_border_mm`（无重依赖，GUI 共用），
    此处保留 re-export 以兼容 `utils.parse_border_mm` 的延迟加载入口。
    """
    from utils.box_geometry import parse_border_mm as _parse

    return _parse(border_value, dpi)
