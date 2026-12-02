# -*- coding: utf-8 -*-
"""手册目录、在线手册地址与模式判据（自 ``desktop/ui/help_dialog.py`` 拆出）。"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

from desktop.utils.files import package_dir

#: 手册条目：(键, 分段开关文案, 文件名)。新增手册只改这里。
MANUAL_ENTRIES: tuple[tuple[str, str, str], ...] = (
    ("gui", "桌面端操作", "user-guide.md"),
    ("cli", "命令行", "cli.md"),
)

#: 生成的 HTML 落在临时目录，**文件名带毫秒时间戳、每次都不一样**。
#:
#: ⚠️ 不要改回固定文件名 + ``?v=<时间戳>`` 查询串那套：
#: 1. Windows 上 ``webbrowser.open`` 走的是 ``os.startfile``，``?v=...``
#:    会被当成路径的一部分，实测地址栏里根本看不到查询串（缓存照旧命中）；
#: 2. 固定文件名 + file:// 会被浏览器按 URL 缓存，改了内容用户还是看到旧版
#:    （曾踩：屏幕上一直是原始 markdown，其实是早期一次 fallback 的产物）。
#: 文件名唯一 → URL 天然唯一 → 缓存不可能命中。
#: 代价是每次点会新开一个标签页（不能复用），但「看错内容」比「多开标签」严重得多。
_HTML_PREFIX = "guji_manual_"

#: 保留最近几份历史 HTML，更早的清理掉，避免临时目录里堆一堆文件。
_KEEP_RECENT = 3


def _cleanup_old_manuals() -> None:
    """删掉更早生成的手册 HTML，只留最近 ``_KEEP_RECENT`` 份。"""
    tmp = Path(tempfile.gettempdir())
    try:
        olds = sorted(
            tmp.glob(f"{_HTML_PREFIX}*.html"),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
    except OSError:
        return
    for p in olds[_KEEP_RECENT:]:
        try:
            p.unlink()
        except OSError:
            pass  # 文件被浏览器占着就跳过，下次再清

def manual_dir() -> Path:
    """手册目录（源码与打包两种模式下都可用）。

    与 ``package_dir()`` 同源：源码模式下 ``desktop/`` 的上一级就是仓库根，
    打包后数据文件由 ``guji.spec`` 的 ``gui_datas`` 落到 ``_internal/``，
    ``package_dir()`` 在 frozen 下返回 ``_MEIPASS/desktop``，再上一级同样是
    资源根，因此 ``package_dir().parent / "docs" / "guide"`` 两种模式通用。
    """
    return package_dir().parent / "docs" / "guide"


#: 在线手册地址（GitHub Pages，随 main 分支自动发布）。
#:
#: 仓库启用了自定义域名 ``liuzunkun.com``，``zunkun.github.io/gujitools/`` 会
#: 301 到 ``liuzunkun.com/gujitools/``；这里保留 GitHub 原生地址，换自定义域名
#: 时链接不会失效。
#:
#: ⚠️ 不要改用 ``raw.githubusercontent.com`` 直链：GitHub raw 对 .html 返回
#: ``text/plain``，浏览器只会显示源码，不会渲染页面。GitHub Pages 才会按
#: ``text/html`` 提供，地址见 ``.github/workflows/manual-pages.yml``。
MANUAL_URL = "https://zunkun.github.io/gujitools/manual.html"

#: 生成 Pages 站点时使用的文件名（运行期不再从安装包里读取）。
STATIC_MANUAL_NAME = "manual.html"


def static_manual_path() -> Path:
    """手册页面在站点/构建目录里的默认文件名（运行期不作为本地兜底）。"""
    return package_dir() / "static" / STATIC_MANUAL_NAME


def prefer_online_manual() -> bool:
    """当前是否该直接打开**在线手册**（GitHub Pages）。

    判据是**打包与否（frozen）**：打包版不再携带 manual.html（省约 11MB），
    点「用户手册」直接用系统浏览器打开 ``MANUAL_URL``；开发模式仍现渲染
    ``docs/guide/*.md``，改完立刻能看到效果，也方便离线调试。

    ``GUJI_MANUAL_ONLINE=1`` / ``=0`` 可强制指定，供冒烟与自测用。
    """
    override = os.environ.get("GUJI_MANUAL_ONLINE")
    if override is not None and override.strip() != "":
        return override.strip().lower() not in ("0", "false", "no")
    return bool(getattr(sys, "frozen", False))
