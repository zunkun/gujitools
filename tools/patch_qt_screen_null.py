#!/usr/bin/env python
"""修复 Qt6Gui.dll ``QHighDpiScaling::screenForPosition`` 的空指针崩溃（二进制补丁）。

背景（2026-11-22 定案）：guji-desktop.exe 在安装版上反复原生崩溃（5 次，
签名一致：Qt6Gui.dll 内偏移随 Qt 版本漂移、异常 c0000005、rcx=0）。用 dmp
反汇编 + 源码比对定位到 qtbase ``qhighdpiscaling.cpp`` 的 ``onScreen`` lambda：

    platformScreen->screen()->geometry().contains(position.point)

``QPlatformScreen::screen()`` 在显示器重配置（息屏/唤醒/热插拔/DPI 变化）
期间会返回 null（QScreen 正在销毁），上面这行没有任何空值防护 ⇒ 对空指针
调 ``QScreen::geometry()`` ⇒ 访问违例。已确认 Qt 6.11 / 6.12 / dev 分支都
未修（6.11 源码第 666 行），升级无解，故对本进程实际加载的 Qt6Gui.dll 做
字节级补丁。

补丁方式：把函数内两处 ``call QPlatformScreen::screen()``（其后紧跟
``call QScreen::geometry()`` 且中间无判空）替换为跳进 ``int3`` 对齐空洞的
trampoline：

    call QPlatformScreen::screen()   ; 原样执行
    test rax, rax                    ; 空判
    je   <"不在此屏"回退路径>          ; null ⇒ 跳过 contains 检查
    ret                              ; 非 null ⇒ 原路径继续（栈已平衡）

"回退路径"从既有条件跳转语义推导：``je X``（没命中 ⇒ 去 X）取 X；
``jne X``（命中才去 X）取 fallthrough。两处分别等价于
「guess 屏失效 → 找兄弟屏」「兄弟屏失效 → 跳过继续扫」。

用法::

    python tools/patch_qt_screen_null.py --check [dll...]   # 只报告
    python tools/patch_qt_screen_null.py --patch [dll...]   # 补丁（先备份 .orig-*）
    python tools/patch_qt_screen_null.py --verify [dll...]  # 打印语义正确的 trampoline 数
    python tools/patch_qt_screen_null.py --restore [dll...] # 从备份还原

不传 dll 时自动探测：dist/guji、安装版 AppData、当前环境 PySide6。
所有偏移从导出表 + 反汇编动态推导，字节模式不符即拒绝（防升版本误伤）。
"""

from __future__ import annotations

import shutil
import sys
import time
from pathlib import Path

import capstone
import pefile

PROJECT_ROOT = Path(__file__).resolve().parents[1]
# 依赖的 Qt 符号（mangled）。补丁只对这些组合生效。
FUNC_SCREEN_FOR_POS = "screenForPosition@QHighDpiScaling"
MANGLED_SCREEN = "?screen@QPlatformScreen@@QEBAPEAVQScreen@@XZ"
MANGLED_GEOMETRY = "?geometry@QScreen@@QEBA?AVQRect@@XZ"

#: trampoline 所需字节数：call rel32(5) + test rax,rax(3) + je rel32(6) + ret(1)
CAVE_SIZE = 15
#: 洞（int3 连续段）最小长度
CAVE_MIN_LEN = 16

DEFAULT_TARGETS = (
    PROJECT_ROOT / "dist/guji/_internal/PySide6/Qt6Gui.dll",
    Path.home() / "AppData/Local/Programs/guji/_internal/PySide6/Qt6Gui.dll",
)


def _load(dll: Path) -> tuple[pefile.PE, bytes, dict[str, int]]:
    """加载 PE，返回 (pe, 映像字节, mangled名->RVA)。"""
    pe = pefile.PE(str(dll), fast_load=True)
    pe.parse_data_directories(
        directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"],
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"],
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_RESOURCE"],
        ]
    )
    if not hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
        raise SystemExit(f"{dll}: 无导出表")
    data = pe.get_memory_mapped_image()
    names: dict[str, int] = {}
    for exp in pe.DIRECTORY_ENTRY_EXPORT.symbols:
        if exp.name:
            names[exp.name.decode(errors="replace")] = exp.address
    return pe, data, names


def _disasm(data: bytes, start: int, end: int):
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    return list(md.disasm(data[start:end], start))


def _analyze(dll: Path):
    """动态推导两处补丁点。

    返回 (pe, data, sites)，site = dict(rva, call_screen_bytes, cave_target,
    null_target, where)。找不到或模式不符时给出明确原因。
    """
    pe, data, names = _load(dll)

    if MANGLED_SCREEN not in names or MANGLED_GEOMETRY not in names:
        raise SystemExit(f"{dll}: 缺少依赖符号 {MANGLED_SCREEN} / {MANGLED_GEOMETRY}，"
                         "不是匹配的 Qt6Gui（防误伤，拒绝补丁）")
    func_rvas = [rva for n, rva in names.items() if FUNC_SCREEN_FOR_POS in n]
    if not func_rvas:
        raise SystemExit(f"{dll}: 找不到 {FUNC_SCREEN_FOR_POS}")
    func_start = func_rvas[0]

    # 函数边界：下一个导出符号（同模块导出通常按地址聚集），上限 2KB 兜底
    nexts = [r for r in names.values() if r > func_start]
    func_end = min(nexts) if nexts else func_start + 0x800

    screen_rva = names[MANGLED_SCREEN]
    geometry_rva = names[MANGLED_GEOMETRY]
    ins_list = _disasm(data, func_start, func_end)

    def call_target(ins):
        if ins.mnemonic != "call" or not ins.op_str.startswith("0x"):
            return None
        return int(ins.op_str, 16)

    # 幂等：函数内已有 call 落在 int3 洞（cave）⇒ 已补丁。补丁后原模式消失，
    # 所以先数 cave 调用，再决定还要不要按模式找补丁点。
    cave_calls = [x.address for x in ins_list
                  if (t := call_target(x)) is not None and _is_trampoline(data, t)]
    if cave_calls:
        return pe, data, [], cave_calls, 0

    sites = []
    for i, ins in enumerate(ins_list):
        if call_target(ins) != screen_rva:
            continue
        # 向后找 ~16 字节内的 call geometry。中间允许 `mov rcx, rax`（传 this），
        # 不允许 test/cmp/对 rax 的写操作（那说明已有判空或 rax 被改写）。
        window = [x for x in ins_list[i + 1:] if x.address < ins.address + 16]
        geo = None
        for x in window:
            if call_target(x) == geometry_rva:
                geo = x
                break
            dst = x.op_str.split(",")[0].strip() if "," in x.op_str else x.op_str
            if x.mnemonic in ("test", "cmp", "and", "or", "xor") and "rax" in x.op_str:
                break  # 已有判空 ⇒ 不补
            if x.mnemonic in ("mov", "pop", "lea") and dst in ("rax", "eax"):
                break  # rax 被改写 ⇒ 模式不符
            if x.mnemonic in ("call", "jmp", "ret") and x is not geo:
                break  # 中间有别的调用/跳转 ⇒ 模式不符
        if geo is None:
            continue
        # 从 geometry 调用向后找首个条件跳转（je/jne），推导 null 回退目标
        null_target = None
        kind = None
        for x in ins_list[i:]:
            if x.address <= geo.address:
                continue
            if x.mnemonic == "test" and "al" in x.op_str:
                continue
            if x.mnemonic in ("je", "jne") and x.op_str.startswith("0x"):
                if x.mnemonic == "je":
                    null_target = int(x.op_str, 16)  # 没命中去 X ⇒ null 也去 X
                else:
                    null_target = x.address + x.size  # 命中才去 X ⇒ null 走 fallthrough
                kind = x.mnemonic
                break
            if x.mnemonic in ("ret",) or x.bytes[0] == 0xCC:
                break
        if null_target is None:
            raise SystemExit(f"{dll}: 0x{ins.address:x} 处推导不到 null 回退目标，拒绝补丁")
        sites.append({
            "rva": ins.address,
            "call_screen_bytes": bytes(ins.bytes),
            "cave_target": geo.address + 1,  # 调试占位，下面替换
            "null_target": null_target,
            "where": f"0x{ins.address:x}(je/jne={kind})",
        })
        # cave 里非 null 时要"原样继续"，故 cave 会先执行原 screen 调用再 ret；
        # 记录 call 后第一条指令地址，供 cave ret 返回——就是 ins.address+5。
        sites[-1]["resume_rva"] = ins.address + len(ins.bytes)

    if len(sites) < 2:
        if cave_calls:
            return pe, data, [], cave_calls, 0
        raise SystemExit(f"{dll}: 只找到 {len(sites)} 处补丁点（期望 2），模式不符，拒绝补丁")

    # 幂等：函数内已有 call 落在 int3 洞（cave）⇒ 已补丁。补丁后原模式消失，
    # 所以先数 cave 调用，再用模式补差集。
    ins_all = ins_list
    cave_calls = []
    for x in ins_all:
        t = call_target(x)
        if t is not None and _in_int3_run(data, t):
            cave_calls.append(x.address)
    expected_patchable = len([s for s in sites if s["rva"] not in cave_calls])
    return pe, data, sites, cave_calls, expected_patchable


def _call_target_addr(data: bytes, rva: int) -> int:
    rel = int.from_bytes(data[rva + 1:rva + 5], "little", signed=True)
    return rva + 5 + rel


def _in_int3_run(data: bytes, rva: int) -> bool:
    i = rva
    while i > 0 and data[i - 1] == 0xCC:
        i -= 1
    j = rva
    while j < len(data) and data[j] == 0xCC:
        j += 1
    return j - i >= CAVE_MIN_LEN and data[i:j].count(0xCC) == j - i


def _is_trampoline(data: bytes, rva: int) -> bool:
    """识别本工具写入的 cave：call rel32 + test rax,rax + je rel32 + ret。"""
    if rva + CAVE_SIZE > len(data):
        return False
    b = data[rva:rva + CAVE_SIZE]
    return (b[0] == 0xE8 and b[5:8] == b"\x48\x85\xc0"
            and b[8:10] == b"\x0f\x84" and b[14] == 0xC3)


def _find_caves(data: bytes, exclude: set[int]) -> list[int]:
    caves = []
    i, n = 0, len(data)
    while i < n:
        if data[i] == 0xCC:
            j = i
            while j < n and data[j] == 0xCC:
                j += 1
            if j - i >= CAVE_MIN_LEN and not any(exclude[r] if r in exclude else False for r in ()):
                caves.append(i)
            i = j
        else:
            i += 1
    return caves


def check(dll: Path) -> str:
    """返回状态串：patched / patchable(<n>处) / 不适用原因。"""
    try:
        pe, data, sites, cave_calls, _ = _analyze(dll)
    except SystemExit as exc:
        return f"不适用：{exc}"
    if cave_calls and not sites:
        return f"已补丁（{len(cave_calls)} 处）"
    if cave_calls:
        return (f"半补丁（已补 {len(cave_calls)} 处，尚有 {len(sites)} 处未补）"
                "——异常状态，请 --restore 后重打")
    return f"可补丁（{len(sites)} 处：{', '.join(s['where'] for s in sites)}）"


def patch(dll: Path, backup: bool = True) -> bool:
    try:
        pe, data, sites, cave_calls, _ = _analyze(dll)
    except SystemExit as exc:
        print(f"  [SKIP] {dll.name}: {exc}")
        return False
    if cave_calls and not sites:
        print(f"  [SKIP] {dll.name}: {check(dll)}")
        return True  # 已补丁不算失败（build.py 幂等重跑场景）
    if backup:
        ver = "unknown"
        try:
            st = pe.FileInfo[0][0].StringTable[0]
            ver = st.entries.get(b"ProductVersion", b"unknown").decode()
        except Exception:  # noqa: BLE001 - 版本号拿不到就用 unknown
            pass
        bak = dll.with_name(f"{dll.name}.orig-{ver}")
        if not bak.exists():
            shutil.copy2(dll, bak)
            print(f"  [BAK ] {bak.name}")

    buf = bytearray(data)
    caves = _find_caves(data, exclude=set())
    caves = [c for c in caves if c > 0x1000]
    if len(caves) < len(sites):
        raise SystemExit(f"{dll}: 代码洞不足（找到 {len(caves)}，需要 {len(sites)}）")

    for s in sites:
        cave = caves.pop(0)
        orig_screen_target = _call_target_addr(buf, s["rva"])  # = QPlatformScreen::screen
        rel_call_screen = orig_screen_target - (cave + 5)
        # cave 布局：call(5)@+0  test(3)@+5  je(6)@+8  ret(1)@+14
        # cave: call screen(); test rax,rax; je null_target; ret
        cave_code = bytearray()
        cave_code += b"\xe8" + rel_call_screen.to_bytes(4, "little", signed=True)
        cave_code += b"\x48\x85\xc0"  # test rax, rax
        cave_code += b"\x0f\x84" + (s["null_target"] - (cave + 14)).to_bytes(
            4, "little", signed=True)
        cave_code += b"\xc3"  # ret
        assert len(cave_code) <= CAVE_MIN_LEN, len(cave_code)
        buf[cave:cave + len(cave_code)] = cave_code
        # 原调用点：call cave（长度不变 5 字节，后续指令原样保留）
        rel = cave - (s["rva"] + 5)
        buf[s["rva"]:s["rva"] + 5] = b"\xe8" + rel.to_bytes(4, "little", signed=True)
        print(f"  [PATCH] 0x{s['rva']:x}: call screen() → cave 0x{cave:x}"
              f"（null → 0x{s['null_target']:x}）")

    _write_pe(pe, dll, buf)
    return True


def _signed(v: int) -> int:
    return v


def _write_pe(pe: pefile.PE, dll: Path, buf: bytearray) -> None:
    """把整个映像按 PE 段布局写回文件。"""
    with open(dll, "r+b") as fh:
        for section in pe.sections:
            va = section.VirtualAddress
            raw = section.PointerToRawData
            size = section.SizeOfRawData
            fh.seek(raw)
            fh.write(bytes(buf[va:va + size]))
    # PE 头（节表之外的头部不需要改：我们只改了节内字节）
    print(f"  [OK  ] {dll.name} 已写盘")


def verify(dll: Path) -> int:
    """打印「语义正确的 trampoline 数」：call 指回 QPlatformScreen::screen 且
    je 回退目标落在 screenForPosition 函数体内。供自测断言。"""
    pe, data, sites, cave_calls, _ = _analyze(dll)
    names = _exports(dll)
    func = names.get(_func_name(names))
    screen_rva = names.get(MANGLED_SCREEN)
    if not func or not screen_rva:
        print("0")
        return 0
    nxt = min((r for r in names.values() if r > func), default=func + 0x800)
    good = 0
    for site in cave_calls:
        cave = site + 5 + int.from_bytes(data[site + 1:site + 5], "little", signed=True)
        tgt_call = cave + 5 + int.from_bytes(data[cave + 1:cave + 5], "little", signed=True)
        tgt_je = cave + 14 + int.from_bytes(data[cave + 10:cave + 14], "little", signed=True)
        if tgt_call == screen_rva and func <= tgt_je <= nxt:
            good += 1
    print(good)
    return good


def _exports(dll: Path) -> dict[str, int]:
    _, _, names = _load(dll)
    return names


def _func_name(names: dict[str, int]) -> str:
    return next(n for n in names if FUNC_SCREEN_FOR_POS in n)


def restore(dll: Path) -> bool:
    baks = sorted(dll.parent.glob(dll.name + ".orig-*"))
    if not baks:
        print(f"  [SKIP] {dll.name}: 没有备份")
        return False
    shutil.copy2(baks[-1], dll)
    print(f"  [REST] {dll.name} ← {baks[-1].name}")
    return True


def resolve_targets(args: list[str]) -> list[Path]:
    if args:
        return [Path(a) for a in args]
    out = [p for p in DEFAULT_TARGETS if p.exists()]
    # 当前环境 PySide6
    try:
        import PySide6
        p = Path(PySide6.__file__).parent / "Qt6Gui.dll"
        if p.exists():
            out.append(p)
    except ImportError:
        pass
    return out


def main(argv: list[str]) -> int:
    mode = None
    rest = []
    for a in argv:
        if a in ("--check", "--patch", "--restore", "--verify"):
            mode = a
        else:
            rest.append(a)
    if mode is None:
        print(__doc__)
        return 2
    targets = resolve_targets(rest)
    if not targets:
        print("没有找到目标 Qt6Gui.dll（dist / 安装版 / 当前环境）")
        return 1
    rc = 0
    for dll in targets:
        print(f"◆ {dll}")
        if mode == "--check":
            print(f"  {check(dll)}")
        elif mode == "--patch":
            if not patch(dll):
                rc = 1
        elif mode == "--verify":
            verify(dll)
        else:
            restore(dll)
    return rc


if __name__ == "__main__":
    started = time.monotonic()
    sys.exit(main(sys.argv[1:]))
