#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""修复 Qt6Gui.dll ``QHighDpiScaling::screenForPosition`` 空指针崩溃的 CLI。

核心实现与启动守卫共享 :mod:`utils.qt_screen_guard`（纯标准库；本脚本只是
命令行外壳，加上 ``--restore`` 备份还原）。

背景：``QPlatformScreen::screen()`` 在显示器重配置期间可能返回 null，
``screenForPosition`` 的 ``onScreen`` lambda 直接调 ``screen()->geometry()``
没有判空 ⇒ 访问违例。Qt 6.10/6.11/6.12/dev 截至 2026-12-16 均未修。

补丁把函数内两处无判空 ``call screen()`` 改成跳到 ``int3`` 代码洞里的
20 字节 trampoline（非空走原路径、空则走原 ``onScreen == false`` 回退，
两条路径都保持栈平衡与 rcx/``this`` 不变）：

    push rcx             ; 保存 this + 对齐栈
    call screen()        ; 原样执行
    test rax, rax        ; 判空
    jne  +7              ; 非空 → 末尾 pop rcx; ret 回原调用点后
    pop  rcx             ; 空 → 恢复 this
    pop  rdx             ; 丢掉 call cave 压入的返回地址（栈平衡）
    jmp  <null 回退点>
    pop  rcx
    ret

用法::

    python tools/patch_qt_screen_null.py --check [dll...]   # 只报告
    python tools/patch_qt_screen_null.py --patch [dll...]   # 幂等；旧版补丁自动重打
    python tools/patch_qt_screen_null.py --verify [dll...]  # 打印语义正确的 trampoline 数
    python tools/patch_qt_screen_null.py --restore [dll...] # 从 .orig-* 备份还原

不传 dll 时自动探测：dist/guji、安装版 AppData、当前环境 PySide6。
字节模式/版本对不上时拒绝修改；补丁前备份 ``Qt6Gui.dll.orig-<文件版本>``。
"""

from __future__ import annotations

import shutil
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils import qt_screen_guard as guard  # noqa: E402

BACKUP_GLOB = "Qt6Gui.dll.orig-*"


def _targets(args: list[str]) -> list[Path]:
    if args:
        return [Path(a) for a in args]
    out: list[Path] = []
    for p in (
        PROJECT_ROOT / "dist/guji/_internal/PySide6/Qt6Gui.dll",
        PROJECT_ROOT / "dist/guji/_internal/Qt6Gui.dll",
        Path.home() / "AppData/Local/Programs/guji/_internal/PySide6/Qt6Gui.dll",
        Path.home() / "AppData/Local/Programs/guji/_internal/Qt6Gui.dll",
    ):
        if p.is_file():
            out.append(p)
    try:
        current = guard.locate_qt6gui_dll()
    except Exception:  # noqa: BLE001
        current = None
    if current is not None and current.is_file():
        out.append(current)
    seen: set[str] = set()
    unique: list[Path] = []
    for p in out:
        key = str(p).lower()
        if key not in seen:
            seen.add(key)
            unique.append(p)
    return unique


def _do_check(dll: Path) -> None:
    info = guard.inspect_dll(dll)
    status = info["status"]
    if status == "patched":
        print(f"  已补丁（{info['sites']} 处）")
    elif status == "patchable":
        print("  可补丁（2 处）")
    elif status == "legacy":
        print(f"  {info['reason']}")
    else:
        print(f"  不适用：{info['reason']}")


def _do_patch(dll: Path) -> bool:
    info = guard.inspect_dll(dll)
    if info["status"] == "patched":
        print("  [SKIP] 已补丁（2 处），不重复改写")
        return True
    result = guard.patch_dll(dll)
    if result["action"] == "patched":
        for i in range(2):
            print(f"  [PATCH] 已写入 trampoline {i + 1}/2")
        print(f"  [OK  ] {dll.name} 已写盘")
        return True
    if result["action"] == "already":
        print("  [SKIP] 已补丁（2 处），不重复改写")
        return True
    print(f"  [SKIP] {result.get('reason') or '不适用'}")
    return False


def _do_verify(dll: Path) -> int:
    info = guard.inspect_dll(dll)
    count = int(info.get("sites") or 0) if info["status"] == "patched" else 0
    print(count)
    return count


def _do_restore(dll: Path) -> bool:
    baks = sorted(dll.parent.glob(BACKUP_GLOB))
    if not baks:
        print(f"  [SKIP] {dll.name}: 没有备份")
        return False
    shutil.copy2(baks[-1], dll)
    print(f"  [REST] {dll.name} ← {baks[-1].name}")
    return True


def main(argv: list[str]) -> int:
    mode = None
    rest: list[str] = []
    for a in argv:
        if a in ("--check", "--patch", "--restore", "--verify"):
            mode = a
        else:
            rest.append(a)
    if mode is None:
        print(__doc__)
        return 2
    targets = _targets(rest)
    if not targets:
        print("没有找到目标 Qt6Gui.dll（dist / 安装版 / 当前环境）")
        return 1
    rc = 0
    for dll in targets:
        print(f"◆ {dll}")
        if mode == "--check":
            _do_check(dll)
        elif mode == "--patch":
            if not _do_patch(dll):
                rc = 1
        elif mode == "--verify":
            _do_verify(dll)
        else:
            if not _do_restore(dll):
                rc = 1
    return rc


if __name__ == "__main__":
    started = time.monotonic()
    sys.exit(main(sys.argv[1:]))
