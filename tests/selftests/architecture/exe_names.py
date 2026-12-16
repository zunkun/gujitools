# -*- coding: utf-8 -*-
"""可执行文件命名的**跨文件一致性**守卫。

背景（真实踩过）：把 GUI 产物从 `guji-gui.exe` 批量改名成 `guji-desktop.exe`
时，`build.py` / `guji_setup.iss` / `README.md` / `tools/smoke_frozen.py` 都改了，
**唯独漏掉 `guji.spec` 的 `name='guji-gui'`**——而 spec 才是产物名的真正来源。
后果不是报错，而是：

- PyInstaller 照样"构建成功"，dist 里躺着的却是 `guji-gui.exe`；
- `build.py` 的 `verify_outputs` 报"缺少 guji-desktop.exe"；
- 安装包的快捷方式指向一个不存在的文件。

产物名分散在四处（构建脚本常量、spec、安装脚本、冒烟脚本），靠人记必然漏。
本模块把它们钉在一起：改一处不改其它，这里就红。
"""

NAME = "exe_names"
DEPENDS: list[str] = []
TITLE = "可执行文件命名四处一致 + README 下载入口"

#: 改名前的旧名（2026-12-16 起产物名统一为 ``gujitools``）。
#: 除「安装脚本清理旧文件」与注释外，任何地方都不该再出现。
OLD_NAMES = ("guji-gui", "guji-desktop")
LEGACY = OLD_NAMES[0]

#: 必须与产物名保持同步的文件（相对仓库根）
SYNCED_FILES = (
    "build.py",
    "guji.spec",
    "guji_setup.iss",
    "tools/smoke_frozen.py",
    "README.md",
)


def run(ctx) -> None:
    import re
    from pathlib import Path

    from tests.selftests._context import ok

    import build

    root = Path(__file__).resolve().parents[3]
    texts = {
        name: (root / name).read_text(encoding="utf-8") for name in SYNCED_FILES
    }

    # ---- 1. build.py 的平台常量自洽 ----
    ok("build.py：Windows 的产物名带 .exe",
       build.GUI_EXE.endswith(".exe"),
       build.GUI_EXE)
    ok("build.py：GUI 产物名已更名为 gujitools",
       build.GUI_EXE == ("gujitools.exe" if build.IS_WINDOWS else "gujitools"),
       build.GUI_EXE)
    ok("build.py：CLI 可执行文件常量 CLI_EXE 已移除",
       not hasattr(build, "CLI_EXE"), "build.CLI_EXE 仍存在")

    spec_names = set(re.findall(r"name='([^']+)'", texts["guji.spec"]))
    expected = {"guji", build.GUI_EXE.removesuffix(".exe")}
    ok("guji.spec：GUI EXE + COLLECT 的 name 与 build.py 完全一致",
       spec_names == expected, f"spec={sorted(spec_names)} 期望={sorted(expected)}")

    # ---- 2. 安装包必须指向同一个 GUI 产物 ----
    iss = texts["guji_setup.iss"]
    gui_target = "{app}\\" + build.GUI_EXE
    # 指向「程序本体」的三处：卸载图标 + 开始菜单 + 桌面快捷方式
    # （开始菜单里另有一条卸载入口，Filename 是 {uninstallexe}，不算）
    app_lines = [
        line for line in iss.splitlines()
        if line.strip().startswith("UninstallDisplayIcon")
        or ("Filename:" in line and "{uninstallexe}" not in line)
    ]
    ok("guji_setup.iss：指向程序本体的快捷方式/卸载图标共 3 处",
       len(app_lines) == 3, f"{len(app_lines)} 处")
    ok("guji_setup.iss：这 3 处全部指向新 GUI 产物",
       all(gui_target in line for line in app_lines),
       "; ".join(line for line in app_lines if gui_target not in line))
    ok("guji_setup.iss：开始菜单里保留了卸载入口",
       any("{uninstallexe}" in line for line in iss.splitlines()
           if "Filename:" in line))

    legacy_iss_lines = [
        line.strip() for line in iss.splitlines()
        if any(old in line for old in OLD_NAMES)
    ]

    def _legacy_allowed(line: str, old: str) -> bool:
        """注释里解释改名来龙去脉是允许的；功能行只允许那条 InstallDelete。"""
        return line.startswith(";") or line.startswith(
            'Type: files; Name: "{app}\\' + old + '.exe"'
        )

    ok("guji_setup.iss：旧名只出现在注释与「升级时删掉旧 EXE」那些行",
       all(
           _legacy_allowed(line, old)
           for line in legacy_iss_lines
           for old in OLD_NAMES
           if old in line
       ),
       "; ".join(
           line for line in legacy_iss_lines
           for old in OLD_NAMES if old in line and not _legacy_allowed(line, old)
       ))
    ok("guji_setup.iss：确实保留着删掉旧 EXE 的行（否则旧版升级会留残留）",
       all(
           any(
               line.strip().startswith(
                   'Type: files; Name: "{app}\\' + old + '.exe"')
               for line in iss.splitlines()
           )
           for old in (*OLD_NAMES, "guji")
       ),
       "; ".join(legacy_iss_lines))

    # ---- 3. 冒烟脚本校验的路径同名 ----
    ok("tools/smoke_frozen.py：校验的是 build.GUI_EXE",
       "from build import GUI_EXE" in texts["tools/smoke_frozen.py"]
       and "dist / GUI_EXE" in texts["tools/smoke_frozen.py"],
       "smoke_frozen 里找不到 GUI 产物名引用")

    # ---- 4. 用户文档里的名要对得上 ----
    ok("README.md：产物说明提到 GUI 产物名",
       build.GUI_EXE in texts["README.md"])
    ok("README.md：worker 子进程说明用的是新名",
       f"{build.GUI_EXE} --worker" in texts["README.md"],
       f"README 缺少 {build.GUI_EXE} --worker 说明")

    # ---- 5. 旧名不许在功能位置残留 ----
    offenders = []
    for name in ("build.py", "guji.spec", "tools/smoke_frozen.py", "README.md"):
        for number, line in enumerate(texts[name].splitlines(), 1):
            if any(old in line for old in OLD_NAMES):
                offenders.append(f"{name}:{number}")
    ok("旧名 guji-gui / guji-desktop 已从 build.py / guji.spec / smoke_frozen / README 清干净",
       not offenders, "; ".join(offenders))

    # ---- 6. 用户手册（docs/guide）里也不许出现旧名 ----
    guide_hits = [
        f"{path.relative_to(root)}:{number}"
        for path in (root / "docs" / "guide").rglob("*.md")
        for number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), 1
        )
        if any(old in line for old in OLD_NAMES)
    ]
    ok("docs/guide/*.md 里没有旧产物名", not guide_hits, "; ".join(guide_hits))

    # ---- 7. README 的下载入口：指向「最新 Release 页」，让人自己去下 ----
    # README 顶部「下载（Windows）」是普通用户唯一的入口。用 releases/latest
    # 而不是某个具体版本的直链：写死版本号会随发版过期（用户会去找一个不存在的
    # 旧文件）。这里只钉「入口在不在」与「安装包命名规则是否同源」。
    readme = texts["README.md"]
    ok("README：有指向最新 Release 页的下载入口（第一屏就能下）",
       "releases/latest" in readme,
       "README 里找不到 releases/latest 链接")
    ok("README：说的是自己去 Release 页下载（不写死具体版本直链）",
       "releases/download/" not in readme,
       "README 里出现了某个具体版本的直链，发版后会过期")
    ok("README：安装包说明与 iss 命名规则同源（都是 gujitools_setup_ 前缀）",
       "gujitools_setup_" in readme
       and "OutputBaseFilename=gujitools_setup_{#VERSION}_{#BUILD_PLATFORM}" in iss,
       "README 里的安装包名与 guji_setup.iss 对不上")

