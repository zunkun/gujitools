# -*- coding: utf-8 -*-
"""拼版页的**内容签名**（纯函数，无 Qt）。

从 ``desktop/components/imposition/page_thumb.py`` 抽出（2026-12-17）：签名不
只是缩略图实体在用——后台合成的增量判据（``_stale_imposition_pages``）、子进程
合成服务（``services.imposition.compose_proc``）都靠同一份签名回答"这一页的内
容变过没有"。子进程不该为算个 sha1 拉起 PySide6，所以签名本体必须住在**无
Qt** 的模块里；``page_thumb`` 原地 re-export，既有 ``from … page_thumb import
page_signature`` 全部照旧。
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from desktop.services.imposition.document import normalize_page


def _file_fingerprint(path_text: str) -> str:
    """一张源图的**文件指纹**（大小 + mtime 纳秒）；取不到当 ``missing``。

    ⚠️ 不读内容：签名在每次刷新时对**每一页**都要算一遍（380 页 × 2 文件
    = 760 次 stat，微秒级），读内容就成灾难了。编辑覆盖后大小或 mtime 必变
    ⇒ 指纹变 ⇒ 签名变 ⇒ 含它的页重生成（2026-10-08"编辑完左列还是老图"
    的实体版防复发）。
    """
    try:
        stat = Path(path_text).stat()
    except OSError:
        return "missing"
    return f"{stat.st_size}-{stat.st_mtime_ns}"


def page_signature(page: dict) -> str | None:
    """一页拼版缩略图实体/成品页的**内容签名**；空页/不可修复页返回 ``None``。

    签名覆盖：页内**有哪些文件**（含文件指纹）、版面（rect/rotation）。
    任何一件变了签名就变——"要不要重算这一页"的判据就这一个。
    ⚠️ 唯一实现在这里：缩略图实体、成品增量合成、子进程合成服务都必须用
    同一份函数，两边口径一岔就会出现"永远重算"或"永远不重算"。
    """
    normalized = normalize_page(page)
    if normalized is None:
        return None
    parts = []
    for item in normalized["items"]:
        x, y, w, h = item["rect"]
        parts.append(
            f"{item['file']}\x1f{_file_fingerprint(item['file'])}"
            f"\x1f{x:.1f},{y:.1f},{w:.1f},{h:.1f}"
            f"\x1f{float(item.get('rotation') or 0.0):.2f}"
        )
    raw = "\x1e".join(parts)
    return hashlib.sha1(raw.encode("utf-8", "replace")).hexdigest()[:16]
