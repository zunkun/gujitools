# -*- coding: utf-8 -*-
"""发布资产守卫：安装包 + 绿色免安装版同名同规则、一起上传、客户端按形态认。

背景（用户 2026-11-03）：``publish_release.py`` 原先只认安装包，绿色版只能手工传。
现在构建同时产出安装包与绿色版（Windows：setup exe + portable zip；Linux：
portable tar.gz + 安装包 deb），发布时一起上传。

背景（用户 2026-12-01）：客户端「检查更新」原先**只认 ``.exe``**，Linux 上永远挑
不到能用的包、绿色版用户被塞安装包。现在按**运行形态**挑（见
``utils/release_target.py``）。本模块钉住"生产方名字 ⇄ 认的一方规则"仍对得上。

本模块钉死四件事：

1. ``build.py`` 的产物名模板（``PORTABLE_TEMPLATE`` / ``DEB_TEMPLATE`` / 安装包名）
   能被 ``publish_release.py`` 的资产规则识别（改一处忘改另一处 ⇒ 资产静默漏发）；
2. 同一版本的多份资产（安装包 + 绿色版 + deb）能一起找到，其它版本/无关文件不混入；
3. 客户端挑包规则认得**每一种**产物名——且**只认自己形态**的那一份；
4. deb 资产也进得了发布清单（不然 Linux 用户永远等不到安装版）。

挑包的完整规则（形态判定、架构优先、跨形态不兜底）由
``tests/selftests/architecture/update_targets.py`` 单独覆盖，这里只守"名字对得上"。
"""

NAME = "release_assets"
DEPENDS: list[str] = []
TITLE = "发布资产：安装包/绿色版/deb 同名规则、一起上传、按形态认"


def run(ctx) -> None:
    from pathlib import Path

    from tests.selftests._context import ok
    from tests.common.tmpdir import temp_dir

    import build
    import publish_release as release
    from utils.release_target import (
        FORM_DEB,
        FORM_PORTABLE,
        FORM_SETUP,
        PLATFORM_LINUX,
        PLATFORM_WINDOWS,
        UpdateTarget,
    )

    version = "2.0.99"
    platform = "windows-x86_64" if build.IS_WINDOWS else "linux-x86_64"
    name = build.PORTABLE_TEMPLATE.format(version=version, platform=platform)

    # ---- 1. 绿色版命名：build.py 产出 ⇄ publish_release.py 识别同源，且不含时间戳 ----
    ok(f"build.py 的绿色版产物名（{name}）能被 publish_release.py 识别",
       release._parse_asset(name) == version, str(release._parse_asset(name)))
    ok("产物名只含「版本 + 平台」，不含构建时间戳",
       f"_{version}_{platform}" in name and "2026" not in name, name)
    ok("绿色版文件名的平台后缀正确（Windows 为 zip，Linux 为 tar.gz）",
       name.endswith(".zip") if build.IS_WINDOWS else name.endswith(".tar.gz"),
       name)

    # ---- 2. 同版本资产全收：安装包 + 绿色版（+ Linux 的 deb）；其它版本不混入 ----
    tmp = Path(temp_dir("release_assets_"))
    # 安装包只有 Windows 出（Inno Setup），所以名字固定成 windows 平台标记；
    # 绿色版随本机平台（build.PORTABLE_TEMPLATE 是平台相关的）。
    installer = tmp / f"gujitools_setup_{version}_windows-x86_64.exe"
    portable = tmp / name
    deb = tmp / build.DEB_TEMPLATE.format(version=version, arch="amd64")
    other_version = tmp / "gujitools_setup_1.0.0_windows-x86_64.exe"
    unrelated = tmp / "unrelated.txt"
    for path in (installer, portable, deb, other_version):
        path.write_bytes(b"x")
    unrelated.write_text("x", encoding="utf-8")

    real_dist = release.DIST
    release.DIST = tmp
    try:
        assets = release._find_assets(version)
        ok("同版本资产全收：安装包 + 绿色版 + deb（且不混入其它版本/无关文件）",
           set(assets) == {installer, portable, deb},
           str([path.name for path in assets]))
        ok("资产按文件名排序（顺序稳定）",
           assets == sorted(assets),
           str([path.name for path in assets]))

        try:
            release._find_assets("9.9.9")
        except release.ReleaseError as exc:
            message = str(exc)
            ok("找不到版本时，报错里带出 dist/ 现有版本",
               "9.9.9" in message and version in message, message)
        else:
            raise AssertionError("[FAIL] 版本缺失时没有报错")
    finally:
        release.DIST = real_dist

    # ---- 3. 客户端挑包：每种产物名都有**且只有**一种形态认它 ----
    windows_setup = UpdateTarget(PLATFORM_WINDOWS, FORM_SETUP, "amd64")
    windows_portable = UpdateTarget(PLATFORM_WINDOWS, FORM_PORTABLE, "amd64")
    linux_portable = UpdateTarget(PLATFORM_LINUX, FORM_PORTABLE, "amd64")
    linux_deb = UpdateTarget(PLATFORM_LINUX, FORM_DEB, "amd64")

    setup_name = f"gujitools_setup_{version}_windows-x86_64.exe"
    portable_win = f"gujitools_portable_{version}_windows-x86_64.zip"
    portable_linux = f"gujitools_portable_{version}_linux-x86_64.tar.gz"
    ok("Windows 安装版的名字只被「安装版」认（绿色版/其它形态都不认）",
       windows_setup.matches(setup_name)
       and not windows_portable.matches(setup_name)
       and not linux_portable.matches(setup_name)
       and not linux_deb.matches(setup_name),
       setup_name)
    ok("Windows 绿色版 zip 只被「Windows 绿色版」认（不会挤掉安装包）",
       windows_portable.matches(portable_win)
       and not windows_setup.matches(portable_win)
       and not linux_portable.matches(portable_win),
       portable_win)
    ok("Linux 绿色版 tar.gz 只被「Linux 绿色版」认",
       linux_portable.matches(portable_linux)
       and not linux_deb.matches(portable_linux)
       and not windows_setup.matches(portable_linux),
       portable_linux)
    ok("deb 产物名（build.DEB_TEMPLATE）只被「Linux deb 版」认",
       linux_deb.matches(deb.name)
       and not linux_portable.matches(deb.name)
       and not windows_setup.matches(deb.name),
       deb.name)

    # ---- 4. 四种资产名都能解析出版本号（发布脚本按它找同版本资产）----
    bad = [
        asset.name
        for asset in (installer, portable, deb)
        if release._parse_asset(asset.name) != version
    ]
    ok("安装包/绿色版/deb 三种资产名都能解析出版本号", not bad, f"解析失败={bad}")

