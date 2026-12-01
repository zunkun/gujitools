# -*- coding: utf-8 -*-
"""Linux 平台插件选路：Wayland 会话下**默认走 XWayland（xcb）**。

背景（2026-12-01 用户实测定性）：原生 Wayland 下，盖住主窗的临时窗（图片预览）
关掉后主窗停止重绘——页面停在最后一帧、输入和逻辑却全正常；同一份代码用
``QT_QPA_PLATFORM=xcb`` 跑完全正常。所以入口默认切 xcb，并留两个开关。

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

    # 真实环境里 Qt 确实带着 xcb 插件（否则默认切 xcb 会把程序搞成起不来）
    ok("本机 Qt 的 xcb 插件在位", QP.xcb_plugin_available() is True)
