# -*- coding: utf-8 -*-
"""屏幕生命周期守卫自测（2026-12-17）。

背景：2026-12-17 06:44 用户改显示器分辨率时操作拼版，Qt 屏幕清单清零的
瞬间创建原生窗口 → ``qFatal Cannot create window: no screens available``
当场闪退（前面已有 stale DPR 警告佐证重配置发生）。守卫
``desktop/ui/screen_watch.py`` 做两件事：屏幕事件进取证日志；屏幕清零瞬间
藏起可见顶层窗口、恢复后摆回。

断言线：

1. ``install`` 幂等且写了「屏幕守卫就位」面包屑；事件落点能写「屏幕事件」
   面包屑（现存块数 + 分辨率摘要）；
2. 空屏藏匿：可见顶层窗口被 ``hide`` 且登记在案；重复事件不重复藏；
3. 屏幕恢复：藏过的窗口 ``show`` 摆回、登记清空（``show`` 保留最大化等
   状态由 Qt 保证，这里只验证可见性）；
4. 已销毁的 C++ 对象不会让藏匿/恢复炸掉；
5. 接线（静态契约）：GUI 入口装了屏幕守卫，且装在崩溃取证函数里
   （失败只打一行、不拦启动）。
"""

from __future__ import annotations

import os
from pathlib import Path

NAME = "screen_watch"
DEPENDS: list[str] = []
TITLE = "屏幕生命周期守卫（空屏藏匿 + 取证面包屑）"

_ENV = "GUJI_CRASH_LOG"


def run(ctx) -> None:
    import utils.crash_log as crash_log

    # 藏匿/恢复操作真窗口，结束后必须清场，别把测试窗口留到别的用例
    try:
        _run(ctx)
    finally:
        try:
            crash_log.uninstall()
        except Exception:
            pass
        os.environ.pop(_ENV, None)


def _run(ctx) -> None:
    from tests.selftests._context import ok, pump

    from desktop.ui import screen_watch
    import utils.crash_log as crash_log

    log_file = Path(ctx.tmp) / "screen_watch" / "crash.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    os.environ[_ENV] = str(log_file)
    crash_log.install(log_file.parent)

    app = ctx.app

    # ---------------- 1. 安装（幂等 + 面包屑） ----------------
    screen_watch._installed = False  # 摘掉别的用例可能装过的状态
    screen_watch._hidden.clear()
    screen_watch.install(app)
    ok("install 不抛且标记已装", screen_watch._installed is True)
    screen_watch.install(app)
    ok("install 幂等（重复调用不炸）", screen_watch._installed is True)
    text = _read(log_file)
    ok("写了「屏幕守卫就位」面包屑（带现存块数）",
       "屏幕守卫就位：现存" in text, text[-200:] if text else "(空)")

    # ---------------- 2. 事件面包屑（现存屏幕非零，不触发藏匿） ----------------
    before = text.count("[crumb] 屏幕事件")
    screen_watch._handle("几何变化")
    text = _read(log_file)
    ok("屏幕事件写进面包屑（几何变化）",
       text.count("[crumb] 屏幕事件") == before + 1, text[-300:] if text else "")
    ok("事件摘要带分辨率（宽x高）", "x" in text.rsplit("屏幕事件", 1)[-1])

    # ---------------- 3. 空屏藏匿 + 恢复 ----------------
    from PySide6.QtWidgets import QWidget

    win = QWidget()
    win.setWindowTitle("screen_watch_selftest")
    win.show()
    pump(app)
    ok("测试窗口可见（前置）", win.isVisible() and screen_watch._hidden == [])
    screen_watch._hide_all()
    ok("空屏：可见顶层窗口被藏起", not win.isVisible(), str(win.isVisible()))
    ok("藏匿窗口登记在案", screen_watch.hidden_count() >= 1,
       str(screen_watch.hidden_count()))
    before_hide = screen_watch.hidden_count()
    screen_watch._hide_all()
    ok("重复空屏事件不重复藏（登记不翻倍）",
       screen_watch.hidden_count() == before_hide,
       f"{before_hide} → {screen_watch.hidden_count()}")
    screen_watch._restore_all()
    pump(app)
    ok("屏幕恢复：窗口摆回（可见）", win.isVisible(), str(win.isVisible()))
    ok("恢复后登记清空", screen_watch.hidden_count() == 0)

    # ---------------- 3b. 重配置收敛刷新（stale DPR / 小窗口症状的对策） ----------------
    screen_watch._refresh_windows()
    pump(app)
    ok("收敛刷新：窗口重新上屏仍可见、不炸", win.isVisible(), str(win.isVisible()))
    ok("收敛刷新写了面包屑",
       "屏幕重配置收敛" in _read(log_file))

    # ---------------- 4. 已销毁对象不炸 ----------------
    ghost = QWidget()
    ghost.show()
    pump(app)
    screen_watch._hide_all()
    ghost.deleteLater()
    pump(app)  # C++ 对象销毁，Python 引用还在 _hidden 里
    screen_watch._restore_all()
    ok("藏匿清单里有已销毁对象：恢复不抛、登记照样清空",
       screen_watch.hidden_count() == 0)

    # ---------------- 5. 接线（静态契约） ----------------
    root = Path(__file__).resolve().parents[3]
    app_src = (root / "desktop" / "app.py").read_text(encoding="utf-8")
    ok("GUI 入口：崩溃取证里装了屏幕守卫",
       "install_screen_watch(app)" in app_src)
    watch_src = (root / "desktop" / "ui" / "screen_watch.py").read_text(
        encoding="utf-8")
    ok("收敛刷新会重补主窗最小化样式位（原生窗口重建后样式位会丢）",
       "enable_native_minimize" in watch_src)
    ok("守卫只做显隐与面包屑（不 import 业务模块）",
       "desktop.pages" not in Path(
           root / "desktop" / "ui" / "screen_watch.py"
       ).read_text(encoding="utf-8"))

    # 清场
    try:
        win.close()
        win.deleteLater()
    except RuntimeError:
        pass
    screen_watch._hidden.clear()
    screen_watch._installed = False


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
