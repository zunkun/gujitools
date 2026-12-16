# -*- mode: python ; coding: utf-8 -*-
"""guji 打包规格：产出桌面端单可执行文件 ``gujitools``。

入口
----
- GUI：`desktop.py` → `gujitools.exe`（windowed，无控制台窗口）

（Linux 上产物没有 `.exe` 后缀：`gujitools`）

⚠️ 这里的 `name=` 是**产物名的唯一来源**：`build.py` 的 `GUI_EXE`、
`guji_setup.iss` 的快捷方式、`tools/smoke_frozen.py` 的校验都跟着它。
改名时要一起改——漏掉 spec 就会「构建成功但没有可执行文件」，
守卫见 `tests/selftests/architecture/exe_names.py`。

跨平台
------
PyInstaller **不能交叉编译**：Windows 上只能产出 .exe，Linux 上只能产出
ELF。同一个 spec 在两边都能跑，差别只由 OS 决定：

- Windows：`.exe` 后缀、`icon=` 生效、再交给 Inno Setup 出安装包；
- Linux：无后缀的可执行文件，图标资源不适用，也没有安装包。

要在 Ubuntu 上出包，就**必须在 Ubuntu 本机**（物理机 / WSL2 / CI runner）
执行 `python build.py`；Windows 侧无论怎么设置都生成不了 Linux 产物。

设计要点
--------
- **worker 复用同一个可执行文件**：GUI 在 frozen 下以
  `sys.executable --worker --config …` 启动自己（见
  desktop/pages/taskdetail/runner.py），因此图形界面可执行文件必须能接受
  `--worker` / `--scan-fonts` / `--yolo-service` 参数（desktop.py 已做路由），
  无需额外入口。
- **不重复打包组件**：`functions` / `utils` / `core` / `static`（含 YOLO
  权重 `static/weights/`）供 worker 子进程使用；`desktop` 子模块与
  `desktop/static` 图标随主程序收集。
- 弹窗/对话框不再有命令行入口，CLI 代码与文档已整体移除。
"""

import os
import sys

from PyInstaller.utils.hooks import collect_submodules

# ------------------------------------------------------------------ 数据文件
# 路径解析基于 __file__，打包后落在 _internal 下同名目录，运行时仍可找到。
def _static_data_files():
    """收集 ``static/``，但跳过旧版 torch 权重（``*.pt``）——推理只用 ONNX。

    ⚠️ 不能直接写 ``('static', 'static')``：那样会把权重目录里残留的
    ``bookcontent-*.pt``（开发机旧数据包/手动下载）一起打进安装包，
    ``tools/check_bloat.py`` 会报错且白占体积。
    """
    collected = []
    for base, _dirs, files in os.walk('static'):
        dest = base.replace(os.sep, '/')
        for name in sorted(files):
            if name.lower().endswith('.pt'):
                continue
            collected.append((os.path.join(base, name), dest))
    return collected


datas = [
    *_static_data_files(),                   # 根目录静态资源（YOLO 权重 static/weights/）
    ('desktop/static', 'desktop/static'),    # GUI 图标 / 流程模板
]
binaries = []
hiddenimports = [
    # PDF 渲染/提取已全面走 pypdfium2（utils/pdf_extract/backend.py），
    # 生产代码不再导入 pymupdf。不要在这里强收：会白白带进
    # mupdfcpp64.dll + _mupdf.pyd 约 37MB，安装包膨胀 ~20MB。
    # DjVu 解码（extract / 预览在惰性导入里，静态分析仍能扫到；显式列出防漏）
    'djvu_rs',
]

# functions/ 和 utils/ 用 importlib.import_module 延迟加载，
# PyInstaller 静态分析检测不到，必须显式收集全部子模块。
hiddenimports += collect_submodules('functions')
hiddenimports += collect_submodules('utils')
# core/ 是中立共享层（参数规格、结果语义），desktop 与 functions 均直接导入，
# 显式收集以防打包时遗漏。
hiddenimports += collect_submodules('core')
# desktop 包内存在延迟导入（stages 里按阶段名 import），必须显式收集。
hiddenimports += collect_submodules('desktop')

# 2026-12-02：删除旧的 torchvision 强制收集（hiddenimports
# torchvision._C_stable/extension + collect_all('torchvision')）。那是 torch
# 推理时代的产物（NMS 走 torchvision.ops.nms）；检测改用 onnxruntime 后运行时
# 已无任何 torchvision 导入，强收会把整个 torch 链拖进产物（500MB+），且
# hiddenimports 会绕过下方 excludes。已用 tools/probe_excludes.py 验证
# 排除后 GUI（真实 ONNX 推理）链正常。


# ⚠️ 不要在这里再收集外部解码器 `opj_decompress`（OpenJPEG）：
# MuPDF 时代它靠小波降档给 JPX 缩略图加速，但 2026-12-02 渲染已整体切到
# PDFium（pypdfium2），JPX 快通道随之移除——运行期代码再无任何
# `opj_decompress` 调用（见 utils/pdf_extract/__init__.py、
# desktop/workers/pdf_render_service/child.py 与 docs/dev/pdf-render-benchmark.md）。
# 曾经的 _collect_openjpeg() 只会在构建机装了 conda openjpeg 时，往包里塞一个
# 没人启动的二进制；没装则每次构建误报「退回 MuPDF、慢 4~5 倍」。已删除，
# tools/check_bloat.py 也把 opj_decompress 列为禁止文件防回归。

# ⚠️ **docs/guide 刻意不打进包**（曾经打过）：用户手册在打包版直接打开
# GitHub Pages 在线手册（见 desktop/ui/help_dialog/paths.py）。
# 安装包里再放一份 md + 6MB 截图纯属浪费。

# ------------------------------------------------------------------ 公共参数
# ultralytics 不手动 --collect-all：内置 hook 已够用，手动收集会拉进
# 训练模块（matplotlib/scipy/pandas）。
excludes = [
    'polars',      # ultralytics 训练/绘图延迟导入，推理不触发（174MB）
    'scipy',
    'matplotlib',  # 被 ultralytics 顶层导入，由 hook 的 stub 满足
    'pandas',
    'IPython',
    'tkinter',
    'pytest',
    'cython',
    'setuptools',
    'markdown',    # 只有构建期/CI 渲染手册用；打包版直接打开在线手册
]

# ------------------------------------------------------- 体积瘦身：无用模块
# 旧数据（SQLite）迁移已彻底移除——存储一直是纯 JSON，不需要 sqlite3。
excludes += [
    'sqlite3',
]

# torch 全家桶（2026-12-02）：检测推理已改用 onnxruntime（CPU），运行时代码
# （desktop/functions/utils/core）不再 import torch/ultralytics。但构建环境
# 若残留 torch（或 onnxruntime.transformers 被收集），PyInstaller 会把整个
# torch 链拖进产物（实测 _internal/torch ≈ 483MB，产物 1505MB）。这里整体排除
# 兜底，瘦身后产物约 1GB → 砍掉近三分之一。排除项已用
# tools/probe_excludes.py 验证：GUI 链（真实 ONNX 推理）+ 导入链均通过。
# （下方"不要加 torch.* 子模块"的历史教训针对的是**子模块级**排除，且当时
# 运行时还在用 torch——现在整体排除是安全的，两者不矛盾。）
excludes += [
    'torch',
    'torchvision',
    'torchaudio',
    'functorch',
    'onnxruntime.transformers',  # machine_info 会 import torch，链的入口
]

# ⚠️⚠️ 绝对不要再把 pywin32（win32api / win32com / win32con / win32gui /
# win32print / pythoncom / pywintypes）加进 excludes！
# 曾经加过，GUI 启动即崩：
#   qfluentwidgets → qframelesswindow/utils/win32_utils.py:9 `import win32api`
#   （**模块顶层、无 try/except**，Windows 上必走）
# 教训：probe_excludes.py 当初只测 torch 链，没测 GUI 链，所以误报"可排除"。
# 现在 run_chain() 已包含 GUI 导入链。

# ⚠️ 不要在这里加 torch.* 子模块——实测一个都排不掉。
# 曾尝试排除 torch.testing / torch._inductor / torch.distributed / torch._dynamo /
# torch.onnx / torch._export / torch._functorch / torch.profiler /
# torch.distributions / torch._higher_order_ops / torch._prims / torch._refs，
# 结果检测直接 ModuleNotFoundError。原因：它们全都在 import torch 或
# import torchvision 时就被顶层引用，没有 try/except 兜底——
#   torch.distributions   ← torch/__init__.py:2059
#   torch._prims         ← torch/_meta_registrations.py ← torch/__init__.py:2486
#   torch._inductor      ← torch/_subclasses/functional_tensor.py ← torch/export
#   torch.distributed    ← torch/utils/data/dataloader.py:20
#   torch.onnx           ← torchvision/ops/_register_onnx_ops.py（我们正用 nms）
# 想验证新的排除项，先跑 `python tools/probe_excludes.py <模块名>`。

# GUI 图标：PyInstaller 的 icon= 只接受 .ico（Windows）/ .icns（macOS），
# Linux 的 ELF 根本不带图标资源——非 Windows 一律传 None，免 SEGV/报错。
_ico = (
    'desktop/static/icon.ico'
    if os.path.isfile('desktop/static/icon.ico') and sys.platform == 'win32'
    else None
)

# ------------------------------------------------------------------ GUI
a_gui = Analysis(
    ['desktop.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excludes,
    noarchive=False,
    optimize=0,
)
pyz_gui = PYZ(a_gui.pure)

exe_gui = EXE(
    pyz_gui,
    a_gui.scripts,
    [],
    exclude_binaries=True,
    name='gujitools',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,                # GUI 无控制台窗口
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=_ico,
)

# ------------------------------------------------------------------ 合并输出
coll = COLLECT(
    exe_gui,
    a_gui.binaries,
    a_gui.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='guji',
)
