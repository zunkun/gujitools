# Input & Output 路径规则（供开发使用）

## 一、通用前置说明

1. **功能入口**：`functions/` 的图像/PDF 功能模块，对应 `extract`、`crop`、`rembg`、`cropremove`、`print` 等实现（桌面端 worker 与库调用共用；命令行入口已移除）。
2. **路径统一标准**：所有路径内部使用 `pathlib.Path`，自动执行 `.expanduser()` 解析 `~` 用户目录符号、`.resolve()` 转为绝对路径；禁止混用 `os.path` 原生接口做判断。
3. **分层职责划分**
   - 参数解析层：仅解析原始字符串参数，`input` 自动转为标准化 `Path` 对象，`output` 保留原始字符串（区分纯名称/完整路径）。
   - `CommandArgs`：纯参数容器，仅存储原始入参，可保留 `build_args` 做参数聚合，**不做文件校验、不计算输出路径、不创建文件夹**。
   - `FunctionBase`（基类）：统一解析 `input`，生成公共字段 `parent_path`、`is_file`、`input`，提供通用输出路径解析工具。
   - 各功能子类：实现命令专属校验、专属输出规则、最终目录创建。
4. **路径工具函数**：所有功能使用 `utils/path_utils.py` 中定义的 `resolve_final_output_dir` 和 `get_extract_output_root` 函数，确保规则统一。

---

## 二、Input 统一规则（全局通用）

### 1. 参数定义

- 输入参数：`input`
- 默认值：`.`（当前目录）
- 支持输入类型：**单个文件 / 文件夹目录**

### 2. 公共字段自动计算（FunctionBase 统一生成）

输入标准化后得到 `self.input: Path`

1. `self.is_file: bool`
   - `True`：输入是独立文件（如 `xxx.pdf`、`xxx.jpg`）
   - `False`：输入是文件夹目录
2. `self.parent_path: Path`（待处理文件/目录的根父目录）
   - 若 `self.is_file = True`：`parent_path = self.input.parent`（文件所在文件夹）
   - 若 `self.is_file = False`：`parent_path = self.input`（输入目录本身）

### 3. 命令专属输入限制

- `extract`：强制要求 `input` 为 **PDF/DjVu 文件或包含它们的目录**；若输入为单个文件，则必须是 PDF/DjVu；若输入为目录，则遍历目录下所有 `.pdf` / `.djvu` / `.djv` 文件。
- `crop`、`rembg`、`cropremove`：支持输入为图片文件或目录（目录下可包含多种图片格式），无强制文件类型限制。
- `print`：额外支持可选参数 `files`（图片绝对路径列表），**该列表顺序即最终 PDF 页序**。
  - 传入时：按列表顺序加载图片（仅过滤不存在的路径），完全**不读目录、不解析文件名**——因此拖拽重排 / 删除条目无需改动任何物理文件；
  - 不传时：回退为遍历 `input` 目录并按 `natural_sort_key`（`utils/sort_utils.py`）排序，保持库调用兼容；
  - `skip_pages` 与 `title_switch_nodes` 中的纯页码按**清单序号**（1 起）匹配，与文件名无关。

---

## 三、Output 通用基础规则（所有命令共用）

1. 输出参数：`output`，可选传参，不传为 `None`，原始值存储为字符串 `self.output_raw`。
2. 最终输出字段：`self.outpath: Path`，是程序最终需要创建的业务目录，所有文件输出到此目录。
3. **所有命令的最终输出目录均包含一个固定的默认子目录名**，该名称由各命令类的 `default_temp_name` 类属性控制：
   - `extract`：`images`（不可覆盖）
   - `detect`：`detect`（**仅落盘时**才计算，`save=False` 时
     不落盘则 `outpath = None`，无输出目录——这种用法只允许代码调用与 GUI）
   - `crop`：`crop`
   - `rembg`：`rembg`
   - `cropremove`：`rembg`（复用 rembg 的默认子目录名）
   - `print`：`pdf`
4. `output` 参数的含义：**指定输出根目录**，实际最终目录会在根目录下追加默认子目录（`extract` 略有不同，详见分命令说明）。
5. `output` 输入分两类：
   - **纯名称字符串**：无 `/ \` 路径分隔符，如 `out`。输出根目录 = `输入路径的父目录 / 名称`（`extract` 对目录输入有特殊处理，见下文）。
   - **完整路径字符串**：包含路径分隔符，如 `D:/data` 或 `/home/user/out`。输出根目录 = 解析后的绝对路径（相对路径基于当前工作目录解析）。

---

## 四、分命令 Output 细分规则

### 1. extract（PDF/DjVu 提取图片）

**输出结构**：`<根目录>/<源文件名(无后缀)>/<图片子目录名>/页码.扩展名`

- **图片子目录名**：固定为 `images`（由 `ExtractFunction.default_temp_name = "images"` 控制）。
- **根目录计算**：调用 `get_extract_output_root(input_path, output_arg, is_file)`。

**规则**：

- 未传 `-o`（`output_raw = None`）：
  - 若输入为**文件**（`is_file=True`）：根目录 = `input.parent`（文件所在父目录）。
  - 若输入为**目录**（`is_file=False`）：根目录 = `input`（输入目录本身）。
- 传纯名称（如 `-o out`）：
  - 若输入为文件：根目录 = `input.parent / out`。
  - 若输入为目录：根目录 = `input / out`。
- 传完整路径（如 `-o /abs/path` 或 `-o D:\data`）：根目录 = 解析后的绝对路径（相对路径基于 CWD 解析）。

**示例**（假设输入文件为 `/a/b.pdf`，输入目录为 `/a/` 且内含 `b.pdf`、`c.pdf`）：

| 命令                              | 输出目录                                                  |
| --------------------------------- | --------------------------------------------------------- |
| `extract -i /a/b.pdf`             | `/a/b_stem/images/1.jpg ...`                              |
| `extract -i /a/b.pdf -o out`      | `/a/out/b_stem/images/1.jpg ...`                          |
| `extract -i /a/b.pdf -o /abs/out` | `/abs/out/b_stem/images/1.jpg ...`                        |
| `extract -i /a/`                  | `/a/b_stem/images/... , /a/c_stem/images/...`             |
| `extract -i /a/ -o out`           | `/a/out/b_stem/images/... , /a/out/c_stem/images/...`     |
| `extract -i /a/ -o /abs/out`      | `/abs/out/b_stem/images/... , /abs/out/c_stem/images/...` |

---

### 2. detect（检测版框功能，非必要步骤）

**输出结构**：`<根目录>/detect/标注图`

- **默认子目录名**：`detect`（`DetectFunction.default_temp_name = "detect"`）。
- **根目录计算**：与 `crop` **完全同源**——`DetectFunction._resolve_outpath()`
  直接调用 `resolve_final_output_dir`，因此 detect 与 crop 是同级步骤，
  输出都落在输入目录**旁边**。

**⚠️ 只有落盘时才计算路径**：`outpath` 的取值取决于 `save`。

- `save=True` → 按上表计算输出目录；
- `save=False` → `outpath = None`，程序**不计算路径、不创建目录、不写任何文件**，
  只上报坐标。只有**代码调用**（中间步骤）与 **GUI detect 阶段**才允许不落盘。

**示例**（输入为 `/a/images/` 目录）：

| 调用方式                                  | 输出目录                            |
| ----------------------------------------- | ----------------------------------- |
| `save=False`                              | 无输出（代码调用 / GUI detect 阶段） |
| `save=True`                               | `/a/detect/`（与 images 并列）      |
| `save=True, output="out"`                 | `/a/out/detect/`                    |
| `save=True, output="/abs/out"`            | `/abs/out/detect/`                  |
| 输入为 `/a/photo.jpg`, `save=True`        | `/a/detect/`（与 photo.jpg 同目录） |

---

### 3. crop（裁剪功能）

**输出结构**：`<根目录>/crop/图片文件`

- **默认子目录名**：`crop`（`CropFunction.default_temp_name = "crop"`）。
- **根目录计算**：调用 `resolve_final_output_dir(input_path, output_arg, is_file, default_subdir="crop")`。

**规则**（`resolve_final_output_dir` 逻辑）：

- 未传 `-o`：根目录 = `input.parent`（输入路径的父目录）。
- 传纯名称（如 `-o out`）：根目录 = `input.parent / out`。
- 传完整路径（如 `-o /abs/path`）：根目录 = 解析后的绝对路径。

**最终输出目录** = 根目录 / `crop`

**示例**（输入为 `/a/images/` 目录，内含图片；或输入为 `/a/photo.jpg` 文件）：

| 命令                             | 输出目录                          |
| -------------------------------- | --------------------------------- |
| `crop -i /a/images/`             | `/a/crop/`（与 images 并列）      |
| `crop -i /a/images/ -o out`      | `/a/out/crop/`                    |
| `crop -i /a/images/ -o /abs/out` | `/abs/out/crop/`                  |
| `crop -i /a/photo.jpg`           | `/a/crop/`（与 photo.jpg 同目录） |
| `crop -i /a/photo.jpg -o out`    | `/a/out/crop/`                    |

---

### 4. rembg（去底色功能）

**输出结构**：`<根目录>/rembg/图片文件`

- **默认子目录名**：`rembg`（`RembgFunction.default_temp_name = "rembg"`）。
- **根目录计算**：调用 `resolve_final_output_dir(input_path, output_arg, is_file, default_subdir="rembg")`。

**规则**：与 `crop` 完全一致，仅默认子目录名不同。

**示例**（输入为 `/a/images/` 目录）：

| 命令                              | 输出目录          |
| --------------------------------- | ----------------- |
| `rembg -i /a/images/`             | `/a/rembg/`       |
| `rembg -i /a/images/ -o out`      | `/a/out/rembg/`   |
| `rembg -i /a/images/ -o /abs/out` | `/abs/out/rembg/` |

---

### 5. cropremove（裁剪 + 去底色复合流程）

**输出结构**：`<根目录>/rembg/图片文件`

- **默认子目录名**：`rembg`（`CropRemoveFunction.default_temp_name = "rembg"`）。
- **根目录计算**：与 `crop`、`rembg` 相同，调用 `resolve_final_output_dir`，`default_subdir="rembg"`。

**规则**：与 `rembg` 输出结构相同，但处理流程为裁剪后去底色。

---

### 6. 实现位置与默认子目录对照

| 功能类               | 文件                       | 使用的工具函数                                                        | 默认子目录名 |
| -------------------- | -------------------------- | --------------------------------------------------------------------- | ------------ |
| `ExtractFunction`    | `functions/extract.py`     | `get_extract_output_root` + `run_on_input_directory` 的 `subdir_name` | `images`     |
| `DetectFunction`     | `functions/detect.py`      | `resolve_final_output_dir`（**仅落盘时** `save=True`）                | `detect`     |
| `CropFunction`       | `functions/crop.py`        | `resolve_final_output_dir`                                            | `crop`       |
| `RembgFunction`      | `functions/rembg.py`       | `resolve_final_output_dir`                                            | `rembg`      |
| `CropRemoveFunction` | `functions/crop_remove.py` | `resolve_final_output_dir`                                            | `rembg`      |

子目录名来自 `functions/base.py` 的 `DEFAULT_TEMP_NAME_MAP`（键为命令名），
`FunctionBase.__init__` 把它取到实例属性 `self.default_temp_name`。
**新增命令时只需在这个映射里加一行**，路径层不需要改。

### 7. 常见调用示例

```python
from core.args import CommandArgs
from functions import get_function

# 输入为单个 PDF，未指定 output → 输出在 PDF 同目录
fn = get_function("extract", CommandArgs(command="extract", input="/path/to/file.pdf"))
fn.execute()
#   → /path/to/file_stem/images/1.jpg ...

# 输入为单个 PDF，output 为纯名称
fn = get_function(
    "extract",
    CommandArgs(command="extract", input="/path/to/file.pdf", output="preview"),
)
#   → /path/to/preview/file_stem/images/1.jpg ...

# 输入为目录，未指定 output → 每个 PDF 一个子目录，输出与输入目录并列
fn = get_function("extract", CommandArgs(command="extract", input="/path/to/pdfs/"))
#   → /path/to/pdfs/pdf1_stem/images/... , /path/to/pdfs/pdf2_stem/images/...

# crop / rembg / cropremove：目录输入时输出与输入目录并列
fn = get_function("crop", CommandArgs(command="crop", input="/path/to/images/"))
#   → /path/to/crop/

fn = get_function(
    "crop",
    CommandArgs(command="crop", input="/path/to/images/", output="out"),
)
#   → /path/to/out/crop/

fn = get_function(
    "rembg",
    CommandArgs(command="rembg", input="/path/to/images/", output="D:/output"),
)
#   → D:/output/rembg/
```

---

## 五、执行时序约束（关键，避免报错）

1. **`CommandArgs` 参数容器阶段**：**禁止任何文件存在性校验、禁止计算 `outpath`、禁止调用 `mkdir` 创建目录**。
2. 文件校验、输出路径计算、目录创建全部下沉至 `FunctionBase` 子类 `__init__` 或 `execute`。
3. 目录创建时机：仅在 `execute()` 业务执行函数内调用 `make_out_dir()` 创建 `self.outpath`，初始化阶段不生成文件夹。
4. 波浪号 `~` 处理：入口参数标准化阶段统一 `expanduser`，全链路路径判断使用标准化绝对路径，防止 MINGW、Windows 路径识别失败。

---

## 六、关键字段对照表（固定命名，全局统一）

| 字段名                   | 类型       | 作用                                                     |
| ------------------------ | ---------- | -------------------------------------------------------- |
| `self.input`             | `Path`     | 标准化后绝对输入路径                                     |
| `self.is_file`           | `bool`     | 标记输入是否为单个文件                                   |
| `self.parent_path`       | `Path`     | 输入对应的父目录（文件输入时为父目录，目录输入时为自己） |
| `self.output_raw`        | `str/None` | 调用方原始 `output` 输入字符串                           |
| `self.outpath`           | `Path`     | 最终业务输出目录（需创建）                               |
| `self.default_temp_name` | `str`      | 类属性，命令默认子目录名                                 |

---

## 七、开发者注意事项

1. 新增命令时，建议直接调用 `resolve_final_output_dir` 或 `get_extract_output_root`，避免重复实现路径计算逻辑。
2. 若命令需要类似 `extract` 的多级目录结构，参考 `ExtractFunction`，使用 `get_extract_output_root` 并配合 `run_on_input_directory` 的 `subdir_name` 参数。
3. 所有路径工具函数均位于 `utils/path_utils.py`，通过 `utils` 包暴露（`from utils import resolve_final_output_dir, get_extract_output_root`）。
4. 修改 `default_temp_name` 后，无需改动其他代码，路径计算自动生效。
5. 测试时应覆盖：文件/目录输入、有无 `output`、纯名称/完整路径，确保输出目录符合预期。

---

## 八、任务目录布局与「同类型多节点」（桌面端任务流程）

上文的路径规则只回答"命令把产物放哪"；任务流程另有一层**任务目录内**的
布局，唯一真源是 `desktop/steps/ports.py::STAGE_LOCATIONS`（加一步 = 加一行表）。

```
tasks/<任务号>/
├── flow.bpmn                 流程图（节点 + 连线，含坐标）
├── <书名>.pdf                 源文件副本
├── state/                    **全部状态侧车**（任务根不放内部 JSON，2026-12-20）
│   ├── pages.json            当前参与处理的页清单
│   ├── boxes.json            检测框坐标（端口 boxes）
│   ├── sizes.json            页面图片原始尺寸（框坐标的缩放基准）
│   ├── print.json            待打印列表 + 页序 + 逐页版面
│   ├── runs.json             每个阶段的执行历史（最新在前）
│   ├── ui.json               界面状态（上次停留的步骤/节点、YOLO 导出记忆）
│   ├── rembg_offsets.json    逐张图片的阈值偏移（黑名单法，只记非 0）
│   ├── rembg_algorithms.json 逐张图片单独指定的去底色算法（只记用户改过的页）
│   ├── rembg_methods.json    每页实际使用的去底色算法（执行记录侧车）
│   ├── rembg_live_params.json 单页实时调整的**参数台账**：{页名: 该页成品是按哪份
│   │                         参数算的}。切页据此判断"要不要再算一遍"，跨会话有效；
│   │                         整批「图片去底色 / 更新」开始时整表清空
│   └── *.json.owner          按节点隔离文件的归属标记（跟数据文件同目录）
├── .aggregate-pending        聚合任务**正在汇集**成员产物（收尾即删，见第 3 小节）
├── drafts/<阶段>.json         用户改过但还没执行的参数暂存
├── drafts/imposition.json    拼版版面（选择态 enabled + 逐页 items）
├── preview/rembg[~节点]/     去底色实时调整的**草稿图**（只在本步**还没执行过**
│                             时用；执行过之后，单页调整直接覆盖 `stages/rembg`
│                             的同名页，拼版 / 第四步同步可见）
├── runs/                     子进程执行配置（run-*.json）
└── stages/
    ├── input/                入口图片（用户直接放进来的图）
    ├── extract/              提取出的页面图
    ├── detect/               「提交本次任务」逐框裁好的成品图（JPEG q95）
    ├── rembg/                「图片去底色 / 更新图片去底色」的成品图（print 的取图
    │                         来源；本步执行过之后，单页调参也会覆盖这里的同名页）
    ├── imposition/           拼版合成出的成品整页图
    └── print/                生成的 PDF
```

> ⚠️ **老任务迁移**：2026-12-20 之前，`boxes.json` / `pages.json` / `runs.json`
> / `ui.json` / `rembg_*` 都散在任务根。`TaskStore` 构造时调
> `migrate_state_layout()` 一次性搬进 `state/`（把旁边的 `.owner` 一起搬），
> 幂等、只搬不删；`flow.bpmn`、源文件副本与用户自己放的文件**不动**。

### 1. 同类型多节点：主节点沿用旧路径（零迁移）

「图片拼版 / 检测版框 / 图片去底色 / PDF排版」这几个步骤在流程图里**可以有多个
节点**，它们彼此独立（各自输入、各自产物、各自参数）。为不惊动任何现存任务，
落点规则是**主节点沿用旧路径、副本节点加后缀**：

| 文件/目录        | 主节点（同阶段第一个节点） | 副本节点（第二个及之后）        |
| ---------------- | -------------------------- | ------------------------------- |
| 阶段产物目录     | `stages/extract`           | `stages/extract~Node_3`         |
| 检测框           | `state/boxes.json`         | `state/boxes~Node_2.json`       |
| 逐张阈值偏移     | `state/rembg_offsets.json` | `state/rembg_offsets~Node_2.json` |
| 单页参数台账     | `state/rembg_live_params.json` | `state/rembg_live_params~Node_2.json` |
| 页面尺寸         | `state/sizes.json`         | `state/sizes~Node_2.json`       |
| 页清单           | `state/pages.json`         | `state/pages~Node_2.json`       |
| 待打印列表       | `state/print.json`         | `state/print~Node_2.json`       |
| 参数暂存         | `drafts/rembg.json`        | `drafts/rembg~Node_2.json`      |
| 拼版版面         | `drafts/imposition.json`   | `drafts/imposition~Node_3.json` |
| 去底色预览草稿   | `preview/rembg`            | `preview/rembg~Node_2`          |
| PDF 排版输出目录 | `stages/print`             | `stages/print~Node_2`           |

- **后缀规则只有一份实现**：`ports.scoped_name`（目录名加在结尾、文件名加在扩展名
  前）；节点 id 先过 `ports.sanitize_node_id`（只留字母数字与 `._-`），防止用户在
  bpmn.io 里把 id 改成带 `/` 的串把产物引到任务目录之外。
- **"谁是主节点"由图决定**：`FlowDiagram.primary_of(stage)` = 该阶段在**文件声明
  顺序**里第一个节点（声明顺序比拓扑序稳定——改连线不会让主节点漂移）。
- **一切读写走 store 的入口**，别自己拼 `~<节点>`：
  `store.node_or_stage_output(task, node, stage, port)`（产物落点）、
  `store.node_input(task, node, port)`（按图回溯供给方，含入口图片回落）、
  `store.scoped_file_scope(task, node)` → 直接展开进
  `load_pages / save_draft / boxes_path / load_imposition_doc / save_print_doc`
  这类读写。
- **运行状态也按节点记**：`runs.json` 的每条记录带 `node` 字段，
  `store.node_states(task)` 给界面用（`stage_states` 保持旧口径兼容）；
  没有 `node` 的老记录归属该阶段的主节点。

#### 归属标记 `*.json.owner`（2026-10-23）

主节点名是**隐式**绑定（靠图里的声明顺序）。删掉主节点后，接替的节点会变成
新主节点、接管旧主名文件——把已删节点的数据误认为自己的。所以按节点存的数据
文件落盘时，旁边同步写 `<文件>.owner`（`{"node_id": "<节点 id>"}`）：

- **写入方**（带 `node_id`）写标记；无节点上下文的旧调用方不写（行为不变）；
- **读取时**标记与当前节点不一致 ⇒ 退回本节点自己的 `~<节点>` 文件，不继承；
- **没有标记**（旧任务/存量文件）⇒ 信任主名文件（零迁移）。
- ⚠️ **跨步骤共享的文件例外**（`pages.json`、`sizes.json`，2026-11-03 修正）：
  标记主人属于**别的阶段**时仍用主名文件——清单是"每任务一份"的页集合，提取/
  检测/去底色各步骤必须读同一份；按 owner 回退会让每一步各读各的
  `pages~<节点>.json` 陈旧副本（症状：第二步只显示 1 页、去底色只显示 2 张）。
  同阶段（或旧主人已不在图里）才退回自己的副本，保留"删主节点不继承"的语义。

实现集中在 `desktop/store/json_io.py`（`write_owner` / `resolve_scoped_path` /
`resolve_shared_scoped_path`），所有按节点隔离的路径入口都过它，别在各处
自己判断归属。


### 2. 「检测版框」有两个动作（同格），别混

`detect`（检测）只产 `state/boxes.json`，`detect_submit`（提交本次任务）
把每个检测框裁成一张图、产 `stages/detect`。**消费方要裁好的图**，所以按图
解析产出方时统一走 `ports.fold_forward(stage, port)` 折到同格里最靠后的那个
动作；而"节点自己往哪写"仍取它本阶段的落点。

`boxes.json` 每条页面记录除 `boxes / origin / updated_at` 外，提交后还会带
`plan`：`{page_class, outputs: [{label, role, placeholder}]}`——它是**产物角色
快照**（`half-unsided` 让拼版认出"无后缀但其实是半幅"的图）。它描述的是
**已经落盘的那批产物**，拖框 / 重跑检测不会清除；下次提交整份重写。

去底色（`rembg`）只有**一个**动作：点「图片去底色 / 更新图片去底色」后写
`stages/rembg`（全量）。改参数/翻页时的**实时重算**分两种情况：本步**已经跑
成功过** ⇒ 直接覆盖 `stages/rembg` 的同名页（下游同步可见）；**还没跑过** ⇒
只写草稿 `preview/rembg[~节点]`，不进下游。

### 3. 聚合任务：成员产物怎么进来（2026-11-17；2026-11-18 晚改口径）

聚合任务的任务目录里，**起点节点的一切都是"汇集"出来的**（唯一实现
`desktop/services/aggregate_ingest.py`，创建后在后台线程跑）。统一模型：
**起点节点 x 的输入做聚合起点的输入，x 的输出做聚合起点的输出**：

| 地方 | 内容 |
| ---- | ---- |
| `stages/input/<NNN>_<原页名>` | 各成员在起点节点上的 **`pages` 输入**，按成员顺序拼起来（检测/去底色/拼版/PDF排版起点都搬；**提取起点除外**——它的输入是成员的源 PDF，不搬） |
| 起点节点的产出落点（`stages/rembg` / `stages/detect` / `stages/imposition`） | 各成员在**同一步骤**的产出，同样按成员顺序 |
| `pages.json` / `sizes.json` / `boxes.json` / `drafts/imposition.json` | 按**新页名**同步重写（框坐标、像素基准、拼版版面都指向聚合任务自己的图）；`pages.json` 指向**起点输入**（提取/拼版起点指向产出） |

- **页名前缀 `NNN_`**（`MEMBER_PREFIX_WIDTH = 3`）：成员各自的 `1.jpg` 必然撞名，
  统一改成 `001_1.jpg`；`natural_sort_key` 下 `001_* < 002_*` 保住成员顺序，
  成员内部仍是原来的页序。输入与产出**用同一前缀** ⇒ 同 stem（`001_1`）天然对齐，
  去底色页的"原图 / 结果"不需要映射表。
- **起点的产出复制过来就算"已完成"**：汇集器写一条合成的 `runs.json` 记录
  （检测写 `detect` + `detect_submit` 两条，后者带 `_preview_run_id`；拼版不写，
  它是合成型阶段）。下游的 `*_input_effective` 靠这条记录才认这份产物。
- **PDF排版起点是例外（2026-11-18 晚口径）**：它的**输出是聚合任务自己生成的
  PDF**，不是成员的输出——不合并成员 PDF、起点不记已完成；汇集只搬成员的
  印刷取图（拼版生效取拼版成品、否则取去底色成品）进 `stages/input`，
  用户在聚合任务里点「PDF排版」现场生成 `print.pdf`（创建时没有输出）。
  **print.json 的页序要组合**：成员第四步手工拖过的顺序/删过的页/旋转/rect
  按文件名映射到聚合入口图后原样重现（`rembg_snapshot` 写聚合入口图全集，
  `plan_print_entries` 的快照判断才走"沿用用户顺序"；没进过第四步的成员
  按目录序补齐，不缺页）。
- **进行中标记**：任务目录下的 `.aggregate-pending`（`AGGREGATE_PENDING_MARKER`）
  ——汇集期间存在，收尾必删。详情页据此说"正在汇集"而不是"输入没就位"。
- 只清理自己命名的 `NNN_` 文件（成员变少/页变少时），**不碰用户手工放进的图**。

### 4. runs.json 记录结构

`{阶段: [record, …]}`，`record` 含 `run_id / status / node / parameters / done /
total / started_at / finished_at / output_path / error`。`output_path` 记的是本次
执行的产物落点（按**跑的那个节点**算）。

#### 输入是否生效：**目录有内容 ≠ 上游执行过**（用户口径 2026-11-03/04）

某个步骤"有没有输入"不能只看目录里有没有文件——预览、历史残留、手工拷图都会
让目录看起来有货。统一判据：

- `store.node_input_effective / stage_input_effective`：路径有内容 **且** 供给方
  的产出动作在 `runs.json` 里有 `status="success"`；合成型阶段（拼版）继续递归
  校验它自己的输入；入口图片（`stages/input`）视为永远生效。
- **检测是两步**：`detect` 产框、`detect_submit` 裁图。消费方按
  `fold_forward` 认 `detect_submit`，而 `detect_submit` 的成功记录还必须带上
  参数 `_preview_run_id` = **最近一次成功检测的 `run_id`**（`store.detect_submit_fresh`）。
  检测又跑过一次而没重新提交 ⇒ 旧裁图立刻失效（老记录无此字段时不判过期）。
- 页面清单（`pages`）也走同一判据：当前步骤输入未生效时清单**只在内存清空、
  不落盘**，避免把目录里的旧图写进 `pages.json`；「插入图片」在上游未生效时
  直接拦下（目标目录就是上游的正式产物目录）。
- 拼版成品的新鲜度除版面文档 mtime 外，还要逐页比对源图签名——上游重跑覆盖
  同名源图时 mtime 比不出来。

---

## 九、历史变更与版本记录

- **v2.3**（当前）：补「任务目录布局与同类型多节点」一节——主节点沿用旧路径、
  副本节点加 `~<节点>` 后缀（B 方案，2026-10-17）。
- **v2.2**：`print` 新增可选入参 `files`（图片路径有序清单），页序由数据层
  决定，彻底移除 GUI 侧为「顺序物化」而建的 `workset` 目录；不传 `files` 时保持
  原有文件名排序行为。
- **v2.1**：把原 `docs/outputpath说明.md` 的内容并入本文（该文件与本文重复，
  已删除），补充「实现位置与默认子目录对照」与常见调用示例。
- **v2.0**：统一 `crop`/`rembg`/`cropremove` 路径规则，引入 `resolve_final_output_dir`，目录输入时输出与输入并列；`extract` 增加 `images` 子目录层，`-o` 对目录输入生效。
- **v1.x**：旧版 `rembg` 在目录输入且未指定 `-o` 时，输出在输入目录内部（`input/rembg`），现已修正。

---

文档维护：`docs/dev/io_path_rules.md`，随代码同步更新。

