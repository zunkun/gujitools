# 技术细节文档（给开发者）

> **日常使用者请到此为止**：如果你只是想处理古籍，
> 请看 [操作指南 `../guide/`](../guide/)（桌面端点鼠标即可）。
> 本目录讲「为什么这么实现」，不是「怎么操作」。

## 目录

| 文档 | 内容 |
| --- | --- |
| [architecture.md](architecture.md) | **全仓架构**：入口/分层/两种页面形态（taskdetail 与 singletask）/公共组件契约/数据缓存/BPM 演进 |
| [build.md](build.md) | **构建与打包**：开发环境、CPU 打包环境、Linux 打包、单可执行文件打包、体积瘦身 |
| [gui/readme.md](gui/readme.md) | **桌面端技术文档索引**：术语、开发约定、快速开始 |
| [io_path_rules.md](io_path_rules.md) | 输入 / 输出路径规则（输出目录解析的唯一权威） |
| [pdf-render-benchmark.md](pdf-render-benchmark.md) | **PDF 整页渲染引擎与 JPX 提取优化**：多引擎实测、内存回收、JPX 快通道与剩余取舍 |
| [utils.md](utils.md) | 工具模块算法：Otsu 阈值、印章提取、border 解析、YOLO、PDF 渲染 |
| [qt-screen-null-patch.md](qt-screen-null-patch.md) | **崩溃问题台账**：Windows Qt 崩溃的现象/根因/修复（§1–8 空屏访问违例二进制补丁；§9 DPR 翻车与 no-screens qFatal——虚拟屏插拔 + DPI 感知固定） |
| [refactor-modularity.md](refactor-modularity.md) | 模块化设计：独立任务页（singletask）的由来、已落地项与后续解耦路线图 |

桌面端（7 份）见 [gui/readme.md](gui/readme.md)：架构、技术规范、交互设计、
布局、需求、界面系统、手册维护说明。

## 相关

- [../api/README.md](../api/README.md) — 自动生成的 API 参考
- [../README.md](../README.md) — 文档总索引

## ⚠️ 目录约定

`docs/` 按**读者**而非按模块划分：

- `guide/` — 给使用者（操作指南 + 配图）
- `dev/` — 给开发者（架构 / 协议 / 布局 / 路径规则）
- `api/` — 自动生成产物

新增文档时按这三类归位。
