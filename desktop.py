"""gujitools 桌面端与 worker 统一入口（薄壳）。

- 启动 GUI：            python desktop.py   （或 hupper -m desktop 热重载开发）
- 子进程执行单个步骤： python desktop.py --worker --config <json>

路由实现体在 `desktop/entry.py`（GUI / worker / --scan-fonts / --yolo-service 的
分支与 GUI 启动前处理都在那里）。之所以拆开：`import desktop` 永远解析到
`desktop/` 包，desktop.py 的实现体在打包后无法按名导入；Nuitka 统一入口
（nuitka_entry.py）因此直接用 `desktop.entry.main`，本文件保持薄壳与源码运行
兼容（PyInstaller 打包入口仍是本文件，见 guji.spec）。
"""

import multiprocessing
import sys


if __name__ == "__main__":
    # ⚠️ extract 的渲染并发是**多进程**（utils/pdf_extract.render_pages_parallel），
    #    会 spawn 子进程。打包（PyInstaller）后**必须**先调 freeze_support():
    #    否则子进程重新执行本 exe 时会走 GUI 分支 —— 又拉起一个完整窗口。
    #    （非打包环境由 spawn 自己 import __mp_main__，靠上面的 `if __name__`
    #    保护即可；这里调用在两种环境下都安全。）
    multiprocessing.freeze_support()
    from desktop.entry import main

    sys.exit(main())
