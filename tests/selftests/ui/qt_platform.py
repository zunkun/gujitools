# -*- coding: utf-8 -*-
"""平台插件选路：Linux 下 Wayland 会话默认走 XWayland（xcb）；Windows 下
DPI 感知固定为「系统感知」（``windows:dpiawareness=1``）。

背景 1（2026-12-01 用户实测定性）：原生 Wayland 下，盖住主窗的临时窗（图片
预览）关掉后主窗停止重绘——页面停在最后一帧、输入和逻辑却全正常；同一份代码
用 ``QT_QPA_PLATFORM=xcb`` 跑完全正常。所以入口默认切 xcb，并留两个开关。

背景 2（2026-12-17 用户实测定性）：125% 缩放下 Qt 6.10 的 Per-Monitor V2
感知会在**没有系统显示事件**时把窗口挂到 DPR=1.0 的屏上——整窗与文字一起
×0.8 变小（1/1.25）、页面碎片、极端时序撞 ``no screens`` qFatal。系统感知
下 Windows 对进程恒报系统 DPI（单屏渲染不变），这一族 bug 失去触发条件。

本用例只钉**纯函数**的边界（真去切平台插件会把测试进程自己搞乱）。
"""

NAME = "qt_platform"
DEPENDS: list[str] = []
TITLE = "Linux 平台插件选路（默认 XWayland）"

#: 一个"Wayland 会话 + XWayland 可用"的最小环境
_WAYLAND = {
    "XDG_SESSION_TYPE": "wayland",
    "WAYLAND_DISPLAY": "wayland-0",
    "DISPLAY": ":0",
}


def run(ctx) -> None:
    from tests.selftests._context import ok

    from desktop.ui import qt_platform as QP

    pick = QP.pick_linux_platform

    ok("Wayland 会话 + 有 DISPLAY + 有 xcb 插件 → 选 xcb",
       pick(dict(_WAYLAND), has_xcb=True, platform="linux") == "xcb")

    ok("没有 DISPLAY（纯 Wayland，无 XWayland）→ 不动",
       pick({k: v for k, v in _WAYLAND.items() if k != "DISPLAY"},
            has_xcb=True, platform="linux") is None)

    ok("X11 会话 → 不动（本来就是 xcb）",
       pick({"XDG_SESSION_TYPE": "x11", "DISPLAY": ":0"},
            has_xcb=True, platform="linux") is None)

    ok("这个 Qt 没有 xcb 插件 → 不动（切过去就是起不来）",
       pick(dict(_WAYLAND), has_xcb=False, platform="linux") is None)

    ok("非 Linux → 不动",
       pick(dict(_WAYLAND), has_xcb=True, platform="win32") is None)

    ok("用户已经指定 QT_QPA_PLATFORM=offscreen → 不抢",
       pick({**_WAYLAND, "QT_QPA_PLATFORM": "offscreen"},
            has_xcb=True, platform="linux") is None)

    ok("GUJI_QPA_PLATFORM=wayland 可强制改回 Wayland",
       pick({**_WAYLAND, "GUJI_QPA_PLATFORM": "wayland"},
            has_xcb=True, platform="linux") == "wayland")

    ok("GUJI_QPA_PLATFORM 优先级高于已有的 QT_QPA_PLATFORM",
       pick({**_WAYLAND, "QT_QPA_PLATFORM": "xcb",
             "GUJI_QPA_PLATFORM": "wayland"},
            has_xcb=True, platform="linux") == "wayland")

    # 真实环境里插件在位（Linux 验 xcb；Windows 本就没有 xcb，验 windows 插件）
    import sys as _sys

    if _sys.platform == "win32":
        from PySide6.QtCore import QLibraryInfo as _QLI
        from pathlib import Path as _Path

        root = _Path(_QLI.path(_QLI.LibraryPath.PluginsPath))
        ok("本机 Qt 的 windows 插件在位",
           (root / "platforms" / "qwindows.dll").is_file(), str(root))
    else:
        ok("本机 Qt 的 xcb 插件在位", QP.xcb_plugin_available() is True)

    # ---------------- Windows DPI 感知固定（2026-12-17） ----------------
    # 背景：125% 缩放下 Qt 6.10 的 Per-Monitor V2 会在没有系统显示事件时把
    # 窗口挂到 DPR=1.0 的屏上——整窗与文字 ×0.8 变小、页面碎片、极端时序撞
    # no-screens qFatal。系统感知下 DPR 恒 1.25，单屏渲染不变。
    win = QP.pick_windows_dpi_awareness

    ok("Windows 默认 → 固定 windows:dpiawareness=1（系统感知）",
       win({}, platform="win32") == "windows:dpiawareness=1")
    ok("非 Windows → 不动",
       win({}, platform="linux") is None)
    ok("GUJI_DPI_AWARENESS 显式指定 → 照办",
       win({"GUJI_DPI_AWARENESS": "permonitorv2"}, platform="win32")
       == "windows:dpiawareness=permonitorv2")
    ok("GUJI_DPI_AWARENESS 显式空串 → 明确要旧行为（不动）",
       win({"GUJI_DPI_AWARENESS": ""}, platform="win32") is None)
    ok("已有 QT_QPA_PLATFORM（offscreen 自测）→ 不抢",
       win({"QT_QPA_PLATFORM": "offscreen"}, platform="win32") is None)
    ok("QT_QPA_PLATFORM=windows:darkmode=2 → 不抢（不拼接用户配置）",
       win({"QT_QPA_PLATFORM": "windows:darkmode=2"}, platform="win32")
       is None)
