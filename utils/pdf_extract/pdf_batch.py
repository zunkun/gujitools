# -*- coding: utf-8 -*-
"""PDF 批次的子进程执行体（必须是模块级函数，供 ProcessPoolExecutor pickle）。"""

import math
import time
from typing import List

from utils.pdf_extract.pages import calculate_zoom, render_zoom
from utils.pdf_extract.quick import _embedded_page_image, _save_embedded_image
from utils.pdf_extract.render import (
    _fail_all_pages,
    _page_fail,
    _page_ok,
    _render_page,
)


def _render_batch_in_worker(payload: tuple) -> dict:
    """子进程执行体：渲染一批 PDF 页并返回结构化结果（纯数据，不落任何 IO 通道）。

    ⚠️ 必须是**模块级函数**（否则无法 pickle 进进程池），且**不 print、不碰
    ``reporter``/``progress``**（原因见 ``_report_batch``）。返回的 ``pages``
    顺序与传入的 ``page_indices`` 一致，父进程据此按序上报。

    payload = (pdf_path, page_indices, out_dir, zoom, ext, quick, dpi)

    返回::

        {
          "pages": [{"idx": int, "ok": bool, "path": str, "w": int, "h": int,
                     "elapsed": float, "err": str | None}, ...],
          "reasons": {降级原因: 次数},   # 只有 quick 模式会产生
          "fallback": int,               # quick 降级的总页数
          "quick_direct": int,           # 直接取内嵌图的总页数
        }
    """
    pdf_path, page_indices, out_dir, zoom, ext, quick, dpi = payload
    reasons: dict = {}
    fallback = 0

    def _fail_all(msg: str) -> dict:
        """整批失败（依赖缺失 / PDF 打不开）。"""
        return _fail_all_pages(page_indices, msg)

    try:
        from utils.pdf_extract.backend import Document
    except ImportError as e:  # pragma: no cover - 依赖损坏时的兜底
        return _fail_all(f"依赖缺失: pypdfium2 未安装。请运行: pip install pypdfium2（{e}）")
    try:
        from PIL import Image  # noqa: F401
    except ImportError as e:
        return _fail_all(f"依赖缺失: Pillow 未安装。请运行: pip install Pillow（{e}）")

    try:
        doc = Document(pdf_path)
    except ImportError as e:
        return _fail_all(f"依赖缺失: pypdfium2 未安装。请运行: pip install pypdfium2（{e}）")
    except Exception as e:  # noqa: BLE001 - 打不开就是整批失败
        return _fail_all(f"打开 PDF 失败: {e}")

    pages: List[dict] = []
    quick_direct = 0
    try:
        for page_idx in page_indices:
            page_start = time.time()
            page = None
            try:
                page = doc.load_page(page_idx)
                page_rect = page.rect
                original_width = page_rect.width
                # 两条路径的 zoom 各算各的：
                # - quick_zoom：用户 zoom 的原语义，供内嵌图「覆盖度」判定与
                #   落盘决策（内嵌图永远是原图字节，不按 DPI 重采样）；
                # - actual_zoom：整页渲染用，兜一个 DPI 下限，避免矢量 PDF
                #   在 zoom=1 时只渲染出 72 DPI（见 DEFAULT_RENDER_DPI）。
                quick_zoom = calculate_zoom(original_width, zoom)
                actual_zoom = render_zoom(original_width, zoom, dpi)

                # 自动模式只在 zoom=1 时考虑直取：zoom≠1 需要重采样，直拷
                # 既拿不到零解码的好处，又容易和整页渲染的尺寸口径不一致。
                auto_quick = bool(quick) and math.isclose(
                    float(zoom), 1.0, rel_tol=0.0, abs_tol=1e-9
                )

                if auto_quick:
                    # 自适应 quick：只有"纯扫描页"才直取；有文字/矢量/注释/
                    # 旋转/裁切等任何可见内容，一律回退整页渲染（原因见
                    # _page_scan_block_reason）。
                    info, why = _embedded_page_image(
                        doc, page, page_rect, ext, quick_zoom
                    )
                    if info is None:
                        img_path, iw, ih = _render_page(
                            page, out_dir, page_idx, ext, actual_zoom
                        )
                        why = why or "未命中内嵌图直取"
                        reasons[why] = reasons.get(why, 0) + 1
                        fallback += 1
                    else:
                        img_path, iw, ih = _save_embedded_image(
                            info, out_dir, page_idx, ext, quick_zoom
                        )
                        quick_direct += 1
                else:
                    # 标准模式（quick=False，或 zoom≠1）：渲染整页为高质量图片
                    img_path, iw, ih = _render_page(
                        page, out_dir, page_idx, ext, actual_zoom
                    )

                pages.append(_page_ok(page_idx, img_path, iw, ih, page_start))
            except Exception as e:  # noqa: BLE001 - 单页失败不拖垮整批
                pages.append(_page_fail(page_idx, e, page_start))
            finally:
                if page is not None:
                    page.close()
    finally:
        # ⚠️ 异常路径也要还句柄（审计 P2）：Windows 上文档没关，
        # 任务目录会一直被占用删不掉
        try:
            doc.close()
        except Exception:  # noqa: BLE001
            pass
    return {
        "pages": pages,
        "reasons": reasons,
        "fallback": fallback,
        "quick_direct": quick_direct,
    }
