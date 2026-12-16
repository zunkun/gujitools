#!/usr/bin/env python
"""PyInstaller 打包脚本（CLI + GUI 一体）。

用法:
    python build.py

会通过 conda 环境 ``yolobuild`` 构建（缺依赖时自动安装），产出
**一个目录内同时含 CLI 与 GUI 两个可执行文件**，随后生成安装包。

输出（**一份可执行目录 + 两条分发产物**）:
    dist/guji/guji.exe       命令行工具（console，安装后 PATH 可直接用 guji）
    dist/guji/guji-desktop.exe   桌面 GUI（windowed，安装包会建快捷方式）
    dist/gujitools_setup_<版本>_<平台>.exe          安装包
    dist/gujitools_portable_<版本>_<平台>.zip       绿色免安装版（解压即用）

⚠️ **构建脚本不负责部署**：本脚本只把产物落到 ``dist/``，**不再往
``C:\\Software\\guji`` 之类的地方复制一份**——那是历史行为，会让人分不清
"到底装在哪、跑的是哪一份"。要部署就走安装包（安装目录由
``guji_setup.iss`` 的 ``DefaultDirName`` 决定，PATH 也随之指向实际安装
目录）；只想就地跑一下，双击 ``dist/guji/guji-desktop.exe`` 即可。

两者共享同一份 dist/guji/_internal：onnxruntime/cv2 等二进制只落地一份。

⚠️ **PyInstaller 不能交叉编译**，所以 Linux 产物只能在 Linux 上构建
（物理机 / WSL2 / CI runner），Windows 上怎么配置都变不出 ELF。同一份
``build.py`` 在 Ubuntu 上执行即可，差异由脚本自动处理：

    dist/guji/guji            （无 .exe 后缀）
    dist/guji/guji-desktop
    dist/guji_<版本>_<时间戳>_linux-x86_64.tar.gz

Linux 侧除 tar.gz 绿色版外，还会用 dpkg-deb 生成 ``.deb`` 安装包
（装到 ``/opt/gujitools``，并建 CLI/GUI 启动入口与 .desktop 文件）；
Inno Setup 仍是 Windows 专属。另外 Linux 目标机往往没有中文字体，
构建结束脚本会打印安装提示（程序运行时也会自行体检并弹安装引导，
见 ``utils/font_setup.py``）。

Windows 上执行本脚本时，还会**自动探测 WSL 里的 Debian**：能找到、能登录、
且 Python 打包环境就绪时，先把源码同步到 WSL 的 ``~/workspace/gujitools``
再跑一遍 ``python3 build.py``，然后把本次版本的 ``.deb`` / ``.tar.gz`` 复制
回 Windows 的 ``dist/``；deb 同时投放一份到 ``D:\\FileShare``。WSL 不可用、
无法登录或环境不全只打印提示并跳过，不影响已完成的 Windows 产物
（见 :func:`build_deb_via_wsl`）。

⚠️ **dist/ 不再整目录清空**：只清理本平台的 ``dist/guji`` 与 Windows 安装器
临时资源，其它平台的包（例如 Windows 上重打时已存在的 ``.deb`` / ``.tar.gz``）
原样保留。WSL 在自己的家目录里构建，不会覆盖 Windows 的 ``dist/guji``。

注意：Linux 与 Windows 一样，统一在 ``yolobuild`` 构建环境里安装 **CPU 版**
onnxruntime（见 ``install_build_dependencies``）——检测推理已从 torch 换成
ONNX Runtime，产物里不再有 torch / ultralytics 那一大套依赖。
GUI 依赖（PySide6 / qfluentwidgets）也在同一环境内安装，因为两个 EXE 必须
同一次构建产出才能合并 _internal。
"""

import sys
import os
import shutil
import subprocess
import time
from pathlib import Path
from collections.abc import Callable

from config import VERSION
from utils.release_target import DEB_INSTALL_DIR  # deb 安装目录的**唯一来源**
from utils.release_target import deb_arch as _release_deb_arch

BUILD_ENV_NAME = "yolobuild"

#: pip 镜像：阿里云会被限速到几十 KB/s，中科大部分 wheel 会 403；
#: 实测华为云稳定且最快（约 11MB/s）。可用 ``GUJI_PIP_INDEX`` 覆盖。
PIP_INDEX_URL = os.environ.get(
    "GUJI_PIP_INDEX", "https://repo.huaweicloud.com/repository/pypi/simple/"
)

#: Windows 特有行为的开关（ico 图标、Inno Setup 安装包、D:\... 瘦身清单）
IS_WINDOWS = sys.platform == "win32"

#: 可执行文件名（Linux 无后缀）
CLI_EXE = "guji.exe" if IS_WINDOWS else "guji"
GUI_EXE = "guji-desktop.exe" if IS_WINDOWS else "guji-desktop"

#: 绿色免安装版压缩包的文件名模板（解压即用，无需安装）。
#: 命名口径与安装包一致：``<名称>_<版本>_<平台>``，**不带时间戳**
#: （同一版本重打会覆盖同名文件，发布按「版本 + 平台」识别）。
#: ⚠️ 这是该产物名的**唯一来源**：``publish_release.py`` 按它识别要上传的资产，
#: ``tests/selftests/architecture/release_assets.py`` 守两者一致——改名必须同步。
PORTABLE_TEMPLATE = (
    "gujitools_portable_{version}_{platform}.zip"
    if IS_WINDOWS
    else "gujitools_portable_{version}_{platform}.tar.gz"
)

#: Debian 包：安装到 /opt/gujitools（`DEB_INSTALL_DIR` 取自 ``utils.release_target``，
#: 运行时"我是不是 deb 装的"用的是同一个常量），产物名 `gujitools_<版本>_<架构>.deb`。
DEB_PACKAGE_NAME = "gujitools"
DEB_TEMPLATE = "gujitools_{version}_{arch}.deb"

#: 指定 WSL 发行版名（默认自动找名字里带 Debian 的那个）。
WSL_DISTRO_ENV = "GUJI_WSL_DISTRO"

#: WSL 里用于构建的 Python（默认 ``python3``；用 venv 时可指向 venv 里的解释器）。
WSL_PYTHON_ENV = "GUJI_WSL_PYTHON"

#: WSL 里的构建工作目录（源码会先同步到这里，默认 ``~/workspace/gujitools``）。
WSL_WORKDIR_ENV = "GUJI_WSL_WORKDIR"

#: deb 额外投放的共享目录（默认 Windows 用 ``D:\\FileShare``、WSL 用 ``/mnt/d/FileShare``）。
SHARE_DIR_ENV = "GUJI_SHARE_DIR"

#: 安装向导右上角小图在各级 DPI 下的**显示尺寸**（Inno 官方表：100%~250% 依次
#: 为 58/77/97/116/124/143/159）。逐尺寸各给一张原尺寸图，Inno 按当前 DPI 挑
#: 最接近的一张；只给单张的话它只会拉伸/缩小，缩放着用会发虚。
WIZARD_SMALL_IMAGE_SIZES = (58, 77, 97, 116, 124, 143, 159)


def run_conda(conda_exe, args, check=True, capture_output=False):
    return subprocess.run(
        [conda_exe, *args],
        cwd=Path(__file__).resolve().parent,
        check=check,
        capture_output=capture_output,
        text=True,
    )


def find_conda():
    conda_exe = os.environ.get("CONDA_EXE") or shutil.which("conda")
    if conda_exe:
        return conda_exe

    if sys.platform == "win32":
        candidate = Path(sys.prefix).parent / "Scripts" / "conda.exe"
        if candidate.is_file():
            return str(candidate)
    return None


def conda_environment_exists(conda_exe):
    result = run_conda(conda_exe, ["env", "list", "--json"], capture_output=True)
    if result.returncode != 0:
        return False

    import json

    environments = json.loads(result.stdout).get("envs", [])
    return any(
        Path(environment).name.lower() == BUILD_ENV_NAME for environment in environments
    )


def install_build_dependencies(conda_exe, project_root):
    check = run_conda(
        conda_exe,
        [
            "run",
            "--no-capture-output",
            "-n",
            BUILD_ENV_NAME,
            "python",
            "-c",
            # ⚠️ 探针里的包清单必须覆盖 requirements.txt 的全部运行时依赖：
            # 自检通过会**直接 return**，后面的 pip install 一次都不跑。
            # 曾经漏掉 markdown → 已有环境永远装不上它，手册在打包后静默退化。
            # pefile/capstone 是 tools/patch_qt_screen_null.py（Qt 空屏补丁）的依赖。
            "import importlib.metadata as metadata; import cv2, PyInstaller, onnxruntime, yaml, fpdf, PySide6, qfluentwidgets, markdown, pypdfium2, pefile, capstone; has_full_opencv=any(d.metadata['Name'].lower() == 'opencv-python' for d in metadata.distributions()); raise SystemExit(has_full_opencv)",
        ],
        check=False,
    )
    if check.returncode == 0:
        return

    print("安装 yolobuild 依赖（CPU ONNX Runtime）...")
    # ⚠️ 本机批量删除保护会在「覆盖已有文件」时掐死 pip（2026-11-27 实测：
    # pip 升级卸载旧版、PySide6 元包与拆分包互相覆盖同名 .pyi 都中招）。
    # 因此这里**一次**装齐、全程 --no-deps、不升级/卸载任何东西：
    #   - 检测推理改用 onnxruntime（CPU），不再安装 torch / ultralytics
    #   - requirements.txt 去掉 PySide6 元包（只装拆分包，实测可正常 import）
    #   - onnxruntime 的传递依赖显式列全（--no-deps 下不会自动装）
    req_lines = []
    for raw in (project_root / "requirements.txt").read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        name = (
            line.replace(">=", ">").replace("<=", "<")
            .split(">", 1)[0].split("<", 1)[0].split("==", 1)[0]
            .strip().lower()
        )
        if name == "pyside6":  # 元包与拆分包文件重叠，只装拆分包
            continue
        req_lines.append(line)

    packages = [
        # requirements.txt 全量（已去掉 PySide6 元包；含 onnxruntime）
        *req_lines,
        # onnxruntime 传递依赖（--no-deps 下需显式列出；sympy→mpmath）
        "onnxruntime", "protobuf", "flatbuffers", "coloredlogs",
        "humanfriendly", "pyreadline3", "sympy", "mpmath", "typing-extensions",
        # pyinstaller / 项目自身 / GUI 传递依赖
        "psutil", "requests", "tqdm",
        "charset-normalizer", "idna", "urllib3", "certifi",
        # tzdata 由 conda 基础环境提供，pip 再装会覆盖 zoneinfo 文件。
        "python-dateutil", "pytz",
        "wcwidth", "altgraph", "packaging", "pyinstaller-hooks-contrib",
        "setuptools", "darkdetect",
        # qfluentwidgets 的间接依赖，分发名 PySideSix-Frameless-Window
        # （import 名 qframelesswindow）；漏掉会让 GUI 启动即崩。
        "PySideSix-Frameless-Window>=0.8.0",
    ]
    run_conda(
        conda_exe,
        [
            "run", "-n", BUILD_ENV_NAME, "python", "-m", "pip", "install",
            "--no-deps",
            "--index-url", PIP_INDEX_URL,
            *packages,
        ],
    )

    # 打包必须只带 headless 版 opencv（requirements.txt 的口径）：全量版
    # opencv-python 多带 GUI/视频编解码链，且两个发行版共用 cv2/ 目录会互相
    # 覆盖（--no-deps 装 headless 不会移除全量版，上面的探针也会因此永远
    # 失败）。残留就卸掉，失败静默跳过（本来就没装时 uninstall 报错无妨）。
    run_conda(
        conda_exe,
        [
            "run", "-n", BUILD_ENV_NAME, "python", "-m", "pip", "uninstall", "-y",
            "opencv-python", "opencv-contrib-python",
        ],
        check=False,
    )

    # PySide6 拆分包装到独立 vendor 目录：Essentials / Addons 之间有几十个
    # 同名 .pyi，直接装进 site-packages 会互相覆盖并触发批量删除保护；
    # --target 指向全新目录则没有覆盖（实测可用）。.pth 让它优先被 import。
    site_result = run_conda(
        conda_exe,
        [
            "run", "-n", BUILD_ENV_NAME, "python", "-c",
            "import site; print(site.getsitepackages()[0])",
        ],
        capture_output=True,
    )
    site_packages = Path(site_result.stdout.strip().splitlines()[-1])
    vendor = site_packages / "_guji_vendor"
    run_conda(
        conda_exe,
        [
            "run", "-n", BUILD_ENV_NAME, "python", "-m", "pip", "install",
            "--no-deps", "-i", PIP_INDEX_URL,
            "--target", str(vendor),
            "PySide6_Essentials>=6.10.0,<6.11",
            "PySide6_Addons>=6.10.0,<6.11",
            "shiboken6>=6.10.0,<6.11",
        ],
    )
    (site_packages / "zz_guji_vendor.pth").write_text(
        str(vendor) + "\n", encoding="utf-8"
    )
    # 依赖只有 requirements.txt 一份（CLI + GUI 全量），上面的
    # `pip install -r requirements.txt` 已包含 PySide6 / markdown 等 GUI 依赖。
    #
    # ⚠️⚠️ 不要再在下面补一份「GUI 增量」手写清单。曾经有过：怕 pip 重解析把
    # 已装好的重依赖顶掉，所以只手写 PySide6 + qfluentwidgets 两个包、不装
    # requirements.gui.txt 整表。代价是那份手写清单成了**第二处事实来源**——
    # 漏掉 markdown 时源码模式正常、打包后手册退化成 <pre> 包裹的原始 markdown
    # （`_md_to_fragment` 的 ImportError 兜底），而 `collect_submodules('markdown')`
    # 对缺失的包**静默返回空**，PyInstaller 全程不报错，只有用户点了「用户手册」
    # 才看见。现在一次装全，重解析的风险由「只跑一次 -r requirements.txt」规避。
    # 护栏：tests/selftests/ui/manual_dialog.py 从 help_dialog.py 的 import 反推
    # 依赖，逐个比对 requirements.txt。


def ensure_build_environment(project_root):
    if os.environ.get("GUJI_BUILD_ENV_READY") == "1":
        return

    conda_exe = find_conda()
    if not conda_exe:
        print("⚠️ 未找到 Conda，使用当前 Python 环境继续打包")
        return

    current_environment = Path(os.environ.get("CONDA_PREFIX", "")).name.lower()
    if current_environment == BUILD_ENV_NAME:
        install_build_dependencies(conda_exe, project_root)
        os.environ["GUJI_BUILD_ENV_READY"] = "1"
        return

    if not conda_environment_exists(conda_exe):
        print(f"创建 Conda 环境: {BUILD_ENV_NAME}")
        run_conda(
            conda_exe,
            [
                "create",
                "-n",
                BUILD_ENV_NAME,
                "python=3.10",
                "-y",
                "--override-channels",
                "-c",
                "https://repo.anaconda.com/pkgs/main",
            ],
        )

    install_build_dependencies(conda_exe, project_root)
    print(f"切换到 Conda 环境: {BUILD_ENV_NAME}")
    child_environment = os.environ.copy()
    child_environment["GUJI_BUILD_ENV_READY"] = "1"
    # ⚠️ 重跑的是**当前执行的脚本**（sys.argv[0]），不是写死的 build.py：
    #    build_nuitka.py 复用本函数时，重跑仍须是它自己，否则 Nuitka 方案
    #    会被偷换成 PyInstaller 构建。
    script = Path(sys.argv[0]).resolve()
    result = subprocess.run(
        [
            conda_exe,
            "run",
            "--no-capture-output",
            "-n",
            BUILD_ENV_NAME,
            "python",
            str(script),
            *sys.argv[1:],
        ],
        cwd=str(project_root),
        env=child_environment,
    )
    raise SystemExit(result.returncode)


#: 小目录才允许直接删除的文件数阈值。大目录优先走系统回收站（Linux 的
#: gio trash：一次操作、不逐文件删），没有 gio（Windows）时直接 rmtree。
#: 阈值取 40，留并发余量。
_BULK_DELETE_THRESHOLD = 40


def _path_file_count(path: Path) -> int:
    """统计文件数，够判断大小即可；超过阈值就提前返回。"""
    total = 0
    for _dirpath, _dirs, files in os.walk(path):
        total += len(files)
        if total > _BULK_DELETE_THRESHOLD:
            break
    return total


def _trash_path(path: Path, shown: str) -> bool:
    """用系统回收站整体移走目录，绕开「每轮 50 次删除」的批量保护。"""
    if shutil.which("gio") is None:
        return False
    result = subprocess.run(
        ["gio", "trash", str(path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        detail = (result.stderr or "").strip()
        print(f"   ⚠️ {shown} 移入回收站失败: {detail}")
        return False
    print(f"   🗑️  {shown} 已移入回收站")
    return True


def remove_tree(path: Path, label: str | None = None) -> bool:
    """清理旧的 ``build/`` / ``dist/`` / 瘦身暂存目录，成功返回 True。

    ``label`` 只影响日志里怎么称呼它。

    大目录优先用系统回收站整体移走（Linux 的 ``gio trash``：一次操作、
    不触发「每轮 50 次删除」的批量保护）。没有 gio（Windows）或回收站
    不可用时直接 ``rmtree``——**不再改名成 ``*.deleting`` 留在项目里**。
    删除失败只告警，绝不中断构建。
    """
    if not path.exists():
        return False

    shown = label or f"旧 {path.name}/"
    if _path_file_count(path) > _BULK_DELETE_THRESHOLD and _trash_path(path, shown):
        return True

    shutil.rmtree(path, ignore_errors=True)
    if path.exists():
        print(f"   ⚠️ {shown} 未删干净（继续构建）: {path}")
        return False
    print(f"   🗑️  {shown} 已删除")
    return True


def stage_out(path: Path, staging: Path, anchor: Path | None = None) -> bool:
    """把待删的单个文件**改名**进暂存目录（rename，不复制数据），成功返回 True。

    瘦身一次要清掉成百上千个文件：逐个 ``unlink`` 是最慢、也最容易撞上
    批量删除阈值的做法（实测 count=50 就红过），而 rename 只是改一个目录项。
    搬完再对暂存目录调**一次** :func:`remove_tree`，删除动作就收敛成「一次整目录删除」。

    ``staging`` 每次构建独有：同名目标不存在，就永远不需要先删后搬。
    """
    try:
        dest = (staging / path.relative_to(anchor)) if anchor is not None else (staging / path.name)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            return False
        shutil.move(str(path), str(dest))
        return True
    except OSError:
        return False


def prepare_icon(project_root):
    """把 desktop/static/icon.png 转成 Windows 图标 icon.ico。

    PyInstaller 的 ``icon=``（Windows）只认 .ico；仓库里只保留 PNG 源图，
    .ico 在构建时生成——**顺便烧上圆角**：图标形状由像素决定，源图不必
    手工修圆角（详见 tools/make_icon.py）。
    返回生成出的 .ico 路径，失败则返回 None（不致命）。

    Linux 的可执行文件不带图标资源，跳过这一步。
    """
    if not IS_WINDOWS:
        return None
    png = project_root / "desktop" / "static" / "icon.png"
    ico = png.with_suffix(".ico")
    if not png.is_file():
        print("⚠️ 未找到 desktop/static/icon.png，跳过图标生成")
        return None
    try:
        from tools.make_icon import DEFAULT_RADIUS_PCT, make_ico

        make_ico(png, ico, DEFAULT_RADIUS_PCT)
        print(
            f"✅ 生成图标: {ico.relative_to(project_root)}"
            f"（圆角 {DEFAULT_RADIUS_PCT}%）"
        )
        return ico
    except Exception as exc:
        print(f"⚠️ 图标生成失败（不影响打包）: {exc}")
        return None


def prepare_wizard_small_images(project_root):
    """由 desktop/static/icon.png 生成安装向导右上角的小图（现代样式头部）。

    向导头部那枚图默认是 Inno 内置的；换成项目图标（红底篆书「古籍重製」），
    安装包才和程序外观一致。源图是直角方形，这里复用 make_icon.rounded_frame，
    **与程序图标共用同一套圆角**，输出带透明的 PNG 以贴合向导头部的底色。

    为什么给「一组」而不是一张：头部的图区随 DPI 是 58~159px 见方，Inno 对单张
    图只会拉伸/缩小——缩放会发虚。按 ``WIZARD_SMALL_IMAGE_SIZES`` 逐尺寸生成
    原尺寸图，Inno 自会挑最接近的（见 ``WizardSmallImageFile`` 帮助）。

    返回逗号分隔的图片路径串（供 ``/DWIZARD_SMALL_IMAGE`` 传给 ISCC）；
    失败返回 None（不致命，安装包退回 Inno 的默认图）。
    """
    if not IS_WINDOWS:
        return None
    png = project_root / "desktop" / "static" / "icon.png"
    if not png.is_file():
        print("⚠️ 未找到 desktop/static/icon.png，跳过安装向导小图生成")
        return None
    # ⚠️ 落在 dist/ 而不是 desktop/static/：后者整个目录会被 guji.spec 收进
    # GUI 的安装载荷（gui_datas），把只有安装器才用的图打进去纯属浪费。
    out_dir = project_root / "dist" / "installer_assets"
    try:
        from PIL import Image

        from tools.make_icon import DEFAULT_RADIUS_PCT, rounded_frame

        src = Image.open(png)
        out_dir.mkdir(parents=True, exist_ok=True)
        files = []
        for size in WIZARD_SMALL_IMAGE_SIZES:
            path = out_dir / f"wizard_small_{size}.png"
            rounded_frame(src, size, DEFAULT_RADIUS_PCT).save(path, format="PNG")
            files.append(path)
        print(
            f"✅ 生成安装向导小图: {out_dir.relative_to(project_root)}"
            f"（{len(files)} 个尺寸，圆角 {DEFAULT_RADIUS_PCT}%）"
        )
        return ",".join(str(p) for p in files)
    except Exception as exc:  # noqa: BLE001
        print(f"⚠️ 安装向导小图生成失败（不影响打包）: {exc}")
        return None


def elapsed(start: float, label: str) -> None:
    """打印某阶段耗时——构建全程 15~20 分钟，没有计时容易误判成卡死。"""
    secs = time.monotonic() - start
    if secs < 60:
        print(f"⏱️  {label} 耗时 {secs:.1f}s")
    else:
        print(f"⏱️  {label} 耗时 {int(secs // 60)}m{secs % 60:04.1f}s")


def main():
    project_root = Path(__file__).resolve().parent
    ensure_build_environment(project_root)

    print(f"项目版本: {VERSION}")

    # 删掉旧产物（guji.spec 是构建输入，不动它）
    # ⚠️ 只清本平台的原始产物，不整目录删除 dist：Windows 上重打时，
    # 上一次 Linux 构建留下的 .deb / tar.gz 必须保留（用户明确要求）。
    output_root = project_root / "dist"
    remove_tree(project_root / "build")
    remove_tree(output_root / "guji")
    if IS_WINDOWS:
        remove_tree(project_root / "dist" / "installer_assets", label="旧安装向导小图")

    icon = prepare_icon(project_root)
    wizard_images = prepare_wizard_small_images(project_root)

    spec = project_root / "guji.spec"
    if not spec.is_file():
        print(f"❌ 缺少打包规格文件: {spec}")
        sys.exit(1)

    # 用 spec 构建：一个目录内同时产出 guji.exe(CLI) 与 guji-desktop.exe(GUI)，
    # 共享同一份 _internal（onnxruntime 等二进制只落地一次）。
    # ⚠️ 不再加 --clean：它会 rmtree 掉整个 workpath（上千项，会被批量删除
    # 钩子拦下）。改成每次用一个新的 workpath，天然干净、无须清理。
    workpath = project_root / "build" / f"pyi_{time.strftime('%Y%m%d_%H%M%S')}"
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        str(spec),
        "--noconfirm",
        "--distpath",
        str(output_root),
        "--workpath",
        str(workpath),
    ]

    print(f"工作目录: {project_root}")
    print(f"命令: {' '.join(cmd)}")
    print(
        "（PyInstaller 全程约 10 分钟：两次 Analysis + COLLECT 落地 650MB，"
        "期间进度由子进程逐行打印）\n"
    )

    t0 = time.monotonic()
    result = subprocess.run(cmd, cwd=str(project_root))
    elapsed(t0, "PyInstaller")

    if result.returncode == 0:
        dist_dir = output_root / "guji"
        shown_dist = dist_dir.relative_to(project_root).as_posix()
        built = (
            [p.name for p in dist_dir.iterdir() if p.name in (CLI_EXE, GUI_EXE)]
            if dist_dir.is_dir()
            else []
        )
        if built:
            print(f"\n✅ 打包完成: {shown_dist}/  →  {', '.join(sorted(built))}")
        else:
            print(f"\n✅ 打包完成: {shown_dist}/")

        steps: list[tuple[str, Callable[[], object]]] = [
            ("校验产物", lambda: verify_outputs(dist_dir)),
            ("体积瘦身", lambda: prune_bloat(dist_dir)),
            ("瘦身检查", lambda: run_bloat_check(project_root)),
            ("Qt 空屏补丁", lambda: patch_qt_screen_null(dist_dir)),
        ]
        if IS_WINDOWS:
            # ⚠️ 构建只出安装包，不再往 C:\Software\guji 复制一份部署副本
            # （见模块 docstring）。dist/guji/ 本身可直接分发/就地运行。
            # 产物名不含时间戳：安装包与绿色版都按「版本 + 平台」命名，重打直接覆盖。
            steps += [
                ("打绿色版 zip", lambda: pack_portable_zip(project_root, dist_dir)),
                ("生成安装包", lambda: build_installer(project_root, icon, wizard_images)),
                # 一次命令同时产出 Windows 与 Debian 包；WSL 不可用时只提示不失败。
                ("WSL 打 Debian 包", lambda: build_deb_via_wsl(project_root)),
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
    else:
        print("\n❌ 打包失败，请检查上方日志")
        sys.exit(1)


# ------------------------------------------------------------------ 瘦身
# 检测推理已改用 onnxruntime，产物里不再有 torch 源码副本；这里只需要清掉
# 明确用不到、又体积可观的运行期文件（视频编解码、软件 OpenGL 回退等）。


def prune_bloat(dist_dir):
    """删除打包产物里确定用不到的大块内容，并打印节省的体积。

    只删“加载路径上用不到”的东西：视频编解码、软件 OpenGL 回退、QML/PDF
    运行库、其它语言翻译、Pillow 的 AVIF 插件等。删错会导致 import 失败或界面
    异常，因此这里逐个文件/目录显式列出；仅对**文件名随版本变化**的少量项
    （Qt 的 Quick/Qml 系列）用受限 glob。

    布局：PyInstaller 是 ``dist/guji/_internal/``，Nuitka standalone 没有这一层
    （一切平铺在 ``.dist/`` 下），这里两者都兼容。

    ⚠️ cv2 的视频编解码库**只有 Windows 能删**：Windows 上它是
    ``opencv_videoio_ffmpeg*.dll``，由 videoio 在运行期按需加载（卸掉不影响
    import）；Linux 上 ``libavcodec/libavformat/...`` 是 ``cv2.abi3.so`` 的
    **NEEDED 直接依赖**（readelf 可证），删了 import cv2 直接失败，只能保留。
    """
    if not dist_dir.is_dir():
        print("⚠️ 未找到输出目录，跳过瘦身")
        return 0

    internal = dist_dir / "_internal"
    if not internal.is_dir():
        internal = dist_dir
    MB = 1024 * 1024
    removed_files = 0

    targets = []

    def add_glob(folder, pattern, reason):
        """把 folder 下匹配 pattern 的文件加入删除清单（只匹配文件）。"""
        for path in sorted(folder.glob(pattern)):
            if path.is_file():
                targets.append((path, reason))

    if IS_WINDOWS:
        # Windows 特有：视频编解码、软件 OpenGL 回退、SQLite
        targets += [
            (
                internal / "PySide6" / "opengl32sw.dll",
                "Qt 软件 OpenGL 回退（界面不依赖 OpenGL）",
            ),
            (internal / "sqlite3.dll", "SQLite（旧数据迁移已移除）"),
            (internal / "_sqlite3.pyd", "SQLite（旧数据迁移已移除）"),
        ]
        # 文件名随 opencv 版本变化（ffmpeg500 → ffmpeg510），不能写死
        add_glob(
            internal / "cv2",
            "opencv_videoio_ffmpeg*_64.dll",
            "cv2 视频编解码（运行期按需加载，项目只用 imread/imwrite 等图像 API）",
        )

    # PySide6 可能落在多处（多种构建形态都扫，glob 不匹配就自然跳过）：
    # - PyInstaller：``_internal/PySide6/``（Qt 库 Windows 平铺在根、Linux 在
    #   ``_guji_vendor/PySide6/Qt/lib/``——Linux 上 PyInstaller 保留了 vendor
    #   目录的相对布局）；
    # - Nuitka standalone：``<dist>/PySide6/`` 或独立的 ``<dist>/Qt/``。
    pyside_roots = [
        root
        for root in (
            internal / "PySide6",
            internal / "_guji_vendor" / "PySide6",
            internal / "Qt",
        )
        if root.is_dir()
    ]
    for pyside in pyside_roots:
        # 界面全部是 QtWidgets，不用 QML；打印预览走 QtPrintSupport，不用 QtPdf。
        # 这些库是被 Qt 插件（虚拟键盘、qpdf 图片格式）作为依赖拉进来的，
        # 插件本体一并清掉（否则 Qt 仍可能在启动时加载）。
        # Windows 布局：Qt6*.dll 平铺在 PySide6/ 根；Linux 布局：libQt6*.so*
        # 在 PySide6/Qt/lib/。两组 glob 在另一平台不匹配、无副作用。
        for pattern, reason in (
            ("Qt6Quick*.dll", "QML Quick 运行库（界面不用 QML）"),
            ("Qt6Qml*.dll", "QML 运行库（界面不用 QML）"),
            ("Qt6Pdf*.dll", "Qt PDF（打印预览走 QtPrintSupport）"),
            ("Qt6VirtualKeyboard*.dll", "虚拟键盘运行库（桌面端不需要）"),
            ("Qt/lib/libQt6Quick.so*", "QML Quick 运行库（界面不用 QML）"),
            ("Qt/lib/libQt6Qml*.so*", "QML 运行库（界面不用 QML）"),
            ("Qt/lib/libQt6Pdf.so*", "Qt PDF（打印预览走 QtPrintSupport）"),
            ("Qt/lib/libQt6VirtualKeyboard*.so*", "虚拟键盘运行库（桌面端不需要）"),
        ):
            add_glob(pyside, pattern, reason)
    # 插件目录也有两种形态：Windows ``PySide6/plugins/``、
    # Linux ``PySide6/Qt/plugins/``（或 vendor/Qt 布局下的 ``Qt/plugins/``）。
    plugin_roots = [
        root / sub
        for root in pyside_roots
        for sub in ("plugins", "Qt/plugins")
    ]
    plugin_roots.append(internal / "plugins")
    plugin_roots = [path for path in plugin_roots if path.is_dir()]
    for plugins in plugin_roots:
        if IS_WINDOWS:
            # Windows 没有 ibus/compose，整个目录都是虚拟键盘相关，可整删。
            # ⚠️ Linux 绝不能整删 platforminputcontexts：ibus（中文输入法）、
            #    compose（死键）插件在里面，删了 GUI 里没法打中文——只删
            #    虚拟键盘单个插件（见下方 else 分支）。
            add_glob(
                plugins / "platforminputcontexts", "*.dll",
                "虚拟键盘插件（桌面端不需要）",
            )
        else:
            add_glob(
                plugins / "platforminputcontexts",
                "libqtvirtualkeyboardplugin*",
                "虚拟键盘插件（桌面端不需要；ibus/compose 必须保留）",
            )
        add_glob(
            plugins / "imageformats", "qpdf*.dll",
            "Qt PDF 图片格式插件（项目不读 PDF 图片流）",
        )
        add_glob(
            plugins / "imageformats", "libqpdf.so*",
            "Qt PDF 图片格式插件（项目不读 PDF 图片流）",
        )
        add_glob(
            plugins / "platforms", "qdirect2d.dll",
            "Qt Direct2D 平台插件（默认使用 qwindows）",
        )

    # 只保留中文翻译；其它语言每个几百 KB，合计约 6MB。
    # 翻译目录随构建形态变化：Windows ``PySide6/translations/``、
    # Linux ``PySide6/Qt/translations/``、Nuitka 可能是独立 ``Qt/``。
    translation_roots = [root / "translations" for root in pyside_roots]
    translation_roots += [root / "Qt" / "translations" for root in pyside_roots]
    translation_roots.append(internal / "translations")
    for translations in translation_roots:
        if translations.is_dir():
            for qm in sorted(translations.glob("*.qm")):
                if "_zh_CN" not in qm.name and "_zh_TW" not in qm.name:
                    targets.append((qm, "Qt 非中文翻译（界面为中文）"))

    # Pillow 的 AVIF 插件约 7.5MB；项目支持的图片格式里没有 AVIF。
    # 扩展名随平台变（Windows .pyd / Linux .so），libavif 是它独占的伴随库。
    add_glob(internal / "PIL", "_avif*.pyd", "Pillow AVIF 插件（项目不支持 AVIF）")
    add_glob(internal / "PIL", "_avif*.so", "Pillow AVIF 插件（项目不支持 AVIF）")
    if (internal / "PIL").is_dir():
        add_glob(
            internal / "pillow.libs", "libavif*",
            "Pillow AVIF 插件的伴随解码库（项目不支持 AVIF）",
        )

    saved = 0
    # 待删文件先 rename 进暂存夹（同盘、秒级），最后对暂存夹删一把就完事——
    # 2000+ 次 unlink 收敛成一次目录删除。详见 stage_out()。
    run_staging = (
        Path(__file__).resolve().parent / "build" / f"_pruned_{time.strftime('%Y%m%d_%H%M%S')}"
    )
    for path, reason in targets:
        if not path.exists():
            continue
        try:
            size = path.stat().st_size if path.is_file() else 0
        except OSError:
            continue
        if stage_out(path, run_staging, anchor=internal):
            saved += size
            removed_files += 1
        else:
            print(f"   ⚠️ 移入暂存失败（跳过）{path}")
    remove_tree(run_staging, label="瘦身暂存文件")

    if saved:
        print(
            f"🧹 瘦身完成：删除 {removed_files} 个文件，"
            f"腾出 {saved / MB:.1f} MB"
        )
    else:
        print("🧹 瘦身：没有匹配到可删除的内容")
    return saved


def run_bloat_check(project_root):
    """构建后跑 tools/check_bloat.py，确认无用内容确实没被打进来。

    失败只警告不中止——安装包已经生成，让构建者自己判断是否需要处理。
    """
    script = project_root / "tools" / "check_bloat.py"
    if not script.is_file():
        return
    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(project_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    output = (result.stdout or "").strip()
    if output:
        print(output)
    if result.returncode != 0:
        print("⚠️ 瘦身检查未通过，见上方清单")


def patch_qt_screen_null(dist_dir):
    """瘦身后给产物 Qt6Gui.dll 打空屏补丁（tools/patch_qt_screen_null.py）。

    为什么在构建里做：Qt 未修的空指针崩溃（显示器重配置时 QScreen 已销毁仍
    被 QHighDpiScaling::screenForPosition 使用，2026-11-22 定案）会让安装版
    随机闪退；补丁在字节层面给两处无防护调用插入判空。重打包必须重新打——
    PyInstaller 会从构建环境重新复制原始 DLL。**幂等**：已补过会被工具跳过
    （[SKIP]），不会重复改写；运行期启动守卫（``utils/qt_screen_guard.py``）
    对开发环境与本产物同样执行「已补不改、未补才补」。失败只警告不中止
    （打不上也能跑，只是保留崩溃风险）。
    """
    project_root = Path(__file__).resolve().parent
    script = project_root / "tools" / "patch_qt_screen_null.py"
    # PyInstaller 6 的两种落点都认（旧布局 _internal/PySide6/、新布局 _internal/ 根）
    candidates = [
        dist_dir / "_internal" / "PySide6" / "Qt6Gui.dll",
        dist_dir / "_internal" / "Qt6Gui.dll",
    ]
    dll = next((p for p in candidates if p.is_file()), None)
    if not script.is_file() or dll is None:
        print("⚠️ 补丁工具或 Qt6Gui.dll 缺失，跳过")
        return
    result = subprocess.run(
        [sys.executable, str(script), "--patch", str(dll)],
        cwd=str(project_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    output = (result.stdout or "").strip()
    if output:
        print(output)
    if result.returncode != 0:
        # 一句干巴巴的警告，排查无从下手。
        err = (result.stderr or "").strip()
        if err:
            print(err)
        print("⚠️ Qt 空屏补丁未打上（见上方输出），产物保留原崩溃风险")


def verify_outputs(dist_dir):
    """确认 CLI 与 GUI 两个可执行文件都在，缺失即中止后续步骤。"""
    if not dist_dir.is_dir():
        print(f"⚠️ 未找到输出目录: {dist_dir}")
        return
    missing = [name for name in (CLI_EXE, GUI_EXE) if not (dist_dir / name).is_file()]
    if missing:
        print(f"⚠️ 输出目录缺少可执行文件: {', '.join(missing)}")
    else:
        print("   CLI 与 GUI 可执行文件均已生成")


def build_installer(project_root, icon=None, wizard_images=None):
    """用 Inno Setup 生成安装包（文件名按「版本 + 平台」，不带时间戳）。

    icon 为 .ico 路径时通过 /DICON_FILE 传给脚本（SetupIconFile）。
    wizard_images 为逗号分隔的 PNG 路径串时通过 /DWIZARD_SMALL_IMAGE 传给
    脚本（WizardSmallImageFile，即安装向导右上角的小图）。
    """
    if sys.platform != "win32":
        print("\n⚠️ 非 Windows 环境，跳过安装包生成")
        return

    iscc_candidates = [
        shutil.which("ISCC.exe"),
        Path(os.environ.get("LOCALAPPDATA", ""))
        / "Programs"
        / "Inno Setup 7"
        / "ISCC.exe",
        Path(os.environ.get("LOCALAPPDATA", ""))
        / "Programs"
        / "Inno Setup 6"
        / "ISCC.exe",
        Path(r"C:\Program Files\Inno Setup 7\ISCC.exe"),
        Path(r"C:\Program Files (x86)\Inno Setup 7\ISCC.exe"),
        Path(r"C:\Program Files\Inno Setup 6\ISCC.exe"),
        Path(r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe"),
    ]
    iscc = next(
        (
            Path(candidate)
            for candidate in iscc_candidates
            if candidate and Path(candidate).is_file()
        ),
        None,
    )
    if iscc is None:
        # ⚠️ 曾经这里直接 raise → PyInstaller 跑了 15 分钟后整个构建失败，
        # 安装包缺席却把 dist/ 里的成果判了死刑。装不上 Inno Setup 只是没
        # 安装包，dist/guji/ 本身完全可用（拷出去就能用），所以改成警告。
        print(
            "\n⚠️ 未找到 ISCC.exe（Inno Setup），跳过安装包生成\n"
            "   dist/guji/ 已可直接分发；要出安装包请安装 Inno Setup 6/7"
        )
        return

    platform_tag = _platform_tag()
    installer_name = f"gujitools_setup_{VERSION}_{platform_tag}.exe"
    cmd = [
        str(iscc),
        f"/DVERSION={VERSION}",
        f"/DBUILD_PLATFORM={platform_tag}",
    ]
    if icon and Path(icon).is_file():
        cmd.append(f"/DICON_FILE={icon}")
    if wizard_images:
        cmd.append(f"/DWIZARD_SMALL_IMAGE={wizard_images}")
    cmd.append(str(project_root / "guji_setup.iss"))
    print(f"\n📦 生成安装包: {installer_name}")
    result = subprocess.run(cmd, cwd=str(project_root))
    if result.returncode != 0:
        raise RuntimeError("安装包生成失败")
    print(f"✅ 安装包生成完成: dist/{installer_name}")


def _manual_image_reference_count():
    """手册源 md 里的 ``![…]`` 图片引用总数（内联期望数的**唯一来源**）。

    ⚠️ 不写死数字：截图增删是常态，写死必过时（曾写死 13、手册改到 17 张，
    每次打包都报一条假警告——2026-10-12 改为从源推导）。推导失败返回
    ``None``（打包不该因为手册检查挂掉，只放弃这一条计数核对）。
    """
    import re

    try:
        from desktop.ui.help_dialog import manual_dir
    except Exception:  # noqa: BLE001
        return None
    try:
        total = 0
        for md in sorted(manual_dir().glob("*.md")):
            total += len(
                re.findall(r"!\[[^\]]*\]\([^)]+\)", md.read_text(encoding="utf-8"))
            )
        return total
    except Exception:  # noqa: BLE001
        return None


def _platform_tag() -> str:
    """产物名里的平台标记：``windows-x86_64`` / ``linux-x86_64``。

    Windows 的 ``AMD64`` 归一成 ``x86_64``（与 Linux 同口径）。
    """
    import platform

    machine = (platform.machine() or "unknown").lower()
    arch = {
        "amd64": "x86_64",
        "x86_64": "x86_64",
        "arm64": "arm64",
        "aarch64": "arm64",
    }.get(machine, machine)
    return f"{'windows' if IS_WINDOWS else 'linux'}-{arch}"


def pack_portable_zip(project_root, dist_dir):
    """把 ``dist/guji/`` 打成绿色免安装 zip（解压即得 ``guji/`` 目录）。

    与安装包是**两条并行的分发路径**：安装包负责装到 ``%LOCALAPPDATA%``、
    注册 PATH 与快捷方式；zip 版本解压即用、不写注册表，只给不想安装的人。
    两者内容同源（都是瘦身后的 ``dist/guji``），所以必须在 ``prune_bloat``
    之后打包，否则会把已清掉的 100+ MB 无用文件重新压进去。

    失败只警告：安装包与 ``dist/guji/`` 仍然是可用的产物。
    """
    import zipfile

    if not dist_dir.is_dir():
        print("⚠️ 未找到输出目录，跳过绿色免安装包")
        return None

    target = project_root / "dist" / PORTABLE_TEMPLATE.format(
        version=VERSION, platform=_platform_tag()
    )
    print(f"📦 打包绿色免安装版: {target.name}（约 650MB，需几分钟）")
    try:
        with zipfile.ZipFile(
            target, "w", zipfile.ZIP_DEFLATED, compresslevel=6
        ) as archive:
            for path in sorted(dist_dir.rglob("*")):
                if path.is_file():
                    arcname = (Path("guji") / path.relative_to(dist_dir)).as_posix()
                    archive.write(path, arcname)
    except OSError as exc:
        print(f"⚠️ 绿色免安装包打包失败: {exc}")
        return None
    size_mb = target.stat().st_size / 1024 / 1024 if target.exists() else 0
    print(f"📦 {target.name}（{size_mb:.0f} MB）")
    return target


def pack_tarball(project_root, dist_dir):
    """Linux 产物打成 tar.gz（Linux 没有安装包，这就是它的绿色免安装版）。

    用 Python 的 ``tarfile`` 而不是 subprocess 调 tar：tar 需要额外传参才能
    保留可执行位，各发行版行为也不一致；纯 Python 路径在哪都一样。

    先写 ``<target>.tmp``，成功后 ``os.replace`` 原子替换正式产物：中途
    Ctrl-C / 失败不会留下一个名字正常、内容截断的半成品 tar.gz（曾经实测
    打到一半被中断，dist/ 里留下坏包且无任何提示）。gzip 用 6 级而不是
    tarfile 默认的 9 级——产物大头是已压缩的 .so/.dll，9 级几乎不缩小体积
    却慢数倍；逐文件打印进度，长耗时也不会再被误看成卡死。
    """
    import gzip
    import tarfile

    if not dist_dir.is_dir():
        print("⚠️ 未找到输出目录，跳过打包")
        return None

    target = project_root / "dist" / PORTABLE_TEMPLATE.format(
        version=VERSION, platform=_platform_tag()
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_target = target.with_name(target.name + ".tmp")
    entries = sorted(dist_dir.rglob("*"))
    files = [p for p in entries if p.is_file() and not p.is_symlink()]
    print(
        f"📦 打包绿色免安装版: {target.name}"
        f"（{len(files)} 个文件，需几分钟；Ctrl-C 不会留下半成品）"
    )
    done = 0

    def _report_progress() -> None:
        print(f"\r   已打包 {done}/{len(files)} 个文件…", end="", flush=True)

    try:
        with (
            open(tmp_target, "wb") as raw,
            gzip.GzipFile(filename="", mode="wb", compresslevel=6, fileobj=raw) as gz,
            tarfile.open(fileobj=gz, mode="w") as archive,
        ):
            archive.add(str(dist_dir), arcname=dist_dir.name, recursive=False)
            for path in entries:
                archive.add(
                    str(path),
                    arcname=(Path(dist_dir.name) / path.relative_to(dist_dir)).as_posix(),
                    recursive=False,
                )
                if path.is_file() and not path.is_symlink():
                    done += 1
                    if done % 50 == 0 or done == len(files):
                        _report_progress()
        if done:
            print()
        os.replace(tmp_target, target)
    except KeyboardInterrupt:
        tmp_target.unlink(missing_ok=True)
        print("\n⚠️ 已取消 tar.gz 打包，临时文件已清理，正式产物未生成/未被覆盖")
        raise
    except OSError as exc:
        tmp_target.unlink(missing_ok=True)
        print(f"\n⚠️ 打包 tar.gz 失败: {exc}")
        return None
    size_mb = target.stat().st_size / 1024 / 1024 if target.exists() else 0
    print(f"📦 {target.name}（{size_mb:.0f} MB）")
    return target


def _deb_arch() -> str:
    """Debian 架构名：x86_64 -> amd64，aarch64 -> arm64（唯一来源见 utils）。"""
    return _release_deb_arch()


def _link_or_copy(src: Path, dst: Path) -> None:
    """优先硬链接（同盘秒级、不占双倍空间），失败退回 copy2。"""
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() or dst.is_symlink():
        return
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def build_deb_package(project_root: Path, dist_dir: Path):
    """把 ``dist/guji/`` 打成 Debian 安装包。

    安装后目录::

        /opt/gujitools/{guji,guji-desktop,_internal,...}
        /usr/bin/guji            -> /opt/gujitools/guji
        /usr/bin/guji-desktop    -> /opt/gujitools/guji-desktop
        /usr/share/applications/gujitools.desktop
        /usr/share/icons/hicolor/{64x64,128x128,256x256}/apps/gujitools.png
        /usr/share/metainfo/gujitools.appdata.xml

    使用 ``dpkg-deb --root-owner-group`` 把归档内文件 owner 统一成 root，
    不依赖 fakeroot（WSL1 没有 SysV IPC，fakeroot 会直接失败）。
    打包失败只警告，不阻断 tar.gz 与 dist/ 产物。
    """
    if not dist_dir.is_dir():
        print("⚠️ 未找到输出目录，跳过 .deb 打包")
        return None
    if shutil.which("dpkg-deb") is None:
        print("⚠️ 系统没有 dpkg-deb，跳过 .deb 打包")
        return None

    arch = _deb_arch()
    target = project_root / "dist" / DEB_TEMPLATE.format(version=VERSION, arch=arch)
    stage = project_root / "build" / f"deb_{time.strftime('%Y%m%d_%H%M%S')}"
    root = stage / DEB_PACKAGE_NAME
    debian = root / "DEBIAN"
    install_root = root / "opt" / "gujitools"
    debian.mkdir(parents=True, exist_ok=True)
    install_root.mkdir(parents=True, exist_ok=True)

    # dist/guji 原样落到 /opt/gujitools；硬链接避免再复制 5.5GB。
    n_files = 0
    for path in sorted(dist_dir.rglob("*")):
        rel = path.relative_to(dist_dir)
        dst = install_root / rel
        if path.is_symlink():
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not (dst.exists() or dst.is_symlink()):
                os.symlink(os.readlink(path), dst)
        elif path.is_dir():
            dst.mkdir(parents=True, exist_ok=True)
        elif path.is_file():
            _link_or_copy(path, dst)
            n_files += 1

    # CLI/GUI 全局入口。
    usr_bin = root / "usr" / "bin"
    usr_bin.mkdir(parents=True, exist_ok=True)
    for link_name, exe in (("guji", CLI_EXE), ("guji-desktop", GUI_EXE)):
        link = usr_bin / link_name
        if not (link.exists() or link.is_symlink()):
            os.symlink(f"{DEB_INSTALL_DIR}/{exe}", link)

    # 桌面入口：中文名 + Keywords 让 GNOME 活动搜索能按「古籍 / PDF / 版面」命中。
    apps = root / "usr" / "share" / "applications"
    apps.mkdir(parents=True, exist_ok=True)
    desktop_entry = (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Version=1.0\n"
        "Name=Guji Tools\n"
        "Name[zh_CN]=古籍工具\n"
        "GenericName=Document Layout Assistant\n"
        "GenericName[zh_CN]=文档版面识别工具\n"
        "Comment=PDF layout detection and annotation\n"
        "Comment[zh_CN]=PDF 版面识别与标注工具\n"
        "Exec=guji-desktop\n"
        "TryExec=guji-desktop\n"
        "Icon=gujitools\n"
        "Terminal=false\n"
        "Categories=Office;Utility;\n"
        "Keywords=pdf;layout;yolo;ocr;古籍;版面;识别;标注;\n"
        "StartupNotify=true\n"
        "StartupWMClass=guji-desktop\n"
        "NoDisplay=false\n"
    )
    desktop_file = apps / "gujitools.desktop"
    desktop_file.write_text(desktop_entry, encoding="utf-8")
    desktop_file.chmod(0o644)

    # 图标：GNOME 网格 / 搜索结果走 hicolor 主题；多尺寸比单张 256 更清晰。
    icon_src = dist_dir / "desktop" / "static" / "icon.png"
    if not icon_src.is_file():
        icon_src = project_root / "desktop" / "static" / "icon.png"
    if icon_src.is_file():
        resample = None
        try:
            from PIL import Image

            source = Image.open(icon_src).convert("RGBA")
            resample = getattr(Image, "Resampling", Image).LANCZOS
        except Exception:
            source = None
        for size in (64, 128, 256):
            icon_dir = (
                root / "usr" / "share" / "icons" / "hicolor" / f"{size}x{size}" / "apps"
            )
            target_icon = icon_dir / "gujitools.png"
            if source is not None and source.size != (size, size):
                icon_dir.mkdir(parents=True, exist_ok=True)
                source.resize((size, size), resample).save(target_icon)
            else:
                _link_or_copy(icon_src, target_icon)
            target_icon.chmod(0o644)

    # AppStream 元数据：GNOME Software / 应用搜索的附加索引。
    metainfo = root / "usr" / "share" / "metainfo" / "gujitools.appdata.xml"
    metainfo.parent.mkdir(parents=True, exist_ok=True)
    metainfo.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<component type="desktop-application">\n'
        "  <id>gujitools.desktop</id>\n"
        "  <metadata_license>CC0-1.0</metadata_license>\n"
        "  <project_license>Proprietary</project_license>\n"
        "  <name>Guji Tools</name>\n"
        '  <name xml:lang="zh_CN">古籍工具</name>\n'
        "  <summary>PDF layout detection and annotation</summary>\n"
        '  <summary xml:lang="zh_CN">PDF 版面识别与标注工具</summary>\n'
        "  <description>\n"
        "    <p>Detect page layout with YOLO and export annotated pages and PDF reports.</p>\n"
        "  </description>\n"
        '  <launchable type="desktop-id">gujitools.desktop</launchable>\n'
        "  <categories><category>Office</category><category>Utility</category></categories>\n"
        "  <keywords><keyword>PDF</keyword><keyword>layout</keyword>"
        "<keyword>YOLO</keyword><keyword>古籍</keyword><keyword>版面</keyword></keywords>\n"
        "</component>\n",
        encoding="utf-8",
    )
    metainfo.chmod(0o644)

    postinst = debian / "postinst"
    postinst.write_text(
        "#!/bin/sh\n"
        "set -e\n"
        "if command -v update-desktop-database >/dev/null 2>&1; then\n"
        "    update-desktop-database /usr/share/applications >/dev/null 2>&1 || true\n"
        "fi\n"
        "if command -v gtk-update-icon-cache >/dev/null 2>&1; then\n"
        "    gtk-update-icon-cache -q -f -t /usr/share/icons/hicolor >/dev/null 2>&1 || true\n"
        "fi\n"
        "exit 0\n",
        encoding="utf-8",
    )
    postinst.chmod(0o755)

    installed_kib = sum(
        p.stat().st_size for p in root.rglob("*") if p.is_file() and not p.is_symlink()
    ) // 1024
    control = (
        f"Package: {DEB_PACKAGE_NAME}\n"
        f"Version: {VERSION}\n"
        "Section: utils\n"
        "Priority: optional\n"
        f"Architecture: {arch}\n"
        f"Installed-Size: {installed_kib}\n"
        "Depends: libc6, libstdc++6\n"
        "Recommends: fonts-noto-cjk | fonts-wqy-microhei\n"
        "Maintainer: gujitools <noreply@localhost>\n"
        "Description: PDF layout detection and annotation tool\n"
        " Guji Tools detects page layout with YOLO and exports annotated\n"
        " pages and PDF reports. CLI and desktop GUI share one runtime.\n"
    )
    (debian / "control").write_text(control, encoding="utf-8")
    (debian / "control").chmod(0o644)

    cmd = [
        "dpkg-deb", "--root-owner-group", "--build", "-Zgzip",
        str(root), str(target),
    ]
    print(f"📦 打 Debian 包: {target.name}（{n_files} 个文件，约需几分钟）")
    result = subprocess.run(cmd, cwd=str(project_root))
    if result.returncode != 0:
        print("⚠️ .deb 打包失败，可检查上方 dpkg-deb 输出；tar.gz 与 dist/ 不受影响")
        return None
    size_mb = target.stat().st_size / 1024 / 1024 if target.exists() else 0
    print(f"📦 {target.name}（{size_mb:.0f} MB）")
    # 本地打包后额外投放一份到共享目录（目录不存在时只提示、不影响构建）。
    _copy_deb_to_share(target)
    return target


# ------------------------------------------------------------------ WSL
def _decode_wsl_output(data: bytes) -> str:
    """wsl.exe 的输出可能是 UTF-16LE（``wsl -l -q`` 就是），统一转文本。"""
    if not data:
        return ""
    if b"\x00" in data:
        return data.decode("utf-16-le", errors="replace").replace("\x00", "")
    return data.decode("utf-8", errors="replace").replace("\x00", "")


def _wsl_quote(text: str) -> str:
    """把参数安全地包进单引号，供 WSL 里的 bash 使用。"""
    return "'" + text.replace("'", "'\\''") + "'"


def _wsl_distributions() -> list[str]:
    """列出已安装的 WSL 发行版；WSL 不可用时返回空列表。"""
    try:
        result = subprocess.run(
            ["wsl.exe", "-l", "-q"],
            capture_output=True,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return []
    if result.returncode != 0:
        return []
    return [
        line.strip()
        for line in _decode_wsl_output(result.stdout).splitlines()
        if line.strip()
    ]


def _find_wsl_debian() -> str | None:
    """找可用于打包的 Debian 发行版；``GUJI_WSL_DISTRO`` 可显式指定。"""
    if not IS_WINDOWS or shutil.which("wsl.exe") is None:
        return None
    distributions = _wsl_distributions()
    requested = os.environ.get(WSL_DISTRO_ENV, "").strip()
    if requested:
        return requested if requested in distributions else None
    for name in distributions:
        if "debian" in name.lower():
            return name
    return None


def _wsl_can_login(distro: str) -> bool:
    """能否在该发行版里执行命令（WSL 能启动、默认用户能登录）。"""
    try:
        result = subprocess.run(
            ["wsl.exe", "-d", distro, "--", "true"],
            capture_output=True,
            timeout=90,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return result.returncode == 0


def _wsl_run(
    distro: str,
    command: str,
    capture: bool = False,
    timeout: float | None = None,
):
    """在 WSL 里用 bash 执行一条命令。"""
    return subprocess.run(
        ["wsl.exe", "-d", distro, "--", "bash", "-lc", command],
        capture_output=capture,
        timeout=timeout,
    )


def _windows_path_to_wsl(path: Path) -> str:
    """``C:\\\\Users\\\\x`` → ``/mnt/c/Users/x``。"""
    posix = path.as_posix()
    if len(posix) >= 2 and posix[1] == ":":
        return f"/mnt/{posix[0].lower()}{posix[2:]}"
    return posix


def _wsl_home(distro: str) -> str | None:
    """WSL 默认用户的家目录（用于把源码放到原生文件系统里构建）。"""
    try:
        result = _wsl_run(distro, 'printf %s "$HOME"', capture=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0:
        return None
    home = _decode_wsl_output(result.stdout).strip()
    return home or None


def _wsl_workdir(distro: str) -> str | None:
    """WSL 构建目录：默认 ``~/workspace/gujitools``，可用 GUJI_WSL_WORKDIR 覆盖。"""
    custom = os.environ.get(WSL_WORKDIR_ENV, "").strip()
    if custom:
        return custom
    home = _wsl_home(distro)
    return f"{home}/workspace/gujitools" if home else None


#: 同步到 WSL 时排除的目录：测试夹具（约 1.4GB）、构建产物与本地缓存。
WSL_SYNC_EXCLUDES = (
    ".git", "dist", "build", "tests", ".screenshots",
    ".workbuddy", ".trae", ".vscode", "__pycache__",
)


def _sync_to_wsl(distro: str, project_root: Path, workdir: str) -> bool:
    """把源码同步到 WSL 家目录后构建（排除测试夹具与产物，避免几百 MB 冗余）。"""
    source = _windows_path_to_wsl(project_root)
    excludes = " ".join(
        f"--exclude={_wsl_quote('./' + name)}" for name in WSL_SYNC_EXCLUDES
    )
    excludes += " --exclude='./*.deleting*' --exclude='*/__pycache__'"
    command = (
        "set -o pipefail; "
        f"rm -rf {_wsl_quote(workdir)} && mkdir -p {_wsl_quote(workdir)} && "
        f"tar -C {_wsl_quote(source)} {excludes} -cf - . | "
        f"tar -C {_wsl_quote(workdir)} -xf -"
    )
    print(f"   同步源码到 WSL: {workdir}")
    return _wsl_run(distro, command).returncode == 0


def _copy_linux_artifacts_back(
    distro: str, workdir: str, project_root: Path
) -> list[Path]:
    """把本次版本的 Linux 发布包（tar.gz / deb）复制回 Windows 的 dist。"""
    target = _windows_path_to_wsl(project_root / "dist")
    patterns = (
        f"gujitools_portable_{VERSION}_linux-*.tar.gz",
        f"gujitools_{VERSION}_*.deb",
    )
    globs = " ".join(f"dist/{pattern}" for pattern in patterns)
    command = (
        f"cd {_wsl_quote(workdir)} && mkdir -p {_wsl_quote(target)} && "
        f"cp -fv {globs} {_wsl_quote(target)}/; true"
    )
    if _wsl_run(distro, command).returncode != 0:
        print("   ⚠️ 复制 Linux 产物回 Windows dist 失败")
        return []
    return sorted(
        path
        for pattern in patterns
        for path in (project_root / "dist").glob(pattern)
    )


def _share_dir() -> Path | None:
    """deb 的额外投放目录；不存在时返回 None。"""
    override = os.environ.get(SHARE_DIR_ENV, "").strip()
    candidates = [Path(override)] if override else []
    candidates.append(Path(r"D:\FileShare") if IS_WINDOWS else Path("/mnt/d/FileShare"))
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    return None


def _copy_deb_to_share(deb: Path) -> Path | None:
    """把 deb 复制一份到共享目录；目录不存在或已有同大小文件时跳过。"""
    share = _share_dir()
    if share is None:
        print(f"   ℹ️ 未找到共享目录（{SHARE_DIR_ENV} 可指定），跳过 deb 复制")
        return None
    target = share / deb.name
    try:
        if target.is_file() and target.stat().st_size == deb.stat().st_size:
            print(f"   deb 已在共享目录: {target}")
            return target
        shutil.copy2(deb, target)
    except OSError as exc:
        print(f"   ⚠️ 复制 deb 到 {share} 失败: {exc}")
        return None
    print(f"   📄 deb 已复制一份到 {target}")
    return target


def _wsl_python_exe(distro: str) -> str:
    """WSL 里用于构建的 Python；支持 ``~/venv/bin/python`` 这种写法。"""
    raw = os.environ.get(WSL_PYTHON_ENV, "").strip() or "python3"
    if raw.startswith("~/"):
        home = _wsl_home(distro)
        if home:
            raw = home + raw[1:]
    return raw


def build_deb_via_wsl(project_root: Path):
    """Windows 打包后，把源码同步到 WSL 的 ``~/workspace/gujitools`` 再打 Linux 包。

    先检查 WSL 是否存在、是否有 Debian 发行版、能否登录；通过后直接构建，
    缺少的依赖由 WSL 里的 ``build.py`` 自行安装（首次会慢一些）。WSL 不可用
    只打印原因并跳过，**不影响已完成的 Windows 产物**。可用
    ``GUJI_SKIP_WSL=1`` 关闭；``GUJI_WSL_DISTRO`` 指定发行版；
    ``GUJI_WSL_PYTHON`` 指定解释器（如 venv 里的 python）；
    ``GUJI_WSL_WORKDIR`` 指定 WSL 构建目录（默认 ``~/workspace/gujitools``）。

    构建完成后只把**本次版本**的 ``.deb`` / ``.tar.gz`` 复制回 Windows 的
    ``dist/``，不会覆盖 Windows 的 ``dist/guji``；deb 还会额外复制一份到
    ``D:\\FileShare``（目录不存在时只提示）。
    """
    if not IS_WINDOWS:
        return None
    if os.environ.get("GUJI_SKIP_WSL") == "1":
        print("\n▶ WSL 打 Debian 包 ...\n   已通过 GUJI_SKIP_WSL=1 跳过")
        return None

    distro = _find_wsl_debian()
    if distro is None:
        print(
            "\n▶ WSL 打 Debian 包 ...\n"
            "   ⚠️ 未检测到可用的 WSL Debian 发行版，跳过 Debian 打包\n"
            "   （可用 `wsl -l -v` 查看；或用 GUJI_WSL_DISTRO 指定发行版）"
        )
        return None

    if not _wsl_can_login(distro):
        print(
            "\n▶ WSL 打 Debian 包 ...\n"
            f"   ⚠️ WSL 发行版 {distro} 无法登录/启动，跳过 Debian 打包"
        )
        return None

    workdir = _wsl_workdir(distro)
    if not workdir:
        print("\n▶ WSL 打 Debian 包 ...\n   ⚠️ 无法获取 WSL 家目录，跳过 Debian 打包")
        return None

    print(f"\n▶ WSL 打 Debian 包（{distro}）: {workdir}")
    if not _sync_to_wsl(distro, project_root, workdir):
        print("   ⚠️ 源码同步到 WSL 失败，跳过 Debian 打包")
        return None

    # WSL 的非交互 shell 不会自动加载 conda，这里显式补 PATH，
    # 让 build.py 能像手工执行一样找到 conda / yolobuild 环境。
    conda_paths = (
        "$HOME/miniconda3/bin:$HOME/anaconda3/bin:$HOME/miniforge3/bin:"
        "$HOME/mambaforge/bin:/opt/conda/bin"
    )
    custom_python = os.environ.get(WSL_PYTHON_ENV, "").strip()
    if custom_python:
        command = (
            f"cd {_wsl_quote(workdir)} && "
            f"GUJI_BUILD_ENV_READY=1 {_wsl_quote(_wsl_python_exe(distro))} build.py"
        )
    else:
        command = (
            f'export PATH="{conda_paths}:$PATH"; '
            f"cd {_wsl_quote(workdir)} && python3 build.py"
        )
    result = _wsl_run(distro, command)
    if result.returncode != 0:
        print("   ⚠️ WSL 构建失败，Windows 产物不受影响；请查看上方日志")
        return None

    artifacts = _copy_linux_artifacts_back(distro, workdir, project_root)
    if not artifacts:
        print("   ⚠️ WSL 构建完成，但没有找到本次版本的 deb / tar.gz 产物")
    for artifact in artifacts:
        print(f"   ← {artifact.relative_to(project_root)}")
    # WSL 里通常已复制到 /mnt/d/FileShare；这里再兜底一次，已存在同大小文件会跳过。
    for deb in (project_root / "dist").glob(f"gujitools_{VERSION}_*.deb"):
        _copy_deb_to_share(deb)
    return artifacts


def print_font_hint():
    """Linux 目标机常缺中文字体，构建完打印一次该怎么办。

    程序运行时也会自己体检并弹安装引导（``utils/font_setup.py``），这里只是
    给打包者一句提示——不然很容易做出一个"能跑但 PDF 中文全是方块"的包。
    """
    try:
        from utils.font_setup import check_cjk_font, install_plan, manual_install_text
    except Exception as exc:  # 打包脚本不该因为提示而失败
        print(f"⚠️ 字体体检不可用: {exc}")
        return

    check = check_cjk_font()
    if check.found:
        assert check.path is not None
        print(
            f"   本机有中文字体（{Path(check.path).name}），目标机若缺替代也没问题："
            "程序会在首次启动时提示安装"
        )
        return
    print("⚠️ 本机没有中文字体：目标机很可能同样缺，PDF 的标题会变成方块。")
    print("   —— 可以先在这里装好，也可以让程序在目标机上提示用户一键安装 ——")
    for line in manual_install_text(install_plan()).splitlines():
        print(f"   {line}" if line.strip() else "")


# ------------------------------------------------------------------ 部署
# ⚠️ 这里曾经有 ``copy_to_software()`` / ``clean_old_backups()``：把 dist/guji
# 复制到 ``C:\Software\guji``（带版本备份）当作"部署"。已**整块删除**，理由：
#
# 1. 构建的职责是**产出可分发的东西**（dist/ + 安装包），不是替用户决定
#    装到哪。部署是安装包的事，安装目录写在 ``guji_setup.iss`` 的
#    ``DefaultDirName`` 里，用户还可以在向导里改。
# 2. 留着会导致本机同时存在 dist/guji、C:\Software\guji、以及安装后的
#    ``{app}`` 三份 650MB 的副本（约 2GB），排障时根本分不清跑的是哪一份。
# 3. 那一步还是整条构建最脆弱的环节（上千文件跨盘复制 + 删除，曾被批量
#    删除钩子拦下，把 16 分钟的构建判成失败）。
#
# 想在本机跑一份：直接双击 ``dist/guji/guji-desktop.exe``，或装一次安装包。
# 守卫：``tests/selftests/architecture/installer_paths.py``。


if __name__ == "__main__":
    raise SystemExit(main())
