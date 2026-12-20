# -*- coding: utf-8 -*-
"""文件与目录相关的通用工具：哈希、自然排序、阶段输出清单、预览缓存键。"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
from functools import lru_cache
from pathlib import Path

from utils.file_utils import is_source_document, replace_with_retry
from utils.sort_utils import natural_sort_key

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def _platform() -> str:
    """当前平台标识（``sys.platform``）。

    抽成函数不是装饰：自测要按 ``"win32"`` / ``"darwin"`` / ``"linux"``
    逐平台验「定位资源/打开目录」的路由，直接替掉本函数即可。
    """
    return sys.platform


def _spawn_opener(args: list) -> bool:
    """拉起打开文件管理器窗口的外部进程（**永不抛**）。

    ⚠️ 以前调用方直接 ``subprocess.Popen(["explorer", …])``：Windows 专属的
    ``explorer`` 在 Linux 上根本不存在，``Popen`` 抛 ``FileNotFoundError``
    一路炸到全局异常钩子——用户 2026-12-01 在 Linux 上报「右键定位图片资源
    报错」。所有平台的外部命令统一从这里走，可执行不存在/拉不起来一律
    返回 ``False``，让调用方走自己的回退链。
    """
    try:
        subprocess.Popen(args, close_fds=True)
        return True
    except OSError:
        return False


def _open_directory(path: Path) -> bool:
    """跨平台**打开一个目录**（平台分流，永不抛，失败返回 ``False``）。"""
    platform = _platform()
    if platform == "win32":
        try:
            os.startfile(str(path))  # type: ignore[attr-defined]
            return True
        except OSError:
            return False
    if platform == "darwin":
        return _spawn_opener(["open", str(path)])
    return _spawn_opener(["xdg-open", str(path)])


def _dbus_show_items(args: list) -> bool:
    """同步调一次 freedesktop ``FileManager1.ShowItems``（失败 → ``False``）。

    Linux 主流文件管理器（GNOME Files / KDE Dolphin / …）都在会话总线上
    实现了 ``org.freedesktop.FileManager1``，``ShowItems`` 能**打开目录并
    选中**该文件——这是 Linux 上最接近 ``explorer /select,`` 的等价物。

    为什么**同步**等返回：成功与否决定要不要回退「只打开所在目录」，
    异步 Popen 拿不到结果。dbus 方法在文件管理器弹窗后即返回（一般毫秒
    级）；超时兜底防文件管理器僵死拖住界面。
    """
    if not shutil.which(args[0]):
        return False  # 这台机器没有 gdbus/dbus-send（精简发行版/容器）→ 走回退
    try:
        done = subprocess.run(
            args,
            timeout=5,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return done.returncode == 0


def _reveal_file(target: Path) -> bool:
    """跨平台**定位一个文件**：打开所在目录并尽量**选中**它。"""
    platform = _platform()
    if platform == "win32":
        # ⚠️ "/select," 与路径必须是**两个参数**：合成一个参数会被当成
        #    名为 "/select,<file>" 的文件名，资源管理器只弹"找不到"。
        #    路径先 normpath 成反斜杠形态——explorer 对正斜杠的 /select
        #    支持不稳（实测会打开库视图而不是定位文件）。
        return _spawn_opener(
            ["explorer", "/select,", os.path.normpath(str(target))]
        )
    if platform == "darwin":
        return _spawn_opener(["open", "-R", str(target)])
    # Linux/*BSD：先试 dbus「打开并选中」，不行退到「只打开所在目录」。
    uri = target.resolve().as_uri()
    for args in (
        [
            "gdbus", "call", "--session",
            "--dest", "org.freedesktop.FileManager1",
            "--object-path", "/org/freedesktop/FileManager1",
            "--method", "org.freedesktop.FileManager1.ShowItems",
            f"['{uri}']", "",
        ],
        [
            "dbus-send", "--session",
            "--dest=org.freedesktop.FileManager1", "--type=method_call",
            "/org/freedesktop/FileManager1",
            "org.freedesktop.FileManager1.ShowItems",
            f"array:string:{uri}", "string:",
        ],
    ):
        if _dbus_show_items(args):
            return True
    return _open_directory(target.parent)


def reveal_in_explorer(path) -> bool:
    """在系统文件管理器里打开 ``path`` 的位置（2026-10-11 用户需求）。

    - ``path`` 是**文件**：打开它所在目录并**选中**该文件；
    - ``path`` 是**目录**：直接打开这个目录。

    ⚠️ **按平台分流**（2026-12-01 用户在 Linux 上报「右键定位图片资源报错」；
    原实现是纯 Windows 的）：Windows ``explorer /select,``；macOS ``open -R``；
    Linux 先走 dbus ``FileManager1.ShowItems``（能选中），不行退 ``xdg-open``
    只开所在目录。

    返回是否真的发起了打开——路径不存在时为 ``False``，调用方不必再判存在性。
    """
    target = Path(path)
    if not target.exists():
        return False
    if target.is_dir():
        return _open_directory(target)
    return _reveal_file(target)


def reveal_dir(path) -> bool:
    """导出收尾用：把 ``path`` **当目录**打开（不存在/不是目录都不弹）。

    ⚠️ 与 :func:`reveal_in_explorer` 的差别只有一个"不存在就不弹"：
    那个是"用户在界面上主动点某个已知文件/目录"，找不到就该当场报错；这个跑在
    **导出完成回调**里，路径由本次导出刚刚算出（可能是 worker 线程回传的
    统计值），不给用户弹一个"找不到"的失败框——导出明明成功了。

    用户 2026-10-16：「导出成功后，打开相应的目录」。

    ⚠️ **跨平台**（2026-12-01，与 :func:`reveal_in_explorer` 同批）：以前是
    裸 ``os.startfile``——Windows 专属，Linux 上 ``AttributeError``。现在统一
    走 :func:`_open_directory`（``os.startfile`` / ``open`` / ``xdg-open``）。
    """
    target = Path(path)
    if not target.is_dir():
        return False
    return _open_directory(target)


# 页缩略图（thumbnails/source 等）的最长边；256px 保证 area=1 半幅裁剪后仍清晰
THUMBNAIL_EDGE = 256

#: 「这个缩略图目录**正有人在填**」的在场标记文件名。
#:
#: 生产方：导入后台任务（``source_thumbnails_worker``）渲染期间写、结束即删；
#: 消费方：PDF 查看器（``pdf_viewer._cache_is_being_filled``）见到它就不自己
#: 补渲，只读 + 每秒回扫。**没有它两边会各渲一遍整本**——一本 28 页的 JPX
#: 扫描件就是 56 次 ~850ms 的解码（用户 2026-10-21 报"缩略图老半天不齐"）。
PRODUCING_MARKER = ".producing"


def set_producing_marker(directory, on: bool) -> None:
    """写/删「这个目录正有人在填」的在场标记（**永不抛**）。

    调用方：导入任务在**提交后台活之前**先立标记（主线程里几微秒，抢在
    查看器 ``set_pdf`` 之前），后台 worker 收尾时撤掉；worker 自己渲染期间
    也会重复立一次（幂等，防"提交了但 worker 还没跑到"的窗口）。
    """
    target = Path(directory)
    marker = target / PRODUCING_MARKER
    try:
        if on:
            target.mkdir(parents=True, exist_ok=True)
            marker.write_bytes(b"1")
        elif marker.exists():
            marker.unlink()
    except OSError:
        pass  # 标记只是协作信号，读写失败不影响正事


#: 「提取图片」产物在任务目录里的相对位置（与 ``ports.STAGE_LOCATIONS`` 的
#: ``stages/extract`` 一致；这里不 import ports 是为了保持本模块零依赖）。
EXTRACT_PAGES_REL = ("stages", "extract")


def task_extract_pages_dir(pdf_path) -> Path | None:
    """任务目录里**已提取的整页图**目录；不是任务目录里的源文件就返回 None。

    ⚠️ 为什么需要（2026-10-21）：生成 256px 缩略图最贵的不是"输出小"，而是
    **解一页内嵌的 JPX**（4285×5736 实测 ~850ms）；而"提取图片"的产物是一张
    2067×2767 的 **JPEG**，从它缩 256px 只要 **21ms**（JPEG 能在 DCT 域降采样）。
    所以**已提取的页**再也不用回源文件渲——省掉 40 倍。

    判据只认"源文件（PDF/DjVu）就在任务目录里"（导入后任务目录存的是源文件副本）：
    拿用户原始下载文件时同级没有 ``stages/``，自然返回 None，行为不变。
    """
    path = Path(str(pdf_path or ""))
    if not is_source_document(path):
        return None
    candidate = path.parent.joinpath(*EXTRACT_PAGES_REL)
    return candidate if candidate.is_dir() else None


#: 「存储位置」指针文件名。它**不能**放在数据根里面（换了根就找不到），
#: 所以固定落在**用户本地配置目录**，只记一行 ``{"data_dir": "…"}``。
DATA_LOCATION_FILENAME = "location.json"

#: 指针文件位置的测试覆盖入口（自测把它指到 ``tests/tmp/``，不碰真实配置）。
DATA_LOCATION_FILE_ENV = "GUJI_LOCATION_FILE"


def user_config_dir() -> Path:
    """本程序的**固定**配置目录（与数据根无关）。

    Windows 用 ``%LOCALAPPDATA%\\guji``；其它平台回落到 ``~/.guji``。
    这里只放"数据根在哪"这类引导信息，不放任务数据。

    ⚠️ 目录名**刻意不改**成 ``gujitools``（2026-12-16 数据根改名时）：改了的话
    老用户写在里面的存储位置指针（``location.json``）会找不到，自定义过
    存储位置的用户升级后会莫名"丢"数据位置。保持原名零风险。
    """
    base = os.environ.get("LOCALAPPDATA")
    if base:
        return Path(base) / "guji"
    return Path.home() / ".guji"


def data_location_file() -> Path:
    """存储位置指针文件：``<用户配置目录>/location.json``（可用环境变量覆盖）。"""
    override = os.environ.get(DATA_LOCATION_FILE_ENV, "").strip()
    if override:
        return Path(override).expanduser()
    return user_config_dir() / DATA_LOCATION_FILENAME


#: 默认数据根目录名（用户文档目录下）。2026-12-16 由 ``guji`` 更名为 ``gujitools``。
DEFAULT_DATA_DIR_NAME = "gujitools"
#: 旧版默认数据根目录名：升级时尝试改名为 :data:`DEFAULT_DATA_DIR_NAME`。
LEGACY_DATA_DIR_NAME = "guji"


def default_guji_data_dir() -> Path:
    """默认数据根：用户文档目录下的 ``gujitools``。"""
    return Path.home() / "Documents" / DEFAULT_DATA_DIR_NAME


def legacy_guji_data_dir() -> Path:
    """旧版默认数据根：用户文档目录下的 ``guji``（仅升级迁移用）。"""
    return Path.home() / "Documents" / LEGACY_DATA_DIR_NAME


def migrate_legacy_default_data_dir(new_dir=None, old_dir=None) -> Path:
    """把旧默认目录 ``~/Documents/guji`` 改名为 ``~/Documents/gujitools``。

    升级兼容口径（用户 2026-12-16）：

    - 新目录已存在：直接使用新目录，旧目录原样保留（不合并、不删除）；
    - 旧目录不存在：返回新目录（首次使用时由调用方创建）；
    - 旧目录存在且改名成功：返回新目录；
    - 改名失败（权限不足、目录被占用、跨卷等 ``OSError``）：
      **继续使用旧目录** ``guji``，保证旧数据仍可访问；
    - 不抛异常（迁移失败不应阻止程序启动）。

    参数可显式传入（自测用隔离目录）；省略时取当前用户的默认路径。
    """
    new_path = Path(new_dir) if new_dir is not None else default_guji_data_dir()
    old_path = Path(old_dir) if old_dir is not None else legacy_guji_data_dir()
    try:
        if new_path.exists():
            return new_path
        if not old_path.is_dir():
            return new_path
    except OSError:
        return old_path
    try:
        old_path.rename(new_path)
        return new_path
    except OSError:
        try:
            if old_path.is_dir():
                return old_path
        except OSError:
            pass
        return new_path


#: 已读入的位置覆盖（``None`` = 用默认数据根）。
_data_dir_override: Path | None = None
#: 是否已经读过指针文件（只读一次，后续调用走缓存）。
_data_dir_loaded = False
#: 升级迁移后实际采用的默认数据根（迁移失败时会回落到旧目录 ``guji``）。
_default_data_dir_resolved: Path | None = None


def _resolved_default_data_dir() -> Path:
    """实际采用的默认数据根（首次调用时尝试把旧 ``guji`` 改名为 ``gujitools``）。"""
    global _default_data_dir_resolved
    if _default_data_dir_resolved is None:
        _default_data_dir_resolved = migrate_legacy_default_data_dir()
    return _default_data_dir_resolved


def _is_legacy_default_data_dir(path: Path) -> bool:
    """``path`` 是否就是旧版默认目录 ``~/Documents/guji``（指针可能记着它）。"""
    try:
        old = legacy_guji_data_dir().expanduser().resolve()
        candidate = Path(path).expanduser().resolve()
    except OSError:
        return False
    return os.path.normcase(str(candidate)) == os.path.normcase(str(old))


def _read_data_location() -> Path | None:
    """读指针文件（坏文件/读不动/内容为空都返回 ``None``，绝不抛）。"""
    try:
        payload = json.loads(data_location_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(payload, dict):
        return None
    raw = str(payload.get("data_dir") or "").strip()
    return Path(raw).expanduser() if raw else None


def _write_data_location(target: Path) -> None:
    """原子写指针文件（临时文件 + ``os.replace``，内容只有 ``{"data_dir": …}``）。"""
    location = data_location_file()
    location.parent.mkdir(parents=True, exist_ok=True)
    temp = location.with_name(
        f"{location.name}.{os.getpid():x}{threading.get_ident():x}.tmp"
    )
    temp.write_text(
        json.dumps({"data_dir": str(target)}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    os.replace(temp, location)


def reload_guji_data_dir() -> Path:
    """丢掉缓存、重新读一次指针文件（设置页改完位置/自测隔离时用）。"""
    global _data_dir_override, _data_dir_loaded, _default_data_dir_resolved
    _data_dir_override = None
    _data_dir_loaded = False
    _default_data_dir_resolved = None
    return guji_data_dir()


def _usable_data_dir(path: Path | None) -> Path | None:
    """已记录的存储位置现在是否还能用（**存在且是目录**才算）。

    用户 2026-11-06：设置的目录可能在移动硬盘/U 盘上，拔掉后启动会在
    ``tasks/`` 的 ``mkdir`` 处炸出「系统找不到指定的路径」的弹窗。那种情况
    按**默认目录**走（并把设置改回默认，见 :func:`guji_data_dir`），而不是报错。
    """
    if path is None:
        return None
    try:
        return path if path.is_dir() else None
    except OSError:
        return None


def guji_data_dir() -> Path:
    """GUI 数据根目录：默认 ``~/Documents/gujitools``，可在设置页改成任意目录。

    位置指针见 :func:`data_location_file`；读一次后缓存，避免每个文件操作
    都去碰磁盘（这个函数在 GUI 里调用非常频繁）。

    ⚠️ 升级迁移（用户 2026-12-16）：旧版默认目录 ``~/Documents/guji`` 存在时
    先尝试改名为 ``gujitools``；改名失败（权限/占用）则继续使用旧目录 ``guji``，
    数据照常可读可写。指针里若记的是旧默认目录，也按同一规则迁移并改写指针。

    ⚠️ 记录的目录**已经不存在**（比如移到移动硬盘后盘没插）时：
    ① 本次回落默认目录，不抛异常；② **把设置也改回默认目录**——否则每次启动
    都要重新探测那个不存在的盘（用户 2026-11-06）。首次调用（启动流程里）就
    把这两件事做完，后续调用直接走缓存。
    """
    global _data_dir_override, _data_dir_loaded
    if not _data_dir_loaded:
        recorded = _read_data_location()
        if recorded is not None and _is_legacy_default_data_dir(recorded):
            migrated = migrate_legacy_default_data_dir()
            if migrated != recorded:
                recorded = migrated
                try:
                    _write_data_location(recorded)
                except OSError:
                    pass  # 写不动指针也不影响本次使用新目录
        _data_dir_override = _usable_data_dir(recorded)
        if recorded is not None and _data_dir_override is None:
            fallback = _resolved_default_data_dir()
            print(f"[guji] 存储位置 {recorded} 已不可用，改用默认目录 {fallback}")
            try:
                _write_data_location(fallback)
            except OSError:
                pass  # 写不动指针（权限/只读）也不影响本次使用默认目录
        _data_dir_loaded = True
    return _data_dir_override or _resolved_default_data_dir()


def set_guji_data_dir(path) -> Path:
    """把数据根改到 ``path``（原子写指针文件，并刷新进程内缓存）。

    ⚠️ 只负责记录位置与建目录，**不搬数据**——迁移由
    ``desktop.settings.location.migrate_data`` 负责；调用方决定搬不搬。

    返回规范化后的绝对路径。
    """
    global _data_dir_override, _data_dir_loaded
    target = Path(path).expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)
    _write_data_location(target)
    _data_dir_override = target
    _data_dir_loaded = True
    return target


#: **独立任务**数据区的目录名（相对 :func:`guji_data_dir`）。
#:
#: 用户 2026-10-03：
#:
#: > 这个缩略图也可以放在 ~/Documents/guji/singletask 下面，
#: > singletask 是独立任务，下面有各种独立功能
#:
#: 与任务流程那套 ``tasks/<id>/`` 是**两个世界**：那边一个 id = 一本完整的书、
#: 带四步流程与 runs/boxes/草稿；这边是左侧导航里那**几个独立功能页**（图片提取 /
#: 去底色 / 生成 PDF / 拼图），每个独立功能自己一个目录、只放自己的缓存与中间物。
SINGLETASK_DIRNAME = "singletask"

#: 独立功能目录名里不能出现的字符（Windows 文件名限制），换成一横线。
_SAFE_CHARS = '<>:"/\\|?*'


def safe_dirname(name: str) -> str:
    """把任意标题洗成能当目录名的一串（去掉非法字符、收敛空白）。"""
    text = "".join("-" if ch in _SAFE_CHARS else ch for ch in str(name)).strip()
    text = "".join(ch for ch in text if ord(ch) >= 32).strip(" .")
    return text or "untitled"


def singletask_dir(func_key: str) -> Path:
    """独立任务区下某个**独立功能**的目录：``<数据根>/singletask/<独立功能>``。"""
    return guji_data_dir() / SINGLETASK_DIRNAME / safe_dirname(func_key)


#: 独立任务页「导出YOLO标注」的记忆文件名（记上次填的名称与导出目录）。
SINGLETASK_YOLO_EXPORT_NAME = "yolo_export.json"


def singletask_yolo_export_path(func_key: str) -> Path:
    """独立任务页「导出YOLO标注」的记忆文件。

    用户 2026-10-16：「导出目录，和前缀都要保存下来，跟任务绑定」——任务流程
    那一侧记在 ``tasks/<id>/ui.json``（见 ``desktop.store.ui_state``），独立
    任务这一侧按**独立功能**记一份（名称 + 目录两个键），即
    ``<数据根>/singletask/<独立功能>/yolo_export.json``。

    ⚠️ 按独立功能记（而不是"每次导出"）：同一批图常要分几次导成不同前缀
    （b1 / b2…）汇进同一个数据集根，每次都重填纯属折腾。
    """
    return singletask_dir(func_key) / SINGLETASK_YOLO_EXPORT_NAME


#: **程序更新**产物目录名（相对 :func:`guji_data_dir`）：应用内下载的安装包落点。
#:
#: 为什么落在**用户数据目录**而不是安装目录（用户 2026-10-16 要求"软件内下载、
#: 别让用户自己下"）：安装目录（``{localappdata}\Programs\guji``）随时会被安装
#: 器覆盖，安装包放那儿会在升级时被一起删掉；数据目录是用户自己的、可写、跨升级
#: 保留，于是"点了稍后"下次还能直接用（见 ``pending_install_file``）。
UPDATES_DIRNAME = "updates"


def updates_dir() -> Path:
    """程序更新目录：``<数据根>/updates``（安装包与"待安装"记录）。"""
    return guji_data_dir() / UPDATES_DIRNAME


def pending_install_file() -> Path:
    """「下好但还没装」的安装包记录：``updates/pending.json``。

    内容形如 ``{"tag": "v2.0.5", "path": …, "name": …, "sha256": …, "size": …}``。
    下次点「检查更新」时若 tag 一致且文件还在，就直接给「立即重启安装」，不必重下。
    """
    return updates_dir() / "pending.json"


#: 独立功能目录名改名时的**旧名 → 新名**映射（2026-10-03 换``disk_key``）。
#:
#: 目录名以前取的是 spec 的中文标题，于是它跟着文案变；而里面躺着用户攒下的
#: 缩略图缓存与**手改过的版面图**（``拼图/edited/``）。文案一改，这些目录就成了
#: 没人再去找的孤儿——现象是"我明明改过版面，重新打开又变回原样"。
#:
#: 现在目录名取 :meth:`StepSpec.disk_key`（步骤路由键，不随文案动）。这条表负责
#: 把已经存在的老目录**搬**过去。⚠️ 它是一次性迁移，不是长期兼容层：新老并存时
#: **以新目录为准**（旧目录留着不删，用户确认没用了自己清）。
_LEGACY_SINGLETASK_DIRS: dict[str, str] = {
    "图片提取": "extract",
    # ⚠️ 键是**旧文案**（2026-12-01 更名「版框」前的目录名），不改。
    "检测文本框": "detect",
    "去底色": "rembg",
    "拼图": "imposition",
    "生成 PDF": "print",
}


def migrate_legacy_singletask_dirs() -> list[str]:
    """把按旧标题建的 ``singletask/<中文名>/`` 搬到新名（见 ``_LEGACY_SINGLETASK_DIRS``）。

    **幂等**：目标已存在就跳过（只当新目录存在的老数据，不会来回搬）；旧目录
    **不删**——里面可能有用户还在意的东西，误删不可恢复。

    返回实际搬动过的目录名（给自测与日志用）。
    """
    base = guji_data_dir() / SINGLETASK_DIRNAME
    moved: list[str] = []
    for old_name, new_name in _LEGACY_SINGLETASK_DIRS.items():
        old_dir = base / safe_dirname(old_name)
        if not old_dir.is_dir():
            continue
        new_dir = base / safe_dirname(new_name)
        if new_dir.exists():
            continue  # 已有新目录（先前搬过/ 或新目录自己有了内容）⇒ 不碰
        try:
            old_dir.rename(new_dir)
        except OSError:
            continue  # 占用/权限/跨卷——留在原地，下次启动再试，绝不半途删
        moved.append(f"{old_name} → {new_name}")
    return moved


def migrate_legacy_singletask_thumbs() -> list[str]:
    """把各独立功能散落的缩略图缓存搬进统一的 ``thumbnails/<用途>/``。

    用户要求「缩略图目录统一在一个大的目录下面，然后大的目录下面有子目录」。
    旧布局（2026-12-20 之前）是三种各写各的：

    - ``singletask/<功能>/thumbs/<边长>/`` → ``thumbnails/images/<边长>/``
    - ``singletask/<功能>/page_thumbs/`` → ``thumbnails/imposition_pages/``
    - ``singletask/<功能>/thumbnails/<书>/`` → ``thumbnails/pages/<书>/``

    **幂等、只搬不删**：目标已存在就跳过；单个目录搬不动（占用/权限）就留在
    原地，下次启动再试。返回搬动清单（给日志/自测用）。

    ⚠️ 这里搬的都是**缓存**（删了也能重生成），所以即使某个目录搬不过去也
    不会丢用户数据；真正要紧的 ``edited/``、``inserted/``、``preview/`` 不
    在搬迁范围内（它们是独立功能的工作文件，不是缩略图）。
    """
    base = guji_data_dir() / SINGLETASK_DIRNAME
    if not base.is_dir():
        return []
    moved: list[str] = []

    def _merge_into(src: Path, dst: Path) -> bool:
        """把 ``src`` 目录**并进** ``dst``（同名跳过、子目录递归），空了就删。

        为什么不是简单的"目标存在就跳过"：真实用户的机器上，新目录可能已经被
        新版写过（``thumbnails/images`` 已存在），而旧的 ``thumbs/`` 里还留着
        更早的缓存。只跳过就等于把旧目录永久留在那儿——用户要的"整洁"没做到。
        这里逐个搬、只搬目标没有的，搬空后删掉旧目录；缓存内容冲突时以新目录
        为准（缓存丢了会重生成，绝不覆盖新数据）。
        """
        if not src.is_dir():
            return False
        moved_any = False
        try:
            dst.mkdir(parents=True, exist_ok=True)
        except OSError:
            return False
        for child in list(src.iterdir()):
            target = dst / child.name
            if target.exists():
                if child.is_dir() and target.is_dir():
                    _merge_into(child, target)
                    try:
                        if not any(child.iterdir()):
                            child.rmdir()
                    except OSError:
                        pass
                else:
                    # 同名缓存：**以新目录为准**（都是可重生成的缩略图；
                    # 留着旧副本只会让用户看到两份/多占磁盘）
                    try:
                        child.unlink()
                    except OSError:
                        pass
                continue
            try:
                child.rename(target)
            except OSError:
                continue
            moved_any = True
        try:
            if not any(src.iterdir()):
                src.rmdir()
        except OSError:
            pass
        return moved_any

    def _move(src: Path, dst: Path, label: str) -> None:
        if not src.is_dir():
            return
        if dst.exists():
            if _merge_into(src, dst):
                moved.append(f"{label}（并入已存在的目标）")
            return
        try:
            dst.parent.mkdir(parents=True, exist_ok=True)
            src.rename(dst)
        except OSError:
            return
        moved.append(label)

    for func_dir in sorted(base.iterdir()):
        if not func_dir.is_dir():
            continue
        name = func_dir.name
        _move(func_dir / "thumbs", func_dir / "thumbnails" / "images",
              f"{name}/thumbs → thumbnails/images")
        _move(func_dir / "page_thumbs", func_dir / "thumbnails" / "imposition_pages",
              f"{name}/page_thumbs → thumbnails/imposition_pages")
        legacy_pages = func_dir / "thumbnails"
        if not legacy_pages.is_dir():
            continue
        for child in sorted(legacy_pages.iterdir()):
            if child.name in {"pages", "images", "imposition_pages"}:
                continue
            if not child.is_dir():
                continue  # 散落的文件不管（不是旧布局的产物）
            _move(child, legacy_pages / "pages" / child.name,
                  f"{name}/thumbnails/{child.name} → thumbnails/pages/{child.name}")
    return moved


def singletask_thumbnails_dir(func_key: str, book: str | Path | None = None) -> Path:
    """独立功能的**页缩略图缓存**：``singletask/<独立功能>/thumbnails/pages[/<书>]``。

    导入 PDF 时**立刻**渲染到这里（用户 2026-10-03："从上一层导入PDF，没有立即
    提取缩略图"）。命中即复用，缺页才渲染——所以第二次打开同一本书几乎不花时间。

    ## 统一缩略图根（2026-12-20）

    用户要求「缩略图目录统一在一个大的目录下面，然后大的目录下面有子目录」。
    现在每个独立功能的缩略图都收在**一个** ``thumbnails/`` 下，按用途分子目录：

    ======================  ==========================================
    ``thumbnails/pages/``   PDF 整页渲染（按书分目录，按页号命名）
    ``thumbnails/images/``  图片源的单张缩略图（按边长分目录，按图键命名）
    ``thumbnails/imposition_pages/``  拼版合成后的整页效果图
    ======================  ==========================================

    ⚠️⚠️ **必须带 ``book`` 分一层目录**（2026-10-03 自测当场逮到）：缩略图文件名是
    **页号**（``0001.jpg``…），而这个缓存目录是**所有书共用**的。不按书分开，A 书
    第 1 页的缩略图会被当成 B 书第 1 页的命中缓存 ⇒ 翻页翻出**别本书的内容**。
    （任务流程那边没事，是因为 ``tasks/<id>/thumbnails/source`` 一本书一个目录。）

    目录名用 ``书名-大小-路径指纹前 8 位``：同名不同书靠指纹区分，同一本书改名后
    仍能命中旧缓存。

    ⚠️ **只放缓存，不放产物**：模块页的输出目录仍然默认在源文件旁边
    （:meth:`desktop.steps.spec.StepSpec.default_output`），别把用户已经习惯的
    产物位置改掉。
    """
    base = singletask_dir(func_key) / "thumbnails" / "pages"
    if book is None:
        return base
    return base / safe_dirname(book_key(book))


@lru_cache(maxsize=8192)
def _resolved_path_digest(text: str) -> str:
    """绝对路径 → 规范化路径的 sha1（**按输入字符串记忆**）。

    ⚠️ 为什么要缓存：``Path.resolve()`` 在 Windows 上是一次
    ``GetFinalPathNameByHandle`` 系统调用（实测 ~0.12ms/次，且内部跑两遍）。
    第四步一页要问两三次"这张图的缩略图在哪"，一本 343 页的书就是近千次
    ——2026-11-21 实测占进页面耗时的一大半（用户报「点任务进详情有些慢」）。

    ⚠️ 语义不变：缓存的 key 是**输入路径字符串**，值仍是"``resolve()`` 之后的
    摘要"。同一个字符串在会话内解析结果恒定（除非有人把该路径换成指向别处的
    软链），而这个函数只用来给**缓存文件名**加路径指纹——真出现抖动也只是
    缓存键换了一个（多解一次码），不会拿错别人的图。
    相对路径不走缓存（它的结果依赖 cwd，会变）。
    """
    return hashlib.sha1(str(Path(text).resolve()).encode("utf-8", "replace")).hexdigest()


def book_key(book: str | Path) -> str:
    """一本书在缓存目录里的唯一名字：``<文件名去后缀>-<大小>-<路径指纹前8位>``。

    路径参与指纹：``D:/书/甲.pdf`` 与 ``E:/书/甲.pdf`` 同名同大小，但不是同一本书。

    ⚠️ 大小每次现取（``stat``），只有**路径摘要**走缓存：大小是键的一部分，
    文件被替换后键必须跟着变（缩略图缓存靠它换代）。
    """
    path = Path(book)
    try:
        size = path.stat().st_size
    except OSError:
        size = 0
    text = str(path)
    if os.path.isabs(text):
        digest = _resolved_path_digest(text)
    else:
        digest = hashlib.sha1(
            str(path.resolve()).encode("utf-8", "replace")
        ).hexdigest()
    return f"{path.stem}-{size}-{digest[:8]}"


def image_thumb_cache_path(
    func_key: str, image: str | Path, edge: int = THUMBNAIL_EDGE,
) -> Path:
    """一张**源图片**在 singletask 缓存里的缩略图路径。

    ``singletask/<独立功能>/thumbs/<边缘边长>/<book_key>.jpg``

    用户 2026-10-03 定的口径：**所有独立任务的左侧都显示缩略图**，且缩略图
    统一缓存在 ``~/Documents/gujitools/singletask`` 下（PDF 用
    :func:`singletask_thumbnails_dir` 的按页编号那套，这里是按图文件本身）。

    - **按图分文件**（不是按页号）：图片源的条目名五花八门（``1.jpg`` /
      ``右-01.png``…），按页号命名必然撞名，撞名就是**别人的图被当成本图的
      缓存**——与 PDF 那条护栏（``book_key`` 分目录）是同一个坑。
    - **按边长分层**：``ThumbStrip.decode_edge`` 会随 dpr 变，1.5 倍屏要
      234px、小图要 156px。混在一个目录里，改一次 dpr 就会拿旧尺寸的缓存
      当命中（条目里发糊），所以边长进目录名。
    - 键里带**大小与路径指纹**（复用 :func:`book_key`）：同名不同图靠它区分，
      同图改名后仍能命中旧缓存。
    """
    return image_thumbs_dir(func_key, edge) / f"{safe_dirname(book_key(image))}.jpg"


def image_thumbs_dir(func_key: str, edge: int = THUMBNAIL_EDGE) -> Path:
    """一批**图片源**的缩略图缓存**目录**：``singletask/<独立功能>/thumbnails/images/<边长>``。

    与 :func:`image_thumb_cache_path` 是同一套规则的两种用法：那个给**单张图**
    的缓存文件路径，这个给**目录**（一批图共用、或宿主需要"重渲一张"时交给
    ``ImageThumbCacheWorker``）。

    ⚠️ 目录**只按「独立功能 + 边长」分层**，不按单图键：单图键里带着大小与路径
    指纹，拿它当目录名既很长，也会让"同一张图被编辑后尺寸变了"直接换目录
    （旧缓存全成孤儿）。⚠️ 边长必须进目录名（``decode_edge`` 随 dpr 变）。
    """
    return singletask_dir(func_key) / "thumbnails" / "images" / str(int(edge))


def page_thumbs_dir(func_key: str) -> Path:
    """独立拼图页的**页面效果缩略图实体**目录：
    ``singletask/<独立功能>/thumbnails/imposition_pages/``。

    与 :func:`image_thumbs_dir`（页内**单张源图**的缩略图）各归各：这里放
    按版面合成的**整页**实体——``page1.jpg`` 从第一页起数，映射数据（页号
    ↔ 文件 ↔ 内容签名）在同目录 ``index.json``（用户 2026-10-09：「缩略图
    实体其实没有生成落地……组合成拼版图片应该另外放在一个目录中，直接
    按照 page1 page2 命名，注意做好映射数据」）。任务流程那边写
    ``tasks/<id>/thumbnails/imposition_pages/``，两边不共用（2026-10-04
    「singletask 和 taskdetail 不是一回事」）。
    """
    return singletask_dir(func_key) / "thumbnails" / "imposition_pages"


# ---------------------------------------------------------------- 序号口径的缩略图
#
# 用户 2026-10-04：「我不需要太多缩略图，只保留一份就可以，一切以最终标准处理，
# 既然最后是按照序号提取的，那么就按照序号处理；如果没有提取之前，可以写一个
# 映射图，原始名称跟序号的映射不就行了」。
#
# 事实基础（``utils/pdf_extract.py`` 的两处落盘，``:254`` 与 ``:317``）：
# **提取产物的文件名就是 ``f"{page_idx + 1}.{ext}"``**——序号 N 恒等于 PDF 的
# 第 N 页，唯一例外是**失败页留空号**（失败页不产出文件，见 ``_report_batch``）。
# 于是「原始名称 ↔ 序号」是恒等映射，不必真去生成一张对照表；真正需要记下来的
# 只有「哪些序号**没**产出」，那才是映射表里唯一有信息量的部分。
#
# ⚠️ **这为什么能砍掉第二份缓存**：此前 extract 一个独立功能目录下有两套缩略图：
# ``thumbnails/<书>/NNNN.jpg``（PDF 整页渲染）与 ``thumbs/256/<图键>.jpg``
# （按提取产物重渲）。实测同页两者像素差 < 12/255（内容基本一致），因为这批书
# 每页恰好一张内嵌整页图。统一到序号口径后，同一页**只落一个文件**：
# 未提取时它是「PDF 第 N 页的渲染」，提取后按产物重渲**覆盖同一个文件**。


def extract_thumbs_dir(
    func_key: str, book: str | Path, edge: int = THUMBNAIL_EDGE,
) -> Path:
    """某个独立功能下**一本书**的序号口径缩略图目录。

    ``singletask/<独立功能>/thumbnails/<书>/<边长>/``

    ⚠️ 仍然**必须带 ``book`` 分一层**（与 :func:`singletask_thumbnails_dir`
    同一条护栏）：文件名是**序号**，A 书第 1 页与 B 书第 1 页会撞名 ⇒ 翻出
    别本书的内容。
    """
    return (
        singletask_thumbnails_dir(func_key, book) / str(int(edge))
    )


def extract_thumb_path(
    func_key: str, book: str | Path, seq: int, edge: int = THUMBNAIL_EDGE,
) -> Path:
    """第 ``seq`` 页（1 起始）的缩略图路径：``<序号4位补零>.jpg``。

    ⚠️ 四位补零不是装饰，是**排序键**：``1.jpg`` 排在 ``10.jpg`` 前面，
    缩略图条的顺序必须与产物序号一致（``collect_result_images`` 用自然排序）。
    """
    return extract_thumbs_dir(func_key, book, edge) / f"{int(seq):04d}.jpg"


def thumb_map_path(func_key: str, book: str | Path) -> Path:
    """序号 ↔ 产物的映射表：``singletask/<独立功能>/thumbnails/<书>/map.json``。

    记录 ``{"book":…, "pages": N, "seqs": [1,2,…]}``——``seqs`` 是**真实产出
    的序号**（失败页不在其中）。它是缩略图与产物之间的唯一权威对照：左栏条目
    按它与缓存文件对齐，缺号的地方不会出现"有缩略图却没产物"的幽灵条目。
    """
    return singletask_thumbnails_dir(func_key, book) / "map.json"


def default_open_dir() -> Path:
    """文件对话框的默认打开目录：用户文档目录。

    QFileDialog 传空串会回退到进程工作目录（打包后就是程序所在目录），
    入口落在安装/项目目录很不合适；统一改从文档目录起步。目录不存在时
    回退到用户主目录，再不行返回空 Path 由调用方保持空串行为。
    """
    documents = Path.home() / "Documents"
    if documents.is_dir():
        return documents
    return Path.home() if Path.home().is_dir() else Path()


def project_root() -> Path:
    """项目根目录（`desktop` 包的上一级）。

    源码模式下 worker 子进程用 `-m desktop.worker` 启动，工作目录必须是
    能解析出 `desktop` 包的那一级；用本函数取，避免依赖某个文件的层数
    （文件挪一层就会算错）。
    """
    return Path(__file__).resolve().parents[2]


def package_dir() -> Path:
    """`desktop` 包目录（源码与打包后都可用）。

    - PyInstaller：`desktop` 作为 PYZ 字节码存档存在，磁盘上没有真正的
      ``desktop/static/icon.png``；数据文件由 spec 的 ``datas`` 落到
      ``_internal/desktop/``，用 ``sys._MEIPASS`` 定位。
    - 源码模式：``__file__`` 就在包内，直接取上一级。
    """
    import sys

    if getattr(sys, "frozen", False):
        # ``_MEIPASS`` 是 PyInstaller 运行时注入的临时解包目录，类型存根里没有，
        # 故走 getattr（缺省空串：只在 frozen 分支取用，那里它一定存在）。
        meipass = getattr(sys, "_MEIPASS", "")
        if meipass:
            return Path(meipass) / "desktop"
    return Path(__file__).resolve().parents[1]


def file_hash(path: Path, chunk_size: int = 1024 * 1024) -> str:
    """流式计算文件 SHA-256（分块读取，避免大 PDF 撑爆内存）。"""
    digest = hashlib.sha256()
    with path.open("rb") as source:
        while chunk := source.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def copy_file_atomic(source: Path, target: Path) -> Path:
    """把 source 复制到 target，**要么没有、要么完整**。

    ⚠️ 不能用裸 ``shutil.copy2(source, target)``：导入后的复制是在**后台
    线程**里跑的，而详情页/PDF 预览随时会来看任务目录里的副本。直接往
    target 写，复制途中它就 ``is_file() == True`` 了，读到的却是半截
    PDF——渲染失败、甚至静默出一张残缺页。

    所以先写同目录的临时文件，落盘后再 ``os.replace`` 原子改名。临时名带
    .part 后缀，``glob("*.pdf")`` 之类的兜底查找也扫不到它。

    ⚠️ 临时名里要带 **pid + 线程号**：同一个副本可能被两个地方同时复制
    （后台队列复制中，用户已经点进详情页 → ``ensure_source_copy`` 又复制
    一遍）。共用一个临时名的话两边会交叉写同一个文件；各自写自己的临时
    文件则内容相同，谁最后 replace 都对。
    """
    # ⚠️ 临时名 = 原名截断 + pid/tid + .part：NTFS 单个文件名上限 255 字符，
    # 长书名（如《长短经.九卷.唐.赵蕤.撰.南宋时期杭州净戒院刊本…》这类古籍
    # 文件名本身就 100+ 字符）再加 pid/tid 后缀就会超限，copy2 直接报
    # 「系统找不到指定的路径」。把名字部分截到安全长度（pid/tid/part 约
    # 占 40 字符），截断后的前缀 + pid/tid 仍能保证两个并发复制不重名——
    # 同名前缀 + 不同 pid/tid 组合出的临时名彼此不同。
    _stem = target.stem[: 255 - 45 - len(target.suffix)]
    temp = target.with_name(
        f"{_stem}.{os.getpid():x}{threading.get_ident():x}{target.suffix}.part"
    )
    try:
        shutil.copy2(source, temp)
    except OSError:
        # 失败别留下半截临时文件，否则会被当成"下次可复用"
        try:
            temp.unlink()
        except OSError:
            pass
        raise
    replace_with_retry(temp, target)  # Windows 上读者会让 os.replace 抛 PermissionError
    return target


def list_stage_images(directory: Path) -> list[Path]:
    """某阶段输出目录中的图片（按页序自然排序，唯一排序键
    ``utils.sort_utils.natural_sort_key``；原这里的 ``natural_key`` 是
    重复实现，2026-10-11 收口）。"""
    if not directory.exists():
        return []
    return sorted(
        (f for f in directory.iterdir() if f.suffix.lower() in IMAGE_SUFFIXES),
        key=lambda f: natural_sort_key(f.name),
    )


def image_files_fingerprint(directory: Path) -> dict[str, tuple[int, int]] | None:
    """目录里**每张图片**的 ``{绝对路径: (字节数, mtime_ns)}``；读不到目录返回 ``None``。

    回答的是"**哪几张**图片被更新了"。目录级聚合（:func:`dir_content_signature`）
    只能说"这个目录里有没有东西变了"，说不清是哪几张——而要**按页**失效旧版面
    （``print.json`` 的逐图 rect）与旧缩略图缓存，就必须精确到文件（用户
    2026-10-18：「上一步更新了哪些图片要有记录」）。

    ⚠️ 只 ``scandir`` + ``stat``，**不解码**任何图片（第四步取图目录可能几百页）。
    ⚠️ 只看**图片后缀**：拼版合成落盘时会先写 ``.part`` 临时文件再原子改名，
    把它算进来会让指纹在合成过程中抖动。
    """
    try:
        with os.scandir(directory) as scan:
            names = [
                entry.name for entry in scan
                if Path(entry.name).suffix.lower() in IMAGE_SUFFIXES
            ]
    except OSError:
        return None
    out: dict[str, tuple[int, int]] = {}
    for name in names:
        path = directory / name
        try:
            info = os.stat(path)
        except OSError:
            continue  # 竞态（正在被覆盖/删除）：跳过这一条，别让整次判定失败
        out[str(path)] = (info.st_size, info.st_mtime_ns)
    return out


def changed_images(
    before: dict[str, tuple[int, int]] | None,
    after: dict[str, tuple[int, int]] | None,
) -> list[str]:
    """两次逐文件指纹之间**内容变了 / 新增**的图片路径（升序）。

    - ``after`` 读不到（目录被删/权限）→ 空表：无从判断，宁可不动；
    - ``before`` 为 ``None``（**第一次见到这个目录**，没有基线）→ 空表：没有
      可比的对象，第一次见面不能算"上一步更新了它"（否则一进任务就会把整目录
      报成"刚更新"，日志与缓存失效都会误伤）。

    ⚠️ **不看 mtime 单值、看 (大小, mtime) 整对**：重合成会把整批成品重写一遍
    （mtime 全变），只有内容真的换了的那些页才是用户要清缓存的对象——大小变了
    必然在列；大小没变而 mtime 变了（同尺寸重编码）也算更新（保守，清缓存无害）。
    """
    if after is None or before is None:
        return []
    return sorted(
        path for path, fingerprint in after.items()
        if before.get(path) != fingerprint
    )


def dir_content_signature(directory: Path) -> tuple[int, int, int] | None:
    """目录里**图片文件**的目录级**内容指纹**：``(文件数, mtime 纳秒之和, 总字节)``。

    回答的是"这批产物的**内容**变了没有"，**不是**"目录换没换"（那是路径字符串
    的活儿）。下游步骤要刷新的判据里，两者都要：上游产物经常被**同名覆盖**——
    拼版成品重合成（``stages/imposition/NNNN.png`` 重新写一遍）、单页重提取、
    编辑器回写源图——路径一个字都没变，只有内容换了。只比路径，第四步的待打印
    列表就会一直停在旧图上（用户 2026-10-18：「图片拼版图片发生变化，PDF排版不能
    实时更新」）。

    取 mtime **之和**而不是最大值：任何一个文件被重写都会改变和（最大值会被
    "本来就是最新的那个"吃掉）。冲突概率极低（要两个文件同时改写且大小也在
    和里抵消）。

    ⚠️ **"哪几张变了"要问 :func:`image_files_fingerprint`**，这个聚合指纹只够
    判断"要不要重刷"。目录不存在 / 读不了返回 ``None``（调用方按"没有内容"处理，
    与空目录互相区分：后者是 ``(0, 0, 0)``）。
    """
    files = image_files_fingerprint(directory)
    if files is None:
        return None
    return (
        len(files),
        sum(fingerprint[1] for fingerprint in files.values()),
        sum(fingerprint[0] for fingerprint in files.values()),
    )
