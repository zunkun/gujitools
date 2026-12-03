#!/usr/bin/env python
"""Nuitka 打包脚本（CLI + GUI 一体）——build.py（PyInstaller）的**并行方案**。

用法::

    python build_nuitka.py          # Nuitka standalone 构建全流程
    python build_nuitka.py --keep   # 构建后保留 Nuitka 的 .build 中间目录

PyInstaller 方案（build.py）**原样保留**，两者产物同名、不同时存在（都占
``dist/guji/``，各自构建前会清掉对方的上一次产物）。

为什么要有这个方案
------------------
Nuitka 把 Python 编译成 C（而非打包字节码）：

- **产物更小**：只收集真正 import 到的模块与 Qt 插件（PyInstaller 的
  PySide6 hook 会把 QML/PDF/虚拟键盘等整库拉进来再靠 prune_bloat 事后删）；
  纯 Python 模块编译成机器码，没有 PYZ 重复开销。
- **反编译门槛更高**：产物是机器码，没有可直接还原的 .pyc。
- 代价：**编译慢**（全量首编约 30~90 分钟，装 ccache 后重编大幅加速）、
  产物与 PyInstaller 布局不同。

产物形态（与 PyInstaller 方案一致）
----------------------------------
    dist/guji/guji            CLI（console）
    dist/guji/guji-desktop    桌面 GUI（Nuitka 是 console 子系统，GUI 分支会
                              自动隐藏「双击时自动创建」的控制台，见
                              desktop/entry.py::_hide_auto_console）
    dist/gujitools_portable_<版本>_<平台>.zip|.tar.gz   绿色版
    dist/gujitools_<版本>_<架构>.deb                     （仅 Linux）

与 PyInstaller 方案的差异（v1 范围）
------------------------------------
- **单入口编译**：Nuitka 只认一个主入口，编译 ``nuitka_entry.py``，产物复制成
  ``guji`` / ``guji-desktop`` 两个名字，运行时按文件名路由（见 nuitka_entry.py）。
- **Windows 安装包（Inno）与 WSL 代理打包不支持**：guji_setup.iss 的文件清单
- **Windows 安装包（Inno）支持**：guji_setup.iss 的文件清单是
  ``Source: "dist\guji\*"; recursesubdirs``，与布局无关，Nuitka 产物直接可用
  （iss 里清 ``_internal`` 的旧版残留条目对不存在的目录无害）。
  **WSL 代理打包不支持**（WSL 里的 build.py 走 PyInstaller 方案）。
- ``tools/smoke_frozen.py`` 按 PyInstaller 的 ``_internal`` 布局写，不适用；
  冒烟请手动跑 ``dist/guji/guji --version`` / ``guji crop ...``。
- Linux 上 cv2 的视频编解码库是 ``cv2.abi3.so`` 的 NEEDED 依赖，删不掉（原因见
  build.py::prune_bloat），这一块 Nuitka 方案同样保留。

构建环境与 build.py 完全共用（conda ``yolobuild``，缺依赖自动装）；本脚本只
额外往该环境装 nuitka / patchelf（Linux）。
"""

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from config import VERSION

# 复用 PyInstaller 方案的全部构建设施：conda 环境、瘦身、打包、校验。
# ⚠️ build.py 与本脚本同目录，仓库根必须已在 sys.path（直接以脚本运行即是）。
from build import (
    CLI_EXE,
    GUI_EXE,
    PIP_INDEX_URL,
    _platform_tag,
    build_deb_package,
    build_installer,
    elapsed,
    ensure_build_environment,
    pack_portable_zip,
    pack_tarball,
    prepare_icon,
    prepare_wizard_small_images,
    print_font_hint,
    prune_bloat,
    remove_tree,
    verify_outputs,
)

#: Nuitka 主入口（产物按它命名，随后改名成 guji / guji-desktop）。
ENTRY_FILE = "nuitka_entry.py"

#: 与 guji.spec 的 excludes 同口径：运行时确定不导入的包，全部不许进产物。
#: 已用 tools/probe_excludes.py 验证过 CLI（真实 ONNX 推理）+ GUI 两条链。
NUITKA_EXCLUDES = (
    "polars", "scipy", "matplotlib", "pandas", "IPython", "tkinter", "pytest",
    "cython", "setuptools", "markdown", "sqlite3",
    "torch", "torchvision", "torchaudio", "functorch",
    "onnxruntime.transformers",
)

#: 动态导入、静态分析可能漏掉的包，显式全收（口径同 spec 的 collect_submodules）。
INCLUDE_PACKAGES = ("functions", "utils", "core", "desktop")

#: 数据目录（spec 的 datas 同口径）：源=目标（相对产物根）。
DATA_DIRS = (
    ("static", "static"),                  # guji.yaml + YOLO 权重 static/weights/
    ("docs/functions", "docs/functions"),  # guji help 的 .md 手册
    ("desktop/static", "desktop/static"),  # GUI 图标 / 流程模板
)


def ensure_nuitka_toolchain(project_root: Path) -> None:
    """往当前（yolobuild）环境补齐 Nuitka 工具链，缺什么装什么。

    - nuitka：编译器本体；
    - patchelf：Linux standalone 必备（PyPI 版自带二进制，免 apt）；
    - ccache：可选，只提示不安装（对首编无用、对重编提速明显）。
    """
    probe = subprocess.run(
        [sys.executable, "-c", "import nuitka"],
        capture_output=True,
    )
    if probe.returncode != 0:
        print("安装 Nuitka ...")
        packages = ["nuitka"]
        if sys.platform != "win32":
            packages.append("patchelf")
        subprocess.run(
            [
                sys.executable, "-m", "pip", "install", "--index-url",
                PIP_INDEX_URL, *packages,
            ],
            check=True,
            cwd=str(project_root),
        )
    if sys.platform != "win32" and shutil.which("ccache") is None:
        print("ℹ️ 未安装 ccache：首编不受影响，重编会慢很多（apt install ccache 可解）")


def build_nuitka_command(project_root: Path, icon: Path | None) -> tuple[list[str], Path]:
    """拼 Nuitka 命令行。参数口径与 guji.spec 一一对齐，注释里标了对应关系。"""
    output_dir = project_root / "build" / f"nuitka_{time.strftime('%Y%m%d_%H%M%S')}"
    cmd = [
        sys.executable, "-m", "nuitka",
        "--standalone",
        # 单入口（见模块 docstring「单入口编译」）
        f"--main={ENTRY_FILE}",
        # PySide6 插件：自动只收用到的 Qt 库/插件（PyInstaller 方案靠 prune 兜底）
        "--enable-plugin=pyside6",
        # conda 的 python 无静态 libpython，禁用静态链接（产物多带 libpython.so）
        "--static-libpython=no",
        "--assume-yes-for-downloads",
        f"--output-dir={output_dir}",
        # 产物二进制叫 guji（.bin/.exe 后缀由平台决定），复制成 GUI 名即可
        "--output-filename=guji",
    ]
    if icon is not None and Path(icon).is_file():
        cmd.append(f"--windows-icon-from-ico={icon}")
    for package in INCLUDE_PACKAGES:
        cmd.append(f"--include-package={package}")
    for source, dest in DATA_DIRS:
        cmd.append(f"--include-data-dir={source}={dest}")
    for exclude in NUITKA_EXCLUDES:
        cmd.append(f"--nofollow-import-to={exclude}")
    return cmd, output_dir


def copy_openjpeg(dist_dir: Path) -> None:
    """把 opj_decompress（JPX 快速缩略图解码器）带进产物（spec 的 _collect_openjpeg
    同口径）。缺了也能跑：运行期自动回落 MuPDF，缩略图慢 4~5 倍，只警告。"""
    exe = shutil.which("opj_decompress")
    if not exe:
        for guess in (
            Path(sys.prefix) / "Library" / "bin",
            Path(sys.executable).parent,
        ):
            for name in ("opj_decompress.exe", "opj_decompress"):
                if (guess / name).is_file():
                    exe = str(guess / name)
                    break
            if exe:
                break
    if not exe:
        print("⚠️ 没找到 opj_decompress，产物将退回 MuPDF 渲染（conda install -c conda-forge openjpeg）")
        return
    source = Path(exe)
    shutil.copy2(source, dist_dir / source.name)
    # Windows 上它动态链接 openjp2 dll，必须同目录；Linux 的 libopenjp2 由
    # 系统或 conda lib 提供，找不到只影响速度、不影响可用性。
    for lib in sorted(source.parent.glob("openjp2*")):
        if lib.is_file():
            shutil.copy2(lib, dist_dir / lib.name)
    print(f"✅ 带上 OpenJPEG 解码器：{source.name}")


def assemble_dist(project_root: Path, output_dir: Path) -> Path:
    """把 Nuitka 产物整理成 dist/guji/（PyInstaller 同形态）。

    Nuitka 输出 ``<output-dir>/nuitka_entry.dist/``：目录整体挪到 ``dist/guji``，
    二进制复制成 CLI / GUI 两个名字（路由按文件名，见 nuitka_entry.py）。
    """
    dist_candidates = list(output_dir.glob("*.dist"))
    if not dist_candidates:
        raise RuntimeError(f"Nuitka 未产出 .dist 目录: {output_dir}")
    built = dist_candidates[0]

    project_dist = project_root / "dist"
    project_dist.mkdir(exist_ok=True)
    final = project_dist / "guji"
    remove_tree(final, label="旧 dist/guji（Nuitka 方案占位）")
    built.rename(final)

    # 二进制：--output-filename=guji → guji.bin（Linux）/ guji.exe（Windows）；
    # 后缀与名字随 Nuitka 版本可能微调，做两级兜底后再改名/复制。
    suffix = ".exe" if sys.platform == "win32" else ".bin"
    binary = final / f"guji{suffix}"
    if not binary.is_file():
        binary = final / CLI_EXE
    if not binary.is_file():
        raise RuntimeError(f"未找到主二进制（guji{suffix} 或 {CLI_EXE}）")
    cli_exe = final / CLI_EXE
    if binary != cli_exe:
        binary.rename(cli_exe)
    shutil.copy2(cli_exe, final / GUI_EXE)
    return final


def main() -> int:
    project_root = Path(__file__).resolve().parent
    ensure_build_environment(project_root)

    print(f"项目版本: {VERSION}")
    print(f"方案: Nuitka standalone（PyInstaller 方案见 build.py）\n")

    icon = prepare_icon(project_root)

    ensure_nuitka_toolchain(project_root)

    cmd, output_dir = build_nuitka_command(project_root, icon)
    print(f"工作目录: {project_root}")
    print(f"命令: {' '.join(cmd)}")
    print("（Nuitka 全量首编约 30~90 分钟；重编有 ccache 会快很多）\n")

    t0 = time.monotonic()
    result = subprocess.run(cmd, cwd=str(project_root))
    elapsed(t0, "Nuitka 编译")
    if result.returncode != 0:
        print("\n❌ Nuitka 编译失败，请检查上方日志")
        return 1

    dist_dir = assemble_dist(project_root, output_dir)
    copy_openjpeg(dist_dir)

    steps = [
        ("校验产物", lambda: verify_outputs(dist_dir)),
        ("体积瘦身", lambda: prune_bloat(dist_dir)),
    ]
    if sys.platform == "win32":
        # iss 的 Source 是 recursesubdirs 整目录收，与 PyInstaller/Nuitka 布局
        # 无关，安装包照常可出（WSL 代理打包仍走 build.py，见 docstring）。
        wizard_images = prepare_wizard_small_images(project_root)
        steps += [
            ("打绿色版 zip", lambda: pack_portable_zip(project_root, dist_dir)),
            ("生成安装包", lambda: build_installer(project_root, icon, wizard_images)),
        ]
    else:
        steps += [
            ("打绿色版 tar.gz", lambda: pack_tarball(project_root, dist_dir)),
            ("打 Debian 包", lambda: build_deb_package(project_root, dist_dir)),
            ("中文字体提示", lambda: print_font_hint()),
        ]

    for label, fn in steps:
        mark = time.monotonic()
        print(f"\n▶ {label} ...")
        fn()
        elapsed(mark, label)

    print(f"\n✅ Nuitka 打包完成: dist/guji/（平台 {_platform_tag()}，版本 {VERSION}）")
    if os.environ.get("GUJI_KEEP_NUITKA_BUILD") != "1":
        remove_tree(output_dir, label="Nuitka 中间构建目录")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
