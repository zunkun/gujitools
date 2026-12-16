# -*- coding: utf-8 -*-
"""「检查更新按程序形态挑包」的纯规则护栏（``utils/release_target.py``）。

为什么单列一个模块（用户 2026-12-01）
------------------------------------
原来的规则只有一句"优先 ``.exe``，其次第一个资产"，于是：

- Linux 用户（tar.gz / deb 装的）永远挑到 Windows 的 ``.exe``，点了"下载"下回来
  一个装不上的东西；
- Windows 绿色版用户挑到安装包，下完还得走安装向导，与"解压即用"的预期相反。

现在的规则是两条纯函数：**形态判定**（:func:`detect_form`）与**资产匹配**
（:func:`select_asset`）。它们判错不会崩，只会悄悄给用户下错包——所以在这里逐条
钉死，而不是等弹窗里肉眼看。

覆盖：

1. 形态判定（Windows 看 ``unins000.exe``、Linux 看是不是在 ``/opt/gujitools``）；
2. 四种资产名与四种形态的**一一对应**（跨形态绝不认）；
3. deb 的架构优先（``amd64`` 机器不装 ``arm64`` 包）；
4. 挑不到时返回 ``{}``（界面据此改走"前往下载页"，而不是给个装不上的包）；
5. 摘要/大小等字段照旧解析；``target`` 字典能原样还原成对象。
"""

from tests.selftests._context import ok

NAME = "update_targets"
TITLE = "检查更新：按程序形态（安装版/绿色版/deb）挑资产"
DEPENDS: list[str] = []

VERSION = "9.9.9"
SETUP_WIN = f"gujitools_setup_{VERSION}_windows-x86_64.exe"
PORTABLE_WIN = f"gujitools_portable_{VERSION}_windows-x86_64.zip"
PORTABLE_LINUX = f"gujitools_portable_{VERSION}_linux-x86_64.tar.gz"
DEB_AMD64 = f"gujitools_{VERSION}_amd64.deb"
DEB_ARM64 = f"gujitools_{VERSION}_arm64.deb"


def _asset(name: str, suffix: str = "") -> dict:
    return {
        "name": name,
        "browser_download_url": f"https://example.test/{suffix or name}",
        "size": 123,
        "digest": "sha256:" + "A" * 64,
    }


def run(ctx) -> None:
    from pathlib import Path

    from tests.common.tmpdir import temp_dir
    from utils.release_target import (
        FORM_DEB,
        FORM_PORTABLE,
        FORM_SETUP,
        PLATFORM_LINUX,
        PLATFORM_WINDOWS,
        UpdateTarget,
        current_target,
        deb_arch,
        detect_form,
        select_asset,
        target_from_mapping,
    )

    # ---- 1. 形态判定：Windows 看安装目录里有没有 Inno 的卸载程序 ----
    exe_dir = Path(temp_dir("update_form_win_"))
    exe = exe_dir / "gujitools.exe"
    exe.write_bytes(b"x")
    ok("Windows：目录里没有 unins000.exe ⇒ 绿色版（解压即用的那种）",
       detect_form(str(exe), "win32") == FORM_PORTABLE,
       detect_form(str(exe), "win32"))
    (exe_dir / "unins000.exe").write_bytes(b"x")
    ok("Windows：目录里有 unins000.exe ⇒ 安装版（Inno 自己的卸载器就在旁边）",
       detect_form(str(exe), "win32") == FORM_SETUP,
       detect_form(str(exe), "win32"))

    # ---- 2. 形态判定：Linux 看可执行文件是不是在 /opt/gujitools 下 ----
    ok("Linux：/opt/gujitools/gujitools ⇒ deb 装的",
       detect_form("/opt/gujitools/gujitools", "linux") == FORM_DEB,
       detect_form("/opt/gujitools/gujitools", "linux"))
    home_exe = Path(temp_dir("update_form_linux_")) / "guji" / "guji"
    ok("Linux：解压目录里的可执行文件 ⇒ 绿色版",
       detect_form(str(home_exe), "linux") == FORM_PORTABLE,
       detect_form(str(home_exe), "linux"))
    # deb 装的真实调用链是 /usr/bin/gujitools → 软链到 /opt/gujitools：
    # 判定必须**先解析软链**，否则 Linux 上永远判成绿色版。
    link = home_exe.parent.parent / "gujitools"
    real_deb_exe = home_exe.parent / "from_deb"
    try:
        link.symlink_to("/opt/gujitools/gujitools")
        ok("Linux：/usr/bin 下的软链先解析再判（deb 装的用户走软链启动）",
           detect_form(str(link), "linux") == FORM_DEB,
           f"link→{link.readlink()} form={detect_form(str(link), 'linux')}")
    except OSError as exc:      # 某些文件系统不许建软链，跳过但不误报
        ok("Linux：软链解析（本机不支持建软链，跳过）", True, f"{exc!r}")
    del real_deb_exe

    # ---- 3. 资产名 ⇄ 形态：一一对应，跨形态绝不认 ----
    win_setup = UpdateTarget(PLATFORM_WINDOWS, FORM_SETUP, "amd64")
    win_portable = UpdateTarget(PLATFORM_WINDOWS, FORM_PORTABLE, "amd64")
    lin_portable = UpdateTarget(PLATFORM_LINUX, FORM_PORTABLE, "amd64")
    lin_deb = UpdateTarget(PLATFORM_LINUX, FORM_DEB, "amd64")

    # deb 的 matches 只到"是不是 deb"这一层（架构在 select_asset 里优先），
    # 所以期望集合里两种架构都算"本形态"。
    pairs = (
        (win_setup, {SETUP_WIN}),
        (win_portable, {PORTABLE_WIN}),
        (lin_portable, {PORTABLE_LINUX}),
        (lin_deb, {DEB_AMD64, DEB_ARM64}),
    )
    all_names = (SETUP_WIN, PORTABLE_WIN, PORTABLE_LINUX, DEB_AMD64, DEB_ARM64)
    wrong: list[str] = []
    for target, own in pairs:
        for name in all_names:
            if target.matches(name) != (name in own):
                wrong.append(f"{target.key}:{name}")
    ok("四种资产名与四种形态严格一一对应（既不漏认也不串门）", not wrong,
       f"不符={wrong}")

    # ---- 4. 挑包：Windows 安装版拿 exe，绿色版拿 zip，Linux 拿 tar.gz/deb ----
    assets = [
        _asset(DEB_ARM64), _asset(DEB_AMD64), _asset(PORTABLE_LINUX),
        _asset(PORTABLE_WIN), _asset(SETUP_WIN),
    ]
    ok("Windows 安装版：挑 .exe（不会挑到 zip/deb）",
       select_asset(assets, win_setup)["name"] == SETUP_WIN,
       select_asset(assets, win_setup)["name"])
    ok("Windows 绿色版：挑 portable zip（用户 2026-12-01 要求“绿色版下绿色版”）",
       select_asset(assets, win_portable)["name"] == PORTABLE_WIN,
       select_asset(assets, win_portable)["name"])
    ok("Linux 绿色版：挑 tar.gz",
       select_asset(assets, lin_portable)["name"] == PORTABLE_LINUX,
       select_asset(assets, lin_portable)["name"])
    ok("Linux deb 版：挑 deb，且**架构优先**（amd64 机器不装 arm64 包）",
       select_asset(assets, lin_deb)["name"] == DEB_AMD64,
       select_asset(assets, lin_deb)["name"])
    ok("deb 架构对不上时的退路：没有本架构包也能挑到另一架构（有总比没有强）",
       select_asset([_asset(DEB_ARM64)], lin_deb)["name"] == DEB_ARM64,
       select_asset([_asset(DEB_ARM64)], lin_deb)["name"])

    # ---- 5. 挑不到就是挑不到：不跨形态兜底、不抛异常 ----
    ok("只有 Windows 资产时，Linux 拿不到包（返回 {} ⇒ 界面改走下载页，绝不下 .exe）",
       select_asset([_asset(SETUP_WIN), _asset(PORTABLE_WIN)], lin_portable) == {},
       str(select_asset([_asset(SETUP_WIN), _asset(PORTABLE_WIN)], lin_portable)))
    ok("空/垃圾 assets 不抛异常，返回 {}",
       select_asset([], win_setup) == {}
       and select_asset(None, win_setup) == {}
       and select_asset(["x", 1, {"name": None}], win_setup) == {},
       "")
    ok("缺下载地址的资产视为不可用（不然会下回来一个空文件）",
       select_asset([{"name": SETUP_WIN}], win_setup) == {},
       str(select_asset([{"name": SETUP_WIN}], win_setup)))

    # ---- 6. 字段解析：摘要去前缀小写、大小转 int、形态/平台一并带出 ----
    chosen = select_asset(assets, win_portable)
    ok("挑中的资产带出 name/url/size/sha256 与形态平台",
       chosen.get("url", "").endswith(PORTABLE_WIN)
       and chosen.get("size") == 123
       and chosen.get("sha256") == "a" * 64
       and chosen.get("form") == FORM_PORTABLE
       and chosen.get("platform") == PLATFORM_WINDOWS,
       f"{chosen}")
    ok("老 release 没有 digest ⇒ sha256 为空串（下载后不做校验，不谎报失败）",
       select_asset([{"name": PORTABLE_WIN, "browser_download_url": "u"}],
                    win_portable).get("sha256") == "",
       "")

    # ---- 7. 形态对象的派生值（文案/收尾动作都从这里取）----
    ok("只有 Windows 安装版能“程序内装完”（其余形态交由用户动手）",
       win_setup.needs_installer
       and not win_portable.needs_installer
       and not lin_portable.needs_installer
       and not lin_deb.needs_installer,
       f"{[t[0].key for t in pairs if t[0].needs_installer]}")
    ok("后缀映射正确（判“上次下好的包还能不能接着用”靠它）",
       win_setup.suffixes == (".exe",)
       and win_portable.suffixes == (".zip",)
       and lin_portable.suffixes == (".tar.gz",)
       and lin_deb.suffixes == (".deb",),
       f"{[t[0].suffixes for t in pairs]}")
    ok("中文标签区分得开（弹窗正文里要写清“这次给的是哪种包”）",
       "安装版" in win_setup.label and "绿色" in win_portable.label
       and "绿色" in lin_portable.label and ".deb" in lin_deb.label,
       f"{[t[0].label for t in pairs]}")
    ok("装法提示随形态变：deb 给 apt 命令、绿色版说解压覆盖、安装版说安装向导",
       "apt install" in lin_deb.install_hint("/tmp/gujitools_9.9.9_amd64.deb")
       and "覆盖" in lin_portable.install_hint("/tmp/x.tar.gz", "/opt/guji")
       and "安装向导" in win_setup.install_hint("/tmp/x.exe"),
       lin_deb.install_hint("/tmp/gujitools_9.9.9_amd64.deb"))

    # ---- 8. 架构名映射 ----
    ok("架构名映射：x86_64→amd64、aarch64→arm64（未知原样带出）",
       deb_arch("x86_64") == "amd64" and deb_arch("AArch64") == "arm64"
       and deb_arch("riscv64") == "riscv64",
       f"{deb_arch('x86_64')} / {deb_arch('AArch64')} / {deb_arch('riscv64')}")

    # ---- 9. target 字典 ⇄ 对象：worker 判定、界面照用（不许自己重判）----
    import sys as _sys

    local = current_target()
    ok("本机形态判定落在已知取值里（platform 与 sys.platform 同源）",
       local.form in (FORM_SETUP, FORM_PORTABLE, FORM_DEB)
       and (local.platform == PLATFORM_LINUX) == _sys.platform.startswith("linux"),
       f"{local}")
    mapped = target_from_mapping(
        {"form": FORM_DEB, "platform": PLATFORM_LINUX, "arch": "arm64"}
    )
    ok("payload 里的 target 字典能还原成对象（form/platform/arch 一字不差）",
       mapped is not None
       and (mapped.form, mapped.platform, mapped.arch) == (FORM_DEB, PLATFORM_LINUX, "arm64"),
       f"{mapped}")
    ok("target 字典残缺时返回 None（调用方据此退回本机判定）",
       target_from_mapping({}) is None
       and target_from_mapping({"form": FORM_DEB}) is None
       and target_from_mapping(None) is None,
       "")

    # ---- 10. worker 的 pick_asset 就是这套规则的入口（别在两处各写一份）----
    from desktop.workers.update_worker import pick_asset

    payload = {"assets": assets, "html_url": "https://example.test/page"}
    ok("update_worker.pick_asset 按传入形态挑包（默认用本机形态兜底）",
       pick_asset(payload, lin_deb)["name"] == DEB_AMD64
       and pick_asset(payload, win_portable)["name"] == PORTABLE_WIN
       and pick_asset(payload, current_target())["name"]
       == select_asset(assets, current_target())["name"],
       f"{pick_asset(payload, lin_deb)['name']}")
