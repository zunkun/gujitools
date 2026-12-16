# -*- coding: utf-8 -*-
"""启动期 Qt6Gui.dll「空屏补丁」守卫（纯标准库，不导入 Qt）。

为什么要有这一层（2026-12-16）：开发环境直接跑 ``python desktop.py`` /
``python -m desktop`` 时用的是 conda / venv 里 ``site-packages/PySide6``
的 ``Qt6Gui.dll``，不是打包产物里的那一份。Qt 的这个空指针 bug 在 6.10 /
6.11 的二进制里都存在（``QHighDpiScaling::screenForPosition`` 对
``platformScreen->screen()->geometry()`` 没有判空，显示器重配置瞬间
``QScreen`` 为 null 即访问违例），所以只给 ``dist/guji`` 打补丁不够：
**每一个实际要加载的 Qt6Gui.dll 都要打**。

做法：在 GUI 入口（``desktop/entry.py``）**首次 import PySide6 之前**调用
:func:`ensure_qt_screen_patched`——
- 已经补过（两处调用点都指向本工具写出的 trampoline）⇒ 一个字节都不动；
- 没补过且字节模式与已知版本一致（恰好两处无判空调用）⇒ 先备份
  ``Qt6Gui.dll.orig-<文件版本>`` 再打补丁；
- 版本/模式对不上（Qt 换了实现、文件损坏、已被别的工具改过）⇒ **拒绝修改**，
  只记一行说明，不拦启动（防误伤比多修一次更重要）。
- 任何异常都吞掉：启动守卫不能成为新的启动失败源。

⚠️ 必须在 ``import desktop.app``（第一条 PySide6 导入）之前执行：DLL 一旦
被加载进进程，文件被占用且已映射的代码段改不了——这时再打补丁对本次进程
无效（对 Windows 甚至可能因共享冲突失败）。
⚠️ 本模块**不 import PySide6**：找 DLL 用 ``importlib.util.find_spec``（只查
路径、不执行 ``__init__.py``）。打包后 ``PySide6`` 是冻结的，改查
``sys._MEIPASS`` 下的 ``PySide6/Qt6Gui.dll``（以及新版根布局）。

字节级细节与 ``tools/patch_qt_screen_null.py`` 保持同一格式（20 字节
trampoline：``push rcx; call screen; test rax,rax; jne; pop rcx; pop rdx;
jmp null_target; pop rcx; ret``——``push/pop rcx`` 保存原 this，cave 内
``call screen`` 栈已对齐，null 路径 ``pop rdx`` 丢掉外层 ``call cave`` 的
返回地址，两条路径都保持栈平衡），两者共用本模块，可互相识别；命令行工具
只多了 ``--restore/--verify`` 外壳。
"""

from __future__ import annotations

import ctypes
import importlib.util
import os
import shutil
import struct
import sys
from pathlib import Path

# 依赖的 Qt 符号（mangled）。补丁只对这些组合生效。
FUNC_SCREEN_FOR_POS = "screenForPosition@QHighDpiScaling"
MANGLED_SCREEN = "?screen@QPlatformScreen@@QEBAPEAVQScreen@@XZ"
MANGLED_GEOMETRY = "?geometry@QScreen@@QEBA?AVQRect@@XZ"

#: trampoline 字节数（20）::
#:     push rcx(1) + call rel32(5) + test rax,rax(3) + jne short(2)
#:     + pop rcx(1) + pop rdx(1) + jmp rel32(5) + pop rcx(1) + ret(1)
#: ⚠️ 三处都别省：
#: - ``push rcx``：保存原调用约定里的 ``this``（``call screen`` 会打乱 rcx），
#:   同时让 cave 里的 ``call screen`` 重新 16 字节栈对齐（``call cave`` 把 rsp
#:   压了 8；不补 push 时被调函数入口对齐错，可能触发 movaps 崩溃）；
#: - null 路径 ``pop rcx`` + ``pop rdx``：前者恢复 this，后者丢掉 ``call cave``
#:   压入的返回地址——否则跳到回退目标时 rsp 少退 8 字节，按 rsp 偏移读的局部
#:   变量全部错位（2026-12-16 20:10 实测崩在 virtualSiblings 的 QList 析构）；
#: - 非 null 路径 ``pop rcx; ret``：同样恢复 this 并弹回原调用点后。
TRAMPOLINE_SIZE = 20
#: 代码洞（连续 ``int3``/0xCC）最小长度（必须容得下整套 20 字节）
CAVE_MIN_LEN = 20
#: 允许在 ``call screen()`` 与 ``call geometry()`` 之间塞多少字节（现有 Qt 为 9）
_GEOMETRY_LOOKAHEAD = 16


class _PEImage:
    """够用就好的 PE 读取器：节表、RVA↔文件偏移、导出符号。"""

    def __init__(self, data: bytes):
        self.data = data
        if len(data) < 0x40 or data[:2] != b"MZ":
            raise ValueError("不是 PE 文件（无 MZ 头）")
        pe = struct.unpack_from("<I", data, 0x3C)[0]
        if pe + 24 > len(data) or data[pe:pe + 4] != b"PE\0\0":
            raise ValueError("不是 PE 文件（无 PE 签名）")
        nsec = struct.unpack_from("<H", data, pe + 6)[0]
        size_opt = struct.unpack_from("<H", data, pe + 20)[0]
        opt = pe + 24
        if opt + size_opt > len(data):
            raise ValueError("PE 头截断")
        magic = struct.unpack_from("<H", data, opt)[0]
        if magic not in (0x10B, 0x20B):
            raise ValueError(f"未知 PE 可选头 magic 0x{magic:x}")
        dd = opt + (112 if magic == 0x20B else 96)
        export_rva, _export_size = struct.unpack_from("<II", data, dd)

        self.sections: list[tuple[int, int, int, int]] = []
        sec_off = opt + size_opt
        for i in range(nsec):
            off = sec_off + 40 * i
            if off + 40 > len(data):
                raise ValueError("节表截断")
            vsize, vaddr, rsize, raddr = struct.unpack_from("<IIII", data, off + 8)
            self.sections.append((vaddr, vsize, raddr, rsize))

        self.exports: dict[str, int] = {}
        if export_rva:
            self._parse_exports(export_rva)

    # -------------------------------------------------------------- 偏移换算
    def rva_to_off(self, rva: int) -> int | None:
        """RVA → 文件内绝对偏移（不落在节的原始数据里返回 None）。"""
        for vaddr, vsize, raddr, rsize in self.sections:
            if vaddr <= rva < vaddr + max(vsize, rsize):
                delta = rva - vaddr
                if delta < rsize:
                    off = raddr + delta
                    if off < len(self.data):
                        return off
        return None

    def section_bytes(self, name: str = ".text"):
        """返回指定节的 ``(vaddr, raw_start, raw_end)``；节不存在返回 None。"""
        for index, (vaddr, _vsize, raddr, rsize) in enumerate(self.sections):
            # 节名在节表 8 字节处，重新读一下（section 元组没带名字）
            pe = struct.unpack_from("<I", self.data, 0x3C)[0]
            size_opt = struct.unpack_from("<H", self.data, pe + 20)[0]
            sec_off = pe + 24 + size_opt + 40 * index
            raw_name = self.data[sec_off:sec_off + 8].split(b"\0", 1)[0]
            if raw_name.decode("ascii", "replace") == name:
                return vaddr, raddr, min(raddr + rsize, len(self.data))
        return None

    def _parse_exports(self, export_rva: int) -> None:
        off = self.rva_to_off(export_rva)
        if off is None or off + 40 > len(self.data):
            return
        _ord_base, nfun, nnam = struct.unpack_from("<III", self.data, off + 16)
        addr_fun, addr_nam, addr_ord = struct.unpack_from("<III", self.data, off + 28)
        fun_off = self.rva_to_off(addr_fun)
        nam_off = self.rva_to_off(addr_nam)
        ord_off = self.rva_to_off(addr_ord)
        if fun_off is None or nam_off is None or ord_off is None:
            return
        for i in range(min(nnam, 200000)):
            n_rva = struct.unpack_from("<I", self.data, nam_off + 4 * i)[0]
            n_off = self.rva_to_off(n_rva)
            if n_off is None:
                continue
            end = self.data.find(b"\0", n_off)
            if end < 0:
                continue
            name = self.data[n_off:end].decode("ascii", "replace")
            ordinal = struct.unpack_from("<H", self.data, ord_off + 2 * i)[0]
            if ordinal >= nfun:
                continue
            func_rva = struct.unpack_from("<I", self.data, fun_off + 4 * ordinal)[0]
            self.exports[name] = func_rva


def _i32(data: bytes, off: int) -> int:
    return struct.unpack_from("<i", data, off)[0]


def _u32(data: bytes, off: int) -> int:
    return struct.unpack_from("<I", data, off)[0]


def _is_trampoline_at(
    img: _PEImage, target_rva: int, screen_rva: int,
    func_start: int, func_end: int,
) -> bool:
    """目标 RVA 处是否为本守卫写出的 20 字节 trampoline 且语义正确。

    字节布局::

        push rcx           51           ; 保存 this + 对齐栈
        call screen()      E8 rel32     ; 偏移 +1..+5，目标 = cave+6+rel
        test rax, rax      48 85 C0
        jne  +7            75 07        ; 非空 → +18（pop rcx; ret）
        pop rcx            59           ; 空 → 恢复 this
        pop rdx            5A           ; 丢掉 call cave 的返回地址（栈平衡）
        jmp  null_target   E9 rel32     ; 偏移 +13..+17，目标 = cave+18+rel
        pop rcx            59           ; 非空 → 恢复 this
        ret                C3           ; 回原调用点后
    """
    off = img.rva_to_off(target_rva)
    if off is None or off + TRAMPOLINE_SIZE > len(img.data):
        return False
    b = img.data[off:off + TRAMPOLINE_SIZE]
    if (b[0] != 0x51 or b[1] != 0xE8
            or b[6:9] != b"\x48\x85\xC0" or b[9:11] != b"\x75\x07"
            or b[11] != 0x59 or b[12] != 0x5A
            or b[13] != 0xE9 or b[18] != 0x59 or b[19] != 0xC3):
        return False
    if target_rva + 6 + _i32(b, 2) != screen_rva:
        return False
    null_target = target_rva + 18 + _i32(b, 14)
    return func_start <= null_target < func_end


def _legacy_trampoline_len(
    img: _PEImage, target_rva: int, screen_rva: int,
    func_start: int, func_end: int,
) -> int:
    """旧版 trampoline 长度（15 = 2026-11-22 版；17 = 中间过渡版）；不是返回 0。

    两者都已被 20 字节版取代：15 字节版 null 路径栈不平衡（直接把返回地址
    留在栈上）；17 字节版补了 ``pop rcx`` 但没保存原 this、也没对齐
    cave 里的 ``call screen`` 栈（call cave 多压了 8 字节）。
    """
    off = img.rva_to_off(target_rva)
    if off is None:
        return 0
    data = img.data
    # 15 字节：call screen; test rax,rax; je null; ret
    if off + 15 <= len(data):
        b = data[off:off + 15]
        if (b[0] == 0xE8 and b[5:8] == b"\x48\x85\xC0"
                and b[8:10] == b"\x0F\x84" and b[14] == 0xC3
                and target_rva + 5 + _i32(b, 1) == screen_rva
                and func_start <= target_rva + 14 + _i32(b, 10) < func_end):
            return 15
    # 17 字节：call screen; test rax,rax; jne +6; pop rcx; jmp null; ret
    if off + 17 <= len(data):
        b = data[off:off + 17]
        if (b[0] == 0xE8 and b[5:8] == b"\x48\x85\xC0"
                and b[8:10] == b"\x75\x06" and b[10] == 0x59
                and b[11] == 0xE9 and b[16] == 0xC3
                and target_rva + 5 + _i32(b, 1) == screen_rva
                and func_start <= target_rva + 16 + _i32(b, 12) < func_end):
            return 17
    return 0


def _find_null_target(
    data: bytes, img: _PEImage, geo_pos: int, geo_rva: int,
    f_off: int, func_start: int, func_end: int,
) -> int | None:
    """从 ``call geometry`` 往后找首个条件跳转，按语义推导 null 回退目标。

    ``je X``：没命中（!=0）就去 X ⇒ null 也去 X；
    ``jne X``：命中（==0）才去 X ⇒ null 走 fallthrough。
    条件跳转可能是近跳（0F 84/85 rel32）也可能是短跳（74/75 rel8）。
    """
    limit = min(geo_pos + 5 + 48, f_off + (func_end - func_start))

    def _decode(test_pos: int) -> int | None:
        op_at = test_pos + 2  # 跳过 test al,al / test eax,eax 的 2 字节
        if op_at + 2 > len(data):
            return None
        insn_rva = func_start + (op_at - f_off)
        if data[op_at] == 0x0F and data[op_at + 1] in (0x84, 0x85):
            if op_at + 6 > len(data):
                return None
            op = data[op_at + 1]
            target = (
                insn_rva + 6 + _i32(data, op_at + 2) if op == 0x84
                else insn_rva + 6  # jne：null 走 fallthrough
            )
        elif data[op_at] in (0x74, 0x75):
            if op_at + 2 > len(data):
                return None
            op = data[op_at]
            target = (
                insn_rva + 2 + struct.unpack_from("<b", data, op_at + 1)[0]
                if op == 0x74 else insn_rva + 2
            )
        else:
            return None
        return target if func_start <= target < func_end else None

    # 首选精确模式：``test al,al`` / ``test eax,eax`` 后紧跟条件跳转
    for pat in (b"\x84\xC0", b"\x85\xC0"):
        p = data.find(pat, geo_pos + 5, limit)
        if p != -1:
            target = _decode(p)
            if target is not None:
                return target
    # 兜底：直接扫条件跳转操作码
    for k in range(geo_pos + 5, max(geo_pos + 5, limit - 2)):
        if (data[k] == 0x0F and k + 1 < len(data) and data[k + 1] in (0x84, 0x85)) or data[k] in (0x74, 0x75):
            op_at = k
            insn_rva = func_start + (op_at - f_off)
            if data[op_at] == 0x0F:
                if op_at + 6 > len(data):
                    break
                op = data[op_at + 1]
                target = insn_rva + 6 + _i32(data, op_at + 2) if op == 0x84 else insn_rva + 6
            else:
                if op_at + 2 > len(data):
                    break
                op = data[op_at]
                target = (
                    insn_rva + 2 + struct.unpack_from("<b", data, op_at + 1)[0]
                    if op == 0x74 else insn_rva + 2
                )
            if func_start <= target < func_end:
                return target
    return None


def _scan_function(img: _PEImage):
    """分析 ``screenForPosition``。

    返回 ``(patched_sites, legacy_sites, unguarded_sites, reason)``：
    - ``patched_sites``：已指向新版 20 字节 trampoline 的调用点 RVA 列表；
    - ``legacy_sites``：仍指向旧版 15/17 字节 trampoline（需重打）的调用点；
    - ``unguarded_sites``：每项 ``{"rva", "offset", "null_target"}``；
    - ``reason``：找不到符号/函数等不适用原因（字符串，正常为空）。
    """
    data = img.data
    names = img.exports
    if MANGLED_SCREEN not in names or MANGLED_GEOMETRY not in names:
        return [], [], [], "缺少依赖符号（不是匹配的 Qt6Gui）"
    screen_rva = names[MANGLED_SCREEN]
    geometry_rva = names[MANGLED_GEOMETRY]
    func_starts = [rva for name, rva in names.items() if FUNC_SCREEN_FOR_POS in name]
    if not func_starts:
        return [], [], [], f"找不到 {FUNC_SCREEN_FOR_POS} 符号"
    func_start = min(func_starts)
    later = [rva for rva in names.values() if rva > func_start]
    func_end = min(later) if later else func_start + 0x800
    f_off = img.rva_to_off(func_start)
    f_end_off = img.rva_to_off(func_end)
    if f_off is None or f_end_off is None or f_end_off <= f_off:
        return [], [], [], "screenForPosition 函数范围不在节内"
    end = min(f_end_off, len(data))

    patched: list[int] = []
    legacy: list[int] = []
    unguarded: list[dict] = []
    pos = f_off
    while pos < end - 5:
        if data[pos] != 0xE8:
            pos += 1
            continue
        rva = func_start + (pos - f_off)
        target = rva + 5 + _i32(data, pos + 1)
        if _is_trampoline_at(img, target, screen_rva, func_start, func_end):
            patched.append(rva)
            pos += 5
            continue
        if _legacy_trampoline_len(img, target, screen_rva, func_start, func_end):
            legacy.append(rva)
            pos += 5
            continue
        if target != screen_rva:
            pos += 1
            continue
        # 找到一处 call screen()：向后最多 16 字节找 call geometry()
        geo_pos = None
        hit_test_rax = False
        for j in range(pos + 5, min(pos + 5 + _GEOMETRY_LOOKAHEAD, end - 4)):
            if data[j] == 0xE8:
                j_rva = func_start + (j - f_off)
                if j_rva + 5 + _i32(data, j + 1) == geometry_rva:
                    geo_pos = j
                break
        if pos + 5 <= end:
            between = data[pos + 5:geo_pos if geo_pos is not None else min(pos + 5 + _GEOMETRY_LOOKAHEAD, end)]
            if b"\x48\x85\xC0" in between or b"\x85\xC0" in between:
                hit_test_rax = True
        if geo_pos is not None and not hit_test_rax:
            null_target = _find_null_target(data, img, geo_pos, geometry_rva, f_off, func_start, func_end)
            if null_target is not None:
                unguarded.append({
                    "rva": rva, "offset": pos, "null_target": null_target,
                })
        pos += 1  # 继续扫（不改步长太多，函数很小）
    return patched, legacy, unguarded, ""


def _find_caves(img: _PEImage, count: int, func_start: int, func_end: int) -> list[int]:
    """在 ``.text`` 里找 ``count`` 段足够长的 0xCC 填充（代码洞），返回起始 RVA。"""
    sec = img.section_bytes(".text")
    if sec is None:
        return []
    vaddr, raw_start, raw_end = sec
    data = img.data
    caves: list[int] = []
    i = raw_start
    while i < raw_end and len(caves) < count:
        if data[i] != 0xCC:
            i += 1
            continue
        j = i
        while j < raw_end and data[j] == 0xCC:
            j += 1
        if j - i >= CAVE_MIN_LEN:
            rva = vaddr + (i - raw_start)
            if rva > 0x1000 and not (func_start <= rva < func_end):
                caves.append(rva)
        i = j
    return caves


def _file_version(path: Path) -> str:
    """读 DLL 的 VS_FIXEDFILEINFO 文件版本（如 ``6.10.3.0``）；失败给 unknown。"""
    if sys.platform != "win32":
        return "unknown"
    try:
        from ctypes import wintypes

        ver = ctypes.WinDLL("version", use_last_error=True)
        ver.GetFileVersionInfoSizeW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(wintypes.DWORD)]
        ver.GetFileVersionInfoSizeW.restype = wintypes.DWORD
        ver.GetFileVersionInfoW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p]
        ver.GetFileVersionInfoW.restype = wintypes.BOOL
        ver.VerQueryValueW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(wintypes.UINT)]
        ver.VerQueryValueW.restype = wintypes.BOOL
        size = ver.GetFileVersionInfoSizeW(str(path), None)
        if not size:
            return "unknown"
        buf = ctypes.create_string_buffer(size)
        if not ver.GetFileVersionInfoW(str(path), 0, size, buf):
            return "unknown"
        ptr = ctypes.c_void_p()
        length = wintypes.UINT()
        if not ver.VerQueryValueW(buf, "\\", ctypes.byref(ptr), ctypes.byref(length)):
            return "unknown"
        if length.value < 16 or not ptr.value:
            return "unknown"
        ms, ls = ctypes.cast(ptr, ctypes.POINTER(ctypes.c_uint32 * 4)).contents[2:4]
        return f"{ms >> 16}.{ms & 0xFFFF}.{ls >> 16}.{ls & 0xFFFF}"
    except Exception:  # noqa: BLE001 - 版本号只用于备份命名
        return "unknown"


def locate_qt6gui_dll() -> Path | None:
    """找**本进程将会加载**的 Qt6Gui.dll（不导入 PySide6）。

    打包环境（PyInstaller ``sys._MEIPASS`` / Nuitka）优先查产物目录；
    源码运行按 ``PySide6`` 包位置查 ``site-packages``。
    """
    base = getattr(sys, "_MEIPASS", None)
    if base:
        root = Path(base)
        for rel in ("PySide6/Qt6Gui.dll", "Qt6Gui.dll"):
            candidate = root / rel
            if candidate.is_file():
                return candidate
    try:
        spec = importlib.util.find_spec("PySide6")
    except Exception:  # noqa: BLE001 - 找不到就当没有
        spec = None
    origin = getattr(spec, "origin", None) if spec is not None else None
    if origin:
        candidate = Path(origin).resolve().parent / "Qt6Gui.dll"
        if candidate.is_file():
            return candidate
    # 兜底：frozen 下 PySide6 被收集在 _internal/PySide6（sys.executable 旁）
    exe_dir = Path(sys.executable).resolve().parent
    for folder in (exe_dir / "_internal", exe_dir):
        for rel in ("PySide6/Qt6Gui.dll", "Qt6Gui.dll"):
            candidate = folder / rel
            if candidate.is_file():
                return candidate
    return None


def inspect_dll(path: str | os.PathLike) -> dict:
    """检查一份 Qt6Gui.dll 的补丁状态。

    返回 ``{"status": "patched"|"patchable"|"legacy"|"unsupported", "reason": str,
    "version": str, "sites": int}``；只读，不写盘。
    """
    p = Path(path)
    result = {"status": "unsupported", "reason": "", "version": "unknown", "sites": 0}
    try:
        data = p.read_bytes()
    except OSError as exc:
        result["reason"] = f"读不到文件：{exc}"
        return result
    result["version"] = _file_version(p)
    try:
        img = _PEImage(data)
    except ValueError as exc:
        result["reason"] = str(exc)
        return result
    patched, legacy, unguarded, reason = _scan_function(img)
    result["sites"] = len(patched)
    if reason:
        result["reason"] = reason
        return result
    if len(patched) == 2 and not legacy and not unguarded:
        result["status"] = "patched"
        return result
    if not patched and not legacy and len(unguarded) == 2:
        result["status"] = "patchable"
        return result
    if legacy and not patched and not unguarded:
        result["status"] = "legacy"
        result["reason"] = (
            f"旧版 trampoline（{len(legacy)} 处，null 路径栈不平衡，需要重打）"
        )
        return result
    if patched or legacy:
        result["reason"] = (
            f"半补丁/旧版补丁（新版 {len(patched)} 处，旧版 {len(legacy)} 处，"
            f"未补 {len(unguarded)} 处）"
        )
    elif patched:
        result["reason"] = f"只识别到 {len(patched)} 处 trampoline（期望 2）"
    else:
        result["reason"] = f"只找到 {len(unguarded)} 处补丁点（期望 2），版本/模式不符"
    return result


def _unpatch_legacy_sites(p: Path) -> bool:
    """把旧版 15/17 字节 trampoline 的调用点与代码洞恢复原状（供重打）。"""
    data = p.read_bytes()
    img = _PEImage(data)
    patched, legacy, unguarded, reason = _scan_function(img)
    if reason or patched or unguarded or not legacy:
        return False
    screen_rva = img.exports[MANGLED_SCREEN]
    func_start = min(
        rva for name, rva in img.exports.items() if FUNC_SCREEN_FOR_POS in name
    )
    later = [rva for rva in img.exports.values() if rva > func_start]
    func_end = min(later) if later else func_start + 0x800
    ops: list[tuple[int, bytes]] = []
    for site_rva in legacy:
        off = img.rva_to_off(site_rva)
        if off is None:
            return False
        # 旧 trampoline 的代码洞地址（调用点 E8 rel32 的目标）
        cave_rva = site_rva + 5 + _i32(data, off + 1)
        cave_off = img.rva_to_off(cave_rva)
        clen = _legacy_trampoline_len(img, cave_rva, screen_rva, func_start, func_end)
        if cave_off is None or clen == 0 or cave_off + clen > len(data):
            return False
        rel = screen_rva - (site_rva + 5)
        ops.append((off, b"\xE8" + rel.to_bytes(4, "little", signed=True)))
        # 代码洞原本是 int3 对齐填充；恢复成 0xCC 才能被新版重打重新选中
        ops.append((cave_off, b"\xCC" * clen))
    with open(p, "r+b") as fh:
        for off, blob in ops:
            fh.seek(off)
            fh.write(blob)
    return True


def patch_dll(path: str | os.PathLike, backup: bool = True) -> dict:
    """给一份 Qt6Gui.dll 打空屏补丁（幂等；旧版 trampoline 自动重打）。

    返回与 :func:`inspect_dll` 同形，``action`` 字段为
    ``"already"`` / ``"patched"`` / ``"skipped"``。任何不适用情形都不改盘。
    """
    p = Path(path)
    info = inspect_dll(p)
    info["action"] = "skipped"
    if info["status"] == "patched":
        info["action"] = "already"
        return info
    if info["status"] == "legacy":
        # 旧版 15 字节 trampoline 的 null 路径会把栈弄歪（2026-12-16 实测）；
        # 17 字节过渡版没保存 rcx/没对齐栈：先恢复旧调用点与代码洞再按新版重打。
        try:
            if not _unpatch_legacy_sites(p):
                info["reason"] = "旧版补丁恢复失败，拒绝重打"
                return info
        except OSError as exc:
            info["status"] = "unsupported"
            info["reason"] = f"写盘失败（恢复旧版补丁）：{exc}"
            return info
        info = inspect_dll(p)
        info["action"] = "skipped"
    if info["status"] != "patchable":
        return info

    try:
        data = p.read_bytes()
        img = _PEImage(data)
        patched, legacy, sites, reason = _scan_function(img)
        if reason or patched or legacy or len(sites) != 2:
            info["status"] = "unsupported"
            info["reason"] = reason or "补丁点在落盘前复核失败"
            return info
        func_start = min(
            rva for name, rva in img.exports.items() if FUNC_SCREEN_FOR_POS in name
        )
        later = [rva for rva in img.exports.values() if rva > func_start]
        func_end = min(later) if later else func_start + 0x800
        caves = _find_caves(img, len(sites), func_start, func_end)
        if len(caves) < len(sites):
            info["status"] = "unsupported"
            info["reason"] = f"代码洞不足（找到 {len(caves)}，需要 {len(sites)}）"
            return info

        if backup:
            version = info.get("version") or "unknown"
            bak = p.with_name(f"{p.name}.orig-{version}")
            if not bak.exists():
                shutil.copy2(p, bak)

        screen_rva = img.exports[MANGLED_SCREEN]
        ops: list[tuple[int, bytes]] = []
        for site, cave_rva in zip(sites, caves):
            site_rva = int(site["rva"])
            null_target = int(site["null_target"])
            call_screen = screen_rva - (cave_rva + 6)
            jmp_rel = null_target - (cave_rva + 18)
            tramp = (
                b"\x51"                      # push rcx（保存 this + 对齐栈）
                + b"\xE8" + call_screen.to_bytes(4, "little", signed=True)
                + b"\x48\x85\xC0"            # test rax, rax（screen() 返回值）
                + b"\x75\x07"                # jne +7 → +18（pop rcx; ret）
                + b"\x59"                    # pop rcx（null：恢复 this）
                + b"\x5A"                    # pop rdx（丢弃 call cave 返回地址）
                + b"\xE9" + jmp_rel.to_bytes(4, "little", signed=True)
                + b"\x59"                    # 非空：pop rcx（恢复 this）
                + b"\xC3"                    # ret
            )
            assert len(tramp) == TRAMPOLINE_SIZE
            cave_off = img.rva_to_off(cave_rva)
            site_off = img.rva_to_off(site_rva)
            if cave_off is None or site_off is None:
                info["status"] = "unsupported"
                info["reason"] = "补丁点/代码洞不在节原始数据内"
                return info
            ops.append((cave_off, tramp))
            ops.append((
                site_off,
                b"\xE8" + (cave_rva - (site_rva + 5)).to_bytes(4, "little", signed=True),
            ))
        with open(p, "r+b") as fh:
            for off, blob in ops:
                fh.seek(off)
                fh.write(blob)
    except OSError as exc:
        info["status"] = "unsupported"
        info["reason"] = f"写盘失败：{exc}"
        return info

    after = inspect_dll(p)
    after["action"] = "patched" if after["status"] == "patched" else "skipped"
    if after["status"] != "patched":
        after["reason"] = after.get("reason") or "补丁后复核未通过"
    return after


def _say(message: str) -> None:
    """尽量往终端写一行；windowed 包没有 stdout/stderr 时静默。"""
    stream = sys.stderr or sys.stdout
    if stream is None:
        return
    try:
        stream.write(message + "\n")
        stream.flush()
    except Exception:  # noqa: BLE001
        pass


def ensure_qt_screen_patched() -> str:
    """启动守卫入口（Windows 生效）：已补丁不动，未补丁且匹配则补。

    返回状态串（``"skip:..."``/``"already"``/``"patched"``/``"failed:..."``），
    永远不抛异常。调用方必须确保此时 PySide6 尚未被导入。
    """
    if sys.platform != "win32":
        return "skip:not-windows"
    try:
        dll = locate_qt6gui_dll()
        if dll is None:
            return "skip:no-dll"
        info = inspect_dll(dll)
        if info["status"] == "patched":
            return "already"
        if info["status"] not in ("patchable", "legacy"):
            _say(f"[qt-guard] 跳过 Qt6Gui.dll 空屏补丁（{info['reason']}）：{dll}")
            return f"skip:{info['reason']}"
        was_legacy = info["status"] == "legacy"
        result = patch_dll(dll)
        if result["action"] == "patched":
            verb = "重新打上（旧版补丁栈不平衡）" if was_legacy else "打上"
            _say(f"[qt-guard] 已为 Qt6Gui.dll {verb}空屏补丁（版 {result['version']}）：{dll}")
            return "patched"
        _say(f"[qt-guard] Qt6Gui.dll 空屏补丁未生效（{result['reason']}）：{dll}")
        return f"failed:{result['reason']}"
    except Exception as exc:  # noqa: BLE001 - 启动守卫绝不能拦启动
        _say(f"[qt-guard] 空屏补丁守卫异常（已忽略）：{exc}")
        return f"failed:{exc}"
