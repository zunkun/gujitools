# -*- coding: utf-8 -*-
"""把宿主窗口的 Wayland surface 从"挂起"里救回来。

**病**（2026-12-01 用户：「只要图片弹窗了，页面就不再反映；点图片还能二次弹窗，
只是页面不再变化」）
--------------------------------------------------------------------------
GNOME/Wayland 下，一扇**盖住宿主窗口的临时窗（图片预览弹窗）**被映射后，合成器
会把宿主窗口的 surface 置为「未暴露」（``QWindow.isExposed() == False``）；
**弹窗关掉后它不会自动恢复**。Qt 在未暴露的窗口上不再把新帧提交给合成器，于是：

* 界面停在最后一帧 —— 用户看到的是"页面卡顿、点了没反应"；
* 但输入与逻辑完全正常 —— 点击照收、状态照变、**点图片还能再弹一次**；
* Python 栈上什么都看不到 —— 没有卡顿看门狗、没有抓取、没有模态窗，日志一片空白。

实测（本机 GNOME/Wayland，Qt 6.10.3，全屏宿主窗口以排除"被别的窗口遮挡"的干扰）::

    全屏进场             exposed=True   paints=690
    静置 1s              exposed=True   paints=0
    弹窗开着             exposed=False          ← 一开就挂起
    关窗后 250~1000ms    exposed=False  paints=0   ← 自己永远回不来
    QWindow.setVisible(False)→(True)  exposed=True  paints=417  ← 只有这条路有效
    接上本模块后：
    关窗后 0.6~1.6s      exposed=True   paints=129（切步骤真的重绘了）

``requestUpdate()`` / ``raise_()`` / ``activateWindow()`` / ``requestActivate()`` /
``resize()`` **全都没用**（都实测过）；唯一有效的是让原生窗口**重新映射一次**。

为什么不直接 ``QWidget.hide()/show()``：那会走控件层、触发 ``hideEvent`` ——
详情页的 ``hideEvent`` 会**释放预览位图**、停掉实时预览，等于把页面状态也搞坏。
这里只动原生窗口（``QWindow.setVisible``），控件树一个标记都不改。

⚠️ 三条触发（见 :class:`SurfaceWatch`），**都只在"确实冻住"时才动手**：

1. **关窗即时**：任何顶层窗隐藏后 120ms 查一次；
2. **切回即修**：宿主收到 ``WindowActivate`` 时查一次（与上次修复隔开 1s——
   否则 unmap/map 自己触发的激活会形成死循环，实测打出 5000+ 次重绘）；
3. **常驻巡检**：每 2s 一次，6s 冷却。

动手的**三个条件必须同时成立**：本程序在前台、宿主可见且没最小化、
``isExposed()`` 为假。少一条都不动——修复动作是一次 unmap/map，代价是整窗
重绘（实测 500~2400 次 paint），用户能看见"闪一下"。

⚠️ 2026-12-01 教训：曾为了"必现"加过一条"Wayland 上关窗就无条件叫醒"，结果
用户反馈**所有窗口开/关都闪一下**——拿"保险"换掉的手感，比偶尔漏修更糟。
现在宁可漏修（日志里有 ``[surface]`` 留痕），也不碰正常的窗口。
"""

from __future__ import annotations

import time

from PySide6.QtCore import QEvent, QObject, Qt, QTimer
from PySide6.QtWidgets import QWidget

#: 巡检间隔（毫秒）：关窗后按这个节奏看一眼宿主还活着吗。
CHECK_MS = 200
#: 巡检总时长（毫秒）：覆盖"合成器慢一拍"和"恢复后又挂起"这两种实测形态。
WATCH_MS = 1600
#: 一次关窗最多重新映射几次（防御性上限，正常 1 次就够）。
MAX_MAPS = 3


def host_frozen(window) -> bool:
    """宿主窗口是不是"看得见但画面停住了"（判据只在这一处）。

    三个条件全成立才算：

    * 拿得到窗口句柄（还没析构）；
    * ``isExposed()`` 为假 —— 合成器认为这块 surface 不用画；
    * 宿主**确实该在屏幕上**（``isVisible()`` 且没最小化）。用户切到别的程序
      或自己最小化了窗口时，未暴露是**正常状态**，那时去重新映射只会把焦点
      抢回来，反而是骚扰。
    """
    try:
        handle = window.windowHandle() if window is not None else None
        if handle is None:
            return False
        if handle.isExposed():
            return False
        return _window_should_be_on_screen(window)
    except (RuntimeError, AttributeError):
        return False  # 控件已析构：什么都不做


def host_needs_revive(window) -> bool:
    """画面**是不是不更新了**（命中任一条就算，见 :func:`window_state`）。

    比只看 ``QWindow.isExposed()`` 宽一层（2026-12-01 用户："重映射也不对"）：
    如果卡在**控件层**（``updatesEnabled=False``），重映射窗口毫无用处——Qt
    压根不往控件树发 paint 事件。那是明确异常，命中即修，且修它**不需要**
    unmap/map（不会闪）。

    ⚠️ Qt 还有一层私有状态（``WA_WState_Exposed``，控件从没收到过 expose 就会
    把 paint 全丢掉），但 PySide6 没暴露这个枚举，查不了也改不了——只能靠
    ``QWindow.isExposed()`` 间接推断。
    """
    try:
        if not window.updatesEnabled():
            return True
        handle = window.windowHandle()
        if handle is None:
            return False
        if handle.isExposed():
            return False
        return _window_should_be_on_screen(window)
    except (RuntimeError, AttributeError):
        return False


def _window_should_be_on_screen(window) -> bool:
    """这个窗口现在**本应**显示在屏幕上吗（可见 + 没最小化）。

    "未暴露"只有在窗口本该可见时才是病；用户最小化/切走时未暴露是正常的，
    那时候去重新映射窗口只会把焦点抢回来。
    """
    try:
        return bool(window.isVisible()) and not bool(window.isMinimized())
    except (RuntimeError, AttributeError):
        return False


def _app_is_foreground() -> bool:
    """本程序现在是前台应用吗（修复动作的**必要条件**）。

    用户已经切到别的程序时，"未暴露"是正常状态，这时候去 unmap/map 只会平白
    闪窗口；等他们切回来，``WindowActivate`` 会补一刀。
    """
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication

    try:
        return QApplication.applicationState() == \
            Qt.ApplicationState.ApplicationActive
    except Exception:  # noqa: BLE001 - 判不出来就当不是
        return False



def resume_if_unexposed(window, *, reason: str = "", on_log=None,
                        watch_ms: int = WATCH_MS) -> bool:
    """宿主 surface 若被挂起就叫醒它，并在 ``watch_ms`` 内巡检，返回是否动过手。

    ``reason`` 只用于日志（哪条关窗路径触发的）；``on_log`` 是写日志的回调
    （一般是 ``crash_log.breadcrumb``），不传则静默——取证设施不许影响修复。

    ⚠️ 定时器 parent 挂在宿主窗口上：窗口一析构，巡检自动停，不会有野回调。
    """
    if not host_frozen(window):
        return False

    state = {"maps": 0, "left_ms": max(0, int(watch_ms))}

    def _log(text: str) -> None:
        if on_log is None:
            return
        try:
            on_log(text)
        except Exception:  # noqa: BLE001 - 取证设施不许影响修复
            pass

    def _check() -> None:
        try:
            handle = window.windowHandle()
            if handle is None:
                return  # 窗口没了，巡检收工
            if handle.isExposed():
                return  # 已经在上屏了
            if state["maps"] >= MAX_MAPS:
                _log(f"[surface] 已重新映射 {state['maps']} 次仍被挂起，放弃：{reason}")
                return
            state["maps"] += 1
            # 重新映射 = 原生层 unmap + map（不走控件层，不触发 hideEvent）
            handle.setVisible(False)
            handle.setVisible(True)
            _log(f"[surface] 重新映射第 {state['maps']} 次（{reason}，"
                 f"暴露={handle.isExposed()}，visible={window.isVisible()}，"
                 f"minimized={window.isMinimized()}）")
        except (RuntimeError, AttributeError) as exc:
            # 句柄失效（窗口被重建/析构）：留着日志，别再往下试
            _log(f"[surface] 巡检中断（{type(exc).__name__}: {exc}）：{reason}")
            state["left_ms"] = 0
        finally:
            # ⚠️ 续期放在 finally：单次失败绝不能把整条巡检链断掉
            state["left_ms"] -= CHECK_MS
            if state["left_ms"] > 0:
                QTimer.singleShot(CHECK_MS, _check)
            else:
                _log(f"[surface] 巡检结束（共重新映射 {state['maps']} 次）：{reason}")

    _log(f"[surface] 宿主未暴露（{reason or '关窗'}），开始巡检 {watch_ms}ms")
    QTimer.singleShot(0, _check)
    return True


#: 常驻巡检间隔（毫秒）。关窗钩子负责"当场"修；这条只管**漏网的**其它弹窗。
WATCH_INTERVAL_MS = 2000
#: 两次修之间至少隔这么久（毫秒），别在真被别的程序盖住时反复折腾窗口。
WATCH_COOLDOWN_MS = 6000
#: 顶层窗隐藏后隔多久才去看宿主（毫秒）：太早的话弹窗还没真正 unmap，看到的
#: 仍是"被盖住"，修了也白修。
AFTER_HIDE_DELAY_MS = 120
#: 刚修完这段时间内，忽略"窗口被激活"触发的修复（秒）。
#: ⚠️ 必须有：unmap/map 自己会把窗口激活一次 ⇒ 又触发激活修复 ⇒ 再 unmap/map，
#:    实测会变成重绘风暴（1.2s 内 5590 次 paint）。这条把回环掐断。
ACTIVATE_SUPPRESS_S = 1.0


class SurfaceWatch(QObject):
    """常驻巡检 + 顶层窗关闭后的即时修复。

    为什么要两层（2026-12-01）：

    * **即时层**：任何顶层窗（图片预览、编辑器、打印、文件框……）隐藏后
      ``AFTER_HIDE_DELAY_MS`` 查一次宿主 —— 这就是用户看到的"关掉弹窗那一
      瞬间页面就活了"。挂在**应用级事件过滤器**上，而不是逐个弹窗里挂钩子：
      以后新加的弹窗不用再记得这件事。
    * **巡检层**：每 ``WATCH_INTERVAL_MS`` 兜一次底（合成器慢一拍、恢复后又
      被挂起这两种实测形态都出现过）。带冷却，窗口真被别的程序盖住时不会
      反复折腾。

    开销：关窗时一次 ``isExposed()``；其余时间每 2s 一次，正常情况**永远不触发
    修复**。修复动作有冷却与次数上限（见 :func:`resume_if_unexposed`）。
    """

    def __init__(self, window, interval_ms: int = WATCH_INTERVAL_MS,
                 cooldown_ms: int = WATCH_COOLDOWN_MS, on_log=None) -> None:
        """:param window: 宿主顶层窗口（一般是主窗口）。"""
        super().__init__(window)
        self._window = window
        self._cooldown_ms = max(0, int(cooldown_ms))
        self._on_log = on_log
        self._last_repair = 0.0
        self._last_repair_mono = 0.0  # 修完的时刻（秒，单调），给激活抑制用
        #: 这个窗口**至少上过屏一次**吗。⚠️ 判"冻住"必须先看到过 True：
        #: 有些平台/环境（离屏自测、合成器压根不给 expose）从头到尾都是
        #: ``isExposed()==False``，那种情况去 unmap/map 只会白闪、什么也修不好。
        self._seen_exposed = False
        self._clock = 0.0          # 毫秒累积（单调计数器）
        self._kick_pending = False  # 关窗即时修复是否已排队
        self._timer = QTimer(self)
        self._timer.setInterval(max(200, int(interval_ms)))
        self._timer.timeout.connect(self._tick)

    def start(self) -> "SurfaceWatch":
        """启动巡检；同时挂上应用级事件过滤器（顶层窗隐藏即修）。"""
        from PySide6.QtWidgets import QApplication

        app = QApplication.instance()
        if app is not None:
            app.installEventFilter(self)
        self._timer.start()
        return self

    def stop(self) -> None:
        from PySide6.QtWidgets import QApplication

        self._timer.stop()
        app = QApplication.instance()
        if app is not None:
            try:
                app.removeEventFilter(self)
            except (RuntimeError, TypeError):
                pass

    # ------------------------------------------------------- 即时层（关窗）
    def eventFilter(self, obj, event) -> bool:  # noqa: N802 - Qt 签名
        try:
            kind = event.type()
            if kind == QEvent.Type.Hide and self._is_other_window(obj):
                # 关窗这一拍宿主还盖着，隔一点再查（见 AFTER_HIDE_DELAY_MS）
                if not self._kick_pending:
                    self._kick_pending = True
                    QTimer.singleShot(AFTER_HIDE_DELAY_MS, self._kick_after_hide)
            elif kind == QEvent.Type.WindowActivate and obj is self._window:
                # 用户切回本程序：这时候页面**必须**是活的（万一关窗那次没修
                # 成——比如当时焦点在别的程序上被守卫挡掉了），这里补一刀。
                # ⚠️ 刚修完的那一秒不响应：unmap/map 会自己激活窗口，不抑制就是死循环。
                if time.monotonic() - self._last_repair_mono >= ACTIVATE_SUPPRESS_S:
                    self._repair("窗口重新激活")
        except Exception:  # noqa: BLE001 - 过滤器里绝不能抛
            pass
        return False  # 只看不拦

    def _is_other_window(self, obj) -> bool:
        """这一下隐藏的是**别的顶层窗**吗（不是宿主自己、也不是子控件）。"""
        if not isinstance(obj, QWidget):
            return False
        try:
            return bool(obj.isWindow()) and obj is not self._window
        except RuntimeError:
            return False

    def _kick_after_hide(self) -> None:
        self._kick_pending = False
        # Wayland 上"临时窗关掉→宿主不再上屏"是**必现**的（实测：只要弹窗盖过
        # 宿主），所以不吃 isExposed 那个不可靠的标志，直接无条件叫醒一次；
        # 其它平台没有这个病，仍然只在真检测到未暴露时才动手。
        self._repair("顶层窗关闭后")

    def _tick(self) -> None:
        self._clock += self._timer.interval()
        if self._repair("常驻巡检", respect_cooldown=True):
            return
        try:
            if host_frozen(self._window):
                return
        except (RuntimeError, AttributeError):
            self.stop()  # 窗口没了，巡检收工

    def _repair(self, reason: str, respect_cooldown: bool = False) -> bool:
        """判定 + 动手；返回是否真的动了手。

        判据全成立才动手：本程序在前台 + **这个窗口曾经真的上过屏** +
        （控件层异常 或 宿主可见且没最小化却未暴露）。

        ⚠️ 曾经有过一条"Wayland 上关窗就无条件叫醒"的路径（``force``），已删除：
        unmap/map 会带来**一次整窗重绘**，用户反馈"什么窗口打开/关闭都闪一下"。
        现在宁可在极端情况下漏修一次（``[surface]`` 会留痕），也不打扰正常使用。
        """
        if not _app_is_foreground():
            return False
        try:
            handle = self._window.windowHandle()
            if handle is not None and handle.isExposed():
                self._seen_exposed = True   # 正常上屏，记一笔
            if not self._seen_exposed:
                return False                # 从没上过屏：判不了，不动手
            if not host_needs_revive(self._window):
                return False
            if respect_cooldown and \
                    self._clock - self._last_repair < self._cooldown_ms:
                return False
        except (RuntimeError, AttributeError):
            self.stop()
            return False
        self._last_repair = self._clock
        self._last_repair_mono = time.monotonic()
        return revive_window(self._window, reason=reason, on_log=self._on_log)


def _on_wayland() -> bool:
    """当前是不是跑在 Wayland 上（这个病只在 Wayland 出现）。

    按平台名判而不是按 ``XDG_SESSION_TYPE``：应用可能跑在 XWayland 上
    （``xcb``），那时合成器那套 suspend/resume 不适用，不该去动窗口。
    """
    from PySide6.QtGui import QGuiApplication

    try:
        return str(QGuiApplication.platformName()).startswith("wayland")
    except Exception:  # noqa: BLE001 - 判不出来就当不是
        return False


def window_state(window) -> str:
    """一行状态摘要：排查"画面不更新"到底卡在哪一层。

    三个层次要分开看，缺一层就会误判：

    * **控件层**：``isVisible`` / ``isEnabled`` / ``updatesEnabled`` —— 任一不对，
      Qt 连 ``paintEvent`` 都不会发（``WA_WState_Exposed`` 是 Qt 私有枚举，
      PySide6 没暴露，查不了；留个心眼即可）；
    * **窗口层**：``QWindow.isExposed`` / ``isActive`` / ``type``；
    * **应用层**：``applicationState``（切到别的程序时"未暴露"是正常的）。
    """
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication

    try:
        handle = window.windowHandle()
        return (
            f"visible={window.isVisible()}, enabled={window.isEnabled()}, "
            f"updatesEnabled={window.updatesEnabled()}, "
            f"minimized={window.isMinimized()}, "
            f"winExposed={handle.isExposed() if handle else None}, "
            f"active={handle.isActive() if handle else None}, "
            f"app={QApplication.applicationState().name}"
        )
    except (RuntimeError, AttributeError, TypeError) as exc:
        return f"（状态取不到：{type(exc).__name__}）"


def revive_window(window, *, reason: str = "手动重绘", on_log=None) -> bool:
    """**把"画面不更新"的所有已知开关一次复位**，并把前后状态写进日志。

    为什么不再只做"重新映射"（2026-12-01 用户："重映射也不对"）：unmap/map 只
    修得了窗口层（``QWindow.isExposed``）；如果卡在**控件层**（
    ``updatesEnabled=False``），重映射没用，
    Qt 照样不往控件树发 paint。这里按层次依次复位，并留下前后状态——下次现场
    一眼就能看出是哪一层。

    顺序有讲究：先修控件层（最便宜），再修窗口层（会闪）。

    ``Ctrl+Shift+R`` 就挂在这里（见 ``desktop/app.py``）。
    """
    def _log(text: str) -> None:
        if on_log is None:
            return
        try:
            on_log(text)
        except Exception:  # noqa: BLE001 - 取证设施不许影响修复
            pass

    from PySide6.QtCore import Qt

    before = window_state(window)
    revivals: list[str] = []
    try:
        if not window.updatesEnabled():
            window.setUpdatesEnabled(True)
            revivals.append("updatesEnabled→True")
        window.update()
        window.repaint()
        handle = window.windowHandle()
        if handle is not None and not handle.isExposed():
            handle.setVisible(False)
            handle.setVisible(True)
            revivals.append("unmap→map")
    except (RuntimeError, AttributeError) as exc:
        _log(f"[surface] 复位中断（{type(exc).__name__}: {exc}）：{reason}")
        return False
    after = window_state(window)
    _log(f"[surface] 复位（{reason}）：{', '.join(revivals) or '无动作（状态本来就对）'}"
         f"\n    前：{before}\n    后：{after}")
    return bool(revivals)
