# -*- coding: utf-8 -*-
"""Qt 空屏补丁自测（2026-11-22）。

背景：安装版反复原生崩溃（5 次签名一致：``QScreen::geometry`` 对空指针），
根因是 qtbase ``qhighdpiscaling.cpp`` 的 ``onScreen`` lambda 里
``platformScreen->screen()->geometry()`` 无空值防护——显示器重配置（息屏/
唤醒/热插拔/DPI 变化）瞬间 ``QPlatformScreen::screen()`` 返回 null 即崩。
Qt 6.11/6.12/dev 均未修，由 ``tools/patch_qt_screen_null.py`` 对
``Qt6Gui.dll`` 做字节级补丁（build.py 瘦身后自动执行）。

断言线：

1. 静态契约：build.py 有补丁步骤、requirements.txt 有 pefile/capstone；
2. 工具在真实 Qt6Gui.dll（dist / 安装版，取其一）上 check → 副本 patch →
   check 必须呈现「可补丁 → 已补丁（2 处）」的完整状态机；
3. 补丁后两处调用点确实指向 trampoline，且 trampoline 的 ``call`` 目标
   解析回 ``QPlatformScreen::screen``、``je`` 目标落在
   ``screenForPosition`` 函数体内（回退语义正确的字节级证据）；
4. 幂等：对已补丁副本再次 patch 必须跳过，不得二次写洞。
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

NAME = "qt_screen_null_patch"
DEPENDS: list[str] = []
TITLE = "Qt 空屏补丁（Qt6Gui.dll screenForPosition 判空）"

_TOOL = "tools/patch_qt_screen_null.py"


def run(ctx) -> None:
    from tests.selftests._context import ok

    root = Path(__file__).resolve().parents[3]

    # ---------------- 1. 静态契约 ----------------
    build_src = (root / "build.py").read_text(encoding="utf-8")
    ok("build.py 瘦身后执行 Qt 空屏补丁",
       '("Qt 空屏补丁"' in build_src and "patch_qt_screen_null(dist_dir)" in build_src)
    req = (root / "requirements.txt").read_text(encoding="utf-8")
    ok("requirements.txt 声明补丁依赖（pefile + capstone）",
       "pefile>=" in req and "capstone>=" in req)
    ok("补丁工具存在", (root / _TOOL).is_file())

    # ---------------- 2. 找一个真实 Qt6Gui.dll ----------------
    candidates = [
        root / "dist/guji/_internal/PySide6/Qt6Gui.dll",
        Path.home() / "AppData/Local/Programs/guji/_internal/PySide6/Qt6Gui.dll",
    ]
    try:
        import PySide6  # noqa: F401

        candidates.append(Path(PySide6.__file__).parent / "Qt6Gui.dll")
    except ImportError:
        pass
    dll = next((p for p in candidates if p.is_file()), None)
    if dll is None:
        ok("找到可测的 Qt6Gui.dll", False, "dist / 安装版 / 当前环境都没有——本用例剩余断言全部跳过")
        return
    ok("找到可测的 Qt6Gui.dll", True, str(dll))

    work = Path(ctx.tmp) / "qt_screen_null_patch"
    work.mkdir(parents=True, exist_ok=True)
    copy = work / "Qt6Gui.dll"

    def tool(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(root / _TOOL), *args],
            cwd=str(root), capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=300,
        )

    # ---------------- 3. check → patch → check 状态机 ----------------
    before = tool("--check", str(dll))
    ok("check 真实 DLL 退出码 0", before.returncode == 0, before.stderr[-300:])
    state = before.stdout.strip().splitlines()[-1] if before.stdout.strip() else ""
    ok("check 输出已补丁或可补丁", ("已补丁" in state or "可补丁" in state), state)

    import shutil

    # 测试对象：优先用 .orig-* 备份（保证是未补丁的原始字节）；没有备份且
    # DLL 本身未补丁时用 DLL 本体；DLL 已补丁且无备份时补丁测试只能跳过。
    baks = sorted(dll.parent.glob(dll.name + ".orig-*"))
    if baks:
        subject = baks[-1]
    elif "已补丁" in state:
        subject = None
        ok("无备份且已补丁：补丁状态机断言跳过", True)
    else:
        subject = dll

    if subject is not None:
        shutil.copy2(subject, copy)
        patched = tool("--patch", str(copy))
        ok("副本 patch 退出码 0", patched.returncode == 0,
           (patched.stderr or patched.stdout)[-300:])
        ok("补丁动作写了两处", patched.stdout.count("[PATCH]") == 2, patched.stdout[-400:])

        after = tool("--check", str(copy))
        ok("补丁后 check = 已补丁（2 处）", "已补丁（2 处）" in after.stdout, after.stdout[-200:])

        # ---------------- 4. 字节级证据 ----------------
        # --verify 打印「语义正确的 trampoline 数」：call 指回
        # QPlatformScreen::screen 且 je 回退目标落在 screenForPosition 函数体内
        probe = tool("--verify", str(copy))
        lines = [ln for ln in (probe.stdout or "").splitlines() if ln.strip()]
        ok("两个 trampoline 均正确：call→QPlatformScreen::screen，je→函数体内",
           bool(lines) and lines[-1].strip() == "2",
           (probe.stdout or probe.stderr)[-400:])

        # ---------------- 5. 幂等 ----------------
        again = tool("--patch", str(copy))
        ok("重复 patch 被跳过", again.returncode == 0 and "[SKIP]" in again.stdout,
           (again.stdout or again.stderr)[-300:])

    # ---------------- 6. 启动期守卫（utils.qt_screen_guard） ----------------
    from utils import qt_screen_guard as guard

    entry_src = (root / "desktop" / "entry.py").read_text(encoding="utf-8")
    guard_call = entry_src.find("_ensure_qt_screen_patched()")
    app_import = entry_src.find("from desktop.app import")
    ok("GUI 入口在 import desktop.app 之前跑空屏守卫",
       guard_call != -1 and app_import != -1 and guard_call < app_import,
       f"guard={guard_call} app={app_import}")
    ok("守卫接线在 Windows 下调用 ensure_qt_screen_patched",
       "ensure_qt_screen_patched" in entry_src and "sys.platform" in entry_src)
    main_src = (root / "desktop" / "__main__.py").read_text(encoding="utf-8")
    ok("python -m desktop 不在顶层导入 desktop.app（走 desktop.entry 薄路由）",
       "from desktop.app import" not in main_src
       and "from desktop.entry import main" in main_src)
    guard_src = (root / "utils" / "qt_screen_guard.py").read_text(encoding="utf-8")
    import ast

    guard_imports = [
        node for node in ast.walk(ast.parse(guard_src))
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]
    guard_import_names = [
        alias.name for node in guard_imports
        if isinstance(node, ast.Import) for alias in node.names
    ] + [
        node.module or "" for node in guard_imports if isinstance(node, ast.ImportFrom)
    ]
    ok("守卫模块不导入 PySide6 / Qt（只查路径、不加载 Qt）",
       not any(name.split(".")[0] in ("PySide6", "shiboken6", "PyQt6")
               for name in guard_import_names), str(guard_import_names))

    found = guard.locate_qt6gui_dll()
    ok("守卫能定位当前环境的 Qt6Gui.dll",
       found is not None and found.is_file(), str(found))
    if subject is not None:
        info = guard.inspect_dll(subject)
        ok("守卫识别未补丁 DLL 为可补丁（恰好 2 处）",
           info["status"] == "patchable", str(info))
        gcopy = work / "Qt6Gui_guard.dll"
        shutil.copy2(subject, gcopy)
        res = guard.patch_dll(gcopy)
        ok("守卫补丁成功（action=patched）",
           res["status"] == "patched" and res["action"] == "patched", str(res))
        probe_g = tool("--verify", str(gcopy))
        lines_g = [ln for ln in (probe_g.stdout or "").splitlines() if ln.strip()]
        ok("守卫写的 trampoline 命令行工具验出 2 处",
           bool(lines_g) and lines_g[-1].strip() == "2",
           (probe_g.stdout or probe_g.stderr)[-200:])
        snap = gcopy.read_bytes()
        res2 = guard.patch_dll(gcopy)
        ok("守卫幂等：已补丁不改写一个字节",
           res2["action"] == "already" and gcopy.read_bytes() == snap, str(res2))
        back_check = tool("--check", str(gcopy))
        ok("守卫补丁后命令行工具 check = 已补丁（2 处）",
           "已补丁（2 处）" in back_check.stdout, back_check.stdout[-200:])
        ok("命令行工具补丁结果被守卫认可为已补丁",
           guard.inspect_dll(copy)["status"] == "patched", str(guard.inspect_dll(copy)))
    bad = work / "not_dll.bin"
    bad.write_bytes(b"MZ" + b"\0" * 64)
    bad_snap = bad.read_bytes()
    bad_res = guard.patch_dll(bad)
    ok("守卫对非 PE/未知版本文件拒绝修改",
       bad_res["action"] == "skipped" and bad.read_bytes() == bad_snap, str(bad_res))
