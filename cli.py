"""

gujitools 命令行工具（CLI entry）。

古籍处理命令行工具（gujitools），提供 PDF 提取、文本区域检测/裁剪、去底色等功能。

启动方式:
    python cli.py <command> [options]
    或 `python -m cli <command> [options]`（走 cli/__main__.py，同一份实现）
    或打包后: guji <command> [options]

路由实现体在 `cli/entry.py`（含 GUJI_YOLO_SERVICE=0、SIGINT 注册等）——本文件
只做转发。之所以拆开：`import cli` 永远解析到 `cli/` 包（见 `cli/__init__.py`），
cli.py 的实现体在打包后无法按名导入；Nuitka 统一入口（nuitka_entry.py）因此
直接用 `cli.entry.main`，cli.py 保持薄壳与源码运行兼容。

命名说明：顶层入口与 GUI 侧对齐——`cli.py` / `desktop.py` 是**两个平行的可执行
入口**，CLI 的实现体在 `cli/` 包里（`cli/__main__.py`），桌面端在 `desktop/`
包里。不叫 `main.py` 是因为本程序有 cli 与 desktop 两个入口，"main" 说不清是
哪一个。
"""

import multiprocessing
import sys


if __name__ == "__main__":
    # ⚠️ extract 的渲染并发是**多进程**，会 spawn 子进程。打包后必须靠
    #    freeze_support() 让子进程走 spawn_main 而不是重新执行 guji.exe。
    multiprocessing.freeze_support()
    from cli.entry import main

    main()
