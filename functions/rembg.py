"""
File: functions/rembg.py
去底色功能：对单张图片执行整图阈值去底色（11 种算法，每种带推荐窗口/灵敏度，默认 Otsu），
可灰度化/二值化/彩色保留印章。

此功能对应 `guji rembg` 命令，处理流程：

1. **图片加载与标准化**
   - 读取图片并统一为 RGB 模式；
   - RGBA 透明图与白底合并（避免 alpha 通道影响阈值计算）。

2. **印章检测**（可选，`--seal` 开关）
   - 基于 HSV 色域双区间提取红色掩码；
   - 连通域过滤噪声（面积/纵横比/填充率三重判定）。

3. **阈值计算**
   - 按 `--algorithm` 选全局算法（Otsu）或局部算法（Niblack/
     Sauvola/Bernsen/Wolf-Jolion），实现见 `utils.rembg_algorithms`；
   - `offset` 只对全局算法生效（叠加后限制在 [30, 240]）；局部算法逐像素
     定阈值，忽略 offset；
   - 默认 Otsu：非白像素不足 500 时阈值退化为 128（与历史产物一致）。

4. **去底处理**
   - 算法输出文本掩码后，统一做印章排除、形态学去噪与输出类型转换；
   - 支持 3 种输出类型：二值(type=1)、1bit(type=2)、灰度(type=3)；
   - `--sealcolor` 开关下输出彩色图，保留红色印章原色；
   - `--sample N`（1/2/3/4 四档）取样倍数：N>=2 时整页先按 N 倍插值放大再
     判定（保留更多细节、抗锯齿），出口缩回原尺寸 w×h 保存；倍数越大抗锯齿
     能力越强、速度越慢、体积越大。

5. **保存为 PNG**（300 DPI，compress_level=6）
"""

from pathlib import Path
import numpy as np
from PIL import Image, ImageOps
import utils
from functions.base import FunctionBase
from utils import resolve_final_output_dir  # 新增导入

# PNG 编码参数（2026-09-27 现场基准，见 .workbuddy/perf/bench_rembg_save_2026-09-27.py）：
# 22MP 大页单张编码耗时  level=9+optimize ≈ 2000ms / level=6 ≈ 326ms / level=3 ≈ 186ms，
# 产物体积 0.47MB → 0.55MB（+17%）→ 0.75MB（+60%）。**编码占单页总耗时 ~70%**
# （load ~0.6s + rembg ~0.3s），是整步吞吐的第一瓶颈——也是「加线程不涨速」的
# 主因（内存带宽在 4 线程即饱和，纯算力没吃满）。
# 选 level=6：6.1 倍编码提速换 17% 体积。⚠️ PNG 无损，压缩级别只影响
# 体积/耗时，**解码后的像素逐位不变**，不影响「预览与产物逐像素一致」契约。
PNG_SAVE_KWARGS = dict(optimize=False, compress_level=6, dpi=(300, 300))


def load_rgb_and_gray(image_path: Path) -> tuple[np.ndarray, np.ndarray]:
    """读取一张图片 → ``(RGB 数组, 灰度数组)``，供整图去底色使用。

    与 ``_process_single_image`` / 桌面端去底色阶段**共用这一份读图口径**：
    EXIF 方向转正、RGBA 合到白底、统一 RGB，任何一处漏掉都会让预览与成品
    方向/颜色对不上。
    """
    with Image.open(image_path) as source:
        source.load()
        # ⚠️ EXIF 方向转正（2026-09-26 第二轮审计）：cv2 链（detect 的框
        #    坐标）与 Qt 预览都按 EXIF 转正，PIL 不转的话去底产物会横躺
        #    90°、与框坐标系错位。先查方向标签再调：无标签时
        #    exif_transpose 也会**整图复制一份**（68MB/页），白背内存。
        if source.getexif().get(274, 1) != 1:
            source = ImageOps.exif_transpose(source)

        # 统一为 RGB：RGBA 与白底合并，其他模式直接转换
        if source.mode == "RGBA":
            img = Image.new("RGB", source.size, (255, 255, 255))
            img.paste(source, mask=source.split()[3])  # alpha 通道作为 mask 合成到白底
        elif source.mode != "RGB":
            img = source.convert("RGB")
        else:
            img = source

        img_arr = np.array(img)
        # 灰度必须走 PIL 的 convert("L")（ITU-R 601-2 系数 + PIL 的舍入）。
        # 换成 cv2.cvtColor 省事，但系数舍入差一点就可能让 Otsu 阈值挪一格，
        # 而「界面所见与最终产物逐像素一致」是硬契约。
        gray_img = img.convert("L")
        gray_arr = np.array(gray_img)
        # 两张 PIL 位图到此已无用（下面只用 numpy 数组）：**立刻关掉**。
        # 一页 5000×4400 是 RGB 68MB + L 23MB，乘以并发数就是白背的峰值内存
        # ——「处理完一张要还回去」说的正是这里。
        gray_img.close()
        img.close()
        if img is not source:
            source.close()
    return img_arr, gray_arr


class RembgFunction(FunctionBase):
    """去底色功能实现类。

    继承 FunctionBase 的并发执行引擎，只需实现 `_process_single_image`。
    """

    def __init__(self, command_args, reporter=None):
        """初始化并推导去底色输出目录。

        先调用基类解析输入/输出路径，再经 _calc_outpath 计算 self.outpath
        （规则见 _calc_outpath：未指定 --output 时与输入并列，否则按用户输出解析）。
        """
        super().__init__(command_args, reporter)
        self._calc_outpath()

    def _calc_outpath(self):
        """计算输出目录。

        使用统一的路径解析规则：
        - 未指定 --output：输出目录 = 输入路径的父目录 / default_temp_name（与输入并列）；
        - 指定简单名称（如 "out"）：输出目录 = 输入路径的父目录 / 名称 / default_temp_name；
        - 指定绝对/相对路径：输出目录 = 解析后的路径 / default_temp_name。

        这样确保目录输入时，输出与输入目录并列，符合用户预期。
        """
        self.outpath = resolve_final_output_dir(
            self.input,
            self.output_raw,
            self.is_file,
            self.default_temp_name,
        )
        print(f"输出目录：{self.outpath}")

    def _process_single_image(self, image_path: Path) -> dict:
        """处理单张图片：加载 → 印章检测 → 阈值计算 → 去底 → 保存。

        参数:
            image_path: 图片文件路径。

        返回:
            {"status": "success/skipped", "file": filename, "output": path}
        """
        assert self.outpath is not None
        # 过滤异常小文件（下载不完整或占位符）
        if not utils.is_valid_image_size(image_path):
            return {
                "status": "skipped",
                "file": image_path.name,
                "reason": "file too small",
            }

        # ⚠️ 读图口径（EXIF 转正 / RGBA 合白底 / 统一 RGB）与桌面端共用一份：
        #    ``load_rgb_and_gray``（任何一处漏掉都会让界面与成品对不上）。
        img_arr, gray_arr = load_rgb_and_gray(image_path)

        # 获取命令行参数
        enable_seal = self.command_args.get("seal", False)
        seal_area = self.command_args.get("sealarea", 80)
        seal_min_sat = self.command_args.get("sealmin_sat", 50)
        seal_color = self.command_args.get("sealcolor", False)
        offset = self.command_args.get("offset", 0)
        img_type = self.command_args.get("type", 1)
        algorithm = self.command_args.get("algorithm", "otsu")
        window = self.command_args.get("window", 25)
        k = self.command_args.get("k", 0.2)
        blur = self.command_args.get("blur", 0)
        feather = self.command_args.get("feather", 0)
        # 取样倍数（用户 2026-12-01 口径）：1 = 不取样（默认）；N>=2 整页按
        # N 倍插值后判定、出口缩回原尺寸。桌面面板勾选「取样倍数」后走同一键。
        sample = int(self.command_args.get("sample", 1))

        # 整图去底：阈值算法 + offset + 印章处理全部收在 utils.rembg_page。
        # ⚠️ 必须走这个函数而不是自己拼 utils 的底层调用——桌面端的去底色
        #    阶段调的是同一个入口，两处组装逻辑分开写必然漂移。
        final_arr = utils.rembg_page(
            img_arr,
            gray_arr,
            algorithm=str(algorithm),
            offset=int(offset),
            window=int(window),
            k=float(k),
            img_type=int(img_type),
            enable_seal=bool(enable_seal),
            seal_color=bool(seal_color),
            seal_area=int(seal_area),
            seal_min_sat=int(seal_min_sat),
            blur=int(blur),
            feather=int(feather),
            sampling=int(sample),
        )

        # 保存为 PNG（300 DPI）
        # 注意：rembg 的输出格式**固定为 PNG**，不读 ext 参数。
        # type=2 是 1bit 单色位图，只有 PNG 能无损承载；JPEG 是 8bit
        # 有损格式，会把二值图重新糊成灰阶，二值化的意义就没了。
        # （历史模板里曾有一个 rembg.ext 键，那是无效配置，已删除。）
        out_path = self.outpath / f"{image_path.stem}.png"
        if final_arr.ndim == 3:
            # 彩色输出（印章原色保留）
            Image.fromarray(final_arr, "RGB").save(out_path, format="PNG", **PNG_SAVE_KWARGS)
        else:
            # 单通道输出（灰度或二值）
            img_out = Image.fromarray(final_arr, "L")
            if img_type == 2:
                img_out = img_out.convert("1")  # 8bit → 1bit 单色位图
            img_out.save(out_path, format="PNG", **PNG_SAVE_KWARGS)

        return {
            "status": "success",
            "file": image_path.name,
            "output": str(out_path),
        }

    def execute(self):
        """执行整图去底色：直接复用基类的并发图片处理引擎。"""
        return super().execute()
