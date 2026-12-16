# -*- coding: utf-8 -*-
"""「我这份程序是什么形态」+「该下哪个发布资产」（**纯规则**，无 Qt / 无重依赖）。

为什么需要它
------------
发布物不止一种（用户 2026-12-01）：

==============================  ==================================================
``gujitools_setup_<版本>_windows-<架构>.exe``     Windows 安装版（Inno Setup）
``gujitools_portable_<版本>_windows-<架构>.zip``  Windows 绿色免安装版
``gujitools_portable_<版本>_linux-<架构>.tar.gz`` Linux 绿色免安装版
``gujitools_<版本>_<架构>.deb``                   Linux 安装版（dpkg/apt）
==============================  ==================================================

而「检查更新」原先**只认 ``.exe``**：Linux 上永远挑不到能用的包，Windows 绿色版
用户也会被塞一个安装包（下下来还得走安装向导，与"解压即用"的预期不符）。所以
先把"我是谁"和"哪个资产是我的"变成两条纯规则：

1. **形态判定**（:func:`detect_form`）——用**运行时可见的事实**判断，不写配置：
   - Windows：安装目录里有 Inno 自己的卸载程序 ``unins000.exe`` ⇒ 安装版；
     没有 ⇒ 绿色版（zip 解出来就是那个目录，Inno 不会往里放卸载器）；
   - Linux：可执行文件在 ``/opt/gujitools``（:data:`DEB_INSTALL_DIR`）下 ⇒
     ``.deb`` 装的；否则 ⇒ 绿色版 tar.gz。
2. **资产匹配**（:func:`select_asset`）——按「形态 + 平台（+ deb 架构）」挑，
   **绝不跨形态兜底**（拿不到就返回 ``{}``，由界面改走「前往下载页」，
   而不是把 .exe 塞给 Linux 用户）。

放在 ``utils`` 而不是桌面侧的理由与 ``utils.version`` 相同：GUI 主进程要用它，
而主进程**不许**进 cv2/torch 这类重依赖——本模块只用标准库。发布脚本
（``publish_release.py``）也复用同一套文件名规则，避免"服务端认的名字"和
"客户端认的名字"各写一份。

⚠️ 文件名的**生产方**仍是 ``build.py``（``PORTABLE_TEMPLATE`` / ``DEB_TEMPLATE``）；
本模块只负责"认"。两侧一致性由 ``tests/selftests/architecture/release_assets.py``
守着——改名字必须两边一起改，否则绿色版被静默漏发/漏认。
"""

from __future__ import annotations

import platform as _platform
import re
import sys
from dataclasses import dataclass
from pathlib import Path

# ------------------------------------------------------------------ 平台 / 形态
PLATFORM_WINDOWS = "windows"
PLATFORM_LINUX = "linux"
PLATFORM_MACOS = "macos"

#: Windows 安装版（Inno Setup 产物，启动向导安装）
FORM_SETUP = "setup"
#: 绿色免安装版（Windows ``.zip`` / Linux ``.tar.gz``，解压即用）
FORM_PORTABLE = "portable"
#: Debian/Ubuntu 安装版（``dpkg`` / ``apt`` 安装，落在 ``/opt/gujitools``）
FORM_DEB = "deb"

#: Inno Setup 的卸载程序文件名：它只存在于**安装版**目录里，是"装过没装过"的
#: 最省事判据（Inno 默认 ``Uninstallable=yes`` 一定生成它）。
WINDOWS_UNINSTALLER = "unins000.exe"

#: ``.deb`` 的安装目录（与 ``build.py::DEB_INSTALL_DIR`` 同源）。运行时据此判断
#: "我是不是 deb 装的"——deb 把整包放在这里，绿色版解压在哪就在哪。
DEB_INSTALL_DIR = "/opt/gujitools"

#: 机器名 → Debian 架构名（与 ``build.py::_deb_arch`` 同一张表；那边委托到这里）。
_DEB_ARCH_BY_MACHINE = {
    "amd64": "amd64",
    "x86_64": "amd64",
    "arm64": "arm64",
    "aarch64": "arm64",
}

#: deb 文件名里可能出现的架构（``gujitools_<版本>_<架构>.deb``）。
DEB_ARCHES = ("amd64", "arm64", "i386", "armhf", "all")

# ------------------------------------------------------------------ 文件名规则
#: 四种发布资产的名字。⚠️ 前端 ``gujitools_`` 之后的段序与 ``build.py`` 一致：
#: ``<名称>_<版本>_<平台>/<架构>``，**不带时间戳**（同版本重打覆盖同名）。
_SETUP_RE = re.compile(
    r"^gujitools_setup_(?P<version>.+)_windows-[\w.-]+\.exe$", re.IGNORECASE
)
_PORTABLE_WINDOWS_RE = re.compile(
    r"^gujitools_portable_(?P<version>.+)_windows-[\w.-]+\.zip$", re.IGNORECASE
)
_PORTABLE_LINUX_RE = re.compile(
    r"^gujitools_portable_(?P<version>.+)_linux-[\w.-]+\.tar\.gz$", re.IGNORECASE
)
_DEB_RE = re.compile(
    r"^gujitools_(?P<version>[0-9][0-9A-Za-z.+~-]*)_"
    rf"(?P<arch>{'|'.join(DEB_ARCHES)})\.deb$",
    re.IGNORECASE,
)


def deb_arch(machine: str | None = None) -> str:
    """本机架构 → Debian 架构名（``x86_64`` → ``amd64``，``aarch64`` → ``arm64``）。"""
    raw = (machine or _platform.machine() or "unknown").lower()
    return _DEB_ARCH_BY_MACHINE.get(raw, raw)


def current_platform(platform_name: str | None = None) -> str:
    """``sys.platform`` → 本模块的平台名（``win32`` → ``windows`` …）。"""
    raw = platform_name or sys.platform
    if raw.startswith("win"):
        return PLATFORM_WINDOWS
    if raw.startswith("linux"):
        return PLATFORM_LINUX
    if raw.startswith("darwin"):
        return PLATFORM_MACOS
    return raw


# ------------------------------------------------------------------ 目标（形态）
@dataclass(frozen=True)
class UpdateTarget:
    """「本机这份程序」的平台 + 发行形态（+ deb 架构）。

    ``form`` 决定**挑哪个资产**、以及下载完怎么收尾（安装向导 / 解压覆盖 /
    ``apt install``）——两件事都从这一个对象派生，避免各处自己再判平台。
    """

    platform: str = PLATFORM_WINDOWS
    form: str = FORM_SETUP
    arch: str = ""

    #: 内部名（日志/自测/``pending.json``）
    @property
    def key(self) -> str:
        """``windows-setup`` / ``windows-portable`` / ``linux-deb`` 这种稳定标识。"""
        return f"{self.platform}-{self.form}"

    @property
    def label(self) -> str:
        """给人看的一行说明（弹窗正文 / 「关于」用）。"""
        table = {
            (PLATFORM_WINDOWS, FORM_SETUP): "Windows 安装版（.exe）",
            (PLATFORM_WINDOWS, FORM_PORTABLE): "Windows 绿色免安装版（.zip）",
            (PLATFORM_LINUX, FORM_PORTABLE): "Linux 绿色免安装版（.tar.gz）",
            (PLATFORM_LINUX, FORM_DEB): "Linux 安装版（.deb）",
        }
        return table.get((self.platform, self.form), f"{self.platform} 免安装版")

    @property
    def suffixes(self) -> tuple[str, ...]:
        """本形态应有的文件后缀（判"上次下好的那包还能不能直接装"）。"""
        table = {
            (PLATFORM_WINDOWS, FORM_SETUP): (".exe",),
            (PLATFORM_WINDOWS, FORM_PORTABLE): (".zip",),
            (PLATFORM_LINUX, FORM_PORTABLE): (".tar.gz",),
            (PLATFORM_LINUX, FORM_DEB): (".deb",),
        }
        return table.get((self.platform, self.form), ())

    @property
    def default_filename(self) -> str:
        """拿不到资产名时的兜底下文件名（只影响落盘名字，不影响挑包规则）。"""
        return f"gujitools{self.suffixes[0]}" if self.suffixes else "gujitools-update"

    @property
    def needs_installer(self) -> bool:
        """下载完能不能"启动安装程序自动装完"——只有 Windows 安装版可以。"""
        return (self.platform, self.form) == (PLATFORM_WINDOWS, FORM_SETUP)

    def matches(self, name: str) -> bool:
        """这个资产文件名是不是**本形态**该用的那个（跨形态一律不认）。"""
        text = str(name or "")
        if not text:
            return False
        if self.form == FORM_SETUP:
            return _SETUP_RE.match(text) is not None
        if self.form == FORM_DEB:
            return _DEB_RE.match(text) is not None
        if self.platform == PLATFORM_WINDOWS:
            return _PORTABLE_WINDOWS_RE.match(text) is not None
        if self.platform == PLATFORM_LINUX:
            return _PORTABLE_LINUX_RE.match(text) is not None
        return False

    def deb_arch(self, name: str) -> str:
        """``.deb`` 文件名里的架构段（不是 deb 或认不出时返回空串）。"""
        match = _DEB_RE.match(str(name or ""))
        return match.group("arch").lower() if match else ""

    def install_hint(self, path=None, program_dir=None) -> str:
        """装这一步该怎么说、怎么做（各形态差别很大，集中在这里免得四处散落）。"""
        where = f"\n安装包位置：{path}" if path else ""
        if self.form == FORM_DEB:
            command = f'sudo apt install "{path}"' if path else "sudo apt install ./<安装包>"
            return (
                "这是 Debian 安装包，需要系统权限安装：\n"
                f"  1. 打开下载文件夹；\n  2. 在终端执行：{command}\n"
                "（也可以双击该文件，交给「软件」/「GDebi」打开）"
                f"{where}"
            )
        if self.form == FORM_PORTABLE:
            target_dir = f"\n程序目录：{program_dir}" if program_dir else ""
            return (
                "这是绿色免安装版：把压缩包解开，用解压出来的内容覆盖当前程序目录"
                "（任务数据在用户目录里，不受影响）。"
                f"{target_dir}{where}"
            )
        return f"点「立即重启安装」会关闭本程序并启动安装向导。{where}"


def detect_form(executable=None, platform_name: str | None = None) -> str:
    """本机这份程序的发行形态（见模块头两条判据，**只看运行时事实**）。

    ``executable`` 默认取 ``sys.executable``（打包后就是 ``gujitools``）；
    自测可传任意路径 + 假平台名，因此判据本身可离线验证。
    """
    raw_platform = platform_name or sys.platform
    plat = current_platform(raw_platform)
    if plat == PLATFORM_WINDOWS:
        exe_dir = Path(str(executable or sys.executable)).parent
        return (
            FORM_SETUP
            if (exe_dir / WINDOWS_UNINSTALLER).is_file()
            else FORM_PORTABLE
        )
    if plat == PLATFORM_LINUX:
        exe = Path(str(executable or sys.executable))
        try:
            resolved = exe.resolve()
        except OSError:      # 路径诡异（不存在/无权限）时退回原样比较
            resolved = exe
        # ⚠️ 安装根目录**也要 resolve**：/opt 可能是软链；且自测在 Windows 上
        # 跑 Linux 路径用例时，未 resolve 的 '/opt/gujitools' 没有盘符，
        # 与 resolve 后的 exe 路径永远比不上（自测 2026-12-16 逮到）。
        try:
            install_root = Path(DEB_INSTALL_DIR).resolve()
        except OSError:
            install_root = Path(DEB_INSTALL_DIR)
        return (
            FORM_DEB
            if resolved == install_root or install_root in resolved.parents
            else FORM_PORTABLE
        )
    # macOS 暂不出包：按绿色版处理（匹配规则里没有对应资产 ⇒ 界面走下载页）
    return FORM_PORTABLE


def current_target(executable=None, platform_name: str | None = None) -> UpdateTarget:
    """本机当前形态的 :class:`UpdateTarget`（平台 + 形态 + 架构）。"""
    return UpdateTarget(
        platform=current_platform(platform_name),
        form=detect_form(executable, platform_name),
        arch=deb_arch(),
    )


def target_from_mapping(data) -> UpdateTarget | None:
    """把 ``fetch_latest_release`` 回报的 ``target`` 字典还原成对象（给界面用）。

    ⚠️ 界面**不能**自己再判一次形态：判定发生在 worker（子线程）里，检查与下载
    必须用同一个结论；主线程重算一次就可能与"这次挑的是哪个包"对不上。
    """
    if not isinstance(data, dict):
        return None
    form = str(data.get("form") or "")
    platform_name = str(data.get("platform") or "")
    if not form or not platform_name:
        return None
    return UpdateTarget(
        platform=platform_name, form=form, arch=str(data.get("arch") or "")
    )


# ------------------------------------------------------------------ 资产匹配
def _digest_of(asset: dict) -> str:
    """资产摘要：GitHub 的 ``digest`` 形如 ``sha256:...``；老 release 没有 ⇒ 空串。"""
    digest = str(asset.get("digest") or "")
    if digest.lower().startswith("sha256:"):
        digest = digest.split(":", 1)[1]
    return digest.strip().lower()


def _as_int(value) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def select_asset(assets, target: UpdateTarget) -> dict:
    """从 release 的 ``assets`` 里挑**本形态**的那一个；挑不到返回 ``{}``。

    返回 ``{"name", "url", "size", "sha256", "form", "platform"}``。

    - **跨形态绝不兜底**：Linux 拿不到 ``.deb``/``.tar.gz`` 时返回 ``{}``
      （界面改走「前往下载页」），而不是把 ``.exe`` 下给用户；
    - ``.deb`` 优先架构完全一致的那份（``amd64`` 机器不装 ``arm64`` 包）；
    - 同类多份时按文件名排序取第一份，结果**稳定**（自测可断言）。
    """
    candidates = []
    for item in assets or []:
        if not isinstance(item, dict):
            continue
        name = str(item.get("name") or "")
        url = str(item.get("browser_download_url") or "")
        if not url or not target.matches(name):
            continue
        candidates.append(item)
    if not candidates:
        return {}
    if target.form == FORM_DEB:
        exact = [
            item for item in candidates
            if target.deb_arch(str(item.get("name"))) == (target.arch or "")
        ]
        candidates = exact or candidates
    candidates.sort(key=lambda item: str(item.get("name") or ""))
    pick = candidates[0]
    return {
        "name": str(pick.get("name") or ""),
        "url": str(pick.get("browser_download_url") or ""),
        "size": _as_int(pick.get("size")),
        "sha256": _digest_of(pick),
        "form": target.form,
        "platform": target.platform,
    }


def asset_version(name: str) -> str:
    """发布资产文件名里解析出的版本号（不是发布资产 ⇒ 空串）。

    ``publish_release.py`` 与自测共用；四种资产名都能认。
    """
    text = str(name or "")
    for pattern in (
        _SETUP_RE, _PORTABLE_WINDOWS_RE, _PORTABLE_LINUX_RE, _DEB_RE,
    ):
        match = pattern.match(text)
        if match is not None:
            return match.group("version")
    return ""


__all__ = [
    "DEB_ARCHES",
    "DEB_INSTALL_DIR",
    "FORM_DEB",
    "FORM_PORTABLE",
    "FORM_SETUP",
    "PLATFORM_LINUX",
    "PLATFORM_MACOS",
    "PLATFORM_WINDOWS",
    "UpdateTarget",
    "WINDOWS_UNINSTALLER",
    "asset_version",
    "current_platform",
    "current_target",
    "deb_arch",
    "detect_form",
    "select_asset",
    "target_from_mapping",
]
