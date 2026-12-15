# 工具模块说明 (`utils/`)

`utils/` 包含通用工具函数，按职责拆分为 13 个模块。所有公共函数通过
`utils/__init__.py` 统一导出，功能模块通过 `import utils` 后直接调用。

> 本文件讲**算法与设计**；逐个函数的签名、参数与 docstring 见自动生成的
> [API 参考 · utils](../api/utils.md)（由 `tools/gen_api_docs.py` 从源码提取）。

## 模块总览

| 模块              | 职责                           | 主要函数 / 常量                                                                                                                 |
| ----------------- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- |
| `box_geometry.py` | 版框几何规则（GUI/CLI 共用） | `parse_border_mm`, `compute_final_boxes`                                                                                        |
| `box_draw.py`     | 检测框标注绘制（GUI/CLI 共用） | `draw_boxes`, `box_color`, `box_name`, `find_cjk_font`                                                                          |
| `image_utils.py`  | 图像处理核心算法               | `calculate_auto_threshold`, `extract_red_seal`, `apply_otsu_to_region`, `apply_otsu_whole`, `rembg_page`, `parse_border`, `parse_border_mm` |
| `rembg_algorithms.py` | 去底色阈值算法族（7 种，统一入口/出口） | `RembgAlgorithm`, `get_algorithm`, `text_mask`, `ALGORITHMS`, `ALGORITHM_KEYS` |
| `image_io.py`     | OpenCV 读写（中文路径安全）    | `imread`, `imwrite`                                                                                                             |
| `transparent_png.py` | 白底 → 透明底的 PNG 编码（第三步提交产物专用） | `save_white_as_transparent`, `describe_encoding`, `WHITE_LEVEL`                                                            |
| `file_utils.py`   | 文件收集与校验                 | `collect_image_files`, `is_valid_image_size`, `IMAGE_EXTS`                                                                      |
| `yolo_utils.py`   | YOLO 模型加载与内容框检测      | `load_yolo_model`, `detect_content_boxes`                                                                                       |
| `pdf_utils.py`    | PDF 渲染与提取                 | `parse_pages`, `validate_page_range`, `calculate_zoom`, `process_page_batch`, `extract_pdf_optimized`, `run_on_input_directory` |
| `pdf_stream.py`   | PDF **边写边落盘**（省掉整本输出缓冲） | `PdfDocument`, `write_streaming`                                                                                                |
| `path_utils.py`   | 输出目录解析                   | `resolve_final_output_dir`, `get_extract_output_root`                                                                           |
| `sort_utils.py`   | 自然排序（cover/menu 优先 + 数字感知页序） | `natural_sort_key`                                                                                                              |
| `string_utils.py` | 字符串辅助                     | `num_to_chinese`                                                                                                                |
| `fonts.py`        | 中文字体候选（跨平台）         | `cjk_font_paths`, `cjk_font_families`, `first_existing_cjk_font`, `GUJI_FONT_ENV`                                               |
| `font_setup.py`   | 中文字体体检与 Linux 补装      | `check_cjk_font`, `install_plan`, `install_cjk_fonts`, `classify_failure`, `manual_install_text`                                |
| `help.py`         | 帮助文本与分页显示             | `process_help_command`                                                                                                          |

---

## box_geometry.py — 版框几何规则（GUI/CLI 共用）

本模块**不导入 cv2/numpy**，因此可以被 GUI 主进程、desktop worker 与 CLI
`functions/` 同时复用——这保证了 detect 阶段预览里画出的"最终大框"与 `crop`
实际切割的区域完全一致（单一实现，不各写一份）。

坐标系一律是原始图片像素 `[x1, y1, x2, y2]`。

### `parse_border_mm(border_value, dpi=300) -> [top, right, bottom, left] | None`

border 参数的**唯一权威实现**：CSS 风格 1~4 值写法，按 DPI 换算为像素
（`px = mm × dpi / 25.4`，默认 300dpi）。

`utils.image_utils.parse_border_mm` 是本函数的向后兼容转发入口，实现已迁移到这里。

### `compute_final_boxes(boxes, area, border_mm) -> list`

由检测框 + `area` + `border` 推导最终裁剪框：

- `area=1`：逐框各出一个框（框本身 + border）；
- `area=2`：左右框的**并集**画布 + border（框间内容丢弃）；
- `area=3`：并集区域**整块**作为 ROI（框间内容保留）+ border。

返回值供 GUI 画参考轮廓、供 `crop`/`cropremove` 实际裁剪，两边共用同一份几何。

---

## box_draw.py — 检测框标注绘制（GUI/CLI 共用）

**为什么放在 utils**：CLI 的 `guji detect --save` 要把左右框画到图片上落地，
GUI 的预览控件也要画同样的框。配色与命名必须一致，否则「命令行看到的」和
「界面看到的」是两套东西。视觉约定集中在这里：

- 左框 `#21c178`（绿）、右框 `#3b82f6`（蓝）、合并框 `#f59e0b`（橙）；
- 标注文字为「左框 (x1,y1,x2,y2)」。

**中文字体**：OpenCV 的 `putText` 不支持中文（会画成 `????`），因此文字用 PIL
绘制。字体按 `utils.pdf_utils.register_fonts` 相同的候选顺序探测 Windows 系统中
文字体（fsgb2312 → simfang → simsun → msyh）；全部缺失时退化为 ASCII 标签
（`L` / `R` / `U`），保证任何环境下都不会崩。

与 `box_geometry.py` 一样，本模块**不参与实际裁剪**，只负责「把框画出来」。

### `draw_boxes(img_bgr, boxes, thickness=4, show_label=True, color=None)`

- **跳过 `None` 项**：只画真正检出的框，避免「只检出左框」时在猜测位置画出错误右框；
- 线宽按图像短边自适应（`min(2..10)`），大图小图都看得清；
- **返回新数组，不修改入参**（便于调用方复用原图）。

颜色常量 `BOX_COLORS_BGR` / `BOX_NAMES` 与
`desktop/components/viewers/image_view/`（子包，配色常量在 `styles.py`）
保持一致。

---

## image_utils.py — 图像处理核心算法

### `calculate_auto_threshold(pixels) -> int`

**大津法（Otsu）阈值计算**：遍历 0~255 所有可能阈值，将像素分为前景(≤t)和背景(>t)两类，使类间方差 `σ² = w_b · w_f · (m_b - m_f)²` 最大的 t 即为最佳阈值。

| 参数   | 类型       | 说明                                      |
| ------ | ---------- | ----------------------------------------- |
| pixels | np.ndarray | 一维 uint8 像素数组（通常为非白像素子集） |
| 返回   | int        | 0~255 范围内的整数阈值                    |

**实现要点**：使用直方图代替逐像素遍历，复杂度 O(256)；预算 `sum_total` 避免重复求和；默认阈值 128。

### `extract_red_seal(rgb_img, min_seal_area, min_saturation) -> (red_mask, has_valid_seal)`

**红色印章提取**：基于 HSV 色域双区间匹配 + 形态学清理 + 连通域过滤。

| 参数           | 类型       | 说明                                          |
| -------------- | ---------- | --------------------------------------------- |
| rgb_img        | np.ndarray | RGB 图像 (H, W, 3)                            |
| min_seal_area  | int        | 印章最小连通域像素面积（默认 80）             |
| min_saturation | int        | HSV 中 S 通道下限，过滤浅红色噪声（默认 50）  |
| 返回           | tuple      | `(red_mask: bool[H,W], has_valid_seal: bool)` |

**算法流程**：

1. RGB → HSV 转换；
2. 双区间 `inRange` 匹配红色（HSV 红色分布在色环两端）：H∈[0,10]∪[162,180]，S≥min_saturation，V≥55；
3. 形态学开运算（2×2 核）去孤立噪点 + 膨胀（1×1 核）修补断裂；
4. `findContours` 提取连通域，三重判定过滤：
   - 面积 ≥ min_seal_area
   - 纵横比 ≤ 2.8（排除细长条状噪声）
   - 填充率 ≥ 0.35（area / 外接矩形面积）
5. 输出 `red_mask`（所有红色像素，用于去底时排除）和 `has_valid_seal`（仅合格印章，用于决定是否输出彩色图）。

### `apply_otsu_to_region(img_rgb, gray, roi_box, threshold, enable_seal, seal_color, red_mask, img_type=1) -> np.ndarray`

**区域去底色**：对图像中指定矩形 ROI 执行 Otsu 去底，返回 ROI 大小的结果数组。

| 参数        | 类型            | 说明                                       |
| ----------- | --------------- | ------------------------------------------ |
| roi_box     | tuple           | (x1, y1, x2, y2) 区域坐标                  |
| threshold   | int             | 二值化阈值                                 |
| enable_seal | bool            | 是否启用印章检测                           |
| seal_color  | bool            | 是否要求彩色印章输出                       |
| red_mask    | np.ndarray/None | 全图红色印章掩码                           |
| img_type    | int             | 1=二值 / 2=1bit / 3=灰度                   |
| 返回        | np.ndarray      | ROI 大小数组（彩色为 3 通道，单通道为 2D） |

**输出规则**：

- `seal_color=True` 且有印章 → RGB：白底 + 红色印章原色 + 黑色文字；
- `img_type=3` → 单通道灰度，文字保留原灰度值；
- `img_type=1/2` → 单通道二值，文字=0（黑），背景=255（白）。

### `apply_otsu_whole(img_rgb, gray, threshold, red_mask, seal_color, img_type=1) -> np.ndarray`

**整图去底色**：与 `apply_otsu_to_region` 逻辑一致，但作用于整图。用于未检测到版框时的 fallback 路径。

### `parse_border(border_value) -> [top, right, bottom, left] or None`

**CSS 风格 border 参数解析（像素单位）**：

| 写法               | 展开结果                           |
| ------------------ | ---------------------------------- |
| 单值 `30`          | [30, 30, 30, 30]                   |
| 两值 `20,30`       | [20, 30, 20, 30]（上下，左右）     |
| 三值 `20,30,25`    | [20, 30, 25, 30]（上，左右，下）   |
| 四值 `10,20,30,40` | [10, 20, 30, 40]（上，右，下，左） |

### `parse_border_mm(border_value, dpi=300) -> [top, right, bottom, left] or None`

与 `parse_border` 写法规则相同，但最终值按 DPI 转换为像素：`px = mm × dpi / 25.4`。

默认 dpi=300（古籍扫描常用值）。`cropremove --border` 使用此函数。

> 实现已迁移到 `utils.box_geometry.parse_border_mm`（无重依赖，GUI 共用），
> 本模块的同名函数只是转发，保留是为了不破坏既有调用点。

### `rembg_page(img_rgb, gray, *, algorithm="otsu", offset=0, window=25, k=0.2, ...) -> np.ndarray`

**整页去底色的唯一实现**：把灰度图交给算法族算文本掩码，再统一做印章排除、
形态学去噪与输出类型转换。CLI（`functions/rembg.py`）、桌面端全量执行与实时
预览都调它，保证三处结果一致。`offset` 只对全局算法生效；局部算法逐像素定
阈值，会忽略 `offset`（桌面面板选局部算法时该控件置灰并归零）。

`threshold` 参数用于**同页左右裁图共享阈值**（桌面任务流程）：调用方先用
`shared_threshold()` 合并算好基础阈值，再传给每张图；传 `None` 时按本图
自行计算。CLI / 独立模块页没有 boxes 上下文，走逐图路径。

---

## rembg_algorithms.py — 去底色阈值算法族

**为什么单独一个模块**：去底色从"只有全局 Otsu"变成 11 种算法可选（5 种常用 +
6 种试验），且要求统一的入口/出口。这里用 `RembgAlgorithm` 抽象基类收口：

```text
入口: thresholds(gray, offset, window, k) -> int（全局）| uint8[H,W]（局部）
出口: text_mask(gray, ...) -> bool[H,W]（True = 文字）
合并: shared_threshold(grays, offset) -> int（仅全局算法；局部返回 None）
```

`shared_threshold` 用于同页左右裁图共享：Otsu 把各图非白像素的直方图相加后
再算一次（不拼大数组）。单图结果与 `thresholds` 逐位一致。（历史上有过
`fixed`（固定 128）与 `mean`（整页平均值）两种全局算法，2026-11-23 按用户口径
下线，老任务里残留的 key 由面板/存储层回落到默认 Otsu。）

| key | 类 | 说明 |
| --- | -- | ---- |
| `otsu` | `OtsuAlgorithm` | 默认；与旧实现逐像素一致（非白子集 + offset + clamp[30,240]） |
| `niblack` | `NiblackAlgorithm` | `mean - k×std`（k 取正值） |
| `sauvola` | `SauvolaAlgorithm` | `mean × (1 + k×(std/R - 1))`，R=128 |
| `bernsen` | `BernsenAlgorithm` | 局部对比度；`k` 映射为对比度下限（k×75） |
| `wolf` | `WolfJolionAlgorithm` | `mean - k×(mean - 全局最小值)×(1 - std/R)` |
| `nick`（试验） | `NickAlgorithm` | 与 `niblack` 数学等价（NICK = k 取负的 Niblack） |
| `feng`（试验） | `FengAlgorithm` | `(1−α1)m + α2(s/Rs)(m − M) + α3M`，Rs 固定 128 |
| `parker`（试验） | `ParkerAlgorithm` | 8 邻域负梯度 `D` 的局部统计，映射回灰度阈值 |
| `gatos`（试验） | `GatosAlgorithm` | 闭运算背景面 `B` ⇒ `T = B − τ`（τ 整页统计） |
| `howe`（试验） | `HoweAlgorithm` | `∇²I > 0` + 对比度门限；省略图割，直接产掩码 |
| `su`（试验） | `SuAlgorithm` | 对比度 Otsu 取边缘，边缘邻域 `(均值+标准差)/2` |

试验算法只供同页对比：文献里的多阶段后处理按各类 docstring 的说明简化，
不承诺逐位复现论文。它们都在 `EXPERIMENTAL_ALGORITHM_KEYS` 里，界面 label
统一带「（试验）」。

**分块 halo 的分两档**：`LocalAlgorithm.text_mask` 默认留 `window // 2` 行；
若算法的阈值建立在「先滤波再统计」的两级图上（Parker 的 8 邻域梯度、Gatos 的
闭运算背景面），必须重写 `_block_halo()` 补足传播距离，否则块缝处会出现阈值
阶跃——自测按「缩小 `_BLOCK_ROWS` 后逐像素一致」钉住，不需要为每种算法再写一份
公式。

**两条实现约束**：

1. **顶部不 import numpy/cv2**：桌面面板要读 `ALGORITHMS` 的 key/label，不能因此
   把 cv2 拉进 GUI 主进程；重依赖全部在函数内延迟导入。
2. **局部算法按 512 行分块**：每块上下留 `window/2` halo，`BORDER_REPLICATE`
   与整页滤波一致；产物与整页计算逐像素相同（自测
   `tests/selftests/rembg/rembg_algorithms.py` 钉住）。

`get_algorithm(key)` 遇到未知 key 直接抛 `ValueError`，不静默回落 Otsu。

---

## image_io.py — OpenCV 读写（中文路径安全）

### `imread(path, flags=cv2.IMREAD_COLOR) -> np.ndarray | None`

### `imwrite(path, image) -> bool`

`cv2.imread` / `cv2.imwrite` 在 Windows 上遇到**中文路径会静默失败**（返回
`None` / 不写文件，且不抛异常），而古籍文件名几乎必然含中文。这两个封装改用
`np.fromfile` + `cv2.imdecode` 读、`cv2.imencode` + `tofile` 写，行为与原生
一致但支持任意路径。

**约定：项目内不要再直接调用 `cv2.imread` / `cv2.imwrite`。**

---

## file_utils.py — 文件收集与校验

### `collect_image_files(input_path, is_file) -> List[Path]`

收集输入路径下的所有图片文件，按自然排序返回。

| 参数       | 类型       | 说明                     |
| ---------- | ---------- | ------------------------ |
| input_path | Path       | 输入路径（文件或目录）   |
| is_file    | bool       | True=单文件，False=目录  |
| 返回       | List[Path] | 按自然排序的图片路径列表 |

**支持的扩展名**（`IMAGE_EXTS`）：`.jpg .jpeg .png .tif .tiff .bmp .gif .webp`

### `is_valid_image_size(path, min_size=100) -> bool`

校验文件大小是否大于最小阈值（默认 100 字节），过滤异常小文件。

---

## yolo_utils.py — YOLO 模型加载与检测

### `load_yolo_model() -> YOLO`

**延迟加载 YOLO 模型单例**：双重检查锁定（double-checked locking）确保多线程下只加载一次。

- 权重文件：`static/weights/` 下由 `utils.data_package.resolve_weights()` 选出的
  **生效那一份**——目录里可同时存在 `bookcontent.onnx` 与多个
  `bookcontent-v<版本>.onnx`，由 `bookcontent.version.json` 的 `name` 决定用哪个；
  sidecar 缺失回退 `bookcontent.onnx`，对不上文件则退本地版本最大的那份
- 一份权重都没有时自动联网下载最新（`GUJI_NO_WEIGHTS_DOWNLOAD=1` 可关掉这条路）
- 强制 CPU 模式（兼容无 GPU 环境；有可用 CUDA 时自动吃 GPU）
- 找不到权重且下载失败时抛出 `FileNotFoundError`

### `detect_content_boxes(image_bgr, model) -> ContentBoxes`

**内容框检测 + 按类别分流 + 互斥消解**（模型 `static/weights/bookcontent.pt` 两类）：

| 参数      | 类型       | 说明                                                                     |
| --------- | ---------- | ------------------------------------------------------------------------ |
| image_bgr | np.ndarray | BGR 格式图像                                                             |
| model     | YOLO       | 模型实例                                                                 |
| 返回      | namedtuple | `ContentBoxes(left_boxes, right_boxes, full_boxes, notes)`，box = (x1,y1,x2,y2,area,conf) |

- `harfcontent`（半幅，原 `bookcontent` 改名）→ 按中线分 left / right；
- `fullcontent`（整幅）→ `full_boxes`，**不**按中线拆分。

**互斥消解**（`resolve_content_boxes`，与 `gujitrain/test/predict_bookcontent.py`
同规则；消解后两类互斥）：窄整幅（宽 ≤70%）剔除 → 半幅 ≥2 个则整幅全删 →
半幅恰好 1 个时与置信度最高的整幅比（整幅须**严格更高**才留整幅）。
`notes` 带出真的触发了哪条规则。

类别号由 `model.names` 按**类名**解析（`_content_class_ids`），不写死下标；
某个类名不存在时该侧的类别号为 `-1`（单类模型可正确退化）。
**不按框宽区分两类的理由**：`harfcontent` 框宽实测约 43%、`fullcontent` 约
95%，但单栏书的 `harfcontent` 框也可能横跨整幅（实测最宽 98.5%），宽度阈值
不可靠——70% 只用于**规则1 对整幅框做合理性检查**，不用于类别判定。

**左右分割算法**（仅 harfcontent）：

1. 计算图像中线 `mid_x = w / 2`；
2. 遍历所有检测框，计算水平中心 `cx = (x1 + x2) / 2`；
3. `cx < mid_x` → left，否则 → right；
4. 每组按面积降序排序，调用方取 `[0]` 即可获得最大候选框。

> ⚠️ **唯一调用方是 `functions/detect.py`**：`functions.detect.detect_page_content()`
> 是本原语的封装（它负责「取最大框的前 4 个坐标」这一步），也是全仓库**唯一**
> 调用 `detect_content_boxes` 的地方。`crop` / `cropremove`（经
> `TextRegionProcessor`）与 GUI 的 detect 阶段都必须走 `detect_page_content`，
> **不得直接调用本文件的原语**。
> `tests/selftests/detect/detect_shared.py` 会扫描全仓库守卫这条约束，违反即测试红。

`functions.detect.PageBoxes` 把结果表达为**槽位**：半幅固定 2 槽 `[左, 右]`
（缺失侧为 None），整幅只占 1 槽 `[整幅]`。下游（`utils.box_geometry
.is_full_content`、`desktop/.../image_view.slot_styles`、`print_plan`）据此
判断整幅页——整幅框本质是"大一点的单独内容框"，**框原样下传**：area=1/2/3
统一按合并语义（不拆 `-l/-r`、不镜像；border 空 → 整页写回、框外白），
只有 **area=4 保留框外内容**（框归一整页，入口
`utils.box_geometry.whole_page_box`，CLI 与 GUI 共用）。

---

## pdf_utils.py — PDF 渲染与提取

### `parse_pages(pages_str, total_pages) -> List[int]`

解析页码字符串为 0-based 页码列表。支持 `"1,3-5,7"` 格式，1-based 输入，0-based 输出。

### `validate_page_range(start, end, total_pages) -> List[int]`

根据 start/end 整数对生成 0-based 页码列表。

### `calculate_zoom(page_width, requested_zoom=1) -> float`

计算实际缩放因子，限制最大输出宽度 6000px：

- 页面宽度 > 3000pt → zoom=1（已足够宽）；
- 页面宽度 × zoom > 6000 → zoom = 6000 / 页面宽度；
- 否则 → 使用用户指定值。

### `render_zoom(page_width, requested_zoom=1, dpi=300) -> float`

**整页渲染**实际使用的缩放因子 = `max(calculate_zoom(...), dpi/72)`，
再受 6000px 封顶。解决「72 DPI 陷阱」：zoom=1 时 1pt 渲染成 1px（=72 DPI），
矢量 PDF 这样提取出来必糊。

⚠️ 只有渲染路径用它。内嵌图（quick）路径仍用 `calculate_zoom`：原图字节
直拷，不按 DPI 重采样，也不该因为下限变严而被判成低清降级。

### `process_page_batch(pdf_path, page_indices, out_dir, zoom, ext, quick, progress) -> List[bool]`

处理一批 PDF 页面，返回每页成功状态。支持 quick 模式（优先提取内嵌图片）和标准模式（渲染整页）。

### `extract_pdf_optimized(...) -> bool`

提取 PDF/DjVu 页面为图片的主入口，支持多进程批次处理。参数包括 zoom、ext、workers、quick、pages、start、end、batch_size、clean。

### `run_on_input_directory(input_path, out_root, ...)`

处理输入路径（文件或目录），对每个 PDF/DjVu 调用 `extract_pdf_optimized`。目录输入时按源文件名创建子目录。

缺失路径或空目录会抛 `ValueError`；单页失败会汇总为 `RuntimeError`，不再静默返回成功。

---

## pdf_stream.py — PDF 边写边落盘（`print` 专用）

### `write_streaming(pdf, path) -> None`

把 fpdf 生成的 PDF **一路写进文件**，而不是先在内存里攒出整本再落盘。

**为什么**（2026-09-26 实测，320 页 4900×4400 扫描页）：

| | 加载完 RSS | `output()` 峰值 | `output()` 耗时 |
| --- | --- | --- | --- |
| `pdf.output(path)` | 2644MB（cache 2548MB） | **5146MB** | 16.5s |
| `write_streaming` | 2642MB | **2819MB（−45%）** | **8.1s** |

`output()` 走 `OutputProducer.bufferize()`，把整本 PDF 写进一个 bytearray
（`fpdf.py:6535`），所以内存 ≈ 图片缓存（≈PDF 体积）+ 输出缓冲（≈PDF 体积）。

**怎么做到的**：`output(output_producer_class=...)` 是公开注入口，而 `OutputProducer`
对 `self.buffer` 只有 `+=`（`output.py:1116`）和 `len()`（算偏移/startxref）两种用法、
从不切片读。于是用 `_SpoolToFile` 顶替 buffer：写文件 + 记长度。

⚠️ 唯一把 buffer 当 bytes 用的是 `_default_file_id()`（拿整个 buffer 做 md5 算
trailer 的 /ID，`output.py:650`）。不碰 fpdf 内部，而是覆盖 `file_id()`——fpdf
文档明说这是留给子类定义自定义 /ID 的钩子（`fpdf.py:5869`）；`_SpoolToFile`
维护**增量 md5**，与全量算结果必然相同，因此 **产物逐字节一致**（护栏
`tests/selftests/printing/print_stream.py` 直接比 A/B 两侧的字节）。

落盘走**临时 `.part` + `os.replace`**：中途失败不会留下半本 PDF 被用户点开。

---

## path_utils.py — 输出目录解析

### `resolve_final_output_dir(input_path, raw_out, is_file, temp_name) -> Path`

解析 `--output` 的最终落点，是各功能模块共用的输出目录规则：

- 未指定 `--output`：文件输入用父目录下的 `temp_name`，目录输入用输入目录下的
  `temp_name`；
- 只给一个名称（不含路径分隔符）：相对输入目录创建；
- 含路径分隔符：按绝对/相对路径解析。

### `get_extract_output_root(input_path, raw_out, is_file) -> Path`

`extract` 专用的输出根目录：多 PDF 时按文件名分子目录，单文件直接落一层。

---

## sort_utils.py — 自然排序

### `natural_sort_key(file_path) -> tuple`

**唯一排序键**（2026-10-11 由 `natural_sort_key` + `pdf_custom_sort_key`
两个键合并而来）：cover/menu 优先 + 数字感知页序。逐级比较：

1. `cover*` 优先，编号小的在前（无编号=0）；
2. `menu` 次之；
3. `<页号>` / `<页号>-l` / `<页号>-r`（`_` 亦可）：先按页号数值，再按侧边
   **r → l → 无后缀**（双页扫描件右侧页先读）；
4. 其余文件垫底，但按文件名里的数字**数值**排序（`page2` < `page10`）。

每级末尾追加**原文件名**做兜底键：`page1.png` 与 `page01.png`、`1.png` 与
`01.png` 的主键相同，不加原名则顺序随 `iterdir()` 漂移（破坏幂等）。

**示例**：`["10.png", "2.png", "2-l.png", "2-r.png", "cover.png", "page10.png",
"page2.png"]` → `["cover.png", "2-r.png", "2-l.png", "2.png", "10.png",
"page2.png", "page10.png"]`

GUI 的待打印列表、拼版、去底色查看器与 CLI `print` 都使用它，保证页序一致。

---

## string_utils.py — 字符串辅助

### `num_to_chinese(num) -> str`

整数 → 中文数字（支持到万以内）。用于 PDF 页码的「第X頁」标注，例如
`2` → `二`、`12` → `十二`。负数会加「負」前缀。

---

## help.py — 帮助文本与分页显示

### `process_help_command(command)`

根据命令名加载对应的 man 风格帮助文本并分页显示。定义在 `utils/help.py` 中，被 CLI 层调用。

---

## fonts.py + font_setup.py — 中文字体：候选、体检、补装

字体分成两层，边界是**有没有副作用**：

| 模块            | 职责                      | 副作用                                  |
| --------------- | ------------------------- | --------------------------------------- |
| `fonts.py`      | 跨平台候选路径 / 字体族名 | 无（纯查表），被 PDF 绘制、GUI 主题共用 |
| `font_setup.py` | 体检 + Linux 自动安装     | 有（跑 apt/dnf、可能弹 pkexec 提权框）  |

### 为什么必须体检

Windows 自带仿宋 / 宋体，候选表必然命中；而 Ubuntu / Debian 的最小安装
**一个中文字体都没有**。缺字体时代码不会抛错，只会静默降级：

- PDF 标题与页码（`pdf_draw.register_fonts`）退回 `Helvetica` → 中文变方块；
- 检测框标注（`box_draw.find_cjk_font`）退回 ASCII 的 `L` / `R` / `U`。

产物已经是错的，流程却一路绿灯。所以 GUI 在 `desktop/app.py` 的 `main()` 里
（**主窗口构造之前**）调 `ensure_cjk_fonts()`：有字体就静默通过，
没有就弹 `desktop/ui/font_setup.py` 的引导框。

### 安装顺序：先仿宋

`install_plan()` 按包管理器给出候选，**顺序即优先级**，
apt 下第一个是 `fonts-cwtex-fs`（cwTeX 仿宋體，Windows 仿宋的最接近品），
其后才是 `fonts-arphic-uming`（文鼎明體）、`fonts-noto-cjk`、文泉驿。
dnf / pacman / zypper 有各自的包名表（ Fedora 叫
`google-noto-serif-cjk-fonts`，不是 Debian 那套）。

### 失败要能归因

`classify_failure(returncode, output)` 把失败分成四类，界面据此给不同建议：

| status       | 含义                      | 界面动作                       |
| ------------ | ------------------------- | ------------------------------ |
| `network`    | 连不上软件源 / 下载失败   | 提示手动安装（离线环境常见）   |
| `permission` | 授权被取消 / 没有提权手段 | 提示手动安装                   |
| `refresh`    | 仓库索引过期（内部用）    | **刷一次元数据后重试同一个包** |
| `failed`     | 其它                      | 贴出日志尾部                   |

关键词表是**中英双语**的：用户在 `zh_CN` 的机器上，apt 会输出「不能解析域名」
而不是 `Temporary failure resolving`，只认英文会把网络问题误判成未知失败。

三条硬约束（改动时别踩）：

1. **非 Linux 一律走 `unsupported` 早退**，`_run` 一次都不能调——Windows 上
   若误进了安装分支，用户点一下就会弹 sudo/pkexec，是最难查的那种 bug
   （`tests/selftests/algorithms/font_setup.py` 用 `_run` 探针钉住"零子进程"）；
2. **pkexec 优先于 sudo**：GUI 里没有终端，`sudo` 会直接报
   `no tty present and no askpass program`；
3. apt 必须带 `-y` 并设 `DEBIAN_FRONTEND=noninteractive`，否则 debconf
   会在无终端时把安装线程整个卡住。

---

## 设计约定

- **算法无关逻辑**放在 `utils/`，业务实现放在 `functions/`，保持职责分离；
- 所有公共函数通过 `utils/__init__.py` 的 `__all__` 统一导出；
- 图像处理函数同时接受 RGB 和灰度数组，避免重复转换；
- `red_mask` 在全图计算一次后裁剪到 ROI 复用，避免重复计算。
