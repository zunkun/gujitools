# -*- coding: utf-8 -*-
"""Linux 上选哪个 Qt 平台插件：**默认走 XWayland（xcb）**。

为什么（2026-12-01，用户实测定性）
--------------------------------
原生 Wayland 下，一扇**盖住宿主窗口的临时窗**（我们的图片预览弹窗）关掉之后，
GNOME 把主窗的 surface 留在"未暴露"，Qt 就不再往合成器提交新帧：

* 界面停在最后一帧 —— 用户看到的是"页面卡顿、点了没反应"；
* 输入和逻辑却完全正常 —— 点击照收、状态照变、**点图片还能再弹一次**；
* Python 栈上什么都看不到 —— 没有卡顿看门狗、没有抓取、没有模态窗，日志空白。

同一份代码用 ``QT_QPA_PLATFORM=xcb``（XWayland）跑**完全正常**（用户实测）。
这条链路（Qt 6.10 + Mutter）我们改不动，就在入口选一条能用的路：**默认 xcb**。

规则（只夹不猜，任何一条不满足就原样不动）
------------------------------------------
1. 只对 Linux 生效；
2. 用户/环境**已经指定** ``QT_QPA_PLATFORM`` 就听他的；
3. 想临时换回去：``GUJI_QPA_PLATFORM=wayland``（或 xcb/offscreen 任意值）——
   这个变量优先级最高，写进新进程的 ``QT_QPA_PLATFORM``；
4. 只有"确实是 Wayland 会话 + 有 ``DISPLAY``（XWayland 可用）+ xcb 插件在位"
   才切；纯 Wayland（没有 XWayland）时保持原样，绝不把程序搞成起不来。

⚠️ 必须在**创建 QApplication 之前**调（见 ``desktop/app.py::main`` 开头）：平台
插件是 QApplication 构造时选的，之后改环境变量没用。
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Mapping

#: 强制指定平台插件的环境变量（优先级高于一切，包括已有的 ``QT_QPA_PLATFORM``）
FORCE_ENV = "GUJI_QPA_PLATFORM"


def pick_linux_platform(env: Mapping[str, str], *, has_xcb: bool,
                        platform: str = "") -> str | None:
    """算出该往 ``QT_QPA_PLATFORM`` 写什么；返回 ``None`` 表示**不动**。

    纯函数：所有外部事实（环境变量、插件是否存在、系统）都由参数喂进来，
    便于直接断言边界（见 ``tests/selftests/ui/qt_platform.py``）。
    """
    if (platform or sys.platform) != "linux":
        return None

    forced = (env.get(FORCE_ENV) or "").strip()
    if forced:
        return forced  # 用户显式点名：照办（含 wayland/offscreen）

    if (env.get("QT_QPA_PLATFORM") or "").strip():
        return None  # 已经有人指定过，不抢

    session = (env.get("XDG_SESSION_TYPE") or "").strip().lower()
    wayland = session == "wayland" or bool((env.get("WAYLAND_DISPLAY") or "").strip())
    if not wayland:
        return None  # X11 会话：本来就是 xcb
    if not (env.get("DISPLAY") or "").strip():
        return None  # 纯 Wayland，没有 XWayland 可退
    if not has_xcb:
        return None  # 这个 Qt 没带 xcb 插件：切过去就是起不来
    return "xcb"


def xcb_plugin_available() -> bool:
    """这个 Qt 构建里有没有 xcb 平台插件（只看文件在不在）。"""
    try:
        from PySide6.QtCore import QLibraryInfo

        root = Path(QLibraryInfo.path(QLibraryInfo.LibraryPath.PluginsPath))
    except Exception:  # noqa: BLE001 - 判不出来就当没有
        return False
    try:
        return any(root.glob("platforms/libqxcb.so"))
    except OSError:
        return False


def prefer_xwayland() -> str | None:
    """按 :func:`pick_linux_platform` 的结论改环境变量，返回设上的平台名。

    幂等：重复调用只会重复设同一个值，不会来回改。
    """
    chosen = pick_linux_platform(
        os.environ, has_xcb=xcb_plugin_available(),
    )
    if chosen is None:
        return None
    if (os.environ.get("QT_QPA_PLATFORM") or "") != chosen:
        if chosen == "xcb":
            print("[guji] 平台插件：xcb（XWayland）—— 原生 Wayland 下临时窗盖住"
                  "主窗会让页面停止重绘；要改回请设 "
                  f"{FORCE_ENV}=wayland")
        else:
            print(f"[guji] 平台插件：{chosen}（来自 {FORCE_ENV}）")
    os.environ["QT_QPA_PLATFORM"] = chosen
    return chosen
