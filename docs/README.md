# gujitools 文档

古籍处理工具文档，涵盖 PDF 提取、版框裁剪、去底色和图片生成 PDF 等功能的使用
说明、算法实现与参数详解。桌面端（GUI）与 worker 子进程共用同一套算法。

## 先看这里：按读者分流

| 你是谁                                 | 从哪看起                                               |
| -------------------------------------- | ------------------------------------------------------ |
| **日常使用者**（处理古籍，不想管代码） | [`guide/`](guide/) — 用户操作手册，照着点即可          |
| **开发者 / 维护者**                    | [`dev/`](dev/) — 架构、协议、布局、路径规则等实现细节  |
| **查函数签名**                         | [`api/`](api/README.md) — 由源码自动生成               |

```
docs/
├── guide/      给使用者：用户操作手册 + 配图
│   ├── user-guide.md    用户操作手册（桌面端任务流程 + 独立任务页，配真实截图）
│   └── screenshots/     界面截图与用户操作手册配图
├── dev/        给开发者：技术细节
│   ├── architecture.md  全仓架构（入口/分层/两种页面形态/公共组件契约）
│   ├── build.md         构建与打包（开发环境/CPU 环境/Linux/体积瘦身）
│   ├── gui/             桌面端技术文档（架构/规范/设计/布局/需求/界面系统等）
│   ├── io_path_rules.md 输入 / 输出路径规则
│   ├── utils.md         工具模块算法说明
│   ├── pyside6-version-lock.md  PySide6/Qt 版本锁定、Wayland 冻屏与升级须知
│   └── refactor-modularity.md  模块化设计与解耦路线图
└── api/        自动生成的 API 参考
```

> AI 助手另有仓库根 [`AGENTS.md`](../AGENTS.md) 作为一页式上手入口（分层规则、
> 事实来源、契约、测试命令），本目录文档是它的展开。

## 使用指南（guide/）

| 文档                                       | 内容                                                           |
| ------------------------------------------ | -------------------------------------------------------------- |
| [guide/user-guide.md](guide/user-guide.md) | **用户操作手册**：桌面端任务流程从导入 PDF 到出 PDF 的完整步骤（**图片拼版为重点功能**）+ 独立任务页用法（配操作截图） |

## 技术细节（dev/）

| 文档                                                           | 内容                                                           |
| -------------------------------------------------------------- | -------------------------------------------------------------- |
| [dev/architecture.md](dev/architecture.md)                     | **全仓架构**：入口/分层/两种页面形态/公共组件契约/数据缓存/BPM 演进 |
| [dev/gui/readme.md](dev/gui/readme.md)                         | 桌面端技术文档索引（术语、开发约定）                           |
| [dev/gui/gui-architecture.md](dev/gui/gui-architecture.md)     | 模块结构、进程模型、文件存储与任务目录                         |
| [dev/gui/gui-technical-spec.md](dev/gui/gui-technical-spec.md) | Worker 消息协议、JSON 数据格式、区域合成几何、缩略图规范       |
| [dev/gui/gui-design.md](dev/gui/gui-design.md)                 | 交互设计：导入流程、步骤条、历史配置、检测框编辑、去底色预览   |
| [dev/gui/gui-layout.md](dev/gui/gui-layout.md)                 | 主窗口、预览区、控制面板与日志布局                             |
| [dev/gui/gui-requirements.md](dev/gui/gui-requirements.md)     | 功能需求、非功能需求                                           |
| [dev/gui/gui-ui-system.md](dev/gui/gui-ui-system.md)           | 界面系统：设计令牌、基础自绘控件、全局样式                     |
| [dev/io_path_rules.md](dev/io_path_rules.md)                   | 输入 / 输出路径规则（供开发参考）                              |
| [dev/utils.md](dev/utils.md)                                   | 工具函数算法：Otsu 阈值、印章提取、border 解析、YOLO、PDF 渲染 |
| [dev/pyside6-version-lock.md](dev/pyside6-version-lock.md)     | **PySide6/Qt 版本锁定**：为什么锁 6.10、Wayland 冻屏（QTBUG-135335）与两条兜底、升级检查清单与开发注意事项 |
| [dev/qt-screen-null-patch.md](dev/qt-screen-null-patch.md)     | **崩溃问题台账**：所有崩溃问题与解决方案都写入此页（§1–8 空屏访问违例：根因/上游未修/二进制补丁；§9 DPR 翻车与 no-screens qFatal：虚拟屏插拔/系统 DPI 感知/screen_watch） |
| [dev/refactor-modularity.md](dev/refactor-modularity.md)       | 模块化设计：独立任务页的由来、已落地项与后续解耦路线图         |

## API 参考（自动生成）

[`api/`](api/README.md) 由 [tools/gen_api_docs.py](../tools/gen_api_docs.py) 用标准库
`ast` **静态解析源码**生成（不导入模块，因此不依赖 cv2/onnxruntime/PySide6，离线可跑）。
源码改动后重跑即可同步：

```bash
python tools/gen_api_docs.py          # 生成 / 覆盖 docs/api/*.md
python tools/gen_api_docs.py --check  # 只校验：与源码不一致时退出码非 0
python tools/check_docs.py            # 校验全部文档：相对链接、锚点、GFM 表格列数
```

`tools/check_docs.py` 会遍历本目录与根 `README.md` 的所有 Markdown，检查相对链接
目标是否存在、`#锚点` 是否命中、表格每行列数是否与表头一致；发现问题时列出文件与
行号并以非 0 退出码结束，适合接入 CI 或提交前自检。

| 文档                                     | 内容                                            |
| ---------------------------------------- | ----------------------------------------------- |
| [api/README.md](api/README.md)           | 索引、收录范围与同步方式                        |
| [api/desktop.md](api/desktop.md)         | 桌面端全部公开 API（52 个模块）                 |
| [api/functions.md](api/functions.md)     | 图像处理功能模块公开 API                        |
| [api/utils.md](api/utils.md)             | 通用工具函数公开 API                            |
| [api/core.md](api/core.md)               | 中立共享层公开 API                              |
| [api/entrypoints.md](api/entrypoints.md) | 顶层入口脚本（desktop.py / config.py）          |
