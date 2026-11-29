# -*- coding: utf-8 -*-
"""服务进程的优先级控制（空闲让出 CPU、真检测升回正常）。"""

from __future__ import annotations

import os
import sys

from functions.yolo_service.common import _log
from functions.yolo_service.constants import _NORMAL_PRIORITY_CLASS

#: 服务端是否已把自身优先级升回正常（一次性；真检测开始时触发）
_priority_boosted = False
_original_affinity: set[int] | None = None


def _set_process_priority(proc, priority_class: int) -> None:
    """设置刚拉起的服务进程优先级（仅 Windows；Linux 在服务端限核）。

    Windows 预热时降到 BELOW_NORMAL；Linux 服务端预热期间限制在一个可用 CPU，
    避免多线程加载与 GUI 抢占全部核心。真检测开始时会恢复正常 CPU 资源。
    """
    if sys.platform != "win32":
        return
    handle = getattr(proc, "handle", None)
    if not handle:
        return
    try:
        import ctypes

        ctypes.windll.kernel32.SetPriorityClass(handle, priority_class)
    except Exception:  # noqa: BLE001 - 优先级是锦上添花，失败绝不影响拉起
        pass


def _limit_background_cpu() -> None:
    """Linux 预热期间将服务限制在一个 CPU，检测时再恢复原 affinity。

    普通用户可以缩小 CPU affinity，却通常无权降低 nice 值后再升回；
    affinity 因而能在不请求额外权限的情况下实现可逆的后台限速。
    """
    global _original_affinity
    if sys.platform != "linux":
        return
    try:
        original = os.sched_getaffinity(0)
        if len(original) <= 1:
            return
        os.sched_setaffinity(0, {min(original)})
    except OSError as exc:
        _log(f"预热期间限制 YOLO 服务 CPU 失败：{exc}")
        return
    _original_affinity = original
    _log(f"YOLO 预热期间限制为 1 个 CPU（可用 {len(original)} 个）")


def _boost_priority() -> None:
    """服务端：真检测开始时恢复正常 CPU 资源（一次性）。

    Windows 恢复 NORMAL 优先级；Linux 恢复服务启动时完整的 CPU affinity。
    """
    global _priority_boosted
    if _priority_boosted:
        return
    _priority_boosted = True
    if sys.platform == "win32":
        try:
            import ctypes

            kernel32 = ctypes.windll.kernel32
            kernel32.SetPriorityClass(
                kernel32.GetCurrentProcess(), _NORMAL_PRIORITY_CLASS)
            _log("检测开始，服务优先级升回正常（NORMAL_PRIORITY_CLASS）")
        except Exception:  # noqa: BLE001 - 优先级失败不应阻止检测
            pass
    elif sys.platform == "linux" and _original_affinity is not None:
        try:
            os.sched_setaffinity(0, _original_affinity)
            _log(f"检测开始，YOLO 服务恢复到 {len(_original_affinity)} 个 CPU")
        except OSError as exc:
            _log(f"检测开始，恢复 YOLO 服务 CPU affinity 失败：{exc}")
