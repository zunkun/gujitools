# AGENTS.md — AI 开发者快速上手

> 本文件是给 AI 助手（和新人）的**仓库级入口文档**：读完后你应该知道代码怎么分层、
> 事实来源在哪、哪些契约不能破坏、改完代码要跑什么。细节见各指向文档，**不要在本文件
> 里展开**——它必须保持一屏能读完的密度。

## python 版本

开发测试使用环境为 python 3.10 版本

```shell
conda activate py310
```

## 项目一句话

古籍扫描件重制工具：PDF 提图 → 检测版框 → 裁剪/去底色 → 生成 PDF。
桌面端入口是 `desktop.py`（PySide6 + qfluentwidgets）；命令行入口（`cli.py` / `cli/` /
打包后的 `guji.exe`）已整体移除，`functions` 由桌面 worker 与库调用共用。

## 分层与方向（有自测守卫）

```
desktop.py（入口，只做路由）
    ↓
desktop（界面 / worker 编排）
    ↓
functions（图像/PDF 功能，worker 与库调用共用的唯一实现）
    ↓
core（命令规格、reporter）   →   utils（纯算法：box_geometry、image_io、page_layout…）
```

- 严格单向：`utils ← core ← {functions, desktop}`；跨层白名单见
  `tests/selftests/architecture/layering.py`（函数内延迟导入放行）。
- **GUI 主进程不许进重依赖**（cv2/onnxruntime）：主进程要用的纯规则放 `utils`；
  重活全部走 worker 子进程（`functions.detect.detect_page_content` 是唯一检测入口）。
- 中文路径禁止直接 `cv2.imread/imwrite`，一律走 `utils.image_io`。

## 桌面端两种页面形态（最容易搞混的事）

|      | 任务流程 taskdetail                                      | 独立任务 singletask                  |
| ---- | -------------------------------------------------------- | ------------------------------------ |
| 位置 | `desktop/pages/taskdetail/`（+ `pages/tasklist/`）       | `desktop/modules/<key>/`             |
| 本质 | 「任务 → 四步 + 可选拼版」的**编排**，数据随任务存       | 把流程中的一步**拆出来**的独立功能页 |
| 数据 | `~/Documents/gujitools/tasks/<任务号>/`                       | 产物落在源文件旁（`<源名>_<后缀>/`） |
| 缓存 | `tasks/<id>/thumbnails/{source,print,imposition,detect}` | `~/Documents/gujitools/singletask/<key>/` |

**契约（破坏即 bug）**：

1. **singletask ≠ taskdetail**：两者只共用渲染组件、参数面板、worker——**数据不相通，
   缓存根各归各，禁止借道**（历史 bug：拼版左列缩略图曾误写进 singletask 缓存区）。
   taskdetail 缓存随 `delete_task` 整体删除，singletask 缓存不随之清理。
   **任务根只放 `flow.bpmn` / 源副本 / 产物目录**；内部状态 JSON 一律在
   `tasks/<id>/state/`（`boxes.json`、`pages.json`、`runs.json`、`ui.json`、
   `rembg_*.json` 及 `*.owner`）。独立功能的缩略图统一在
   `singletask/<key>/thumbnails/{pages,images,imposition_pages}/`（唯一根，别在
   调用处另拼目录）。
2. **公共组件只认「输入目录 + 输出目录」**：执行内核唯一输入形状是
   `StepRequest(source, dest, args)`（`desktop/steps/kernel.py`）；参数面板契约只有
   `get_args/apply_args/reset_to_default`（`desktop/components/panels/base.py`）。
   组件层不许出现 taskdetail 专属概念（如「在流程中启用拼版」开关已参数化为
   `ImpositionPanel(enable_switch=…)`）。这样未来 BPM 才能用同一批组件定义任意流程，
   singletask 也因此能天然充当 BPM 里的单步执行器。
3. taskdetail 代码 **0 处 import** `desktop.modules`；模块页不 import pages
   （导航壳层 `desktop/shell.py` 例外——它住 desktop 包根，是导航宿主）。

## 单一事实来源（改这里，别另写一份）

| 事实                                                           | 唯一来源                                                                                                                                                 |
| -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 命令规格与默认参数（`core/command_spec.py`）                   | `core/command_spec.py`（桌面参数面板与 functions 校验共用的事实来源）                                                                                     |
| 桌面参数面板默认值                                             | `desktop/components/panels/params_spec.py`                                                                                                               |
| 步骤元数据（文案/过滤串/输出规则/导航/流程角色）               | `desktop/steps/spec.py::SPECS`（`STAGES`/`MODULES`/`PANEL_CLASSES` 全部派生）                                                                            |
| 同类型多节点的落点（`stages/<阶段>~<节点>`、`boxes~<节点>.json`…） | `desktop/steps/ports.py::scoped_name`（**主节点沿用旧路径 ⇒ 零迁移**）；读写统一走 `store.node_or_stage_output` / `store.scoped_file_scope`，别在各处自己拼 `~<节点>` |
| 某节点某端口的输入（按图回溯供给方）                           | `desktop/store/tasks.py::node_input`（= `FlowDiagram.nearest_producer_node`）；「同格多动作前折」= `ports.fold_forward`                                    |
| 任务流程连线（BPM 边表）                                       | `desktop/steps/ports.py::SUPPLIERS`；落点表 `STAGE_LOCATIONS`                                                                                            |
| 「这一步能不能跑」的就绪判据                                   | `desktop/steps/ports.py::stage_blocking_inputs`（**不是** `stage_inputs` 那份静态声明）                                                                  |
| 流程图模型（**唯一真源**，含任意节点类型/DI 坐标/折点/边标签） | `desktop/steps/bpmn_diagram.py::FlowDiagram`（读/写 `tasks/<id>/flow.bpmn`）                                                                             |
| 流程图渲染（只读，照文件画）                                   | `desktop/components/bpmn_view.py::BpmnView`（`paintEvent` 自绘；网关菱形、结束事件双圈）                                                                 |
| 流程图编辑（拖拽/连线/增删/改名）                              | `desktop/components/bpmn_editor.py::BpmnEditor`（继承 `BpmnView`）                                                                                       |
| 运行顺序（**状态机**，替代端口级边表推顺序）                   | `desktop/steps/scheduler.py::Scheduler`（顺序取 `stage_order()` 拓扑序；跳过看 `CONDITIONS`）                                                            |
| 流程合法性（保存时拒绝不合法流程）                             | `desktop/steps/validate.py::validate_flow`（错误=拒绝保存，警告=只提示；规则见 `docs/tasks/bpm测试.md`）                                                 |
| 流程弹窗（查看/编辑，创建任务与详情页共用）                    | `desktop/components/flow_dialog.py::FlowPanel` + `pages/taskdetail/flow_mixin.py::FlowMixin`                                                             |
| 旧的运行语义模型（阶段序列 + 端口边表，仍供槽位计算）          | `desktop/steps/flow.py::FlowDefinition`（页面渲染**不再**用它）                                                                                          |
| 创建任务**页面**（顶部顺序：任务类型 → 任务名称 → 类型自己的内容；类型=`CheckBoxGroup` 单选，常规任务=选 PDF + 流程编辑器） | `desktop/pages/createtask/page.py::CreateTaskPage`（内含 `components/create_task_dialog.py::CreateTaskPanel`；2026-10-06 起不再是弹窗）                  |
| **聚合任务**（选若干已有任务在**同一节点**上的**结果**作输入；派生流程/落库/候选的判据） | `desktop/steps/aggregate.py::derive_aggregate_diagram`（起始节点清单 `AGGREGATE_START_STAGES`，**含 extract**）+ 候选并集 `any_member_stages`／默认落点 `preferred_start_stage`／缺节点点名 `missing_members` + `store.create_aggregate_task`（record 带 kind/members/member_stage）+ `services/aggregate_ingest.py`（只搬**产出**，拼版例外）+ `components/aggregate_create_panel.py`（创建页「聚合任务」类型的内容） |
| 任务流程编辑**页面**（详情页页头进入）                         | `desktop/pages/taskflow/page.py::TaskFlowPage`（内含 `components/flow_dialog.py::FlowPanel`，`close_window=False`）                                      |
| 详情页查看/编辑流程                                            | `desktop/components/flow_dialog.py::FlowPanel` + `pages/taskdetail/flow_mixin.py::FlowMixin`                                                             |
| 弹窗外壳（标题+内容+按钮）                                     | `desktop/components/dialog_shell.py::shell_dialog`（⚠️ **不要**用 qfluentwidgets 的 `Dialog`，它只支持"字符串+两按钮"、没有 `viewLayout`）               |
| 默认流程模板文件                                               | `desktop/static/task_default.bpmn`（新任务用，自定义初值也是它）。**它是真源**——页面照着渲染、状态机照着排顺序；`tools/gen_default_bpmn.py` 只是校验工具 |
| 运行阶段的中文节点名                                           | `desktop/steps/ports.py::stage_label`（`detect_submit` 必须走它，否则流程图出现两个「检测版框」；`store.STAGE_LABELS` 是它的派生）                      |
| 框几何/绘制                                                    | `utils/box_geometry.py`（半幅恒 2 槽、整幅恒 1 槽）；标注统一 `utils/box_draw.draw_slots`                                                                |
| 框类型人工干预交互流（切类型/整幅互斥/删框）                   | `desktop/components/box_kinds.py::BoxKindEditor`（taskdetail 与独立检测页共用）                                                                          |
| 编辑生效链的查看器原语（立即上屏/单条缩略图刷新）              | `desktop/components/viewers/edit_sync.py`                                                                                                                |
| 拼版「插入/上传」的落点、重名避让、候选扫描与成页配对          | `desktop/services/imposition_insert.py`（`inserted/imposition/`；同一张图可多次上传）                                                                    |
| InfoBar 弹出（位置/时长/兜底）                                 | `desktop/ui/toast.py::show_toast`                                                                                                                        |
| 色距字号                                                       | `desktop/ui/theme.py`                                                                                                                                    |
| 「检查更新」按程序形态挑包（安装版 exe / 绿色版 zip·tar.gz / deb，含形态判定与架构优先） | `utils/release_target.py::UpdateTarget` + `select_asset`（worker 只包一层 `pick_asset`；发布脚本认资产名走同一套 `asset_version`）                        |
| JSON 落盘                                                      | `desktop/store/json_io.py`（临时文件 + `os.replace` 原子写）                                                                                             |

## 改完代码必须做的事

```bash
# 桌面自测（offscreen；--only 按改动选模块，自动补依赖；动共享底层才全量）
QT_QPA_PLATFORM=offscreen python tests/gui_selftest.py --only <模块1[,模块2]>
QT_QPA_PLATFORM=offscreen python tests/gui_selftest.py --list     # 列出全部模块

# API 文档同步（docs/api/ 是自动生成的，不要手编）
python tools/gen_api_docs.py --check     # 不一致退出码非 0；重生成去掉 --check

# 文档链接/表格校验（改任何 md 后）
python tools/check_docs.py
```

⚠️ 自测退出码 127 是伪错误（`QThread: Destroyed`），且会吃掉末段模块——
必须比对 `--list` 计划数与日志中 `==标题==` 数，缺了用 `--only` 补跑。
⚠️ 测试耗时，**不要每改一小处就跑**：按改动攒批，最后统一跑相关模块。

## 发布 Release（一条命令，别手写 git/gh 流程）

```bash
python publish_release.py --dry-run   # 先看计划：版本 / 发布资产 / 要推的提交
python publish_release.py             # 真发布；加 --build 会先跑 python build.py
```

- 脚本读 `config.py` 的 `VERSION`，到 **`dist/`** 找同版本的发布资产
  （Windows：`gujitools_setup_<版本>_<平台>.exe` +
  `gujitools_portable_<版本>_<平台>.zip`；Linux：`gujitools_portable_*.tar.gz` +
  `gujitools_<版本>_<架构>.deb`），
  一起作为同一个 Release 的资产上传。产物名**不含时间戳**，同版本重打覆盖同名
  文件；`dist/` 被 `.gitignore` 忽略（含几百 MB 的安装包与绿色版），**不进仓库**。
- 只有本地版本比线上新才继续，自动完成：提交 `config.py`（`update: version`）
  → 推分支 → 打 `v<版本>` tag → `gh release create` 上传全部发布资产并设为 latest。
- `gh` 已本机安装并登录，用 `gh auth status` 自查；**不要**另写发布命令。
- GitHub 直连不通时，先在当前命令环境设
  `HTTPS_PROXY=http://127.0.0.1:7890` 再跑（**不要**写进 git config）。
- 工作区只允许 `config.py` 版本号这一处未提交改动，其它改动会被拒绝发布。

## AI 写代码 / 写文件的落点（临时文件必清理）

- **测试代码只进 `tests/`**：能被自测框架发现的用例放  `tests/selftests/<分类>/<模块名>.py`（分类见 `tests/selftests/` 下现有目录，如
  `flow` / `printing` / `image_editor`；顶部必须有 `NAME` / `TITLE`，依赖写
  `DEPENDS`）；探针、截图等辅助脚本放 `tests/probes/`，进度协议双跑放
  `tests/reporter/`，共享设施放 `tests/common/`。**`tests/` 根目录只留入口
  `gui_selftest.py` 与 `__init__.py`，禁止新建独立脚本。**
- **测试单文件 ≤ 600 行**：超过就按
  [`docs/dev/testing-standards.md`](docs/dev/testing-standards.md) §2.1 拆成
  `tests/selftests/<分类>/<模块名>/` 包（`__init__.py` 重导出 + `summary.py` 编排 +
  `_helpers.py` + `p01.py`/`p02.py` 按章节分片，跨片夹具挂 `st`）。运行器同等发现
  单文件与包，`--only <NAME>` 不变；改哪章只动哪个 `pNN.py`。
- **测试产生的临时数据一律落 `tests/tmp/`**——`tests/common/tmpdir.py` 是唯一落点：
  新代码 `from tests.common.tmpdir import temp_dir` 用 `temp_dir("前缀_")`；存量代码/测试入口
  在**最顶部**调一次 `install()`（它把 `tempfile.tempdir` 与 `TMPDIR/TEMP/TMP` 一起
  指过去，连 **worker 子进程**也覆盖）。
  ⚠️ 两个"落错地方"都不行：落**系统临时目录** ⇒ 产物散在项目外、看不见清不掉；
  落**仓库里**（根目录/`tests/` 顶层）⇒ 被 `git add -A` 当**普通文件**收进仓库。
  `tests/tmp/` 在仓库内、且已被 `.gitignore` 忽略（`git check-ignore -v tests/tmp/`
  可自证）⇒ 既能翻看现场，又不会被追踪。⚠️ `install()` 必须**早于任何 `tempfile`
  调用**（`gettempdir()` 算过一次就缓存，晚了改不动）。收工 `clean()` 清空。
- **临时脚本 / 日志 / JSON dump 一律放 `_scratch/`**（仓库根下，自己 `mkdir -p` 即可），
  **收工前必须删净**。它已被 `.gitignore` 的 `_*/` 整目录忽略
  （`git check-ignore -v _scratch/` 可自证），所以 `git add -A` 带不走。
- ⚠️ **根目录散落的 `_xxx.py` / `_xxx.log` 是漏网的**：`_*/` 只忽略**目录**，不忽略
  **文件** ⇒ 曾经的 `_pwrun.py`、`_selftests.log` 差点被提交（已实际发生过一次）。
- ⚠️ **别往 `.gitignore` 补 `_*.py`**：它**同时匹配 `__init__.py`**（`_`+`_init`+`.py`）。
  真要补只能补窄模式（如 `/_pw*.py`、`/_pyright_*.py`）。
- 所有编写代码最后都要通过 pylance 检查通过，不要提交不通过的代码。
- 收工自查：`git status --short` 里不该出现 `??` 的临时文件；必要时 `git clean -nd` 看一眼。

## 其他硬规则（违反过、踩过坑）

- 绝对导入；仓库根用 `desktop.utils.files.project_root()`。
- `QThread.run()` 必须 try/except（异常逃出 = “点了没反应”+ 被当作用户取消）。
- 跨线程信号用 `desktop.workers.connect_queued`，别裸 `connect(lambda)`。
- 界面控件 `paintEvent` 自绘，不引样式表；下拉用 `widgets.combo_box()`。
- 按页号命名的缓存不能跨书共用（键含文件大小/边长，见 `utils/files.py`）。
- 仓库长期有在制品：**不要自动 `git commit`**（等用户明示）；回滚禁用
  `git checkout HEAD -- <路径>`（会抹掉未提交在制品）。

## 文档地图

| 需要什么                                                         | 去哪                                                                       |
| ---------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 全仓架构（入口/分层/进程模型/BPM 演进）                          | [`docs/dev/architecture.md`](docs/dev/architecture.md)                     |
| 桌面端细节（模块树、数据区、编辑生效链）                         | [`docs/dev/gui/gui-architecture.md`](docs/dev/gui/gui-architecture.md)     |
| Worker 协议 / JSON 格式 / area 几何                              | [`docs/dev/gui/gui-technical-spec.md`](docs/dev/gui/gui-technical-spec.md) |
| 用户操作手册（推送 main 后 GitHub Pages 自动发布，不进安装包）   | [`docs/guide/user-guide.md`](docs/guide/user-guide.md)                     |
| API 参考（自动生成）                                             | [`docs/api/`](docs/api/README.md)                                          |
| 模块化解耦历史与路线图                                           | [`docs/dev/refactor-modularity.md`](docs/dev/refactor-modularity.md)       |
| I/O 路径规则                                                     | [`docs/dev/io_path_rules.md`](docs/dev/io_path_rules.md)                   |
| 测试与验收规范（分层/用例契约/改什么跑什么/DoD）                 | [`docs/dev/testing-standards.md`](docs/dev/testing-standards.md)           |
| **PySide6/Qt 版本锁定、Wayland 冻屏与升级须知**（改依赖前必读）  | [`docs/dev/pyside6-version-lock.md`](docs/dev/pyside6-version-lock.md)     |
| **Windows Qt6Gui 空屏崩溃（screenForPosition 空指针）与补丁/启动守卫** | [`docs/dev/qt-screen-null-patch.md`](docs/dev/qt-screen-null-patch.md)   |
