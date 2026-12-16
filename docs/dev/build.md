# 构建与打包（开发者）

> 本文档由原 README 的开发/打包章节迁移而来。只想使用程序请看
> [用户操作手册](../guide/user-guide.md)；Windows 用户直接下载
> [Release 安装包](https://github.com/zunkun/gujitools/releases/latest)即可，不需要装 Python。

## 开发环境

```bash
python -m pip install -r requirements.txt   # 依赖就一份，含 CLI + GUI 全量

# 启动桌面端
python desktop.py
# 开发热重载（可选）
# --shutdown-interval 2：Linux 下 hupper 默认 1 秒就强杀，GUI 收尾来不及
hupper --shutdown-interval 2 -m desktop

# 命令行（与安装后的 guji 等价）
python cli.py --help
```

- 国内网络环境可以为普通 PyPI 依赖选择镜像源。清华源示例：

  ```bash
  python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
  ```

- 阿里云源示例：

  ```bash
  python -m pip install -i https://repo.huaweicloud.com/repository/pypi/simple/ -r requirements.txt
  ```

- Python 版本要求 3.10。
- YOLO 模型权重需放在 `static/weights/`（打包内置 `bookcontent.onnx`）。运行期下载的
  `bookcontent-v<版本>.onnx` **保留发布名**留在同一目录，由 `bookcontent.version.json`
  指定哪一份生效——目录里可以有多份，只用一份。

主要依赖（详见仓库根 [requirements.txt](../../requirements.txt)）：

| 依赖                   | 用途          | 命令                                  |
| ---------------------- | ------------- | ------------------------------------- |
| pypdfium2              | PDF 渲染      | extract                               |
| PyYAML                 | YAML 配置读取 | run                                   |
| Pillow                 | 图像读写      | 所有图像命令（含 detect --save 标注） |
| opencv-python-headless | 图像处理      | detect / rembg / crop / cropremove    |
| numpy                  | 数组运算      | detect / rembg / crop / cropremove    |
| onnxruntime            | YOLO 模型推理 | detect / crop / cropremove            |
| fpdf2                  | PDF 生成      | run                                   |

项目不使用 OpenCV 的窗口、摄像头或 GUI 接口，因此依赖已使用
`opencv-python-headless` 替代 `opencv-python`。它仍然提供 `import cv2` 和图像
处理功能，但不会携带 GUI 相关库；如果以后增加 `imshow` 等窗口功能，再改回
`opencv-python`。检测推理使用 `onnxruntime`（CPU），不再有 `ultralytics`
把完整版 `opencv-python` 重新装回来的问题。

改完代码的自测命令、文档同步见仓库根 [AGENTS.md](../../AGENTS.md)。

## 创建独立打包环境

建议使用独立的 `yolobuild` 环境打包（名字沿用历史，与 YOLO 推理无关）：
PyInstaller 会按环境里的实际依赖收集产物，专用环境能避免把开发环境的杂项包
带进安装包，也避免 `pip install` 覆盖开发环境正在使用的 PySide6 / numpy 版本。

```bash
conda create -n yolobuild python=3.10 -y
conda activate yolobuild
python build.py
```

现在直接执行 `python build.py` 会自动检查并准备 `yolobuild`，然后在该环境中
继续执行打包。如果没有安装 Conda，则直接使用当前 Python 环境继续打包；手动
激活环境主要用于提前安装或检查依赖。

检测推理已经改用 **ONNX Runtime（CPU）**，因此不再需要安装或检查 torch /
ultralytics，也不存在 CUDA 版 PyTorch 被误打包的问题。

### 打包体积

`requirements.txt` 里声明的是 `onnxruntime`（CPU wheel），PyInstaller 只会收集
onnxruntime 的运行库和 `static/weights/bookcontent-v*.onnx`，不再有
`torch_cpu.dll` / `torch_cuda.dll`、`cudnn*.dll` 这类大文件。

> ⚠️ **`guji.spec` 必须排除 `onnxruntime.transformers`**：onnxruntime 包里有个
> 调试函数会 `import onnxruntime.transformers.machine_info`，而该子包依赖
> torch / scipy / networkx。不排除时 PyInstaller 会顺着静态分析把整个 torch
> 拖进产物（实测 torch 目录 483MB，连带 scipy/sympy/matplotlib 约 680MB）。同时显式排除
> torch 全家桶与 matplotlib/pandas 等训练、绘图栈；`tools/check_bloat.py`
> 会检查这些目录是否又出现。

2026-12-02 实测（Windows）：`dist/guji` 约 **288MB**，绿色版 zip 约 **122MB**，
安装包约 **88MB**；`guji.exe crop` 与 GUI 启动在冻结产物中均验证通过。
`static/weights` 只保留 `bookcontent-v*.onnx`，旧 `.pt` 权重不再进安装包；
用户手册也已移出安装包（GitHub Pages 在线访问）。

`build.py` 生成 onedir 包，并在成功后调用 Inno Setup 生成按「版本 + 平台」命名的
安装包（`gujitools_setup_<版本>_<平台>.exe`，**不带时间戳**），另加一份绿色免安装
zip（`gujitools_portable_<版本>_<平台>.zip`）。**构建只产出 `dist/` 下的三样东西——一份可执行
目录 + 一个安装包 + 一个绿色版压缩包**：它不会（也不该）把程序复制到
`C:\Software` 之类的地方去"部署"，装到哪、PATH 指向哪，由安装包决定
（见下文「安装后」与「绿色免安装版」）。构建前应确认 `ISCC.exe` 已安装且
位于 Inno Setup 默认安装目录或 `PATH` 中（没装也不会让构建失败，只会跳过
安装包，`dist/guji/` 照样可用）。不要只删除 `dist` 后重复打包。

> ⚠️ 打包成功后会在**体积瘦身之后**执行「Qt 空屏补丁」步骤：给产物里的
> `Qt6Gui.dll` 打 `QHighDpiScaling::screenForPosition` 空指针判空补丁
> （`tools/patch_qt_screen_null.py --patch`，幂等，已补输出 `[SKIP]`）。
> PyInstaller 每次都会重新复制原始 DLL，所以这一步每次构建都必须跑；
> 原因、版本核验与启动守卫见 [qt-screen-null-patch.md](qt-screen-null-patch.md)。

> **一次完整构建约需数分钟**：PyInstaller（两次 Analysis + COLLECT）占大头，
> 体积瘦身视磁盘而定，Inno Setup 压缩约两分钟。每个阶段结束会打印
> `⏱️ … 耗时 …`，**长时间无输出不等于卡死**。若把输出接给 `tail`/`grep` 之类的
> 过滤器，中间过程会被缓冲到进程结束才显示，看起来像假死。

## Linux / Ubuntu 打包

> ⚠️ **PyInstaller 不能交叉编译**：Windows 上只能产出 `.exe`，Linux 上只能产出
> ELF。想要 Ubuntu 的包，就**必须在 Linux 本机**（物理机 / WSL2 / CI runner）
> 执行同样的命令，Windows 侧无论怎么配置都变不出来。

```bash
# 1) 系统依赖（Ubuntu 22.04 / 24.04）
sudo apt-get update
sudo apt-get install -y python3.10 python3-pip python3-venv \
    libgl1 libglib2.0-0 libfontconfig1 fontconfig \
    libxcb-cursor0 libxkbcommon-x11-0 libegl1 libdbus-1-3 xdg-utils

# 2) Python 依赖（与普通安装完全同一份 requirements.txt）
python3 -m pip install -r requirements.txt

# 3) 构建
python3 build.py
```

Windows 上执行 `python build.py` 时还会自动探测 WSL 里的 Debian：能登录且
Python 打包环境就绪时，会先把源码同步到 WSL 的 `~/workspace/gujitools`
（排除 `tests/`、`dist/`、`build/`、`.git` 等大目录），在原生文件系统里
再跑一遍本脚本，然后把本次版本的 `.deb` / `.tar.gz` 复制回 Windows 的
`dist/`，deb 还会额外复制一份到 `D:\FileShare`（目录不存在时只提示）。
环境不就绪只打印准备命令并跳过，不影响 Windows 产物。

产物在 `dist/guji/`（**无 `.exe` 后缀**）：

```
dist/guji/guji        命令行
dist/guji/guji-desktop    桌面 GUI
dist/gujitools_portable_<版本>_linux-x86_64.tar.gz
```

Linux 没有安装包（Inno Setup 是 Windows 专属），改为 `tar.gz` 分发；需要
AppImage 或 `.desktop` 再另行打包。

> ⚠️ 渲染走 pypdfium2（PDFium），**不需要**再装外部 `opj_decompress`
> （conda `openjpeg`）：MuPDF 时代的 JPX 快通道在 2026-12-02 切 PDFium
> 时已经移除，运行期代码里再无对它的调用。`guji.spec` /
> `build_nuitka.py` 里旧的收集逻辑已删除，`tools/check_bloat.py` 把
> `opj_decompress` 列为禁止文件防回归——若构建日志再出现「退回 MuPDF」
> 之类的提示，多半是工作区还是旧 `guji.spec`（该文件被 gitignore
> 排除、是本地维护的那一份，先确认它已同步）。

版本下限与 PyQt/PySide 版本绑定：

| 目标系统          | 要求                                                                                                                   |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **Ubuntu 22.04+** | 直接可跑（现役 PySide6 6.11 的 wheel 是 manylinux_2_34）                                                               |
| Ubuntu 20.04      | glibc 2.31 不够，需把 PySide6 降到 `6.8.x`（manylinux_2_28）                                                           |
| Windows 10 / 11   | Qt 官方支持 **Win10 1809（17763）+**；`requirements.txt` 已把 PySide6 锁在 `<6.13`（6.12 是最后一个支持 Win10 的版本） |

**中文字体**：Ubuntu 最小安装通常一个中文字体都没有，缺字体时 PDF 的标题会
静默变成方块。GUI 启动时会体检——没有就直接问要不要从软件源装（首选仿宋
`fonts-cwtex-fs`，装不了才提示手动装）。要提前装好也可以：

```bash
sudo apt-get install -y fonts-cwtex-fs fonts-noto-cjk   # 或 fonts-arphic-uming
fc-cache -f
```

详见 [utils.md](utils.md) 的「中文字体层」一节。

> `build.py` 在构建开头只清理**本平台**的 `dist/guji` 与 `build/`（含瘦身清出
> 的文件），**不再整目录清空 `dist/`**：Windows 上重打时，上次 Linux 构建留下
> 的 `.deb` / `.tar.gz` 会原样保留。删除失败只在日志里警告，不会让整轮构建失败。

## CLI 与 GUI 一体打包

程序名为**古籍重製**。`python build.py` 一次构建产出**两个可执行文件**，
放进同一个目录并共享同一份 `_internal`：

| 入口         | 产物                         | 类型     | 说明                                      |
| ------------ | ---------------------------- | -------- | ----------------------------------------- |
| `cli.py`     | `dist/guji/guji.exe`         | console  | 命令行工具，安装后 PATH 中可直接用 `guji` |
| `desktop.py` | `dist/guji/guji-desktop.exe` | windowed | 桌面 GUI，无控制台窗口，安装包建快捷方式  |

两者由 `guji.spec` 的两次 `Analysis` + 一次 `COLLECT` 合并产出。这样 onnxruntime/cv2/Qt
等二进制只在 `_internal` 里落地一份；若分两次独立打包再塞进同一个
安装包，这些运行库会出现两份。

**不重复打包组件**：每个入口只收集自己真正用到的东西。

- 两边共用：`functions` / `utils` / `weights` / `static` / `docs/functions`（GUI 的
  worker 子进程要跑同样的 CLI 功能；`guji help` 读的是 `docs/functions/`）；
- **只进 GUI**：`desktop` 子模块与 `desktop/static`——CLI 完全不碰 desktop，
  若一起收集会把 66 个 desktop 模块 + 103 个 Qt 模块白白塞进 CLI 的字节码包；
- PYZ（纯 Python 字节码）是每个 EXE 各自内嵌的，无法跨 EXE 共享，
  这属于双 EXE 结构的固有开销。

### 用户手册：构建期预生成一个自包含 HTML

手册有两条路，判据是**打包与否**（不是"文件在不在"）：

| 模式                        | 手册从哪来                                          | 截图              |
| --------------------------- | --------------------------------------------------- | ----------------- |
| 开发（`python desktop.py`） | 点按钮时现渲染 `docs/guide/*.md` 到 `%TEMP%`        | 绝对 `file://`    |
| 打包（安装版）              | 构建期已生成 `desktop/static/manual.html`，点开即用 | **内联 data URI** |

构建时 `build.py` 会额外跑一步「预生成手册」：把 `user-guide.md` / `cli.md` 连同
12 张截图**压进一个约 8MB 的自包含 HTML**（用户手册改版后为 13 张）。所以——

- `docs/guide/` 整目录**不进安装包**（md 与 6MB 截图对最终用户没用）；
- `markdown` 库也被 `guji.spec` 的 `excludes` 排掉：运行期不渲染手册；
- 手册**不再打进安装包**：打包版直接打开 GitHub Pages 上的在线手册。改了手册
  推送到 `main` 后由 `.github/workflows/manual-pages.yml` 自动发布，用户无需
  重装；开发模式仍是改完即见。

`tools/build_manual_site.py` 会把 `docs/guide` 渲染成一个自包含的
`manual.html`（截图内联），只上传这一个文件，所以 **Pages 的 Source 必须选
「GitHub Actions」**，不能选「Deploy from a branch → /docs」——后者会把
`docs/` 下所有开发文档、API 文档一起公开。

仓库启用了自定义域名 `liuzunkun.com`：手册最终地址是
`https://liuzunkun.com/gujitools/manual.html`，而
`https://zunkun.github.io/gujitools/manual.html` 会 301 过去。

本地预览 Pages 产物（输出到 `_site/`，已在 `.gitignore` 中）：

```bash
python tools/build_manual_site.py
```

`tools/smoke_frozen.py` 会核对「安装包内没有 `manual.html`、`docs/guide`、
`markdown`，且 `MANUAL_URL` 指向 GitHub Pages」。

依赖只有 `requirements.txt` **一份**（CLI + GUI 全量）：CLI 与 GUI 打进同一个
目录、共享同一份 `_internal`，构建环境本来就必须同时具备两边的依赖，拆两份
文件只会造成「两处事实来源」。

`yolobuild` 里装的是这份全量表（PySide6 / PySide6-Fluent-Widgets / markdown
都在里面）。**只跑一次 `pip install -r requirements.txt`**——不要再加一份
「GUI 增量」手写清单：那份清单曾漏掉 `markdown`，导致源码模式下手册是结构化
HTML、安装版里退化成 `<pre>` 包裹的原始 markdown，而 `collect_submodules()`
对缺失的包静默返回空，PyInstaller 全程不报错，只有点了「用户手册」才暴露。

> ⚠️ `build.py` 的 `install_build_dependencies()` 开头有个**环境自检探针**
> （import 一串包），通过就直接 return、后面的 pip install 一次都不跑。
> 所以**往 requirements.txt 加包时必须同步加进探针**，否则已有的
> `yolobuild` 环境永远装不上它。

### 安装后（Windows 安装包的行为）

- **安装目录**：`{localappdata}\Programs\guji`，即
  `C:\Users\<你>\AppData\Local\Programs\guji`。纯用户级安装（`PrivilegesRequired=lowest`，
  不弹 UAC），也不往系统盘根的公共 `C:\Software` 里塞东西；向导里可以改目录。
- **CLI**：**实际安装目录**（`{app}`）会加入当前用户 PATH，重开终端即可
  `guji --help`。目录改了 PATH 条目跟着改，安装脚本里不写死任何绝对路径；
  安装/卸载时会顺带把历史遗留的旧目录条目（`{sd}\Software\guji`、
  `{localappdata}\Software\guji`）从 PATH 里清掉，不留死路径。
- **GUI**：开始菜单「古籍重製」（安装时可选桌面快捷方式）；
- GUI 的重处理子进程在打包环境下以 `guji-desktop.exe --worker --config …` 启动
  自身（`desktop.py` 负责路由），因此不需要额外的可执行文件。

打包后 `desktop` 包位于 PYZ 字节存档内，磁盘上没有 `desktop/static/icon.png`；
窗口图标改由 `desktop/utils/files.py` 的 `package_dir()` 指向
`_internal/desktop/static`（spec 的 `datas` 已收集该目录）。

### 绿色免安装版（Windows zip）

构建成功后会额外把瘦身后的 `dist/guji/` 压成
`dist/gujitools_portable_<版本>_windows-<架构>.zip`。解压得到 `guji/` 目录，
双击 `guji-desktop.exe` 即可运行：不写注册表、不建快捷方式、不注册 PATH，
卸载只需删目录（任务数据仍在 `~/Documents/guji`，与安装版相同）。

- **内容同源**：安装包与 zip 都是同一份瘦身后的 `dist/guji`，所以 zip 必须在
  `prune_bloat()` **之后**打，否则会把已经清掉的 100+ MB 无用文件重新压进去。
- **必须整目录使用**：`.exe` 依赖同级的 `_internal/`，不能只拷单个 exe。

发布由根目录的 `publish_release.py` 统一完成：它按「版本 + 平台」找出同版本的安装包与
绿色版，作为同一个 Release 的资产一起上传（Linux 还有 `gujitools_<版本>_<架构>.deb`）。
产物名不含时间戳，同版本重打会覆盖同名文件。

客户端「检查更新」**按运行形态挑包**（规则唯一来源 `utils/release_target.py`）：
Windows 安装版挑 `setup_*.exe`、Windows 绿色版挑 `portable_*_windows-*.zip`、
Linux 绿色版挑 `portable_*_linux-*.tar.gz`、deb 装的挑 `.deb`（架构一致优先）。
形态判定不写配置：Windows 看安装目录里有没有 Inno 的 `unins000.exe`，Linux 看
可执行文件是否在 `/opt/gujitools` 下。挑不到本形态的资产时界面改走「前往下载页」，
**绝不跨形态兜底**（不会把 .exe 下给 Linux 用户）。多传其它形态的资产不会影响
自动更新，反而各形态用户都能各取所需；产物名模板（`PORTABLE_TEMPLATE` /
`DEB_TEMPLATE` / 安装包名）与认名规则的一致性由
`tests/selftests/architecture/release_assets.py` 守着。

## 体积瘦身

`python build.py` 在 PyInstaller 结束后会执行 `prune_bloat()`，并跑
`python tools/check_bloat.py` 复核。清理的是确定用不到的部分：

| 内容                                      | 约省   | 说明                                                                 |
| ----------------------------------------- | ------ | -------------------------------------------------------------------- |
| `cv2/opencv_videoio_ffmpeg*_64.dll`       | 39 MB  | 视频编解码，项目只用 `imread`/`imwrite` 等图像 API                   |
| `PySide6/opengl32sw.dll`                  | 20 MB  | Qt 软件 OpenGL 回退，界面不依赖 OpenGL                               |
| `PySide6/Qt6Quick/Qml/Pdf/VirtualKeyboard`| ~17 MB | 界面是 QtWidgets，不用 QML；打印预览走 QtPrintSupport                 |
| `PySide6/translations`（非中文）          | 6.4 MB | 桌面端界面为中文，只保留 `*_zh_CN/_zh_TW.qm`                          |
| `PIL/_avif*.pyd`                          | 7.5 MB | Pillow 的 AVIF 插件；项目支持的图片格式不含 AVIF                     |
| `sqlite3.dll` / `_sqlite3.pyd`             | 1.6 MB | 旧数据迁移已移除                                                     |

> 另：`opj_decompress` 不在删除清单里、也不需要——`guji.spec` 已不再收集它，
> 若产物里出现，`tools/check_bloat.py` 会直接报出来（JPX 已走 PDFium）。

> ffmpeg / Qt 的文件名会随版本变化（如 `ffmpeg500` → `ffmpeg510`），
> `prune_bloat()` 用受限 glob 匹配，`check_bloat.py` 也会按同样的模式复核，
> 避免升级依赖后瘦身静默失效。

检测推理换成 onnxruntime 后，`_internal` 里不再有 torch 源码副本、`torch_cpu.dll`
与 `torch/bin/protoc.exe`，也不需要再为这些内容写专门的清理逻辑。

`guji.spec` 的 `excludes` 只排除明确用不到的东西（`sqlite3`、构建期专用的
`markdown`、`setuptools`、`IPython` 等）。

> ⚠️ **绝对不要把 pywin32 加进 excludes**：`qfluentwidgets → qframelesswindow →
> win32_utils.py` 在模块顶层 `import win32api`，排掉会让 GUI 启动即崩。
> 新增排除项前先跑 `python tools/probe_excludes.py <模块名>`。

> 两个平台的包体差异（Windows ~200MB vs Linux ~500MB）、Linux 侧可优化的
> 44MB 测试文件、OpenCV headless 为何砍不动、以及换推理引擎的收益评估，
> 全部实测数据见 [package-size-analysis.md](package-size-analysis.md)。

打包后自检：

```bash
python tools/check_bloat.py    # 确认无用内容没被打回来
python tools/smoke_frozen.py   # frozen 端到端冒烟（含 YOLO 推理）
```
