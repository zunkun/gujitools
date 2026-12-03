"""CLI 入口的路由实现体。

⚠️ 从顶层 ``cli.py`` 迁入：``cli.py`` 与 ``cli/`` 包同名，Python 解析 ``import cli``
永远得到**常规包**（见 ``cli/__init__.py`` 说明），所以 cli.py 的 main() 在打包后
无法被其它编译模块按名导入。Nuitka 打包的统一入口（``nuitka_entry.py``）因此
改从 ``cli.entry`` 导入；``cli.py`` 保留为薄壳，源码运行（``python cli.py``）
行为不变。
"""

import os
import signal
import sys

# ⚠️ CLI **不使用**常驻 YOLO 服务（原则：cli 与 desktop 是两套系统，内存不互通）。
# CLI 的每次执行都是一次性任务：模型在本进程内加载、进程退出即释放，不占常驻内存。
# 常驻服务只属于 desktop（见 desktop/entry.py，它会把 GUJI_YOLO_SERVICE 置 1 并
# 传给自己的 worker 子进程）。这里显式置 0，防止任何函数层代码误把 CLI 的检测
# 交给常驻服务。必须先于 cli.__main__ / functions 的任何导入执行。
os.environ["GUJI_YOLO_SERVICE"] = "0"

# Windows 上 stdout/stderr 默认编码为 cp936(GBK)，IDE 集成终端按 UTF-8 解码
# 会导致中文乱码。启动时强制重配置为 UTF-8。
if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            # getattr 规避 TextIO 类型未声明 reconfigure 的报错
            getattr(_stream, "reconfigure")(encoding="utf-8", errors="replace")

from cli.__main__ import main as cli_main


def main() -> None:
    """程序主入口：注册信号处理并委托给 CLI 层。"""

    # 捕获 Ctrl+C，避免打印 traceback
    def _handle_sigint(signum, frame):
        print("\n中断：已收到退出信号，正在终止...")
        sys.exit(130)

    try:
        signal.signal(signal.SIGINT, _handle_sigint)
    except Exception:
        # 某些平台（如部分 Windows 控制台）不支持 signal 注册
        pass

    # 委托给 CLI 层执行命令解析与功能分发，并将其退出码透传给进程
    sys.exit(cli_main())
