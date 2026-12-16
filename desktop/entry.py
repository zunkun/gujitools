"""gujitools 桌面端入口的路由实现体（GUI / worker / 扫描子进程）。

⚠️ 从顶层 ``desktop.py`` 迁入：``desktop.py`` 与 ``desktop/`` 包同名，Python 解析
``import desktop`` 永远得到**常规包**，所以 desktop.py 的 main() 在打包后无法被
其它编译模块按名导入。Nuitka 打包的统一入口（``nuitka_entry.py``）因此改从
``desktop.entry`` 导入；``desktop.py`` 保留为薄壳，源码运行（``python desktop.py``
或 ``hupper -m desktop``）行为不变。
"""

import os
import sys
from pathlib import Path

# Windows + Anaconda 环境常见 OpenMP 运行时重复，默认兜底放行
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")


def _purge_stale_qt_runtime() -> None:
    """删除覆盖安装/解压升级后残留的旧版 Qt 运行库（仅打包环境）。

    旧版产物把 ``Qt6*.dll`` / ``pyside6.abi3.dll`` / ``shiboken6.abi3.dll``
    放在 ``_internal/PySide6/``、``_internal/shiboken6/`` 下，新版统一放在
    ``_internal/`` 根。Inno 与解压覆盖都只覆盖同名文件，不删旧位置的文件；
    残留的旧 DLL 会被优先加载，与新 ``QtCore.pyd`` 的绑定版本不匹配，启动即报::

        ImportError: DLL load failed while importing QtCore: 找不到指定的程序

    判据：根目录同名文件存在，则子目录里的副本必是旧版残留（新版布局不会
    两处都放）。只在 ``sys._MEIPASS`` 存在（PyInstaller frozen）时执行，源码
    与 Nuitka（无 _MEIPASS）运行不受影响。
    """
    base = getattr(sys, "_MEIPASS", None)
    if not base:
        return
    internal = Path(base)
    for sub in ("PySide6", "shiboken6"):
        folder = internal / sub
        if not folder.is_dir():
            continue
        for stale in folder.glob("*.dll"):
            if not (internal / stale.name).is_file():
                continue
            try:
                stale.unlink()
            except OSError:
                # 文件被占用时删不掉（例如旧进程还在跑），忽略即可
                pass


def _prepare_gui_startup() -> None:
    """GUI 启动前的降本处理——必须在 ``import qfluentwidgets`` 之前跑。

    目前只做一件事：用轻量 stub 顶掉 ``darkdetect``。

    qfluentwidgets 顶层会 ``import darkdetect``，而它在 Windows 上首次导入要
    初始化 Windows Runtime 去读系统主题，**实测 294ms**（第二次导入只要 1.3ms）。
    本项目的主题是写死的（``desktop.app.main()`` 里 ``setTheme(Theme.LIGHT)``），
    探测结果根本不会被采纳，这笔钱是白花的。

    stub 覆盖 qfluentwidgets 实际用到的四个入口：

    - ``theme()`` → 恒为 ``"Light"``。注意 ``qconfig.theme`` 的 setter 会拿它
      去 ``Theme(t)``，所以必须是 "Light"/"Dark" 这种字面量，不能返回 None；
    - ``isDark()`` / ``isLight()``；
    - ``listener(cb)`` → 空实现（``SystemThemeListener.run()`` 在 win32 分支会
      调它并阻塞，而我们不需要跟随系统主题变化）。

    ⚠️ 写进 ``sys.modules`` 后会**永久屏蔽**真实的 darkdetect（之后的 import
    不再执行模块体），所以只在 GUI 分支调用，worker 子进程不受影响。
    """
    import types

    if "darkdetect" in sys.modules:
        return
    stub = types.ModuleType("darkdetect")
    # ⚠️ 往模块对象上挂属性：``ModuleType`` 没有这几个成员，用 ``setattr``
    #    避开静态检查（运行时与直接赋值完全一样）。
    setattr(stub, "theme", lambda: "Light")
    setattr(stub, "isDark", lambda: False)
    setattr(stub, "isLight", lambda: True)
    setattr(stub, "listener", lambda callback=None: None)
    sys.modules["darkdetect"] = stub


def _hide_auto_console() -> None:
    """Windows 下隐藏「双击启动时自动创建的控制台窗口」（Nuitka 打包专用）。

    PyInstaller 的 GUI 用 windowed 模式没有控制台；Nuitka 方案是 console 子系统
    （否则 ``guji`` 命令行没输出），双击 ``guji-desktop.exe`` 会弹一个空控制台。
    处理方式：仅当控制台是**本进程自己带起来的**（GetConsoleProcessList 只有
    自己，即双击/启动器场景）才隐藏——从终端里启动调试时控制台属于用户的
    终端，保留不动。设 ``GUJI_KEEP_CONSOLE=1`` 可整体关掉这一行为。
    """
    if sys.platform != "win32" or os.environ.get("GUJI_KEEP_CONSOLE") == "1":
        return
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
        user32 = ctypes.windll.user32  # type: ignore[attr-defined]
        attached = (ctypes.c_ulong * 1)()
        if kernel32.GetConsoleProcessList(attached, 1) <= 1:
            user32.ShowWindow(kernel32.GetConsoleWindow(), 0)  # SW_HIDE
    except Exception:
        # 拿不到控制台句柄就算了，不影响 GUI 启动
        pass


def _ensure_qt_screen_patched() -> None:
    """启动期给本进程将要加载的 ``Qt6Gui.dll`` 补「空屏」补丁（Windows）。

    ⚠️ **必须在 import desktop.app（第一条 PySide6 导入）之前调用**：DLL 一旦
    加载进进程，文件被占用且已映射代码段改不了；这时再打补丁对本次进程无效。
    开发环境（site-packages/PySide6）与打包环境（_MEIPASS 下）都走这里：
    已补过就跳过、不写盘；未补且字节模式匹配（版本相符）才备份并打补丁；
    模式/版本对不上则拒绝修改。细节与判据见 ``utils/qt_screen_guard.py``。
    """
    if sys.platform != "win32":
        return
    try:
        from utils.qt_screen_guard import ensure_qt_screen_patched

        ensure_qt_screen_patched()
    except Exception:  # noqa: BLE001 - 启动守卫绝不该拦启动
        pass


def main() -> int:
    """桌面端统一入口：按参数路由到 GUI / worker / 扫描子进程。

    若命令行含 ``--worker`` 则作为 GUI 子进程执行 desktop.worker.main()，
    ``--scan-fonts`` 作为字体扫描子进程（GUI 侧派生，见
    ``desktop.services.font_catalog``），否则启动 GUI（desktop.app.main()）。
    返回值为进程退出码。
    """
    # 常驻 YOLO 服务**只属于 desktop 侧**（原则：cli 与 desktop 是两套系统、内存
    # 不互通；CLI 在自己的入口 cli/entry.py 里显式置 0，一次性任务用完即释放）。
    # 在这里 setdefault，GUI 进程与它派生的所有 worker 子进程都会带上这个标记，
    # 检测于是交给常驻服务、模型全局只加载一次。用 setdefault 而非直接赋值：
    # 外部显式设 0 仍可整体关掉（排障用）。
    os.environ.setdefault("GUJI_YOLO_SERVICE", "1")

    if "--yolo-service" in sys.argv:
        # 常驻 YOLO 服务进程：desktop 侧的检测按需把它拉起来，之后 desktop 的
        # 多次执行共用这一份模型（见 functions/yolo_service.py）。放在这里早分支，
        # 服务进程不必付 GUI/worker 那套导入。
        from functions.yolo_service import serve

        return serve()

    if "--scan-fonts" in sys.argv:
        # 字体扫描子进程（打包环境专用分支）：fontTools 逐字体解 cmap 是十几秒的
        # 纯 Python 活，放进 GUI 进程会攥着 GIL 把界面拖慢一倍以上。GUI 侧
        # （desktop/services/font_catalog.py）因此另起本 exe 来扫——源码运行时走
        # ``python -m utils.font_scan``，打包后 exe 不认 ``-m``，故留这个早分支。
        # 放在 GUI 导入之前：子进程不该为扫字体付 PySide6/qfluentwidgets 的启动费。
        from utils.font_scan import cli_main

        return cli_main(sys.argv)

    if "--worker" in sys.argv:
        from desktop.worker import main as worker_main

        return worker_main()

    # GUI 主进程**禁止**加载 YOLO 模型（onnxruntime 等重依赖不许进界面
    # 进程，见 AGENTS.md 分层守卫）：服务没走成时宁可报错，也不回落到本进程内。
    # ⚠️ 只放在 GUI 分支：worker 子进程允许回落（它本来就是一次性的重活进程），
    # 常驻服务进程自己更不需要这个开关。
    os.environ.setdefault("GUJI_YOLO_REQUIRE_SERVICE", "1")

    # ⚠️ 必须在 import desktop.app（第一条 PySide6 导入）之前跑：
    #    混在 _internal/PySide6 下的旧 Qt DLL 会让这一步直接 ImportError。
    _purge_stale_qt_runtime()
    # ⚠️ 必须在 import desktop.app（第一条 PySide6 导入）之前：已加载的 Qt6Gui.dll
    #    不能就地改，补丁要在这之前落盘（开发环境与打包环境同一入口）。
    _ensure_qt_screen_patched()
    _prepare_gui_startup()
    # Nuitka 产物是 console 子系统（CLI 分支需要），双击 GUI 时把自动弹出的
    # 控制台藏掉（见函数说明；PyInstaller 产物无 _MEIPASS 之外无影响——它
    # 本来就没有控制台，GetConsoleWindow 为 None，函数体自然不动作）。
    _hide_auto_console()

    from desktop.app import main as app_main

    return app_main()
