# -*- coding: utf-8 -*-
"""「定位图片资源/打开目录」的跨平台路由（用户 2026-12-01 Linux 报错）。

报障形态：Linux 上右键「定位图片资源」直接抛
``FileNotFoundError: [Errno 2] 没有那个文件或目录: 'explorer'``——
``reveal_in_explorer`` / ``reveal_dir`` 原是纯 Windows 实现（``explorer /select,``
与 ``os.startfile`` 都是 Windows 专属）。本用例钉住三件事：

1. **路由分平台**：Windows ``explorer /select,``、macOS ``open -R``、Linux 先
   dbus ``FileManager1.ShowItems``（gdbus → dbus-send 两条）再退「只开所在
   目录」；目录一律"直接打开"（``os.startfile`` / ``open`` / ``xdg-open``）；
2. **永不抛**：可执行不存在/拉不起来一律返回 ``False``，不炸全局异常钩子
   （调用方靠返回值走回退提示，见 ``locate_resource`` 用例）；
3. **回退链**：Linux 下 dbus 两条路都失败 → 至少打开**所在目录**。
"""

NAME = "reveal_platform"
DEPENDS: list[str] = []
TITLE = "定位资源/打开目录的跨平台路由"


def run(ctx) -> None:
    from pathlib import Path

    from tests.common.tmpdir import temp_dir
    from tests.selftests._context import ok

    import desktop.utils.files as files_mod

    src = Path(temp_dir("reveal_")) / "0001.png"
    src.write_bytes(b"x")
    parent = src.parent

    # ---- 1. reveal_in_explorer：三个平台的文件/目录路由 ----
    spawned: list[tuple] = []
    dbused: list[tuple] = []
    opened: list[Path] = []
    originals = {
        name: getattr(files_mod, name)
        for name in ("_platform", "_spawn_opener", "_dbus_show_items", "_open_directory")
    }

    def install(platform: str, dbus_ok: bool = False) -> None:
        spawned.clear()
        dbused.clear()
        opened.clear()
        files_mod._platform = lambda: platform
        files_mod._spawn_opener = (
            lambda args: spawned.append(tuple(args)) or True
        )
        files_mod._dbus_show_items = (
            lambda args: dbused.append(tuple(args)) or dbus_ok
        )
        files_mod._open_directory = (
            lambda p: opened.append(Path(p)) or True
        )

    try:
        install("win32")
        ok("Windows 定位文件：explorer /select, 与路径是两个参数",
           files_mod.reveal_in_explorer(src)
           and len(spawned) == 1
           and spawned[0][0] == "explorer"
           and spawned[0][1] == "/select,"
           and spawned[0][2] == str(src)
           and not dbused,
           f"spawned={spawned}")
        ok("Windows 定位目录：直接打开目录（os.startfile 一层）",
           files_mod.reveal_in_explorer(parent)
           and opened[-1] == parent and len(spawned) == 1,
           f"opened={opened}")

        install("darwin")
        ok("macOS 定位文件：open -R <文件>",
           files_mod.reveal_in_explorer(src)
           and spawned[-1] == ("open", "-R", str(src)),
           str(spawned))
        ok("macOS 定位目录：open <目录>",
           files_mod.reveal_in_explorer(parent)
           and opened[-1] == parent,
           str(opened))

        install("linux", dbus_ok=True)
        ok("Linux 定位文件：走 dbus FileManager1.ShowItems（不再找 explorer）",
           files_mod.reveal_in_explorer(src)
           and len(dbused) == 1
           and "org.freedesktop.FileManager1.ShowItems" in " ".join(dbused[0])
           and not spawned,
           f"dbused={dbused} spawned={spawned}")

        install("linux", dbus_ok=False)
        ok("Linux dbus 两条路都不通 → 退到打开所在目录（不静默不抛）",
           files_mod.reveal_in_explorer(src)
           and len(dbused) == 2  # gdbus 与 dbus-send 各试了一次
           and opened[-1] == parent,
           f"dbused={dbused} opened={opened}")

        gone = Path(temp_dir("reveal_gone_")) / "nope.png"  # 不创建
        spawned.clear()
        opened.clear()
        ok("路径不存在：返回 False（调用方按回退处理，不抛）",
           files_mod.reveal_in_explorer(gone) is False
           and not spawned and not opened,
           f"spawned={spawned} opened={opened}")
    finally:
        for name, value in originals.items():
            setattr(files_mod, name, value)

    # ---- 2. _open_directory：目录命令本身也分平台 ----
    started: list[str] = []
    import os

    had_startfile = hasattr(os, "startfile")
    original_startfile = getattr(os, "startfile", None)
    os.startfile = started.append  # type: ignore[assignment]
    try:
        files_mod._spawn_opener = (
            lambda args: spawned.append(tuple(args)) or True
        )
        spawned.clear()
        for platform, expect in (
            ("win32", "startfile"),   # 走 os.startfile，不 Popen
            ("darwin", "open"),       # Popen ["open", dir]
            ("linux", "xdg-open"),    # Popen ["xdg-open", dir]
        ):
            files_mod._platform = lambda p=platform: p
            started.clear()
            spawned.clear()
            ok(f"{platform} 打开目录：{expect}",
               files_mod._open_directory(parent)
               and ((expect == "startfile" and not spawned)
                    or (len(spawned) == 1 and spawned[0][0] == expect
                        and spawned[0][1] == str(parent)
                        and not started)),
               f"spawned={spawned} started={started}")
    finally:
        if had_startfile:
            os.startfile = original_startfile  # type: ignore[assignment]
        else:
            del os.startfile  # type: ignore[attr-defined]
        files_mod._platform = originals["_platform"]
        files_mod._spawn_opener = originals["_spawn_opener"]

    # ---- 3. reveal_dir：同样跨平台（以前是裸 os.startfile，Linux 上 AttributeError）----
    try:
        files_mod._open_directory = (
            lambda p: opened.append(Path(p)) or True
        )
        opened.clear()
        ok("reveal_dir 走统一目录打开（当前平台不抛、不弹）",
           files_mod.reveal_dir(parent) and opened[-1] == parent,
           str(opened))
        ok("reveal_dir 对不存在的目录：False 不弹",
           files_mod.reveal_dir(gone) is False and len(opened) == 1,
           str(opened))
    finally:
        files_mod._open_directory = originals["_open_directory"]
