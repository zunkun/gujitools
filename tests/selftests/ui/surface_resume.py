# -*- coding: utf-8 -*-
"""宿主窗口「上屏自愈」：判据真值表 + 修复动作真的会发生。

背景见 ``desktop/ui/surface_resume.py``：GNOME/Wayland 下临时窗关掉后，宿主
窗口的 surface 会留在「未暴露」，Qt 于是不再提交新帧 —— 页面看着像卡死、
其实输入和逻辑都正常（用户 2026-12-01 报障）。

这里用**假窗口**钉住两件事（真窗口的暴露状态离屏测不出来）：
1. ``host_frozen`` 的四个判据组合：只有"未暴露 + 可见 + 没最小化"才算冻住；
2. 真冻住时 ``resume_if_unexposed`` 会做 unmap → map（这是唯一有效的动作，
   ``requestUpdate``/``raise_``/``activateWindow``/``resize`` 实测都救不回来）。
"""

NAME = "surface_resume"
DEPENDS: list[str] = []
TITLE = "宿主窗口上屏自愈（Wayland 冻屏）"


def run(ctx) -> None:
    from tests.selftests._context import ok, pump

    from desktop.ui import surface_resume as S

    app, w = ctx.app, ctx.w

    # ---------------------------------------------------- 1. 判据真值表（假窗口）
    class _Handle:
        def __init__(self, exposed):
            self.exposed = exposed
            self.calls: list[bool] = []

        def isExposed(self):
            return self.exposed

        def setVisible(self, on):
            self.calls.append(bool(on))
            if on:
                self.exposed = True  # 打一次 map 就恢复（模拟实测行为）

    class _Win:
        def __init__(self, exposed=False, visible=True, minimized=False):
            self.handle = _Handle(exposed)
            self._visible = visible
            self._minimized = minimized

        def windowHandle(self):
            return self.handle

        def isVisible(self):
            return self._visible

        def isMinimized(self):
            return self._minimized

    ok("已暴露 → 不算冻住", S.host_frozen(_Win(exposed=True)) is False)
    ok("未暴露 + 可见 + 未最小化 → 判为冻住",
       S.host_frozen(_Win(exposed=False)) is True)
    ok("未暴露但窗口是隐藏的 → 不算（不能去抢）",
       S.host_frozen(_Win(exposed=False, visible=False)) is False)
    ok("未暴露但已最小化 → 不算（不能把窗口拽回来）",
       S.host_frozen(_Win(exposed=False, minimized=True)) is False)
    ok("None 不炸也不判冻住", S.host_frozen(None) is False)
    ok("没有 windowHandle 的对象不判冻住", S.host_frozen(object()) is False)

    # --------------------------------------------------- 2. 修复动作真的发生
    frozen = _Win(exposed=False)
    ok("真冻住时 resume 会动手",
       S.resume_if_unexposed(frozen, reason="自测") is True)
    pump(app, times=10)
    ok("动的是 unmap → map（别的招式实测都没用）",
       frozen.handle.calls[:2] == [False, True], str(frozen.handle.calls))
    ok("修完就停手（已暴露，巡检不再折腾）",
       frozen.handle.exposed is True, str(frozen.handle.calls))

    # ------------------------------------------------ 3. 不冻时纯空转、不碰窗口
    logs: list[str] = []
    healthy = _Win(exposed=True)
    ok("不冻时 resume 不动手",
       S.resume_if_unexposed(healthy, reason="自测",
                             on_log=logs.append) is False)
    ok("不冻时一个动作都不做", healthy.handle.calls == [], str(healthy.handle.calls))
    ok("不冻时不写日志", logs == [], str(logs))

    # ------------------------------------- 3b. 三层判据：控件层也要能认出来
    ok("正常窗口不需要复活", S.host_needs_revive(w) is False)
    state = S.window_state(w)
    ok("状态摘要带齐三层判据",
       "updatesEnabled=" in state and "winExposed=" in state
       and "app=" in state, state)

    saved = w.updatesEnabled()
    w.setUpdatesEnabled(False)
    try:
        ok("updatesEnabled=False 会被认出来（重映射救不了的那一层）",
           S.host_needs_revive(w) is True)
        ok("复活会把它打开",
           S.revive_window(w, reason="自测", on_log=logs.append) is True)
        ok("updatesEnabled 已复位", w.updatesEnabled() is True)
        ok("窗口没被隐藏（修控件层不需要 unmap/map）", w.isVisible() is True)
    finally:
        w.setUpdatesEnabled(saved)

    before_state = S.window_state(w)
    S.revive_window(w, reason="自测", on_log=logs.append)
    ok("正常窗口复活后状态不变、窗口仍可见（不会闪/不会隐藏）",
       S.window_state(w) == before_state and w.isVisible() is True,
       f"{before_state} → {S.window_state(w)}")

    # ------------------------------------------- 4. 巡检对象：能起停、不误修
    watch_logs: list[str] = []
    watch = S.SurfaceWatch(w, interval_ms=200, on_log=watch_logs.append).start()
    pump(app, times=8)
    ok("巡检挂着时不误修（正常窗口）", watch_logs == [], str(watch_logs))
    watch.stop()
    ok("巡检停掉后不再有个定时器在跑", watch._timer.isActive() is False)
