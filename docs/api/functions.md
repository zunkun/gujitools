<!-- 本文件由 tools/gen_api_docs.py 自动生成，请勿手工编辑。修改源码后重跑生成命令即可。 -->

# functions API 参考

图像处理功能模块：GUI 与 CLI 共用同一套算法

覆盖 15 个模块、12 个公开类、49 个公开函数/方法（生成于 2026-12-01）。

> 生成命令：`python tools/gen_api_docs.py`。签名与说明均直接取自源码，表格中标注 _—_ 表示该符号尚未编写 docstring。

## 模块一览

| 模块 | 类 | 函数 |
| --- | --- | --- |
| [`functions`](#functions) | 0 | 1 |
| [`functions.base`](#functionsbase) | 1 | 4 |
| [`functions.crop`](#functionscrop) | 1 | 1 |
| [`functions.crop_remove`](#functionscrop_remove) | 1 | 1 |
| [`functions.detect`](#functionsdetect) | 3 | 16 |
| [`functions.extract`](#functionsextract) | 1 | 2 |
| [`functions.init`](#functionsinit) | 1 | 3 |
| [`functions.print.constants`](#functionsprintconstants) | 0 | 0 |
| [`functions.print.execute`](#functionsprintexecute) | 1 | 2 |
| [`functions.rembg`](#functionsrembg) | 1 | 3 |
| [`functions.text_region`](#functionstext_region) | 1 | 2 |
| [`functions.yolo_service`](#functionsyolo_service) | 1 | 8 |
| [`functions.yolo_service.common`](#functionsyolo_servicecommon) | 0 | 5 |
| [`functions.yolo_service.constants`](#functionsyolo_serviceconstants) | 0 | 0 |
| [`functions.yolo_service.server`](#functionsyolo_serviceserver) | 0 | 1 |

---

## `functions`

源码：[`functions/__init__.py`](../../functions/__init__.py)

File: functions/__init__.py
功能模块包：每个命令对应一个功能实现类。

模块职责:
- `base.py`: FunctionBase 基类，提供输入路径解析、输出路径计算、并发执行引擎。
- `text_region.py`: TextRegionProcessor 基类，封装 YOLO 检测 + 逐框裁剪 + 输出构建。
- `extract.py`: 从 PDF 提取页面图片（ExtractFunction）。
- `detect.py`: 检测整页图片的内容框（半幅左右 / 整幅），只上报坐标不写盘（DetectFunction）。
- `crop.py`: 裁剪原图像素（CropFunction），继承 TextRegionProcessor。
- `rembg.py`: 整图去底色/二值化/印章保留（RembgFunction）。
- `crop_remove.py`: 裁剪 + 去底色（CropRemoveFunction），继承 TextRegionProcessor。

通过 `get_function(command, command_args)` 工厂方法获取对应实例。

加载策略:
- 各功能类延迟加载，`get_function('extract')` 只导入 extract.py（仅需 pymupdf/PIL），
  不会触发 crop.py 的 cv2 依赖。这使得 `guji extract` 在未安装 cv2 的环境也能运行。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `get_function(command: str, command_args: ArgsProvider, reporter: Optional[Reporter]=None)` | 工厂函数：根据命令字符串返回对应的功能实例。 |

#### `get_function(command: str, command_args: ArgsProvider, reporter: Optional[Reporter]=None)`

工厂函数：根据命令字符串返回对应的功能实例。

延迟导入对应模块，避免未使用的命令触发重依赖（如 crop 触发 cv2）。

参数:
    command: 命令名称（extract/detect/crop/rembg/cropremove/print）。
    command_args: 已解析的命令参数对象。
    reporter: 结构化汇报通道（进度 / 检测框 / 尺寸）。None 时功能模块用空实现，
        输出与历史「只 print」行为一致；desktop 传入 JSON Lines 实现。

返回:
    FunctionBase 子类实例，或 None（命令不存在）。

---

## `functions.base`

源码：[`functions/base.py`](../../functions/base.py)

File: functions/base.py
Function 基类与并行执行引擎。

本模块提供 `FunctionBase`，它封装了：
- 输入路径解析（文件/目录）与输出路径计算辅助方法；
- 并发处理流水线：从 `collect_input_files` 获取待处理文件并使用线程池并行处理；
- 日志记录与失败重试机制（默认最多重试 max_retries 次）。

子类只需实现 `_process_single_image()`，返回包含 `status` 与 `file` 字段的字典。

### `class FunctionBase`

抽象基类，提供通用执行引擎。

关键约定：
- `_process_single_image(path)`：子类实现单张图片处理逻辑，返回 `{'status': ..., 'file': filename, ...}`；
- `_collect_input_files()`：默认从 `utils.collect_image_files` 获取输入文件列表，子类可以覆盖；
- `execute()`：负责并发调度、重试、日志写入与最终统计。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command_args: ArgsProvider, reporter: Optional[Reporter]=None)` | 解析输入路径与输出占位，输入不存在时直接抛 FileNotFoundError。 |
| `parse_user_output(raw_out: Optional[str], file_stem: Optional[str]=None) -> Path` | 统一解析用户传入的 `--output` 参数。 |
| `make_out_dir()` | 创建最终输出目录 self.outpath。 |
| `execute() -> dict` | 执行入口：并行处理所有输入图片，支持多轮重试与日志记录。 |

##### `__init__(command_args: ArgsProvider, reporter: Optional[Reporter]=None)`

解析输入路径与输出占位，输入不存在时直接抛 FileNotFoundError。

is_file 以「是文件或带扩展名」判断；outpath 留待子类在自身初始化里算。
command_args 只需满足 ArgsProvider 协议（有 get 方法），不限定具体类型。

reporter 是结构化汇报通道（进度 / 检测框 / 尺寸）：CLI 不传 → 空实现，
实际输出与人读日志逐字不变；desktop 传 JSON Lines 实现 → 不必再跑正则
去解析中文提示文案。

##### `parse_user_output(raw_out: Optional[str], file_stem: Optional[str]=None) -> Path`

统一解析用户传入的 `--output` 参数。

规则：
- 若未指定，文件输入默认使用父目录下以文件名为名的目录；目录输入使用 parent/temp 作为默认输出；
- 若只传入单个名称（无路径分隔符），则相对于输入目录创建；
- 若传入包含路径分隔符，则按绝对/相对路径解析为最终 Path。

##### `make_out_dir()`

创建最终输出目录 self.outpath。

必须在 self.outpath 已由子类初始化阶段计算完成后调用，否则抛出
RuntimeError。目录以 parents=True, exist_ok=True 创建，已存在时不会报错。

注意：--clean 的清空逻辑在 execute() 中（先 rmtree 再 mkdir），本方法
不处理 clean，仅确保目录存在。输出目录的推导规则由子类 __init__ 中的
_calc_outpath / parse_user_output 负责，不在本方法内。

##### `execute() -> dict`

执行入口：并行处理所有输入图片，支持多轮重试与日志记录。

实现细节：
- 使用 ThreadPoolExecutor 并发调用 `_process_single_image()`；
- 对出错的文件会记录到失败日志，并在可重试次数内再次尝试；
- 最终按文件名排序导出统计信息与输出路径。

---

## `functions.crop`

源码：[`functions/crop.py`](../../functions/crop.py)

File: functions/crop.py
裁剪功能：基于 YOLO 检测定位文本框并裁剪原图像素。

与 cropremove 共享「检测文本框 → 逐框裁剪」规则（继承 TextRegionProcessor），
但不做 Otsu 去底色，仅裁剪原始图像像素。

### `class CropFunction(TextRegionProcessor)`

裁剪功能：输出原始彩色像素。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(*args, output_suffix: str='.png', **kwargs)` | 初始化裁剪功能并覆盖输出后缀与输出目录。 |

##### `__init__(*args, output_suffix: str='.png', **kwargs)`

初始化裁剪功能并覆盖输出后缀与输出目录。

output_suffix 为全局输出文件后缀（默认 ".png"，自动转小写）。构造时
重新计算 self.outpath（覆盖基类/父类的计算），确保裁剪结果按配置后缀保存。

---

## `functions.crop_remove`

源码：[`functions/crop_remove.py`](../../functions/crop_remove.py)

File: functions/crop_remove.py
复合流程：裁剪（基于检测）+ 去底色（Otsu / 红色印章保留）。

与 crop 共享「检测文本框 → 逐框裁剪」规则（继承 TextRegionProcessor），
区别是 ROI 做 Otsu 二值化去底色，并支持印章保留。

- 检测出几个文本框就裁几张图（半幅 -l/-r，整幅用页名）；
- `border` 控制空白边界（详见 TextRegionProcessor）；
- 额外参数：offset / type / seal / sealcolor / sealarea / sealmin_sat。

线程安全说明：每张图的 img_rgb / gray / threshold / red_mask 通过
`_on_boxes_detected` 返回的 ctx 字典传递，绝不写入 self 实例变量，
从而可被 ThreadPoolExecutor 并发调用而不串扰。

### `class CropRemoveFunction(TextRegionProcessor)`

裁剪 + Otsu 去底色。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command_args, reporter=None)` | 初始化裁剪+去底色功能，固化去底色参数并推导输出目录。 |

##### `__init__(command_args, reporter=None)`

初始化裁剪+去底色功能，固化去底色参数并推导输出目录。

将 default_temp_name 设为 "rembg"，并将 offset/type/seal/sealcolor/
sealarea/sealmin_sat 等命令级常量只读存入实例（线程安全）。最后重新计算
self.outpath，使输出落入 rembg 目录。

---

## `functions.detect`

源码：[`functions/detect.py`](../../functions/detect.py)

File: functions/detect.py
检测功能：在整页图片中检测内容框（半幅左右两栏 / 整幅单区）。

这是「检测」这一步的唯一实现——`crop = detect + 裁剪`、`cropremove =
detect + 裁剪 + 去底色`，两者都通过本模块拿框，而不是各自调用
`utils.detect_content_boxes`。GUI 的 detect 阶段同样复用这里，因此
「CLI 与 desktop 用同一套算法、只是参数不同」在检测这一步也成立。

**两类内容框**（模型 `static/weights/` 下当前生效的 `bookcontent*.pt`，两类对一页互斥）：
- `harfcontent`（半幅，原 `bookcontent` 改名）：双栏排版中的一栏，一页最多
  左右两个框 → 检测结果落在 `PageBoxes.left` / `PageBoxes.right`；
- `fullcontent`（整幅）：整页只有一个内容区 → 落在 `PageBoxes.full`，
  **不**按中线拆分（否则会被误判成左栏或右栏）。

⚠️ 模型偶尔会在同一页同时给出两类，因此检测后按**互斥规则**强制消解
（`utils.yolo_utils.resolve_content_boxes`，与参考实现
`gujitrain/test/predict_bookcontent.py` 同规则）：

1. **窄整幅剔除**：整幅框宽必须 > 页宽的 70%，否则视为失败检测丢弃；
2. **双半幅压制整幅**：半幅 ≥2 个 → 整幅框一律删；
3. **单半幅比置信度**：半幅恰好 1 个 → 与置信度最高的整幅比，整幅严格更高
   才留整幅（平局留半幅）；没有半幅时整幅原样保留。

消解结果由 `PageBoxes.notes` 带出（触发了哪条规则），CLI 与 GUI 都会打出来。

与其它功能类的区别：
- **`save` 决定是否落盘**。不带 `--save` 时 `self.outpath = None`，不计算路径、
  不创建目录、不写任何文件，只上报坐标——此时它纯粹是 `crop` / `cropremove`
  的前置中间步骤，供代码调用或 GUI 的 detect 阶段使用。
- **命令行下必须给 `--save`**：不落盘时命令行没有任何产出去处（坐标只打到
  stdout，下游 `crop` / `cropremove` 各自会重新检测），属于白算一趟，因此
  CLI 入口会直接拒绝（`cli.__main__._reject_dry_run`）。本模块**不**做这个限制——
  它是可复用的库层，`DetectFunction` 作为中间步骤被代码调用时必须保持可用。
- **落地时**输出标注图（框 + 坐标文字），输出目录规则与 `crop`
  **完全一致**（都调 `utils.path_utils.resolve_final_output_dir`）：
  `<输入父目录>/detect`，即与 crop 同级、落在输入目录旁边。
- **`execute()` 被重写**：基类语义是「建目录 → 处理 → 落盘 → 统计」，
  对不落盘的检测无意义。

### `class PageBoxes(NamedTuple)`

一页的检测框结果。

三类字段互斥地描述**同一页**的形态（模型两类对一页互斥）：

- 半幅页（harfcontent）：``left`` / ``right`` 各可能有值，另一侧为 None；
- 整幅页（fullcontent）：只有 ``full`` 有值，``left`` / ``right`` 为 None；
- 无框：三者皆 None。

⚠️ **存储槽位约定**（GUI boxes.json / 检测事件 / 下游布局共用）：
``slots()`` 给出的槽位数编码形态——半幅固定 2 槽 ``[左, 右]``（保留左右
身份，缺失侧为 None），整幅只占 1 槽 ``[整幅]``。下游据此判断整幅页：
整幅框原样下传（区域随框走），检测出几个框就裁几张图
（用户 2026-09-29 改定）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `is_full() -> bool` | 本页是否为「整幅」内容（fullcontent）。半幅优先（见 :meth:`slots`）。 |
| `has_any() -> bool` | 本页是否检出了任何框。 |
| `conflict() -> bool` | 是否同时检出了半幅与整幅。 |
| `slots() -> list` | 按**槽位约定**给出框列表（半幅 2 槽 / 整幅 1 槽 / 无框空）。 |

##### `conflict() -> bool`

装饰器：`property`

是否同时检出了半幅与整幅。

**消解之后必定为 False**（见 `utils.yolo_utils.resolve_content_boxes`）；
保留此判据只为防御手工构造 / 旧存档数据。

##### `slots() -> list`

按**槽位约定**给出框列表（半幅 2 槽 / 整幅 1 槽 / 无框空）。

半幅优先于整幅：万一两类同时存在（消解失灵 / 手工构造），按半幅处理——
保证「harfcontent 逻辑与原来完全一致」，整幅不会把已检出的半幅挤掉。

⚠️ 规则本体在 ``utils.box_geometry.page_box_slots``——独立「检测文本框」
模块页与任务流程第二步都要按同一条约定还原事件里的框，规则只留一份，
这里只是它的对象侧入口。

### `class DetectReport(NamedTuple)`

一次「按路径检测」的模型来源信息（只为日志服务，不参与任何决策）。

### `class DetectFunction(FunctionBase)`

检测功能：逐图检测内容框（半幅左右 / 整幅）并上报坐标。

是否落盘由 `save` 决定：关闭时**不生成任何文件**（供代码调用 /
GUI detect 阶段当中间步骤），开启时把标注图（框 + 坐标文字）落地，
视觉与 GUI 的 detect 预览一致。

注意：命令行下「不带 `--save`」会被 CLI 入口拒绝，但那是入口层的
取舍，与本类无关——本类保持可复用，不在此处设限。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command_args, reporter=None)` | 初始化检测功能（本对象**不持有**模型）。 |
| `execute() -> dict` | 逐图检测，返回汇总结果。 |

##### `__init__(command_args, reporter=None)`

初始化检测功能（本对象**不持有**模型）。

`save`（默认关闭）决定是否把标注图落地，落地目录同 crop 的
输出规则（`-o` 或默认 `detect` 目录），仅在开启时才创建。

⚠️ 这里刻意不保存模型实例：检测统一走
`detect_page_content_by_path`——优先交给常驻 YOLO 服务（服务自己读图、
模型全局只加载一次），服务不可用时它自己在本进程内加载一次单例即可
（`utils.load_yolo_model()` 本身就有双重检查锁）。早先构造期就
`load_yolo_model()` 会让每一次"服务可用"的检测白付 5 秒。

##### `execute() -> dict`

逐图检测，返回汇总结果。

**默认不写任何文件**；`--save` 开启时把标注图落地到 `outpath`。

为什么重写：`FunctionBase.execute` 的语义是「建输出目录 → 处理 →
落盘 → 统计写出数量」，而检测默认没有产出，也不该凭空创建输出
目录。这里保留**相同的并发与进度汇报行为**（含失败重试），只在
`--save` 时才做落盘相关的准备。

返回:
    {"processed": n, "detected": n, "failed": n,
     "left": n, "right": n, "full": n, "output": 目录或 None}

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `extract_first_box(boxes) -> Optional[Box]` | 从 `detect_content_boxes` 的返回里取面积最大的框的 4 个坐标。 |
| `last_detect_report() -> DetectReport` | 取本线程最近一次按路径检测的来源信息（默认 in-process/0.0）。 |
| `backend_log_line(backend: str, load_seconds: float) -> str` | 把「模型从哪来、加载用了多久」说成一句人读日志（GUI 与 CLI 共用措辞）。 |
| `warm_up_detect_model() -> Tuple[str, float]` | 准备好检测模型，返回 ``(可写进日志的说明, 本次加载耗时秒)``。 |
| `detect_page_content_by_path(image_path, model=None) -> PageBoxes` | 按**路径**检测一页的内容框：优先常驻 YOLO 服务，失败回落本进程内。 |
| `detect_page_boxes_by_path(image_path, model=None) -> Tuple[Optional[Box], Optional[Box]]` | 兼容入口：只返回 ``(left, right)`` 两个框。 |
| `format_box(box) -> str` | 把框格式化为 `x1,y1,x2,y2`，None 显示为 `-`（日志用，CLI/GUI 共用一份）。 |
| `detect_page_content(img_bgr, model=None) -> PageBoxes` | 检测一页图片的内容框，返回 :class:`PageBoxes`（左右半幅 / 整幅）。 |
| `detect_page_boxes(img_bgr, model=None) -> Tuple[Optional[Box], Optional[Box]]` | 兼容入口：只返回 ``(left, right)`` 两个框。 |
| `resolution_note(page: PageBoxes) -> Optional[str]` | 检测后处理（互斥消解）的说明行；没有可说的就返回 None。 |

#### `extract_first_box(boxes) -> Optional[Box]`

从 `detect_content_boxes` 的返回里取面积最大的框的 4 个坐标。

`detect_content_boxes` 各侧返回 ``[(x1, y1, x2, y2, area, conf), ...]``，
已按面积降序排列，故取 ``[0]`` 即最大候选框。统一在此处裁剪到前 4 个
元素——此前 CLI 与 GUI 各自写了一遍
``left_boxes[0][:4] if left_boxes else None``。

参数:
    boxes: 单侧框列表，可为空。

返回:
    (x1, y1, x2, y2)，或 None（该侧无框）。

#### `backend_log_line(backend: str, load_seconds: float) -> str`

把「模型从哪来、加载用了多久」说成一句人读日志（GUI 与 CLI 共用措辞）。

用户明确要求能看到「加载 yolo … 用时 xx s」：服务化之后模型加载发生在
**常驻服务进程**里，而那边没有控制台（输出进 `%TEMP%/guji-yolo-service.log`），
所以只能由调用方把服务回报的耗时转发到自己的日志里——否则用户完全看不出
模型到底加载了没有、用了几秒。

⚠️ in-process 时**不要**再以「加载 YOLO 模型完成」开头：`load_yolo_model()`
自己已经打印过一行带明细的（导入/读权重各多少），再说一遍就是重复噪音。
这里的措辞重点是**归属**——cli 一次性任务用完即释放、desktop 交给常驻服务。

#### `warm_up_detect_model() -> Tuple[str, float]`

准备好检测模型，返回 ``(可写进日志的说明, 本次加载耗时秒)``。

⚠️ 调用方应在**开始逐张检测之前**调它：模型加载的耗时必须单独计时、单独报出，
不能落到"第一张图"的耗时里——用户明确提过那样看起来不合理（第一张 5 秒、
其余 200 毫秒，像是某张图有问题，其实是模型在加载）。

#### `detect_page_content_by_path(image_path, model=None) -> PageBoxes`

按**路径**检测一页的内容框：优先常驻 YOLO 服务，失败回落本进程内。

给"手上有路径"的调用方用（CLI 的 detect/crop/cropremove、GUI 的 detect
阶段）。服务化只改**模型住在哪个进程**，不改算法：

- 服务可用 → 模型全局只有一份，多个 worker、多次执行、多个线程共用，
  日志里「加载 YOLO 模型完成」只出现一次（在服务进程里）；
- 服务不可用 → 回落到 ``detect_page_content(imread(path), model)``，行为与
  引入服务之前**完全一致**（最坏就是慢那几秒）。

⚠️ ``GUJI_YOLO_REQUIRE_SERVICE=1`` 时**不回落**：服务没走成就抛
``RuntimeError``。那是 GUI 主进程的保护（torch 不许进界面进程）。

⚠️ 与 `detect_page_content` 的分工：那个是**算法入口**（吃 ndarray，
crop/GUI 都靠它保证框一致，不要绕过）；本函数是**取图方式的选择**，
内部最终仍然调它。

副作用：把本次的模型来源写进线程内的 :func:`last_detect_report`，
调用方据此打「加载 YOLO 模型完成: 用时 X s」这类日志。

参数:
    image_path: 图片路径（服务侧同样走 `utils.imread`，支持中文路径）。
    model: 本进程内已加载的模型；非 None 时说明调用方已经付过加载成本，
        直接用它在进程内算，不再绕服务。

返回:
    :class:`PageBoxes`（左右半幅 / 整幅 / 无框）。

#### `detect_page_boxes_by_path(image_path, model=None) -> Tuple[Optional[Box], Optional[Box]]`

兼容入口：只返回 ``(left, right)`` 两个框。

**仅为旧调用方保留签名**（测试/截图工具按 2 元组解包）。整幅页的框折算到
``left``——新代码请用 :func:`detect_page_content_by_path` 拿 ``full`` 身份，
否则会把整幅当成"左栏"。

#### `detect_page_content(img_bgr, model=None) -> PageBoxes`

检测一页图片的内容框，返回 :class:`PageBoxes`（左右半幅 / 整幅）。

这是检测算法的**唯一入口**：crop / cropremove / GUI detect 阶段都调用
它（经 `detect_page_content_by_path` 取图），保证各处的框完全相同。
互斥消解（窄整幅剔除 / 双半幅压制整幅 / 单半幅比置信度）在底层
`utils.detect_content_boxes` 内完成，本函数只做「取最大框」与打包。

参数:
    img_bgr: BGR 图像数组（由 `utils.imread` 读取，支持中文路径）。
    model: YOLO 模型实例；None 时使用进程内单例。

返回:
    :class:`PageBoxes`。半幅页给 left/right，整幅页给 full；
    `notes` 带出触发的消解规则（供日志）。

#### `detect_page_boxes(img_bgr, model=None) -> Tuple[Optional[Box], Optional[Box]]`

兼容入口：只返回 ``(left, right)`` 两个框。

**仅为旧调用方保留签名**（测试/截图工具按 2 元组解包）。整幅页的框折算到
``left``；新代码请用 :func:`detect_page_content`。

#### `resolution_note(page: PageBoxes) -> Optional[str]`

检测后处理（互斥消解）的说明行；没有可说的就返回 None。

模型对一页可能同时给出两类框（实测把推理尺寸调到 1280 时会出现
「整幅-半幅-整幅-半幅」四个框），因此检测后按互斥规则消解——
见 `utils.yolo_utils.resolve_content_boxes`：
窄整幅剔除 → 双半幅压制整幅 → 单半幅与整幅比置信度。

`page.notes` 记录了**哪条规则真的触发了**。必须让用户看得见：否则
「页面上明明有个整幅框，产物里却没有」无从解释。返回值交给调用方
`print` / `_emit_log`（CLI 与 GUI 各打一遍）。

---

## `functions.extract`

源码：[`functions/extract.py`](../../functions/extract.py)

File: functions/extract.py
从 PDF / DjVu 中提取页面图片的功能实现。

此功能对应 `guji extract` 命令，将源文件每页渲染为图片并保存到输出目录。

处理流程：
1. 计算输出根目录（支持文件/目录两种输入，--output 统一作为根目录）；
2. 从命令参数收集 zoom、ext、pages、workers 等选项；
3. 委托给 `utils.pdf_extract.run_on_input_directory` 执行实际渲染。

注意：此功能不使用 FunctionBase 的并发执行引擎（不需要 _process_single_image），
因为页面渲染的并发逻辑在 `utils.pdf_extract` 内部实现。

### `class ExtractFunction(FunctionBase)`

PDF / DjVu 提取功能实现类。

直接重写 execute()，不使用基类的并发图片处理引擎。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command_args, reporter=None)` | 调用基类完成输入解析后，立即计算输出根目录。 |
| `execute()` | 执行提取：收集参数并委托给 utils.pdf_extract。 |

##### `execute()`

执行提取：收集参数并委托给 utils.pdf_extract。

输出规则：
- 每个源文件（PDF/DjVu）的输出位置为
  <out_root>/<源文件名>/<default_temp_name>/，
  其中 <out_root> 即 self.outpath，<default_temp_name> 为类属性。
- 不再区分单文件/目录，统一行为。

---

## `functions.init`

源码：[`functions/init.py`](../../functions/init.py)

File: functions/init.py
`guji init` 命令的功能实现。

该模块负责交互式生成 `guji.yaml` 配置文件，引导用户输入项目元数据
（名称、描述、版本）和输入路径，并基于模板 `static/guji.yaml`
生成最终的配置文件，同时保留模板中的所有注释和键顺序。

关键行为：
- 如果 `guji.yaml` 已存在且未使用 `--force`，会询问是否覆盖。
- 可以交互式或通过命令行参数 `-i/--input` 提供输入路径。
- **不再询问输出根目录**，`extract.output` 始终保持为空（null）。
- 后续命令（crop/rembg/cropremove）的 `input` 根据输入类型自动计算：
    - 若输入是 PDF/DjVu 文件 → `<父目录>/<源文件名>/<DEFAULT_EXTRACT_NAME>`（实际路径）
    - 若输入是目录 → `<输入目录>/<pdf_file_name>/<DEFAULT_EXTRACT_NAME>`（占位符，用户可自行替换）
- `print` 命令的 `input` 自动指向 `rembg` 的输出目录（`DEFAULT_REMBG_NAME`），
  与其他命令共用相同的 `<pdf_stem>` 或 `<pdf_file_name>` 父目录，
  以便用户直接生成最终的 PDF。
- 依赖 `ruamel.yaml` 保留注释和格式，若未安装则报错提示。

### `class InitFunction`

交互式生成 guji.yaml 配置文件的命令实现。

根据用户输入或命令行 -i/--input 计算各子命令的 input 路径，并写入由
static/guji.yaml 模板派生的配置，保留原模板的注释与键顺序。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command_args)` | 读取 --force 与 -i/--input，供 execute 生成配置。 |
| `execute()` | 在进程当前目录生成 guji.yaml。 |

##### `execute()`

在进程当前目录生成 guji.yaml。

文件已存在且未加 --force 时交互确认；用户回答 n 则原样返回
``{"status": "cancelled"}`` 不做任何写入。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `safe_input(prompt_text: str, use_path_completer: bool=False) -> str` | 统一输入封装，支持路径补全。 |

#### `safe_input(prompt_text: str, use_path_completer: bool=False) -> str`

统一输入封装，支持路径补全。

⚠️ stdin 关闭时（在 GUI/测试进程里构造、或管道里跑）`input()` 会抛
`EOFError`——以前它会一路穿透，调用方看到的是"莫名其妙的 EOFError"
（2026-09-26 审计）。这里换成一句能照做的提示。

---

## `functions.print.constants`

源码：[`functions/print/constants.py`](../../functions/print/constants.py)

print 阶段的常量：打印分辨率、二值处理与 fpdf 压缩级别。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PRINT_IMAGE_DPI | `300` |
| PRINT_KEEP_BINARY | `True` |
| PRINT_IMAGE_ZLIB_LEVEL | `3` |

---

## `functions.print.execute`

源码：[`functions/print/execute.py`](../../functions/print/execute.py)

`PrintFunction`：图片目录 → PDF 的执行核心。

### `class PrintFunction(FunctionBase)`

把图片目录合成 PDF 的命令实现。

直接重写 ``execute()``：参数全部来自命令行 / YAML 配置块，实际排版由
``_generate_pdf`` 完成，不使用基类的并发图片处理引擎。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command_args, reporter=None)` | 调用基类完成输入解析后，立即计算输出 PDF 路径。 |
| `execute() -> dict` | 收集打印参数并委托 _generate_pdf 生成 PDF。 |

##### `execute() -> dict`

收集打印参数并委托 _generate_pdf 生成 PDF。

从 command_args 读取纸张尺寸（默认 A4）、方向（默认 landscape）、
页边距、标题与页码相关配置，以及 skip_pages（默认空列表）与
workers（默认 4）。将参数透传给 _generate_pdf，返回其
{"processed": N, "output": path} 结果字典。

---

## `functions.rembg`

源码：[`functions/rembg.py`](../../functions/rembg.py)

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

### `class RembgFunction(FunctionBase)`

去底色功能实现类。

继承 FunctionBase 的并发执行引擎，只需实现 `_process_single_image`。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command_args, reporter=None)` | 初始化并推导去底色输出目录。 |
| `execute()` | 执行整图去底色：直接复用基类的并发图片处理引擎。 |

##### `__init__(command_args, reporter=None)`

初始化并推导去底色输出目录。

先调用基类解析输入/输出路径，再经 _calc_outpath 计算 self.outpath
（规则见 _calc_outpath：未指定 --output 时与输入并列，否则按用户输出解析）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `load_rgb_and_gray(image_path: Path) -> tuple[np.ndarray, np.ndarray]` | 读取一张图片 → ``(RGB 数组, 灰度数组)``，供整图去底色使用。 |

#### `load_rgb_and_gray(image_path: Path) -> tuple[np.ndarray, np.ndarray]`

读取一张图片 → ``(RGB 数组, 灰度数组)``，供整图去底色使用。

与 ``_process_single_image`` / 桌面端去底色阶段**共用这一份读图口径**：
EXIF 方向转正、RGBA 合到白底、统一 RGB，任何一处漏掉都会让预览与成品
方向/颜色对不上。

---

## `functions.text_region`

源码：[`functions/text_region.py`](../../functions/text_region.py)

File: functions/text_region.py
文本区域处理基类：YOLO 检测 → 按框裁剪 → 输出构建。

crop 和 cropremove 共享相同的检测与裁剪规则，唯一区别是 ROI 处理：
- crop：裁剪原图像素
- cropremove：Otsu 去底色

2026-10-22 起**不再有 area 参数**：检测出几个文本框就各自裁成一张图
（半幅页带 ``-l``/``-r`` 后缀，整幅页用页名）；无框的页原样透传。

本基类将公共流程模板化，子类只需实现差异方法：
- `_on_boxes_detected(img_bgr, boxes)`：检测到框后预处理，返回上下文 ctx
- `_process_roi(img_bgr, box, ctx)`：处理单个文本框区域
- `_handle_no_boxes(img_bgr, image_path)`：无检测框时的处理
- `_save_output(arr, out_path)`：保存输出图片

ctx 通过参数传递（而非 self 实例变量），保证 ThreadPoolExecutor 并发安全。

**几何规则来源**：border 的画布尺寸与粘贴落点由
`utils.box_geometry.build_output_layout` 统一计算（与 desktop 侧预览共用同一份
规则）。本模块只负责用 numpy 把布局"画"出来，不再自行推导几何。

### `class TextRegionProcessor(FunctionBase)`

文本区域处理基类：封装 YOLO 检测 + 按框裁剪 + 输出构建。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command_args, reporter=None)` | 计算输出目录；YOLO 模型**延迟**到真正需要检测时才加载。 |
| `execute()` | 执行文本区域处理：委托基类并发引擎逐图处理。 |

##### `__init__(command_args, reporter=None)`

计算输出目录；YOLO 模型**延迟**到真正需要检测时才加载。

检测本身走 `detect_page_content_by_path`：优先交给**常驻 YOLO 服务**
（模型全局只加载一次、多进程共用），服务不可用时它自己在本进程内
加载单例。因此本对象不持有模型。

##### `execute()`

执行文本区域处理：委托基类并发引擎逐图处理。

复用 FunctionBase.execute() 的线程池、重试与日志；单图完整流程
（读取→YOLO 检测→逐框裁剪→输出）在 _process_single_image 中。

⚠️ 在进入并发引擎**之前**先把模型备好（`warm_up_detect_model`）：
这笔开销被单独计时、单独报出，不会压在"第一张图"的耗时上。

---

## `functions.yolo_service`

源码：[`functions/yolo_service/__init__.py`](../../functions/yolo_service/__init__.py)

常驻 YOLO 服务：**desktop 侧**多次检测共用同一份已加载的模型。

## 归属：只属于 desktop，CLI 不用

原则（用户定）：**cli 与 desktop 是两套系统，内存不互通**。

- **desktop**：GUI 每点一次「检测」都是新的 worker 子进程，进程一退模型就没了，
  下一次又从头付一遍——所以模型放进这里这个常驻进程，desktop 的多次执行共用。
  **常驻不退出**（用户 2026-10-13 口径："yolo 加载到内存全局，会只加载一次，
  不要释放"——约 350MB 换每一轮会话都零加载等待，且跨 app 重启仍命中）。
  `desktop.py` 会把 ``GUJI_YOLO_SERVICE`` 置 ``1`` 并传给它派生的全部 worker。
- **CLI**：一次性任务，模型在本进程内加载、进程退出即释放，**不占常驻内存**。
  `cli.py` 显式把 ``GUJI_YOLO_SERVICE`` 置 ``0``，因此 CLI 的 crop/detect/cropremove
  完全不经过本模块（直接走 `functions.detect.detect_page_boxes` 的进程内路径），
  行为与本模块引入之前完全一致。

## 为什么需要它

frozen 打包下 `import torch` + 首次 `YOLO(weights)` 要 **约 5.4 秒**，desktop 侧
不常驻的话，每次点「检测」都要重付。把模型搬进独立常驻进程，desktop 的多次
执行只加载一次。

## 两个关键设计

1. **过 socket 的是路径，不是像素**。检测只需要路径，服务自己读图。既省掉把
   几十 MB 图像编码/解码两趟的开销，也让调用方在只做检测时**根本不必解码**
   （比原来还少一次 `imread`）。一条请求一行 JSON，开销约 1ms，相对单页推理的
   一两百毫秒可忽略。
2. **失败一律回落**。连不上 / 握手失败 / 超时 / 协议错 / 服务报错 → 客户端返回
   `None`，调用方在本进程内加载模型继续做（见 `functions/detect.py::
   detect_page_boxes_by_path`）。**任何情况下检测都不会不可用**，最坏就是慢那
   5 秒——与引入本模块之前完全一致。

## 发现与生命周期

服务把 `{port, fp, pid}` 写进 ``%TEMP%/guji-yolo-service.json``，客户端读它来
连接；``fp`` 是**身份指纹**（版本 + 权重路径 + 权重大小/修改时间），不一致就
（多半是升级后残留的旧服务）忽略并另起一个——**不做互相驱逐**，免得两个
版本互相杀。⚠️ 默认已无常驻 TTL（见下），升级残留的旧服务不会再"自灭"：
它无害（指纹不符没人连它），只是白占一份内存，手动清掉或重启后想清可用
环境变量 `GUJI_YOLO_TTL` 给新服务加空闲上限。

服务端**允许并发连接**（每个客户端线程一条）：desktop 的批量检测本来就是
多线程共享一个模型并发推理，服务里也必须保持同样的并发度，否则等于把并行度
砍成 1。模型加载本身仍然只做一次（双重检查锁在 `yolo_utils` 里）。

子模块（按职责）::

    constants   发现文件名 / 超时 / 日志上限 / 优先级常量
    common      服务开关、发现文件与日志路径、身份指纹
    priority    服务进程优先级
    server      服务端主循环与请求处理
    __main__    `python -m functions.yolo_service` 入口

客户端（连接缓存、拉起服务、检测/预热/状态查询）住在本文件——它与
``_given_up`` / ``_local`` 这些**进程内可变状态**同处一个命名空间，
``yolo_service._given_up = False`` 这类外部重置才能照旧生效。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _SERVICE_PROCS | `[]` |

### `class ServiceDetect(NamedTuple)`

一次「经服务完成」的检测结果。

`model_load_seconds > 0` 表示**这一张**把模型加载起来了（服务刚被拉起、
或刚被 TTL 收走后又拉起）；为 0 表示服务里已有模型、直接复用。

`full` 是整幅内容（fullcontent）的框（与 left/right 互斥，互斥由检测侧的
消解规则保证）；`notes` 是消解触发的规则说明，客户端据此打日志。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `service_in_use() -> bool` | 本线程是否已经在用常驻服务（日志里说明"模型住在哪"用）。 |
| `detect_boxes_via_service(image_path) -> ServiceDetect \| None` | 把一张图交给常驻服务检测，返回 :class:`ServiceDetect`。 |
| `warm_up() -> tuple[str, float]` | 确保模型就绪，返回 ``(backend, 本次加载耗时秒)``。 |
| `warm_up_service_only() -> tuple[str, float]` | 预加载专用：**只走常驻服务**，绝不回落本进程内加载。 |
| `service_model_loaded(timeout: float=CONNECT_TIMEOUT) -> bool \| None` | 轻量探测：常驻服务里模型是否**已经**就绪（不拉起、不加载）。 |
| `client_log(message: str) -> None` | 客户端侧诊断写服务日志（公开入口；GUI 侧预加载调度也用它）。 |
| `service_status(timeout: float=CONNECT_TIMEOUT)` | 查询当前服务的状态（测试与排障用）；没有服务返回 None。 |
| `shutdown_service(timeout: float=CONNECT_TIMEOUT) -> bool` | 让**本构建**的服务退出（desktop 关闭时调用；测试收尾也用它）。 |

#### `detect_boxes_via_service(image_path) -> ServiceDetect | None`

把一张图交给常驻服务检测，返回 :class:`ServiceDetect`。

**`None` 表示"这次没走成服务"**（服务关着、拉不起来、连不上、协议错、
服务端报错都算），调用方应当回落到本进程内加载模型。注意它与"服务算完
但没检到框"不同——后者返回 ``ServiceDetect(None, None, 0.0)``。

#### `warm_up() -> tuple[str, float]`

确保模型就绪，返回 ``(backend, 本次加载耗时秒)``。

**单独成一步**的意义：模型加载（frozen 下约 5 秒）必须被单独计时、单独报出，
否则会落到"第一张图"的耗时里，看起来像某一张特别慢。

backend 为 ``"service"``（常驻服务里就绪）或 ``"in-process"``（服务不可用，
本进程内加载）。耗时 0.0 表示模型本来就绪、这次没花时间——正常复用时的样子。

#### `warm_up_service_only() -> tuple[str, float]`

预加载专用：**只走常驻服务**，绝不回落本进程内加载。

与 :func:`warm_up` 的唯一区别是失败语义：服务连不上/拉不起时返回
``("unavailable", 0.0)``，而**不会**在调用进程里 `load_yolo_model()`。
这是给 GUI 主进程（desktop 侧预加载）用的——GUI 主进程禁重依赖
（torch/ultralytics 不许进主进程，见 AGENTS.md 分层守卫），回落加载
等于把约 350MB 的 torch 拽进界面进程。

返回 ``(backend, 加载耗时秒)``：backend 为 ``"service"``（服务里就绪）、
``"disabled"``（GUJI_YOLO_SERVICE 关闭）或 ``"unavailable"``（服务没走成）。
耗时 0.0 表示模型本来就绪或没有加载发生。

#### `service_model_loaded(timeout: float=CONNECT_TIMEOUT) -> bool | None`

轻量探测：常驻服务里模型是否**已经**就绪（不拉起、不加载）。

预加载调度的「二次进入只检测是否加载」用：只发一条 ``status`` 指令，
没有服务时直接 ``None``，绝不 spawn、绝不触发模型加载。

#### `shutdown_service(timeout: float=CONNECT_TIMEOUT) -> bool`

让**本构建**的服务退出（desktop 关闭时调用；测试收尾也用它）。

只动自己指纹的服务——开发版与正式版可同时存在，互不驱逐。

---

## `functions.yolo_service.common`

源码：[`functions/yolo_service/common.py`](../../functions/yolo_service/common.py)

服务开关、发现文件/日志路径与身份指纹（客户端与服务端共用）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `require_service() -> bool` | 是否**禁止**回落到本进程内加载模型（默认否 ⇒ CLI 行为不变）。 |
| `service_file(fp: str) -> Path` | 发现文件的完整路径（**按指纹区分**，开发版与正式版各用各的）。 |
| `log_file() -> Path` | 服务日志路径（服务是分离进程、没有控制台，日志必须落文件才可诊断）。 |
| `model_fingerprint() -> str` | 服务身份指纹（公开版；供日志/诊断读取，不参与内部决策）。 |
| `sweep_stale_service_files() -> int` | 删掉「属主进程已死」的发现文件，返回删除个数。 |

#### `require_service() -> bool`

是否**禁止**回落到本进程内加载模型（默认否 ⇒ CLI 行为不变）。

置 ``GUJI_YOLO_REQUIRE_SERVICE=1`` 的进程里，一旦"这次没走成服务"就报错，
而不是自己 `import torch` 载模型。给 GUI 主进程用——它不许进重依赖
（torch/ultralytics 约 350MB，见 AGENTS.md 分层守卫）。

与 :func:`_service_enabled` 同款真假解析（``0/false/no/off`` 为假）。

#### `model_fingerprint() -> str`

服务身份指纹（公开版；供日志/诊断读取，不参与内部决策）。

内容与 :func:`_fingerprint` 完全一致——版本 + 权重路径 + 权重大小/修改时间。

#### `sweep_stale_service_files() -> int`

删掉「属主进程已死」的发现文件，返回删除个数。

⚠️ 发现文件只在服务**正常退出**时清（`_remove_service_file`）；被 kill、崩溃、
断电都会留下它，而且它是**按指纹分文件**的——换权重、升级版本各留一份、
从不回收（2026-09-26 审计）。留着不只是垃圾：客户端扫到陈旧文件会去连一个
已经不存在的端口，白等一轮建连超时。

---

## `functions.yolo_service.constants`

源码：[`functions/yolo_service/constants.py`](../../functions/yolo_service/constants.py)

常驻 YOLO 服务的常量：发现文件、超时、日志上限与进程优先级。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SERVICE_FILE_PREFIX | `"guji-yolo-service-"` |
| DEFAULT_TTL_SECONDS | `None` |
| CONNECT_TIMEOUT | `3.0` |
| DETECT_TIMEOUT | `300.0` |
| SPAWN_WAIT | `25.0` |
| _BELOW_NORMAL_PRIORITY_CLASS | `16384` |
| _NORMAL_PRIORITY_CLASS | `32` |

---

## `functions.yolo_service.server`

源码：[`functions/yolo_service/server.py`](../../functions/yolo_service/server.py)

常驻服务进程：监听回环端口、处理请求、写发现文件。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `serve() -> int` | 服务主循环：绑定回环端口、写发现文件、**默认常驻**（TTL 仅在显式 |

#### `serve() -> int`

服务主循环：绑定回环端口、写发现文件、**默认常驻**（TTL 仅在显式
设了 `GUJI_YOLO_TTL` 时生效）。返回进程退出码。

---
