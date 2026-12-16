# -*- coding: utf-8 -*-
"""支持 python -m desktop 与 hupper -m desktop 热重载开发。

⚠️ **不要在模块顶层 import desktop.app / PySide6**：GUI 入口的启动守卫
（``desktop/entry.py::_ensure_qt_screen_patched``，给 Qt6Gui.dll 打空屏补丁）
必须赶在第一条 PySide6 导入之前执行；顶层导入会把 Qt 提前加载进进程，补丁
既落不了盘也对本次进程无效。因此与 ``desktop.py`` 一样只保留薄路由。
"""

import sys

if __name__ == "__main__":
    # ⚠️ extract 渲染是多进程（见 utils/pdf_extract.render_pages_parallel）：
    #    spawn 子进程时本模块会以 __mp_main__ 被重新导入，靠此保护不会重跑 main()；
    #    打包环境还需要 freeze_support()（此处保留，两种入口行为一致）。
    import multiprocessing

    multiprocessing.freeze_support()
    from desktop.entry import main

    sys.exit(main())
