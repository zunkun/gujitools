# -*- coding: utf-8 -*-
"""PDF 页渲染**出进程**（GUI 进程里只发请求，不碰 PDFium 的像素）。

## 为什么仍然出进程

旧渲染引擎 PyMuPDF 的 ``page.get_pixmap()`` 在**整段解码期间持有 GIL**，扫描
古籍常见的 **JPX（JPEG2000）** 一页要 ~850ms，GUI 线程拿不到一次时间片。

现在渲染换成 PDFium（``utils.pdf_extract.backend``）：JPX 缩略图约 20ms、
整页 300 DPI 约 0.47s，且渲染调用在 C 层执行、不再长期占 GIL。但**渲染仍然
留在子进程**：

- 单页大图（2480×3509 RGB ≈ 26MB）的解码缓冲被隔离在子进程，主进程内存不涨；
- PDFium 遇到畸形 PDF 的崩溃不会带走 GUI；
- 多子进程可以真并行（本模块默认按 CPU 数开 2~3 个），吞吐不低于线程池。

单飞锁（``render_lock``）只用于子进程池不可用时的进程内兜底，把并发压平。

## 用法

调用方**必须是后台线程**（``PreviewWorker.run`` / ``SourceThumbnailsWorker.run``
之类），这些函数是**阻塞**的：

- :func:`render_jpeg`：渲一页，返回 JPEG 字节（缩略图 / 大图预览）；
- :func:`page_count`：页数；
- :func:`extract_page`：单页"提取图片"落盘（与批量提取逐位一致）；
- :func:`shutdown`：退出前收子进程。

## 降级

子进程起不来（打包漏模块 / 权限 / OOM）时**自动退回进程内渲染**（并持
``single_flight`` 单飞锁），行为与改动前一致——宁可慢一点，也不能让缩略图
整片不出来。降级只发生一次，之后一直走进程内（避免每个请求都白试一遍）。

``GUJI_PDF_RENDER=inproc`` 可强制关闭出进程（排障 / 单测用）。

⚠️ 2026-11-22 起拆成子包（constants / child / thumbs / pool / inproc /
api）。本 ``__init__`` 只做重导出：既有 ``from desktop.workers.pdf_render_service
import X`` 全部不变；子模块之间不要反过来导入本包（会形成循环）。
"""

from __future__ import annotations

from .api import (
    extract_page,
    page_count,
    prewarm,
    render_jpeg,
    render_jpegs,
    render_stream,
)
from .child import (
    _child_djvu_render_jpeg,
    _child_extract_page,
    _child_page_count,
    _child_render_jpeg,
    _child_render_safe,
    _child_warmup,
    _is_djvu,
)
from .constants import (
    CALL_TIMEOUT_S,
    ENV_MODE,
    EXTRACT_WORKERS,
    MAX_WORKERS,
    POOL_FAILURE_LIMIT,
)
from .inproc import _inproc_render_jpeg
from .pool import (
    _NoPool,
    _call,
    _drop_pool,
    _fallback_count,
    _mode,
    _note_success,
    _pool_or_none,
    _silent_failure,
    _worker_count,
    offloaded,
    reset_stats,
    shutdown,
    stats,
    workers,
)
from .thumbs import _thumb_from_page_image

__all__ = [
    "ENV_MODE",
    "EXTRACT_WORKERS",
    "extract_page",
    "offloaded",
    "page_count",
    "prewarm",
    "render_jpeg",
    "render_jpegs",
    "render_stream",
    "reset_stats",
    "shutdown",
    "stats",
    "workers",
]
