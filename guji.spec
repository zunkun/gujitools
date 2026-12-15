# -*- mode: python ; coding: utf-8 -*-
"""guji 打包规格：一个目录内同时提供 CLI 与 GUI 两个可执行文件。

入口
----
- CLI：`cli.py`       → `guji.exe`（console，PATH 里直接敲 guji）
- GUI：`desktop.py`   → `guji-desktop.exe`（windowed，无控制台窗口）

（Linux 上同这两个产物只是没有 `.exe` 后缀：`guji` / `guji-desktop`）

⚠️ 这里的 `name=` 是**产物名的唯一来源**：`build.py` 的 `CLI_EXE`/`GUI_EXE`、
`guji_setup.iss` 的快捷方式、`tools/smoke_frozen.py` 的校验都跟着它。
改名时四处要一起改——漏掉 spec 就会「构建成功但没有 GUI 可执行文件」，
守卫见 `tests/selftests/exe_names.py`。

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
- **两个 EXE 共享同一份 `_internal`**：入口分别是 cli.py 与 desktop.py，
  各自做一次 Analysis，但合并进同一个 COLLECT。PyInstaller 会把两份的
  binaries/datas 归并去重——torch/cv2/Qt 这些数百 MB 的二进制只落地一份。
  若分成两次独立打包再塞进同一个安装包，torch 会出现两份（约 +600MB）。
- **不重复打包组件**：各入口只收集自己真正用到的东西。
  `functions`/`utils`/`static`（含 YOLO 权重 `static/weights/`）/`docs` 两边共用（GUI 的 worker
  子进程要跑同样的 CLI 功能）；而 `desktop` 子模块与 `desktop/static`
  图标**只进 GUI**——CLI 用不到，收集进去只会把 66 个 desktop 模块加
  103 个 Qt 模块白白塞进 CLI 的 PYZ。
- PYZ 字节码是每个 EXE 各自内嵌的（torch 等的 .py 无法跨 EXE 共享），
  这部分重复是双 EXE 结构的固有开销，无法再省。
- `--worker` 子进程：GUI 在 frozen 下以 `sys.executable --worker --config …`
  启动自己（见 desktop/pages/taskdetail/runner.py），因此 GUI 的 EXE 必须
  能接受 `--worker` 参数（desktop.py 已做路由），无需额外入口。
"""

import os
import sys

from PyInstaller.utils.hooks import collect_all, collect_submodules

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
    *_static_data_files(),                   # 根目录静态资源（guji.yaml + YOLO 权重 static/weights/）
    ('docs/functions', 'docs/functions'),    # help 系统的 .md 文档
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
# core/ 是中立共享层（参数规格、结果语义），cli 与 desktop 均直接导入，
# 显式收集以防打包时遗漏。
hiddenimports += collect_submodules('core')

# 2026-12-02：删除旧的 torchvision 强制收集（hiddenimports
# torchvision._C_stable/extension + collect_all('torchvision')）。那是 torch
# 推理时代的产物（NMS 走 torchvision.ops.nms）；检测改用 onnxruntime 后运行时
# 已无任何 torchvision 导入，强收会把整个 torch 链拖进产物（500MB+），且
# hiddenimports 会绕过下方 excludes。已用 tools/probe_excludes.py 验证
# 排除后 CLI（真实 ONNX 推理）+ GUI 两条链均正常。


# --------------------------------------------- JPX 快速通道（OpenJPEG 解码 CLI）
# 作用：扫描古籍常见内嵌 **JPX(JPEG2000)**，MuPDF 只能整帧全分辨率解码
# （实测 ~870ms/页，且不解小图）；`opj_decompress -r N` 按小波层降分辨率解，
# 出 256px 缩略图只要 ~170ms（**快 5 倍**）。见
# `desktop/workers/pdf_render_service.py::_child_jpx_thumb`。
#
# ⚠️ **缺了也能跑**（运行期找不到就自动回落 MuPDF），只是缩略图慢 4~5 倍，
#    所以这里**探测到就带上、探测不到只警告**，绝不让打包失败。
def _collect_openjpeg():
    """把 opj_decompress 连同 openjp2.dll 收进包（返回 PyInstaller binaries）。"""
    import shutil
    from pathlib import Path

    exe = shutil.which('opj_decompress')
    if not exe:
        for guess in (
            Path(sys.prefix) / 'Library' / 'bin',
            Path(sys.executable).parent,
        ):
            for name in ('opj_decompress.exe', 'opj_decompress'):
                if (guess / name).is_file():
                    exe = str(guess / name)
                    break
            if exe:
                break
    if not exe:
        print(
            '[guji.spec] ⚠️ 没找到 opj_decompress，打包产物将退回 MuPDF 渲染'
            '（缩略图会慢约 4~5 倍）。装法：conda install -c conda-forge openjpeg'
        )
        return []
    source = Path(exe)
    out = [(str(source), '.')]
    # Windows 上它是动态链接的，dll 必须跟在同一目录（运行时按 exe 同级查找）
    for dll in source.parent.glob('openjp2*'):
        if dll.is_file():
            out.append((str(dll), '.'))
    print(f'[guji.spec] ✅ 带上 OpenJPEG 解码器：{[Path(s).name for s, _ in out]}')
    return out


binaries += _collect_openjpeg()

# ------------------------------------------------------- 仅 GUI 需要的部分
# desktop 包内存在延迟导入（stages 里按阶段名 import），必须显式收集。
# 但**只对 GUI 收集**：CLI 入口 cli.py 完全不碰 desktop，若也收集会把
# 66 个 desktop 模块 + 103 个 PySide6/qfluentwidgets 模块塞进 CLI 的 PYZ，
# 属于重复打包组件。图标同理——只有 GUI 用得上。
# ⚠️ **docs/guide 刻意不打进包**（曾经打过）：用户手册在构建期就被渲染成一个
# 自包含 HTML（截图内联），落在 desktop/static/manual.html —— 见 build.py 的
# build_manual_html()。安装包里再放一份 md + 6MB 截图纯属浪费。
# CLI 的 `guji help` 用的是 docs/functions（上面 datas 里），与这里无关。
gui_datas = datas + [
    ('desktop/static', 'desktop/static'),
]
# ⚠️ markdown **只给构建环境用**：手册在构建期就渲染完了，运行时只是打开一个
# 现成的 HTML，不需要 markdown 库。这里不再 collect_submodules('markdown')，
# 并在 excludes 里排掉，省下一份纯 Python 包（含它的扩展）。
gui_hiddenimports = (
    hiddenimports
    + collect_submodules('desktop')
)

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
    'markdown',    # 只有构建期渲染手册用；运行时直接打开预生成的 HTML
]

# ------------------------------------------------------- 体积瘦身：无用模块
# 旧数据（SQLite）迁移已彻底移除——存储一直是纯 JSON，不需要 sqlite3。
excludes += [
    'sqlite3',
]

# torch 全家桶（2026-12-02）：检测推理已改用 onnxruntime（CPU），运行时代码
# （cli/desktop/functions/utils/core）不再 import torch/ultralytics。但构建环境
# 若残留 torch（或 onnxruntime.transformers 被收集），PyInstaller 会把整个
# torch 链拖进产物（实测 _internal/torch ≈ 483MB，产物 1505MB）。这里整体排除
# 兜底，瘦身后产物约 1GB → 砍掉近三分之一。排除项已用
# tools/probe_excludes.py 验证：CLI 链（真实 ONNX 推理）+ GUI 链均通过。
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
# 现在 run_chain() 已包含 GUI 导入链，但**排除项仍必须同时过 CLI + GUI 两条链**。

# ⚠️ 不要在这里加 torch.* 子模块——实测一个都排不掉。
# 曾尝试排除 torch.testing / torch._inductor / torch.distributed / torch._dynamo /
# torch.onnx / torch._export / torch._functorch / torch.profiler /
# torch.distributions / torch._higher_order_ops / torch._prims / torch._refs，
# 结果 `guji crop` 直接 ModuleNotFoundError。原因：它们全都在 import torch 或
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

# ------------------------------------------------------------------ CLI
a_cli = Analysis(
    ['cli.py'],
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
pyz_cli = PYZ(a_cli.pure)

exe_cli = EXE(
    pyz_cli,
    a_cli.scripts,
    [],
    exclude_binaries=True,
    name='guji',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,                 # CLI 必须保留控制台（输出进度/日志）
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=_ico,
)

# ------------------------------------------------------------------ GUI
a_gui = Analysis(
    ['desktop.py'],
    pathex=[],
    binaries=binaries,
    datas=gui_datas,
    hiddenimports=gui_hiddenimports,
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
    name='guji-desktop',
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
    exe_cli,
    a_cli.binaries,
    a_cli.datas,
    exe_gui,
    a_gui.binaries,
    a_gui.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='guji',
)
