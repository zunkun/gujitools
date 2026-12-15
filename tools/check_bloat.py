# -*- coding: utf-8 -*-
"""打包产物瘦身校验：确认 dist/guji/_internal 不含已判定无用的内容。

与 build.py 的 prune_bloat() 配套。单测只能守住源码，守不住打包产物——
PyInstaller hook / 第三方包的惰性 import 很容易悄悄把几十 MB 无用内容带回来
（典型：onnxruntime 的 transformers 子包会拖进整个 torch）。构建后跑一次这个
脚本即可发现：

    python tools/check_bloat.py              # 检查并打印体积
    python tools/check_bloat.py --json       # 机器可读输出

退出码非 0 表示存在应被清理的内容。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# 这些文件一旦出现，说明瘦身没生效或又被引回来了
FORBIDDEN_FILES = [
    ("PySide6/opengl32sw.dll",
     "Qt 软件 OpenGL 回退：界面不依赖 OpenGL"),
    ("sqlite3.dll",
     "SQLite：旧数据迁移已移除，存储一直是纯 JSON"),
    ("_sqlite3.pyd",
     "SQLite：同上"),
    ("desktop/static/manual.html",
     "手册已改为 GitHub Pages 在线访问，不再打包约 11MB 的 HTML"),
    # MuPDF 时代的 JPX 快通道（2026-12-02 切 PDFium 后已移除）：运行期无调用，
    # guji.spec 不再收集；出现即说明有人按旧提示往构建机装了 conda openjpeg。
    ("opj_decompress",
     "OpenJPEG 解码器：JPX 已走 PDFium，运行期无人调用，不要打包"),
    ("opj_decompress.exe",
     "OpenJPEG 解码器：同上"),
]

# 检测已经换成 onnxruntime（CPU），这些训练/绘图栈一个都不该进产物。
# 典型回归：onnxruntime/__init__.py 的调试函数 import 了
# onnxruntime.transformers.machine_info，未在 guji.spec 排除时会把 torch
# 全家桶拖进来（实测 torch 目录 483MB，连带 scipy/sympy/matplotlib 约 680MB）。
FORBIDDEN_GLOBS = [
    ("torch", "torch 已不在依赖里（检测走 onnxruntime）"),
    ("torch-*.dist-info", "同上"),
    ("torchvision*", "同上"),
    ("torchaudio*", "同上"),
    ("functorch*", "torch 的一部分"),
    ("scipy*", "scipy 由 torch/networkx 间接带入，推理不需要"),
    ("networkx*", "networkx 由 torch 间接带入"),
    ("matplotlib*", "matplotlib 由 torch/networkx 间接带入"),
    ("pandas*", "pandas 已不在依赖里"),
    ("seaborn*", "seaborn 已不在依赖里"),
    # 瘦身项：视频编解码、QML/PDF、虚拟键盘、AVIF
    ("cv2/opencv_videoio_ffmpeg*_64.dll",
     "cv2 视频编解码：项目只用 imread/imwrite 等图像 API"),
    ("PySide6/Qt6Quick*.dll", "QML Quick 运行库：界面不用 QML"),
    ("PySide6/Qt6Qml*.dll", "QML 运行库：界面不用 QML"),
    ("PySide6/Qt6Pdf*.dll", "Qt PDF：打印预览走 QtPrintSupport"),
    ("PySide6/Qt6VirtualKeyboard*.dll", "虚拟键盘：桌面端不需要"),
    ("PySide6/plugins/platforminputcontexts/*.dll", "虚拟键盘插件"),
    ("PySide6/plugins/imageformats/qpdf*.dll", "Qt PDF 图片格式插件"),
    ("PySide6/plugins/platforms/qdirect2d.dll", "Qt Direct2D 平台插件"),
    ("PIL/_avif*.pyd", "Pillow AVIF 插件：项目不支持 AVIF"),
    ("static/weights/*.pt", "推理已改用 ONNX，旧 torch 权重不应再进安装包"),
]

# 反向守卫：瘦身不能把**运行期必需**的模块也瘦掉。
# 曾经把 win32api 写进 excludes → GUI 启动即崩
# （qframelesswindow/utils/win32_utils.py:9 顶层 import win32api）。
# 这里在构建产物里逐个核对其存在性，比等用户双击才崩要早得多。
REQUIRED_GLOBS = [
    ("win32/win32api.pyd", "pywin32：qframelesswindow/utils/win32_utils.py 顶层依赖"),
    ("win32/win32gui.pyd", "pywin32：同上"),
    ("pywin32_system32/pywintypes*.dll", "pywin32 运行时：pywintypes"),
    ("onnxruntime/capi/onnxruntime_pybind11_state*.pyd",
     "onnxruntime 推理核心：被 excludes 误删会导致检测不可用"),
]


def dir_size(path: Path) -> tuple[int, int]:
    """返回（总字节数，文件数）。"""
    total = 0
    count = 0
    for item in path.rglob("*"):
        if item.is_file():
            try:
                total += item.stat().st_size
                count += 1
            except OSError:
                pass
    return total, count


def main() -> int:
    project_root = Path(__file__).resolve().parents[1]
    dist_dir = project_root / "dist" / "guji"
    internal = dist_dir / "_internal"

    if not internal.is_dir():
        msg = f"未找到 {internal} —— 请先执行 python build.py"
        print(msg)
        return 0 if "--json" in sys.argv else 1

    problems: list[str] = []

    for rel, reason in FORBIDDEN_FILES:
        if (internal / rel).exists():
            problems.append(f"{rel} —— {reason}")

    for pattern, reason in FORBIDDEN_GLOBS:
        hits = sorted(p.relative_to(internal).as_posix() for p in internal.glob(pattern))
        if hits:
            problems.append(f"{pattern} 命中 {len(hits)} 个（{hits[0]}…）—— {reason}")

    # Qt 翻译只保留中文：出现其它语言的 .qm 说明瘦身没跑
    translations = internal / "PySide6" / "translations"
    if translations.is_dir():
        extra = sorted(
            p.name for p in translations.glob("*.qm")
            if "_zh_CN" not in p.name and "_zh_TW" not in p.name
        )
        if extra:
            problems.append(
                f"PySide6/translations 残留 {len(extra)} 个非中文翻译（{extra[0]}…）"
                " —— 界面为中文，其它语言应被瘦身删除"
            )

    # 反向守卫：必需模块被瘦掉 → 同样算失败。
    # pywin32 只存在于 Windows 产物；Linux 构建里核对它必然误报（2026-11-27）。
    if sys.platform == "win32":
        for pattern, reason in REQUIRED_GLOBS:
            if not any(internal.glob(pattern)):
                problems.append(f"缺少 {pattern} —— {reason}（被 excludes 误删？）")

    total, count = dir_size(dist_dir)
    mb = 1024 * 1024

    if "--json" in sys.argv:
        print(json.dumps({
            "dist_mb": round(total / mb, 1),
            "file_count": count,
            "problems": problems,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"打包产物: {dist_dir}")
        print(f"体积: {total / mb:.1f} MB / {count} 个文件")
        if problems:
            print(f"\n❌ 发现 {len(problems)} 项应被清理的内容：")
            for p in problems:
                print(f"   - {p}")
            print("\n请检查 build.py 的 prune_bloat() 是否执行。")
        else:
            print("✅ 瘦身检查通过：未发现无用内容")

    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
