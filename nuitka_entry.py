"""Nuitka 打包统一入口：按可执行文件名路由 CLI / GUI。

背景
----
PyInstaller 方案（guji.spec）编译两个入口、共享一份 ``_internal``；Nuitka 只认
**一个**主入口（multidist 按「主文件名」分发，而发布名 ``guji`` / ``guji-desktop``
与仓库里的入口文件名对不上），因此这里提供单一主入口，编译后把产物二进制复制
成 ``guji`` / ``guji-desktop`` 两个名字，运行时按**自己的文件名**路由——产物形态
（一个目录、两个可执行、依赖只落地一份）与 PyInstaller 方案完全一致。

路由规则
--------
- 文件名（去后缀）为 ``guji-desktop`` → GUI / worker / 扫描 / YOLO 服务
  （分支见 ``desktop/entry.py``，worker 子进程由 GUI 以 ``sys.executable
  --worker`` 拉起，文件名不变、自然落回本入口）；
- 其余一律 → CLI（``cli/entry.py``）。默认收敛到 CLI：改名/未知名字最坏也
  只是拿到了命令行，不会误拉起界面。
"""

import multiprocessing
import sys
from pathlib import Path

#: 与 build.py 的 GUI_EXE（去后缀）对齐：改名必须两处同步。
DESKTOP_EXE_STEM = "guji-desktop"


def is_desktop_invocation() -> bool:
    """当前进程是否以 ``guji-desktop`` 这个名字被启动。"""
    return Path(sys.argv[0] or "").stem.lower() == DESKTOP_EXE_STEM


def main() -> int:
    """按可执行文件名路由到对应入口并执行。

    CLI 分支内部会 ``sys.exit``（退出码透传），不会返回；GUI 分支返回退出码。
    """
    if is_desktop_invocation():
        from desktop.entry import main as desktop_main

        return desktop_main()

    from cli.entry import main as cli_entry_main

    cli_entry_main()  # 内部 sys.exit(cli_main())，正常不会走到这里
    return 0


if __name__ == "__main__":
    # extract 的渲染并发是多进程，会 spawn 子进程；Nuitka 原生支持
    # multiprocessing，freeze_support() 在此为无害调用（PyInstaller 专用语义）。
    multiprocessing.freeze_support()
    sys.exit(main())
