# -*- coding: utf-8 -*-
"""gujitools 桌面端主窗口：左侧导航壳层（任务管理 + 独立模块）。"""

from __future__ import annotations
import os
import sys
from PySide6.QtCore import QSize, QTimer
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget
from PySide6.QtGui import QIcon
from qfluentwidgets import setTheme, Theme
# ⚠️ 无边框**主窗口**基类（背后是 WindowsFramelessMainWindow：frameless 标志 +
# 原生命中测试的拖拽/缩放/贴边）。直接取自 ``qframelesswindow``——它是
# qfluentwidgets 的依赖（qfluentwidgets 自己就在 import 它），所以不是新依赖。
from qframelesswindow import FramelessMainWindow
from desktop.components.update_banner import UpdateBanner
from desktop.shell import NAV_COMPACT_WIDTH, ModuleShell
from desktop.store import TaskStore
from desktop.ui import theme as T
from desktop.ui.menu import install_title_bar
from desktop.ui.native_minimize import enable_native_minimize
from desktop.utils.icon import rounded_window_icon
from desktop.ui.style import apply_app_style
from desktop.ui.window_size import apply_window_size
from desktop.utils.files import package_dir
from desktop.workers import WorkerHost

#: 主窗口标题（仅显示用；单例激活**不**按标题找窗口——开发版与正式版标题
#: 相同，两个窗口同开时按标题找会激活错构建，见 desktop/single_instance.py）
WINDOW_TITLE = "古籍重製"

#: 主窗口**期望**尺寸与最小尺寸（逻辑像素）。**只是期望**：真正落地前会按屏幕
#: 可用区域夹一次（见 desktop/ui/window_size.py），否则 1920×1080 @125% 的
#: 机器上 920 高会顶到任务栏后面去。截图脚本也复用这两个常量，别再写一份。
#:
#: 因为默认启动即最大化（见 WINDOW_START_MAXIMIZED），这两个值的实际角色是
#: **还原尺寸**：用户点标题栏的「还原」按钮/双击标题栏时落到的大小。
#:
#: ⚠️ 最小宽度**要把左侧导航栏那一截算进去**（2026-10-02）：1080 是**正文区**
#: 的设计下限（四个步骤的参数表单在这个宽度下才不被挤扁——第三步的输入框
#: 226px，再窄就掉到 178px），而壳层的导航栏是**常驻外框**、折叠时也占
#: ``NAV_COMPACT_WIDTH``。只写 1080 的话，用户在最小窗口下就正好少这 48px，
#: `tests/selftests/ui/panel_label_fit.py` 的 200px 下限当场就红（实测 178px）。
#: 屏幕不够宽时 window_size.apply_window_size 会把最小尺寸再夹下来，不影响小屏。
CONTENT_MIN_WIDTH = 1080
WINDOW_SIZE = QSize(1440, 920)
WINDOW_MIN_SIZE = QSize(CONTENT_MIN_WIDTH + NAV_COMPACT_WIDTH, 720)

#: 启动时是否直接最大化（用户 2026-10-01 定：「我这个 1920 的屏幕默认就占满
#: 屏幕吧，现在默认宽度跟 1920 差不了多少，最大化最小化没什么意义」）。
#:
#: 理由成立：夹紧后的默认宽度已经是可用宽度的 94%（1536 → 1440），留的那 96px
#: 除了露出桌面什么用都没有；而本程序四个步骤的界面都是"越大越好"，用户开机
#: 十有八九第一件事就是按最大化。索性直接给。
#:
#: ⚠️ 保留了还原尺寸（WINDOW_SIZE）与最小尺寸（WINDOW_MIN_SIZE），所以「还原」
#: 依旧有意义——最大化不等于把窗口定死。这也是**只影响主窗口**的开关：图片
#: 预览/编辑/拼版选图等弹窗一律不最大化（用户明确要的是"程序"占满屏幕）。
WINDOW_START_MAXIMIZED = True


#: 启动后多久**后台静默**查一次更新（ms，用户 2026-10-15）。与详情页预热
#: （``MainWindow.PREWARM_DELAY_MS``）错开一点，别挤在启动那一瞬间抢网络/CPU。
STARTUP_UPDATE_CHECK_MS = 4000

#: 启动后多久把「YOLO 空闲预热」登记进后台队列（ms）。
#:
#: 登记不等于加载：真正预热还要等前台 GUI 连续 30 秒无输入、且没有模态窗口
#: （判据见 ``desktop.services.yolo_prewarm``）。这里只决定"什么时候进队列"，
#: 而队列按「详情页预热 → YOLO → 字体扫描」串行，所以这个延时必须**略晚于**
#: ``MainWindow.PREWARM_DELAY_MS``（1200）——早于它的话，YOLO 可能抢在详情页
#: 预热之前就开始（队列一旦起了某件活就不会中途相让）；再晚则会落到字体扫描
#: 后面去（字体扫描在详情页建好那一刻登记，约 +2.5s）。
STARTUP_YOLO_PREWARM_MS = 1500


class MainWindow(FramelessMainWindow, WorkerHost):
    """主窗口：左侧导航壳层（任务管理 + 独立模块）与详情页跳转。

    2026-10-02 起，窗口中央从「列表页/详情页两页对切」升级为
    :class:`desktop.shell.ModuleShell`：左边一条 qfluentwidgets
    导航栏，右边页面栈。任务管理仍是首页，其余是彼此独立的工具模块
    （图片提取 / 去底色 / 拼图）。

    ⚠️ **2026-10-15 起窗口是"无边框 + 自绘标题栏"**（基类
    ``qframelesswindow.FramelessMainWindow``，标题栏由
    ``desktop/ui/menu.py::install_title_bar`` 装配）：用户要求"菜单不要另起一行、
    要跟在标题后面"，而 Windows 原生标题栏塞不进任何 Qt 控件、``QMainWindow``
    自己的菜单栏又天生独占标题栏下面一整行——只能换标题栏。拖拽 / 四边缩放 /
    双击最大化 / 贴边吸附仍走系统原生命中测试（库处理 ``WM_NCHITTEST`` 与
    ``SC_MOVE``），窗口尺寸夹紧（``apply_window_size``）与
    ``desktop/single_instance.py`` 的 HWND 前台切换都不受影响。

    ⚠️ **对外的属性名一个都没变**：``list_page`` / ``detail_page`` / ``pages``
    / ``store`` 全部转发给壳层同名成员（见下面几个 property）。自测
    （``tests/selftests/_context.py``）按这些名字取页面操作控件，转发一层
    既升级了布局、又不改测试契约。
    """

    #: 启动后多久**开始**预热详情页（ms）。预热本身不再阻塞主线程：这一刻只是
    #: 起一个后台线程去导入模块（首帧早已画完，导入期间的 GIL 让出对界面无感），
    #: 页面真正的构造会等到"用户停手 ≥1s"的空闲档口再做。详见
    #: ``desktop.shell.task_pages.DetailPrewarmer``。
    PREWARM_DELAY_MS = 1200

    def __init__(self) -> None:
        super().__init__()
        # 本窗口自己的后台线程登记表（目前只有「检查更新」用；见 ui/menu.py）。
        # ⚠️ 必须在任何 run_worker / shutdown_workers 之前——它建两张引用表。
        self._init_worker_host()
        self.setWindowTitle(WINDOW_TITLE)
        # 期望 1440×920 / 最小 1080×720，但**先按屏幕可用区域夹一次**：
        # 1920×1080 @125% 的机器逻辑可用高只有 824，直接上 920 会让窗口底部
        # （日志状态条、第四步按钮）永远压在任务栏后面，非最大化就够不着。
        apply_window_size(self, WINDOW_SIZE, WINDOW_MIN_SIZE)

        # ========== 加载窗口图标 desktop/static/icon.png ==========
        # 打包后 desktop/ 是 PYZ 内字节码，磁盘上无此路径，改从
        # _internal/desktop/static 取（spec datas 已收集）——用 package_dir()
        #
        # 源图保持直角原图即可：形状由像素决定，圆角在这里统一裁
        # （ICON_RADIUS_RATIO，与打包脚本 tools/make_icon.py 同一套规则）。
        icon_path = package_dir() / "static" / "icon.png"
        if icon_path.exists():
            icon = rounded_window_icon(icon_path)
            self.setWindowIcon(icon if icon else QIcon(str(icon_path)))
        # ==========================================================

        # 自绘标题栏（图标 / 标题 / 菜单同排）+ 中央壳层。⚠️ 必须在图标之后：
        # install_title_bar 要把窗口图标同步给标题栏的 iconLabel（见那里说明）。
        install_title_bar(self)
        # 无边框窗口缺 WS_MINIMIZEBOX：最小化会退化成"左下角老式瓦片"且
        # 任务栏没有按钮（用户 2026-11-18 报障）。构造后补一次原生样式位，
        # 离屏/非 Windows 自动跳过（见 native_minimize.py 的根因分析）。
        enable_native_minimize(self)

        self._store = TaskStore()
        # 壳层持有「导航栏 + 页面栈 + 各模块页」；详情页仍是惰性创建
        # （构造约 400ms，用户还在列表页时不该付这笔钱）。
        self.shell = ModuleShell(self._store)
        # 顶部「有新版本」提示条（用户 2026-11-02）：默认收起，检查到新版才显示，
        # 用户点右侧关闭按钮即可收起。它与壳层**竖排**在中央区（提示条吃 36px，
        # 壳层占满剩余高度）。
        self.update_banner = UpdateBanner(self)
        self._update_notices: dict[str, str] = {}
        central = QWidget(self)
        central_layout = QVBoxLayout(central)
        central_layout.setContentsMargins(0, 0, 0, 0)
        central_layout.setSpacing(0)
        central_layout.addWidget(self.update_banner)
        central_layout.addWidget(self.shell, 1)
        self.setCentralWidget(central)
        # 两个更新控制器各管一摊（程序 / 数据包），顶部提示条按来源聚合：
        # 一个来源更新文案时，另一个来源的提示不该被覆盖掉。
        for key, attr in (
            ("app", "update_controller"),
            ("data", "data_package_controller"),
        ):
            controller = getattr(self, attr, None)
            if controller is not None:
                controller.notify.connect(
                    lambda text, key=key: self._show_update_notice(key, text)
                )
        self.setStyleSheet(f"QMainWindow {{ background: {T.CANVAS}; }}")
        self.shell.list_page.open_detail.connect(self._open_detail)
        # 预热详情页（见 _prewarm_detail_page）：① 刚点完导入；② 启动后空闲。
        # 两处都不占用户的操作响应路径，却把那笔 Qt 构造开销提前付掉。
        # ⚠️ 此处只是**登记**：后台队列按「详情页预热 → YOLO → 字体扫描」串行
        #    执行（desktop.services.background_tasks），三者不并行。
        self.shell.list_page.import_queued.connect(self._prewarm_detail_page)
        QTimer.singleShot(self.PREWARM_DELAY_MS, self._prewarm_detail_page)

        # 画面巡检：**只在原生 Wayland 上装**。
        # 为什么会冻（2026-12-01）：盖住宿主的临时窗关掉后，合成器把主窗留在
        # 『未暴露』，Qt 就不再上屏——页面停在最后一帧，输入和逻辑却全正常。
        # 现在 Linux 默认走 XWayland（见 ``desktop/ui/qt_platform.py``），这条路
        # 上不会有这个问题，所以巡检**不装**；只有用户显式 ``GUJI_QPA_PLATFORM=
        # wayland`` 时才装上兜底（判据收得很紧，正常开关窗口一次都不碰）。
        from PySide6.QtWidgets import QApplication

        if QApplication.platformName() == "wayland":
            from desktop.ui.surface_resume import SurfaceWatch

            self._surface_watch = SurfaceWatch(self, on_log=_surface_log).start()

        # 手动复活：万一画面还是冻住，Ctrl+Shift+R 把可控开关逐层复位（
        # updatesEnabled → update/repaint → unmap/map），并把前后状态写进日志。
        # 不装巡检时它就是唯一的手动出口；装了巡检它也不冲突（更彻底的那一下）。
        from PySide6.QtGui import QKeySequence, QShortcut

        from desktop.ui.surface_resume import revive_window

        QShortcut(QKeySequence("Ctrl+Shift+R"), self).activated.connect(
            lambda: revive_window(self, reason="Ctrl+Shift+R", on_log=_surface_log)
        )
    # ---------------------------------------------------- 对外契约（转发壳层）
    # ⚠️ 这几个 property 是**测试与截图脚本的公开接口**，改名会连带弄坏它们：
    # 自测用 ``window.pages.setCurrentWidget(window.list_page)``、
    # _context.py 用 ``window.detail_page`` / ``window.list_page.store``。
    @property
    def store(self):
        """任务存储：转发壳层（壳层与各页面各自持有引用，见 setter 的说明）。"""
        shell = getattr(self, "shell", None)
        return shell.store if shell is not None else self._store

    @store.setter
    def store(self, value) -> None:
        """整体换掉数据目录（测试/截图脚本把 store 指向临时目录时用）。

        ⚠️ 赋值必须**传到壳层**，不能只改 MainWindow 自己：壳层存了一份（惰性
        详情页构造时取它）、列表页存了一份、已建出来的详情页又存了一份。只改
        这里的话，惰性构造的详情页会继续读**真实数据目录**——表现是"打开的是
        同名任务号的另一个任务"（`tests/selftests/task/last_stage.py` 实测）：
        它给 MainWindow 换 store 后打开 0001，而详情页
        拿的是真实目录里的 0001，于是落到了那台机器上真正停留的步骤。
        """
        self._store = value
        shell = getattr(self, "shell", None)
        if shell is not None:
            shell.rebind_store(value)

    @property
    def pages(self):
        """页面栈（``QStackedWidget``）：转发给壳层，兼容既有调用点。"""
        return self.shell.pages

    @property
    def list_page(self):
        """任务列表页：转发给壳层。"""
        return self.shell.list_page

    @property
    def detail_page(self):
        """详情页实例（惰性构造）：转发给壳层。

        读它本身就等于声明「现在就需要详情页」，因此访问即构造——与启动期
        惰性并不冲突。
        """
        return self.shell.detail_page

    def _prewarm_detail_page(self) -> None:
        """预构造详情页骨架与**第一步**面板（用户一进去看到的就是它）。

        ⚠️ 只预热第一步：第 2/3/4 步的面板**用户不进去就不建**（2026-09-25
        用户明确要求）。构造面板是纯 Qt + Python 密集活，机器若正在跑导入
        后台（子进程在密集渲染），同样的代码会被拖慢——
        所以既不该在点进详情时现造，也不该替没进去的步骤提前造。

        ⚠️ **不再在主线程上同步做**（2026-11-29）：这里只是排程，实活拆成
        「后台导入（≈700ms，零冻结）」+「空闲时构造（≈280ms，用户停手才做）」，
        见 ``desktop.shell.task_pages.DetailPrewarmer``。原先的那一版一次性
        冻结 700~880ms，是启动后唯一一次可感知的卡顿。

        ⚠️ **并且要排队**（同日）：启动后三件后台活（详情页预热 / YOLO 预热 /
        字体扫描）统一走 ``desktop.services.background_tasks`` 的串行队列，
        本项排第一，同一时刻只有一件在跑。

        预热时机：① 刚点完导入（列表页 import_queued）；② 启动后
        PREWARM_DELAY_MS（列表已画完、用户还在看列表）。两处都不占用户的
        操作响应路径。
        """
        self.shell.prewarm_detail_page()

    def _open_detail(self, task_id: str) -> None:
        """打开任务详情页（转发壳层；那里才是唯一实现处）。"""
        self.shell.open_detail(task_id)

    def _back_to_list(self) -> None:
        """返回任务列表（转发壳层）。"""
        self.shell.back_to_list()

    def _show_update_notice(self, key: str, text: str) -> None:
        """聚合两个更新控制器的顶部提示（``text`` 为空 = 清掉这一条）。

        程序更新与数据包更新是两个独立来源，提示文案不该互相覆盖；多条时用
        「　·　」连成一行（提示条只有 36px 高，只放得下一行）。
        """
        if text:
            self._update_notices[key] = text
        else:
            self._update_notices.pop(key, None)
        self.update_banner.show_message("　·　".join(self._update_notices.values()))

    def keyPressEvent(self, event) -> None:  # noqa: N802
        """←/→ 转发给壳层（详情页翻页）。

        ⚠️ 点击预览大图（QLabel 默认不收焦点）后，焦点落在**主窗口本身**，
        按键只会到这里——不转发的话，用户点完图片按左右毫无反应
        （用户 18:29 实测）。转发实现见 ModuleShell.keyPressEvent。
        """
        self.shell.keyPressEvent(event)
        if not event.isAccepted():
            super().keyPressEvent(event)

    def showEvent(self, event) -> None:
        """上屏后装一个 expose 兜底（QTBUG-135335，仅原生 Wayland 生效）。

        上游 bug：QtWayland 在窗口重新可见时发 expose 要求出新内容，而
        ``QWidgetRepaintManager`` 认为"尺寸没变就不用画"把请求丢掉 ⇒ 整页停在
        最后一帧（输入与逻辑照常）。典型触发：图片预览弹窗盖住宿主再关掉。
        兜底做法见 ``desktop/ui/expose_repaint.py``（只在"未暴露→暴露"那一刻
        补一次 ``update()``，平时不多画、不会闪）。
        """
        super().showEvent(event)
        try:
            from desktop.ui.expose_repaint import install

            install(self)  # 幂等；xcb/Windows 上直接返回不装
        except Exception as exc:  # noqa: BLE001 - 兜底装不上不该拦住窗口
            print(f"[guji] expose 兜底跳过：{exc}")

    def closeEvent(self, event) -> None:
        """关闭窗口时让壳层收尾所有 worker 子进程与后台线程。

        壳层会把收尾分发给任务列表页、懒建的详情页与已构造的模块页；
        详情页持有 worker 子进程与后台线程的引用，直接退出会让进程被强杀。
        ⚠️ 本窗口自己也有后台线程（「检查更新」的网络请求，见 ``ui/menu.py``）：
        ``self.shutdown_workers()`` 收它，与壳层那份各管各的、互不重叠。
        """
        # ⚠️ 三步**各自独立**：任何一步抛异常都不能跳过后面的线程收尾
        #    （2026-12-03：拼版合成线程还在跑时关窗，收尾被跳过 → Qt abort）。
        try:
            self.shutdown_workers()
        except Exception as exc:  # noqa: BLE001 - 收尾尽力而为
            print(f"[guji] 主窗口线程收尾失败：{exc}")
        try:
            self.shell.shutdown_workers()
        except Exception as exc:  # noqa: BLE001 - 收尾尽力而为
            print(f"[guji] 壳层线程收尾失败：{exc}")
        if self.shell._detail_page is not None:
            try:
                self.shell._detail_page.closeEvent(event)
            except Exception as exc:  # noqa: BLE001 - 收尾尽力而为
                print(f"[guji] 详情页收尾失败：{exc}")
        event.accept()  # 文件存储无需关闭


def _surface_log(text: str) -> None:
    """surface 巡检的日志出口（取证设施，失败静默）。"""
    try:
        from utils.crash_log import breadcrumb

        breadcrumb(text)
    except Exception:  # noqa: BLE001 - 取证不许影响功能
        pass


def _install_sigint_handler(app: QApplication) -> None:
    """让 Ctrl+C 真的能停掉 GUI（一次优雅、连按两次硬退）。

    Qt 事件循环阻塞在 C 层，Python 的 SIGINT 处理器只有在上层循环被
    周期性唤醒时才有机会执行，因此配一个空转 QTimer。

    ⚠️ 2026-11-28（用户报「Ctrl+C 停不掉 hupper」）两个真问题：

    1. **``app.quit()`` 打不穿嵌套事件循环**。它只让**主**循环退出；一旦
       代码正停在 ``QDialog.exec()`` / ``QEventLoop.exec()``（弹窗、合成
       等待、文件对话框……）里，主循环的退出意图要等那个嵌套循环自己返回
       才生效——期间进程活着、事件照收、窗口照常显示，用户按 Ctrl+C 就是
       "毫无反应"。所以这里先把可见的模态一个个 ``reject()`` 掉，让嵌套
       循环拿到返回值，主循环才真的能退。
    2. **收尾期间第二次 Ctrl+C 必须能硬退**。``closeEvent`` → 停 worker /
       停常驻服务那段一旦卡住，用户只能 ``kill -9``；这里记一次时间戳，
       0.5 秒后（手抖的连击不算）再按一次直接 ``os._exit``。

    另外每次都往 crash.log 记一条 ``[exit]``：这条日志是判断"信号到底有没有
    送到进程"的唯一依据——终端里按了 Ctrl+C 而日志里没有这一行，就说明
    信号压根没到（终端 / hupper / 平台问题），不必再怀疑应用代码。
    """
    import os
    import signal
    import time

    from PySide6.QtCore import QTimer
    from PySide6.QtWidgets import QDialog

    state = {"first": 0.0}

    def _handle_sigint(signum, frame) -> None:  # noqa: ARG001 - 标准库签名
        now = time.monotonic()
        try:
            from utils.crash_log import log as _log
        except Exception:  # noqa: BLE001 - 取证不该影响退出
            _log = None
        if not state["first"]:
            state["first"] = now
            if _log is not None:
                try:
                    _log("[exit] 收到 SIGINT")
                except Exception:  # noqa: BLE001
                    pass
            # ⚠️ 先让字体扫描**子进程**收手：它可能正在 fontTools 里逐个读字体
            #    （首次约 11s），留着它就是一个退出后仍占 CPU 的野进程。
            #    这里等它一下（上限 600ms；SIGTERM 一到它就在下一个字体文件前
            #    停住，实测 30ms 内退）：不等的话收尾会多花时间，总耗时反而
            #    超过 hupper 默认的 1s 而被强杀。
            #    （2026-11-29 起扫描已搬出 GUI 进程，不再有"攥着 GIL 拖慢收尾"
            #     与 ``QThread: Destroyed while thread is still running`` 的问题。）
            try:
                from desktop.services.font_catalog import shutdown_background_scan

                shutdown_background_scan(600)
            except Exception:  # noqa: BLE001 - 取证/收尾都不该影响退出
                pass
            # 先把可见模态逐个关掉：``app.quit()`` 只退主循环，嵌套 ``exec()``
            # 不退，窗口就会一直留着（用户看到的就是"按了没反应"）。
            for widget in app.topLevelWidgets():
                try:
                    if widget.isVisible() and isinstance(widget, QDialog):
                        widget.reject()
                except Exception:  # noqa: BLE001 - 某个窗口关不掉不该拦住退出
                    pass
            app.quit()
            return
        # 已经按过一次：0.5 秒内的重复按键不算数（手抖别把正常收尾跳掉），
        # 过了这个点还在 = 优雅退出没成，这才放行硬退。
        if now - state["first"] < 0.5:
            return
        if _log is not None:
            try:
                _log("[exit] 再次收到 SIGINT（优雅退出未完成）→ 强制结束进程")
            except Exception:  # noqa: BLE001
                pass
        os._exit(1)  # 收尾卡住时的逃生门：立刻结束，不再等任何线程

    try:
        signal.signal(signal.SIGINT, _handle_sigint)
    except (ValueError, OSError):
        return
    keepalive = QTimer()
    keepalive.timeout.connect(lambda: None)
    keepalive.start(200)
    # 持有引用，防止被 GC。⚠️ ``_sigint_keepalive`` 是动态挂到 QApplication 上的
    # 私有属性，类型存根里没有，用 ``setattr`` 挂（运行时与直接赋值一样）。
    setattr(app, "_sigint_keepalive", keepalive)


def _install_crash_forensics(app) -> None:
    """装崩溃取证（日志 + Qt 消息 + 原生转储），落在数据根的 ``logs/`` 下。

    用户 2026-11-21：生产版反复在 ``Qt6Gui.dll+0xe0130``（``QScreen::geometry``
    首指令）崩，而 WER ``LocalDumps`` 在这台机器上实测**不落盘**，等于完全没有
    现场。这里自备三条证据链，见 :mod:`utils.crash_log` 与 :mod:`utils.crash_dump`。

    ⚠️ 顺序不能反：先 ``crash_log``（faulthandler 抢到异常过滤器），再
    ``crash_dump``（它保存上一个过滤器并在末尾回调）；反了就没有 Python 栈。
    ⚠️ 取证是排障设施：任何一步失败都只记一行、**绝不拦启动**。数据根可能在
    拔掉的移动硬盘上（见 ``guji_data_dir`` 的注释），那种情况直接放弃。
    """
    try:
        from pathlib import Path

        from desktop.utils.files import guji_data_dir
        from utils.crash_log import install as install_crash_log

        log_dir = Path(guji_data_dir()) / "logs"
        install_crash_log(log_dir)
        # 原生 minidump 只支持 Windows（utils.crash_dump 在导入期就要 WinDLL）。
        # 非 Windows 下 Python 栈日志照常落盘，这里直接跳过，别把"平台不支持"
        # 当成故障打印出来。
        if sys.platform == "win32":
            try:
                from utils.crash_dump import install as install_crash_dump

                install_crash_dump(log_dir)
            except Exception as exc:  # noqa: BLE001 - 转储装不上，日志还有
                print(f"[guji] 原生崩溃转储跳过：{exc}")
        try:
            from desktop.ui.qt_log import install as install_qt_log

            install_qt_log()
        except Exception as exc:  # noqa: BLE001
            print(f"[guji] Qt 消息接入跳过：{exc}")
        # ---- 卡顿看门狗（用户 2026-11-21「拼版卡死」没有现场）----
        # 闪退有 faulthandler 兜着，**卡死什么都没有**：主线程被占住时进程活着、
        # 一个字都不写，用户只能强杀，事后无从查起。这里让主线程每 0.5s 打一次
        # 心跳，另一个线程盯着；超过阈值没心跳就把所有线程的栈写进 crash.log
        # （``[stall]`` 前缀，栈里能看出卡在哪一行、谁在持锁）。
        # ⚠️ 心跳必须挂在**主线程**的事件循环上：后台 worker 打心跳等于没盯住。
        try:
            from PySide6.QtCore import QTimer

            from utils.crash_log import install_stall_watchdog

            dog = install_stall_watchdog()
            heartbeat = QTimer(app)
            heartbeat.setInterval(dog.poll_ms)
            heartbeat.timeout.connect(dog.beat)
            heartbeat.start()
            setattr(app, "_stall_heartbeat", heartbeat)  # 方便排查时取
        except Exception as exc:  # noqa: BLE001 - 看门狗装不上不该拦住界面
            print(f"[guji] 卡顿看门狗跳过：{exc}")
        # ---- 输入占用监护（用户 2026-11-28「卡顿时 python 没有反应」）----
        # 看门狗只认「主线程不转」。另一类假死是主线程照常转、输入被模态层
        # 吞掉：心跳、探活、定时器全正常，Python 侧一个字都没有。这里补上
        # 「谁攥着输入 / 多久没收到真实输入事件」这条唯一可观测的线索。
        try:
            from desktop.ui.input_watch import install as install_input_watch

            watch = install_input_watch(app)
            setattr(app, "_input_watch", watch)  # 排查时能取到
        except Exception as exc:  # noqa: BLE001 - 监护装不上不该拦住界面
            print(f"[guji] 输入监护跳过：{exc}")
        # ---- 屏幕生命周期守卫（2026-12-17「改分辨率后 no screens 崩溃」）----
        # 显示器重配置瞬间 Qt 屏幕清单可能为 0，此刻创建原生窗口直接 qFatal。
        # 这里把屏幕增删/几何/缩放变化接进取证日志，并在屏幕清零的瞬间把
        # 可见顶层窗口藏起、恢复后摆回（避开 qFatal 的主要入口）。见
        # :mod:`desktop.ui.screen_watch`。
        try:
            from desktop.ui.screen_watch import install as install_screen_watch

            install_screen_watch(app)
            setattr(app, "_screen_watch", True)  # 排查时能确认已装
        except Exception as exc:  # noqa: BLE001 - 守卫装不上不该拦住界面
            print(f"[guji] 屏幕守卫跳过：{exc}")
    except Exception as exc:  # noqa: BLE001
        print(f"[guji] 崩溃取证跳过：{exc}")


def main() -> int:
    """创建 QApplication、套用样式并显示主窗口，返回退出码。

    设环境变量 ``GUJI_GUI_SELFTEST=1`` 时，主窗口构造并短暂跑过事件循环后
    自动退出（退出码 0）。仅供打包后冒烟使用——GUI 是 windowed 程序，没有
    控制台，导入期崩溃会弹错误框并一直挂住，靠"进程还活着"根本判断不了
    成败；有了这个开关就能用**退出码**判定。
    """
    # ---- 平台插件：Linux 上默认走 XWayland（必须在 QApplication 之前）----
    # 原生 Wayland 下，盖住主窗的临时窗（图片预览）关掉后主窗会停止重绘：
    # 页面停在最后一帧、输入与逻辑却全正常（2026-12-01 用户实测定性：同一份
    # 代码 ``QT_QPA_PLATFORM=xcb`` 完全正常）。选路逻辑与开关见
    # ``desktop/ui/qt_platform.py``（要改回：``GUJI_QPA_PLATFORM=wayland``）。
    try:
        from desktop.ui.qt_platform import prefer_xwayland

        prefer_xwayland()
    except Exception as exc:  # noqa: BLE001 - 选平台失败不该拦住启动
        print(f"[guji] 平台插件选择跳过：{exc}")
    # ---- Windows DPI 感知固定为「系统感知」（必须在 QApplication 之前）----
    # 2026-12-17 用户实测定性：125% 缩放下 Qt 6.10 的 Per-Monitor V2 感知会
    # 在没有任何系统显示事件时把窗口挂到 DPR=1.0 的屏上——整窗与文字一起
    # ×0.8 变小、页面碎片、极端时序撞 no-screens qFatal。系统感知下 DPR 恒
    # 1.25（单屏渲染不变），这一族 bug 失去触发条件。见
    # ``desktop/ui/qt_platform.py::pick_windows_dpi_awareness``。
    try:
        from desktop.ui.qt_platform import prefer_windows_dpi

        prefer_windows_dpi()
    except Exception as exc:  # noqa: BLE001 - 选平台失败不该拦住启动
        print(f"[guji] DPI 感知选择跳过：{exc}")

    app = QApplication(sys.argv)
    # ---- 崩溃取证：越早越好（用户 2026-11-21）----
    # 崩溃点在 Qt 的 C++ 里、Windowed 程序又没有控制台，先取证再谈别的：
    # 之后任何一步崩掉，数据根的 logs/ 下都会有日志（+ 原生转储）。
    _install_crash_forensics(app)
    # ---- 子进程全部拴在本进程上（用户 2026-11-21 报"拼版崩溃后一堆野进程"）----
    # 建作业对象并把自己装进去：之后派生的所有子进程（YOLO 常驻服务、
    # multiprocessing 池、渲染服务）都继承这个作业，本进程一退出——正常关、
    # 崩溃、任务管理器强杀都一样——系统把它们一并终止，不会再留下父进程已死
    # 却不退出的孤儿（现场实测残留 9 个、约 550MB）。
    # ⚠️ 必须在**任何子进程被拉起之前**装好（YOLO 预热最早在 3s 后检查空闲，
    #    只有 GUI 连续空闲 30 秒才会拉服务；渲染服务更晚，所以放在 main() 开头即可）；
    #    装不上只记一行
    #    日志，绝不拦启动。
    # Job Object 是 Windows 专有；POSIX 下子进程由系统回收，
    # kill_children_on_exit() 必然返回 False，不用当告警刷启动日志。
    if sys.platform == "win32":
        try:
            from utils.proc_job import kill_children_on_exit

            if not kill_children_on_exit():
                print("[guji] 进程组看护未启用（Job Object 装配失败），"
                      "崩溃后子进程可能残留")
        except Exception as exc:  # noqa: BLE001 - 看护装不上不该挡住界面
            print(f"[guji] 进程组看护跳过：{exc}")
    setTheme(Theme.LIGHT)
    apply_app_style(app)  # 统一字体、主题色、底色与滚动条
    from desktop.ui.widgets import install_button_pointer_cursor

    install_button_pointer_cursor(app)  # 所有按钮 hover 手型光标
    from desktop.ui.font_setup import ensure_cjk_fonts

    ensure_cjk_fonts()  # 没有中文字体时先弹安装引导，再进主界面

    # ---- 独立功能目录改名的一次性迁移 ----
    # singletask/<独立功能>/ 以前按 spec 中文标题命名（``拼图/``、``去底色/``…），
    # 现已改用不变的 ``disk_key``。里面是缩略图缓存与**用户手改过的版面图**，
    # 不搬就等于丢了（"明明改过版面，重新打开又变回原样"）。放在字体引导
    # 之后、建窗口之前：失败只记日志，不拦启动（见函数 docstring）。
    try:
        from desktop.utils.files import (
            migrate_legacy_singletask_dirs,
            migrate_legacy_singletask_thumbs,
        )

        for line in migrate_legacy_singletask_dirs():
            print(f"[guji] singletask 目录迁移：{line}")
        # 缩略图缓存收进统一的 thumbnails/<用途>/（2026-12-20 用户要求）
        for line in migrate_legacy_singletask_thumbs():
            print(f"[guji] singletask 缩略图迁移：{line}")
    except Exception as exc:  # noqa: BLE001 —— 迁移绝不该挡住进主界面
        print(f"[guji] singletask 目录迁移跳过：{exc}")

    # ---- 单例守卫：同一个构建只允许一个 GUI 实例 ----
    # 已有本构建实例在跑 → 经本构建专属通道把**那个**窗口带到前台，本进程退出。
    # ⚠️ 激活不按窗口标题找（旧行为）：开发版与正式版标题同为「古籍重製」，
    # 两个窗口同开时按标题找会命中另一个构建的窗口。现在走按构建身份命名的
    # QLocalServer 通道，第二实例让第一实例报出主窗口 HWND 再做前台切换。
    # 身份是 **desktop 包目录**：开发版与正式版的目录不同，因此两个程序可以
    # 同时存在、互不阻拦（用户原则）。冒烟模式（GUJI_GUI_SELFTEST）不检查：
    # 打包冒烟可能在 GUI 开着时运行，不该让它被单例挡住而"空过"。
    window_holder: dict = {"window": None}
    if not os.environ.get("GUJI_GUI_SELFTEST"):
        from desktop.single_instance import (
            acquire,
            start_activation_server,
            try_activate_existing,
        )

        identity = str(package_dir())
        if not acquire(identity):
            try_activate_existing(identity)
            return 0
        # 我是本构建的第一个实例：先架起激活通道占住位子（窗口建好前也可能
        # 有第二实例连上来），窗口经 provider 惰性取得。
        start_activation_server(identity, lambda: window_holder["window"])

    window = MainWindow()
    window_holder["window"] = window
    # 默认占满屏幕（见 WINDOW_START_MAXIMIZED）；夹紧后的 WINDOW_SIZE 是还原
    # 尺寸。冒烟模式仍走 show()：无头环境不该依赖窗口管理器对最大化的处理。
    if WINDOW_START_MAXIMIZED and not os.environ.get("GUJI_GUI_SELFTEST"):
        window.showMaximized()
    else:
        window.show()
    # 启动后**后台静默**查一次更新（用户 2026-10-15）：有新版本只在「帮助 → 检查
    # 更新」菜单项上挂提示，不弹任何窗；用户中途点菜单会把这同一次检查升级成显式。
    # ⚠️ 放在 ``main()`` 而**不是** ``MainWindow.__init__``：自测是直接构造窗口
    #    （``ctx.w``）的，放 __init__ 会让每个用例都偷偷发一次真实请求，还会污染那些
    #    把 ``update_worker.fetch_latest_release`` 换成替身的用例。
    if not os.environ.get("GUJI_GUI_SELFTEST"):
        # YOLO 模型**空闲预热**：不必先进入「检测版框」步骤，但不能打扰用户操作。
        # request_prewarm 只有在 GUI 前台连续 30 秒无输入时才启动加载；实际 torch
        # 导入/载权重在服务子进程中，Linux 预热限核，GUI 主进程绝不加载模型。
        # 这里仅排程检查，真正预热不会与下面的网络更新检查同时启动。
        from desktop.services.yolo_prewarm import request_prewarm

        request_prewarm(STARTUP_YOLO_PREWARM_MS)
        # 设置页「自动更新」两项（用户 2026-11-02，默认**关**）：打开后程序更新会
        # 自动**下载安装包**（在「帮助 → 检查更新」中完成安装），数据包则自动
        # **下载并替换生效**。默认关 ⇒ 只检查并提示，不自动下载。
        from desktop.settings.config import auto_update_app, auto_update_data

        controller = getattr(window, "update_controller", None)
        if controller is not None:
            QTimer.singleShot(
                STARTUP_UPDATE_CHECK_MS,
                lambda: controller.check_silently(auto=auto_update_app()),
            )
        # 顺带后台静默查一次**去底色数据包**（权重仓库的 database release，用户
        # 2026-10-16）：有新模型只在「帮助 → 检查数据包」菜单项上挂提示，用户
        # 点进去才下载启用。⚠️ 唯一的例外是本机**一份权重都没有**（被删/安装
        # 损坏）：那时检测根本跑不起来，控制器会直接下载最新那份并启用
        # （用户 2026-10-22）。与上面那次错开同一时刻发起——两次网络互不冲突。
        data_controller = getattr(window, "data_package_controller", None)
        if data_controller is not None:
            QTimer.singleShot(
                STARTUP_UPDATE_CHECK_MS,
                lambda: data_controller.check_silently(auto=auto_update_data()),
            )
    # 列表数据推迟到窗口显示之后的**下一拍**：TaskListPage 首次渲染要建每行的
    # 控件、还要读各任务的 runs.json（实测 ~74 ms），放在 show() 之前等于推迟
    # 窗口出现。先给用户一个空壳窗口，再填内容。
    # ⚠️ 这里的 ``QTimer`` **不要**再写一行函数内 import：QTimer 在模块顶部已经导入，
    #    函数内重复导入会让它在**那行之前**的用法被 Pyright 判成"未绑定变量"
    #    （``reportUnboundVariable``）——启动静默检查那次就踩在这上面。
    QTimer.singleShot(0, window.list_page.refresh)
    # ⚠️ 启动**不再**自动跳回上次任务详情页（用户 2026-10-06 改口径）：一律
    #    停在「任务管理」列表页，由用户自己点哪个任务。任务级「上次停留的
    #    步骤」记忆**照旧**——点进任务详情时仍落到上次那一步，见
    #    `TaskDetailPage._initial_stage_index`。全局 `ui.json` 的 last_task
    #    记录仍照写（历史行为、不再当启动入口），将来若要恢复一键跳回，
    #    只需在这里加一个显式入口，不必重造记录。
    _install_sigint_handler(app)
    if os.environ.get("GUJI_GUI_SELFTEST"):
        # 延迟一拍再退出：让事件循环真正转起来，能抓到构造期之外的错误
        QTimer.singleShot(500, app.quit)
    try:
        code = app.exec()
    finally:
        # 退出留痕（2026-11-28）：终端里按了 Ctrl+C 却什么都没发生时，这一行
        # 是唯一能区分"信号没到进程"与"到了但收尾卡住"的证据。日志里没有
        # ``[exit] 主循环退出`` 就说明信号根本没进来，别再怀疑应用代码。
        try:
            from utils.crash_log import log as _log

            _log(f"[exit] 主循环退出（code={code}），开始收尾")
        except Exception:  # noqa: BLE001 - 取证不该影响退出
            pass
        # 先停后台任务队列：它只是个定时器，但停掉之后就不会再去访问正在
        # 被拆掉的页面/窗口（``is_done`` 回调会碰到已析构的 Qt 对象）。
        try:
            from desktop.services.background_tasks import shutdown as _queue_stop

            _queue_stop()
        except Exception:  # noqa: BLE001 - 退出路径尽力而为
            pass
        # 字体扫描**子进程**可能还在 ``fontTools`` 里（首次约 11s）：必须收掉，
        # 否则 GUI 退了它还占着一个核（野进程）。SIGTERM 后它会在下一个字体
        # 文件前停手（实测 30ms 内退），等不到才强杀——见
        # ``font_catalog.FontCatalog.shutdown``。
        try:
            from desktop.services.font_catalog import shutdown_background_scan

            shutdown_background_scan()
        except Exception:  # noqa: BLE001 - 退出路径尽力而为
            pass
        # desktop 关闭 → 释放常驻 YOLO 服务（模型 + torch 运行时约 350MB）。
        # ⚠️ 只在 GUI 路径做：worker 子进程不拥有服务，不该替 GUI 去关它。
        # 用户原则：desktop 关闭，YOLO 就释放；关掉之后下次检测重新拉起服务
        # （约 5 秒）。`shutdown_service` 内部吞掉所有异常，finally 里安全。
        from functions.yolo_service import shutdown_service

        shutdown_service()
        # 收尾走到这里 = 干净退出。``[exit]`` 两行之间差了很久，就说明卡在
        # ``shutdown_service()``（常驻服务不响应/子进程不退），而不是信号没到。
        try:
            from utils.crash_log import log as _log

            _log("[exit] 收尾完成，进程结束")
        except Exception:  # noqa: BLE001
            pass
        # 最后一道保险（2026-12-03）：收尾时没等到的线程被 ``stop_thread`` 摘出，
        # 若进程继续走解释器收尾，运行中的 QThread 会在引用清空时被析构 →
        # Qt abort（`QThread: Destroyed while thread is still running`）。
        # 给它们一点自然跑完的时间；还在跑就**硬退**，别拆带活干的线程。
        try:
            from desktop.workers.worker_host import wait_detached

            pending = wait_detached(3000)
        except Exception:  # noqa: BLE001 - 兜底失败按"没有在跑的"处理
            pending = []
        if pending:
            try:
                from utils.crash_log import log as _log

                names = "、".join(
                    (t.objectName() or "<unnamed>") for t in pending)
                _log(f"[exit] {len(pending)} 个后台线程未结束（{names}），"
                     "跳过解释器收尾直接退出")
            except Exception:  # noqa: BLE001
                pass
            try:
                sys.stdout.flush()
                sys.stderr.flush()
            except Exception:  # noqa: BLE001
                pass
            os._exit(code)
    return code
