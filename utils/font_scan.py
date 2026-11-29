# -*- coding: utf-8 -*-
"""扫描系统字体目录，找出所有含中文的字体文件。

与 `utils.fonts` 的分工
-----------------------
`utils.fonts` 是**纯查表**：一张跨平台候选清单，查它永远很快（只 stat 几个
已知路径），覆盖日常要用的字体。`utils.fonts` 因此是生成 PDF 的唯一入口——
**出 PDF 的路上绝不做全盘扫描**，那会白白多花好几秒。

本模块要回答的问题只有一个：**这台机器上哪些字体文件含汉字**。用户自己装的
补字字体（花园明朝、BabelStone Han、京華老宋体…）只有真的问过系统才知道，
而它们恰恰是古籍异体字最需要的字体。

三级来源（越靠前越省）
----------------------
1. **fontconfig 的索引**（Linux，:func:`_fontconfig_entries`）：``fc-list
   :charset=4e00,7535`` 直接问系统"哪些字体同时有「一」和「电」"。这份字符集
   是 ``fc-cache`` 装字体时就算好并落盘的，**不用再读一个字体文件**——本机
   2965 个字体、131ms 出结果，与逐个文件读 cmap 的 11~15 秒**结果完全一致**
   （51/51 逐条对上，2026-11-29 实测）；
2. **fontTools 逐文件读 cmap**（Windows/macOS，或 Linux 上没有 ``fc-list``
   的精简镜像）：只读 ``cmap`` 表（``TTFont(lazy=True).getBestCmap()``），
   **不把字形/轮廓读进内存**，但每个文件仍要解压 cmap、建 Python 对象——
   本机 2965 个文件 11~15 秒。这是兜底路径，不是主路径；
3. 真的一无所得时调用方退回 `utils.fonts` 的静态候选表（永远可用、毫秒级）。

不论走哪条路，结果都**缓存到磁盘**（用户级 cache 目录，**不放 /tmp**：tmpfs
每次重启就清空，等于每次开机都重扫一遍，这就是"第一次启动卡、第二次好"的
根因）；缓存未命中时才起**独立子进程**（``python -m utils.font_scan``，见
`desktop.services.font_catalog`）——fontTools 是纯 Python，放在 GUI 进程的
线程里会一路抢 GIL；子进程还会自己把 nice 调低（见 :func:`lower_priority`）。

绝不出现在主线程与生成 PDF 的路径上。扫描失败（没装 fontTools、目录不可读、
文件损坏）一律返回空元组——调用方把它当"没有额外字体"，仍有候选表可用。
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from utils.fonts import GROUP_OTHER, FontEntry

#: 缓存文件名（放在**用户级 cache 目录**，见 :func:`_cache_dir`）
_CACHE_NAME = "cjk-fonts.json"
#: 缓存目录名（与其它工具的 cache 分开，便于用户整体清理）
_CACHE_SUBDIR = "gujitools"
#: 扫描目录树的最大深度，防止 /usr/share/fonts 下的深层嵌套拖慢扫描
_MAX_DEPTH = 4
from utils.fonts import FONT_EXTS as _FONT_EXTS  # 唯一定义处在 utils/fonts.py（见那里的说明）
#: 判定"含中文"的探针码位：一（常用）、电（常用），两者都有才算
_PROBE_CODEPOINTS = (0x4E00, 0x7535)


def font_directories() -> tuple[str, ...]:
    """按平台给出要扫描的字体目录（可能不存在，调用方自己判空）。"""
    home = str(Path.home())
    if sys.platform == "win32":
        local = os.environ.get("LOCALAPPDATA", "")
        dirs = [
            os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts"),
        ]
        if local:
            dirs.append(os.path.join(local, "Microsoft", "Windows", "Fonts"))
        return tuple(dirs)
    if sys.platform == "darwin":
        return (
            "/System/Library/Fonts",
            "/Library/Fonts",
            os.path.join(home, "Library", "Fonts"),
        )
    return (
        "/usr/share/fonts",
        "/usr/local/share/fonts",
        os.path.join(home, ".fonts"),
        os.path.join(home, ".local", "share", "fonts"),
    )


def _iter_font_files():
    """遍历字体目录下的字体文件（带深度限制，跳过不可读目录）。"""
    for root_dir in font_directories():
        root = Path(root_dir)
        if not root.is_dir():
            continue
        base_depth = len(root.parts)
        for dirpath, dirnames, filenames in os.walk(root):
            depth = len(Path(dirpath).parts) - base_depth
            if depth >= _MAX_DEPTH:
                dirnames[:] = []
            for name in filenames:
                if name.lower().endswith(_FONT_EXTS):
                    yield os.path.join(dirpath, name)


def _directory_fingerprint(files) -> str:
    """目录指纹：文件数 + 总大小 + 最新 mtime。装/删字体后它会变。"""
    count = 0
    total = 0
    newest = 0.0
    for path in files:
        try:
            stat = os.stat(path)
        except OSError:
            continue
        count += 1
        total += stat.st_size
        newest = max(newest, stat.st_mtime)
    return f"{count}:{total}:{int(newest)}"


def _read_display_name(font) -> str:
    """取字体的人类可读名：优先中文（简/繁），其次英文。"""
    try:
        names = font["name"].names
    except Exception:
        return ""
    buckets: dict[int, str] = {}
    for record in names:
        if record.nameID not in (1, 4, 16):
            continue
        try:
            value = record.toUnicode().strip()
        except Exception:
            continue
        if not value:
            continue
        # langID：0x804 简体中文、0x404 繁体中文、0x409 英文
        buckets.setdefault(record.langID, value)
    for lang in (0x804, 0x404, 0x409):
        if buckets.get(lang):
            return buckets[lang]
    return next(iter(buckets.values()), "") if buckets else ""


def _probe_file(path: str) -> tuple[str, bool] | None:
    """读一个字体文件：返回 (显示名, 是否含汉字)；读不动返回 None。"""
    try:
        from fontTools.ttLib import TTCollection, TTFont

        if path.lower().endswith(".ttc"):
            fonts = TTCollection(path, lazy=True).fonts[:3]
        else:
            fonts = [TTFont(path, lazy=True)]
        display = ""
        has_cjk = False
        for font in fonts:
            try:
                cmap = font.getBestCmap()
            except Exception:
                continue
            # getBestCmap 可能返回 None（无 cmap 表）：此时按原行为抛错跳过该字体
            assert cmap is not None
            if all(code in cmap for code in _PROBE_CODEPOINTS):
                has_cjk = True
            if not display:
                display = _read_display_name(font)
        if not display:
            display = os.path.splitext(os.path.basename(path))[0]
        return display, has_cjk
    except Exception:
        return None


#: ``fc-list`` 的超时（秒）。正常 0.1~0.3s；卡住说明 fontconfig 缓存坏了，
#: 不如放弃这条快路、老老实实逐文件读。
_FONTCONFIG_TIMEOUT_S = 20.0


def _fc_charset_pattern() -> str:
    """fontconfig 的字符集匹配式：与逐文件探测**同一判据**（都要求这些码位全有）。"""
    return ":charset=" + ",".join(f"{code:04x}" for code in _PROBE_CODEPOINTS)


def _has_cjk_char(text: str) -> bool:
    """文本里是否含汉字（基本区 / 扩展 A / 扩展 B 起）。"""
    return any(
        "\u3400" <= ch <= "\u9fff" or "\U00020000" <= ch <= "\U0003ffff"
        for ch in text
    )


def _preferred_display_name(fullname: str, family: str) -> str:
    """从 fontconfig 的名称清单里挑一个显示名。

    ``fullname`` / ``family`` 都是「本地化名,英文名,……」的逗号清单，**顺序由
    fontconfig 的 locale 决定**，不保证本地化名在前（实测朱雀仿宋的全名只有
    英文，中文名只出现在 ``family`` 的第二段）。界面是中文的，所以：
    先在全名清单里找含汉字的那一段，再在家族清单里找，都没有才退回英文全名。
    这对应 fontTools 路径里 ``_read_display_name`` 的「中文优先」口径。
    """
    full = [part.strip() for part in fullname.split(",") if part.strip()]
    fam = [part.strip() for part in family.split(",") if part.strip()]
    for part in full + fam:
        if _has_cjk_char(part):
            return part
    return full[0] if full else (fam[0] if fam else "")


def _fontconfig_entries() -> tuple[FontEntry, ...] | None:
    """问 fontconfig 要「含汉字」的字体清单（Linux）；不可用返回 ``None``。

    为什么这是主路径而不是"再优化一下逐文件扫描"：fontconfig 在**装字体时**
    就把每个字体的 charset（它能画哪些码位）算好存进自己的缓存了，
    ``fc-list :charset=…`` 只是一次缓存查询，**一个字体文件都不用打开**。
    本机实测 131ms / 2965 个字体，结果与逐文件读 cmap 的 11~15 秒**逐条一致**。
    任何"把文件读得更快一点"的做法都比不过"根本不读"。

    只有 Linux 有 fontconfig；Windows/macOS 返回 ``None``，调用方走
    fontTools 兜底（见 :func:`scan_system_fonts`）。

    ⚠️ 返回 ``None``（不可用）与返回空元组（系统真没有中文字体）语义不同：
    后者会兜底再逐文件查一遍——宁可贵一次，也别因为 fontconfig 缓存过期
    就把用户刚装的字体漏掉。
    """
    if not sys.platform.startswith("linux"):
        return None
    exe = shutil.which("fc-list")
    if exe is None:
        return None
    try:
        proc = subprocess.run(
            [
                exe,
                _fc_charset_pattern(),
                "--format",
                "%{file}\t%{index}\t%{fullname}\t%{family}\n",
            ],
            capture_output=True,
            timeout=_FONTCONFIG_TIMEOUT_S,
            check=False,
        )
    except Exception:  # noqa: BLE001 - 超时/权限/不存在：退回逐文件
        return None
    if proc.returncode != 0:
        return None
    # 一个 .ttc 里有多份字面（SC/TC/JP/KR、不同字重各占一个 index），按文件
    # 只留 **index 最小**的那一份——与 fontTools 路径取 ``fonts[0]`` 一致。
    # ⚠️ 不能"遇到第一行就用"：fc-list 的输出是按家族名排的，不是按 index。
    by_path: dict[str, tuple[int, str, str]] = {}
    for line in proc.stdout.decode("utf-8", "replace").splitlines():
        parts = line.split("\t")
        if len(parts) < 4:
            continue
        path, raw_index, fullname, family = parts[0], parts[1], parts[2], parts[3]
        path = path.strip()
        if not path:
            continue
        try:
            index = int(raw_index)
        except ValueError:
            index = 0
        current = by_path.get(path)
        if current is not None and current[0] <= index:
            continue
        by_path[path] = (index, fullname, family)

    entries = []
    for path, (_index, fullname, family) in by_path.items():
        # 显示名口径与 `_read_display_name` 对齐：优先**全名**（nameID 4，
        # 带字重，如 "等线 Light"），且优先含汉字的那一段；都没有则用家族名，
        # 最后退回文件名。
        display = _preferred_display_name(fullname, family)
        if not display:
            display = os.path.splitext(os.path.basename(path))[0]
        entries.append(FontEntry(display=display, path=path, group=GROUP_OTHER))
    entries.sort(key=lambda e: (e.display.lower(), e.path))
    return tuple(entries)


def _cache_dir() -> Path:
    """缓存目录：用户级 cache，**不是临时目录**。

    ⚠️ 曾经的写法是 ``tempfile.gettempdir()``，而主流 Linux 发行版的 ``/tmp``
    是 tmpfs（本机实测 ``findmnt /tmp`` → tmpfs）——**每次重启就被清空**。
    于是每次开机后的第一次启动都要重扫 11~15 秒，第二次启动命中缓存又是毫秒级，
    表现为"第一次卡、再打一次就好"。缓存不是一次性的中间产物，它跨重启有价值。
    """
    if sys.platform == "win32":
        base = os.environ.get("LOCALAPPDATA") or str(
            Path.home() / "AppData" / "Local")
    else:
        base = os.environ.get("XDG_CACHE_HOME") or str(Path.home() / ".cache")
    return Path(base) / _CACHE_SUBDIR


def _cache_path() -> Path:
    """缓存文件位置（用户可随时删除，删了只是重扫一次）。"""
    return _cache_dir() / _CACHE_NAME


def _load_cache(fingerprint: str):
    """读磁盘缓存；指纹不符（装过新字体）返回 None。"""
    try:
        data = json.loads(_cache_path().read_text(encoding="utf-8"))
    except Exception:
        return None
    if data.get("fingerprint") != fingerprint:
        return None
    try:
        return tuple(
            FontEntry(display=row[0], path=row[1], group=int(row[2]))
            for row in data.get("fonts", [])
        )
    except Exception:
        return None


def _save_cache(fingerprint: str, entries) -> None:
    """写磁盘缓存；写不进去（权限/磁盘满）无所谓，下次重扫即可。"""
    try:
        payload = {
            "fingerprint": fingerprint,
            "fonts": [[e.display, e.path, e.group] for e in entries],
        }
        path = _cache_path()
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
        except OSError:
            pass
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def cached_entries() -> tuple[FontEntry, ...] | None:
    """读**已校验**的缓存；没有、过期或损坏都返回 ``None``（**绝不触发扫描**）。

    给 GUI 侧用（``desktop.services.font_catalog``）：命中就直接上屏，一个字体
    文件都不用读；只有返回 ``None`` 时才需要另起子进程去扫。

    成本：枚举字体目录 + stat 每个文件（本机 2753 个文件约 17ms），可以放在
    主线程里跑——它比"扫一遍字体内容"便宜三个数量级。
    """
    try:
        files = list(_iter_font_files())
        return _load_cache(_directory_fingerprint(files))
    except Exception:
        return None


# ------------------------------------------------------------ 子进程入口 ----
#: 子进程降到的 nice 值（Linux/macOS）。只"降"不"升"，普通用户无需提权。
_BACKGROUND_NICE = 15
#: Windows 的 BELOW_NORMAL_PRIORITY_CLASS（ctypes 里没有这个名字，写常量）
_WIN_BELOW_NORMAL = 0x4000


def lower_priority() -> None:
    """把**当前进程**调成后台优先级（失败静默：扫不扫都比前台体验次要）。

    - Linux/macOS：``os.nice(+15)``——调度器让所有正常优先级的活儿先行；
      nice 只能往下调（不加权限就能降权），正好符合"非必须的活"；
    - Windows：``BELOW_NORMAL_PRIORITY_CLASS``。
    """
    try:
        if sys.platform == "win32":
            import ctypes

            # 0x4000 = BELOW_NORMAL_PRIORITY_CLASS
            ctypes.windll.kernel32.SetPriorityClass(
                ctypes.windll.kernel32.GetCurrentProcess(), _WIN_BELOW_NORMAL)
        else:
            os.nice(_BACKGROUND_NICE)
    except Exception:  # noqa: BLE001 - 降权失败不该让扫描失败
        pass


def scan_command() -> tuple[list[str], str | None]:
    """返回 ``(启动命令, 工作目录)``——GUI 侧照着起子进程。

    - 开发/源码运行：``<python> -m utils.font_scan``，工作目录=项目根
      （``-m`` 会把 cwd 放进 ``sys.path``，所以能 import 到 utils）；
    - PyInstaller 打包：exe 不认 ``-m``，改走 ``<exe> --scan-fonts``
      （路由在 ``desktop.py::main``，那里是唯一入口）。
    """
    if getattr(sys, "frozen", False):
        return [sys.executable, "--scan-fonts"], None
    root = str(Path(__file__).resolve().parent.parent)
    return [sys.executable, "-m", "utils.font_scan"], root


def cli_main(argv: list[str] | None = None) -> int:
    """子进程入口：降优先级 → 扫描 → 写缓存。返回进程退出码。

    参数：``--force`` 忽略缓存强制重扫（排障用）。其余参数忽略。
    """
    args = list(sys.argv[1:] if argv is None else argv)
    lower_priority()
    started = time.time()
    try:
        entries = scan_system_fonts(force="--force" in args)
    except Exception as exc:  # noqa: BLE001 - 子进程失败不该留半份缓存
        print(f"[font-scan] 扫描失败：{type(exc).__name__}: {exc}", flush=True)
        return 1
    print(
        f"[font-scan] 完成：{len(entries)} 个中文字体，"
        f"耗时 {time.time() - started:.1f}s（{last_engine()}），缓存 {_cache_path()}",
        flush=True,
    )
    return 0


def scan_system_fonts(
    force: bool = False, should_stop=None
) -> tuple[FontEntry, ...]:
    """扫描系统里的中文字体，返回按显示名排序的条目。

    两条实现路径（结果等价，见模块文档）：

    1. **fontconfig 索引**（Linux 且装 ``fc-list``）：131ms 出结果，不打开
       任何字体文件——这是常态；
    2. **fontTools 逐文件读 cmap**：Windows/macOS 与精简镜像的兜底，
       只读 ``cmap`` 表，**不把轮廓读进内存**；本机 2965 个文件 11~15 秒。

    ⚠️ 慢的是"逐个文件解 cmap"，不是内存占用——所以两条路都不会把 1.4GB
    字体读进内存。即便如此，本函数也只在**子进程**里调（见
    `desktop.services.font_catalog` 与 :func:`cli_main`）：fontTools 是纯
    Python，放进 GUI 进程的线程里会抢 GIL，把界面绘制拖慢一倍以上。
    结果会写磁盘缓存（用户级 cache 目录），之后每次调用毫秒级返回。

    :param force: 忽略**本模块的缓存**重扫（``fc-list`` 每次都是现查，不受影响）。
    :param should_stop: 可选的「该收手了吗」回调，**每处理一个字体文件查一次**
        （只对逐文件路径有意义；fontconfig 路径 131ms 就结束了，无需协作中止）。
        中止时返回**已扫到的部分**且**不写缓存**——半份结果不能当成完整缓存。
    """
    files = list(_iter_font_files())
    fingerprint = _directory_fingerprint(files)
    if not force:
        cached = _load_cache(fingerprint)
        if cached is not None:
            return cached

    entries = _fontconfig_entries()
    if entries:
        scan_system_fonts._last_engine = "fontconfig"
        _save_cache(fingerprint, entries)
        return entries

    scan_system_fonts._last_engine = "fonttools"
    entries = []
    seen: set[str] = set()
    for path in files:
        if should_stop is not None and should_stop():
            # 退出中：半份列表不落缓存（下次还要重扫），直接交回去
            return tuple(entries)
        probed = _probe_file(path)
        if probed is None:
            continue
        display, has_cjk = probed
        if not has_cjk or path in seen:
            continue
        seen.add(path)
        entries.append(FontEntry(display=display, path=path, group=GROUP_OTHER))

    entries.sort(key=lambda e: (e.display.lower(), e.path))
    result = tuple(entries)
    _save_cache(fingerprint, result)
    return result


def scan_seconds_hint() -> float:
    """上一次扫描的耗时（秒）；没有记录返回 0.0（调试用）。"""
    return getattr(scan_system_fonts, "_last_seconds", 0.0)


def last_engine() -> str:
    """上一次扫描走的路径：``fontconfig`` / ``fonttools`` / 空串（还没扫过）。

    排障用：用户说"字体列表不全"时，先看它走的是哪条路。
    """
    return getattr(scan_system_fonts, "_last_engine", "")


def timed_scan(force: bool = False) -> tuple[tuple[FontEntry, ...], float]:
    """带计时的扫描（调试与自测用）：返回 (条目, 耗时秒)。"""
    started = time.time()
    entries = scan_system_fonts(force=force)
    spent = time.time() - started
    scan_system_fonts._last_seconds = spent
    return entries, spent


if __name__ == "__main__":  # pragma: no cover - 子进程入口，自测走 cli_main
    sys.exit(cli_main())
