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
#: Windows DPI 感知覆盖（值直接拼进 ``windows:dpiawareness=``；设空串=不动）
DPI_AWARENESS_ENV = "GUJI_DPI_AWARENESS"
#: Windows 默认写法：**系统 DPI 感知**（见 :func:`pick_windows_dpi_awareness`）
WINDOWS_DEFAULT = "windows:dpiawareness=1"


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
        return any(root.glob("platforms/libqxcb.so")) or any(
            # Windows 的 PySide6 里 xcb 插件叫 qxcb.dll（2026-12-17：原先只找
            # .so，Windows 上这条自测恒假失败）
            root.glob("platforms/qxcb.dll"))
    except OSError:
        return False


def pick_windows_dpi_awareness(env: Mapping[str, str],
                               platform: str = "") -> str | None:
    """Windows 要不要把 ``QT_QPA_PLATFORM`` 定成 ``windows:dpiawareness=1``。

    为什么（2026-12-17，用户实测定性）：本机 2560×1440 @ **125%**，Qt 6.10 在
    **Per-Monitor V2** 感知下自翻车——没有任何系统显示事件，进程内把窗口挂到
    DPR=1.0 的屏上：整窗与文字一起 ×0.8 变小（1/1.25）、页面碎片，expose 时刷
    ``cached device pixel ratio stale``，极端时序下还撞
    ``Cannot create window: no screens available`` qFatal。降成**系统 DPI
    感知**后，Windows 对进程恒报系统 DPI（125% 下 DPR 恒 1.25），单屏渲染
    结果不变（原生分辨率、不虚化），这一族 DPR bug 全部失去触发条件。代价：
    多屏且不同缩放时非主屏是位图拉伸（发虚）——可接受，且可用
    ``GUJI_DPI_AWARENESS=permonitorv2`` 改回。

    规则（与 :func:`pick_linux_platform` 同一「只夹不猜」口径）：

    1. 只对 Windows 生效；
    2. ``GUJI_DPI_AWARENESS`` 显式给了值（如 ``permonitorv2``）就照办，
       给了空串就**不动**；
    3. ``QT_QPA_PLATFORM`` 已被指定（offscreen/minimal/自定义）就不抢——
       往 offscreen 上拼 dpiawareness 会直接起不来；
    4. 返回 ``None`` = 不动环境变量。
    """
    if (platform or sys.platform) != "win32":
        return None
    forced = (env.get(DPI_AWARENESS_ENV) or "").strip()
    if forced:
        return f"windows:dpiawareness={forced}"
    if forced == "" and DPI_AWARENESS_ENV in env:
        return None  # 显式给了空串：明确要旧行为
    qpa = (env.get("QT_QPA_PLATFORM") or "").strip()
    if qpa:
        return None  # 已经有人指定过（含 offscreen 自测），不抢
    return WINDOWS_DEFAULT


def prefer_windows_dpi() -> str | None:
    """按 :func:`pick_windows_dpi_awareness` 的结论改环境变量，返回设上的值。

    ⚠️ 与 :func:`prefer_xwayland` 一样：必须在 QApplication 之前调用。
    """
    chosen = pick_windows_dpi_awareness(os.environ)
    if chosen is None:
        return None
    os.environ["QT_QPA_PLATFORM"] = chosen
    print(f"[guji] 平台插件：{chosen} —— 125% 等系统缩放下渲染不变，"
          f"规避 Qt 6.10 逐显示器 DPR bug；要改回设 "
          f"{DPI_AWARENESS_ENV}=permonitorv2")
    return chosen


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
