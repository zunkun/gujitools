# -*- coding: utf-8 -*-
"""各步骤右下角「上一页 / 下一页」页码切换组件自测（用户 2026-12-28）。

> 所有步骤右下角要有 页码切换上一页下一页，跟 图片拼版一样的组件

守护三件事：

1. 组件本体 ``PageNav``：两个按钮的文案/提示与启用规则（首页禁上一页、
   末页禁下一页、无页/单页两键都禁）；
2. **所有步骤预览都挂了它**：图片拼版（原本就有）、提取（PdfViewerWidget）、
   检测/图片列表（ImageViewerWidget）、去底色（RembgPreviewWidget）、
   PDF排版（PrintPreviewWidget）；
3. 点按钮走的就是 ``strip.navigate`` / 拼版 ``_step_page`` 同一条翻页路，
   当前行 / 当前页真的会跟着动。
"""

from __future__ import annotations

from pathlib import Path

NAME = "page_nav"
DEPENDS: list[str] = []
TITLE = "各步骤右下角「上一页 / 下一页」页码切换组件"


# ------------------------------------------------------------------ 工具
def _tiny_images(tmp: Path, count: int) -> list[Path]:
    """造 count 张真 PNG（查看器的解码 worker 要能读到文件）。"""
    from PySide6.QtGui import QColor, QImage

    out: list[Path] = []
    for index in range(count):
        path = tmp / f"nav_{index}.png"
        image = QImage(12, 16, QImage.Format.Format_RGB32)
        image.fill(QColor(255, 255, 255))
        assert image.save(str(path)), f"写示例图失败：{path}"
        out.append(path)
    return out


def _assert_states(ok, label: str, nav, expect_prev: bool, expect_next: bool):
    ok(
        f"{label}：按钮启用态符合当前页（上一页={expect_prev} / 下一页={expect_next}）",
        nav.prev_button.isEnabled() is expect_prev
        and nav.next_button.isEnabled() is expect_next,
        f"prev={nav.prev_button.isEnabled()} next={nav.next_button.isEnabled()}",
    )


# ------------------------------------------------------------------ 用例
def _check_component(ok) -> None:
    from desktop.components.page_nav import PageNav

    nav = PageNav()
    seen: list[int] = []
    nav.step_requested.connect(seen.append)
    ok(
        "PageNav：文案与图片拼版一致（「上一页」「下一页」+ PAGE 图标）",
        nav.prev_button.text() == "上一页"
        and nav.next_button.text() == "下一页",
    )
    ok(
        "PageNav：悬停提示带方向键（← / ↑、→ / ↓）",
        "← / ↑" in nav.prev_button.toolTip()
        and "→ / ↓" in nav.next_button.toolTip(),
        f"{nav.prev_button.toolTip()} / {nav.next_button.toolTip()}",
    )
    nav.set_state(-1, 0)
    _assert_states(ok, "PageNav 无页", nav, False, False)
    nav.set_state(0, 1)
    _assert_states(ok, "PageNav 单页", nav, False, False)
    nav.set_state(0, 3)
    _assert_states(ok, "PageNav 首页", nav, False, True)
    nav.next_button.click()
    nav.set_state(1, 3)
    _assert_states(ok, "PageNav 中间页", nav, True, True)
    nav.prev_button.click()
    ok("PageNav：点击只发翻页增量（+1 / -1）", seen == [1, -1], str(seen))
    nav.set_state(2, 3)
    _assert_states(ok, "PageNav 末页", nav, True, False)


def _check_imposition(ctx, ok) -> None:
    from desktop.components.imposition.view import ImpositionViewWidget
    from desktop.components.page_nav import PageNav

    def page(index: int) -> dict:
        return {
            "items": [{
                "file": f"C:/guji_fake/{index}.png",
                "rect": [0.0, 0.0, 100.0, 200.0],
                "rotation": 0.0,
            }]
        }

    view = ImpositionViewWidget()
    view.set_pages([page(i) for i in range(1, 4)], current=0)
    ok("拼版：翻页用的是共用 PageNav 组件", isinstance(view.page_nav, PageNav))
    ok(
        "拼版：旧名字 prev_button / next_button 仍指向同一对按钮",
        view.prev_button is view.page_nav.prev_button
        and view.next_button is view.page_nav.next_button,
    )
    _assert_states(ok, "拼版首页", view.page_nav, False, True)
    view.next_button.click()
    ok("拼版：点下一页切到第 2 页", view.current_index() == 1,
       str(view.current_index()))
    _assert_states(ok, "拼版中间页", view.page_nav, True, True)
    view.next_button.click()
    _assert_states(ok, "拼版末页", view.page_nav, True, False)
    view.prev_button.click()
    ok("拼版：点上一页回到第 2 页", view.current_index() == 1,
       str(view.current_index()))
    view.deleteLater()


def _check_pdf_viewer(ctx, ok) -> None:
    from desktop.components.page_nav import PageNav
    from desktop.components.viewers.pdf_viewer import PdfViewerWidget
    from tests.selftests._context import make_pdf, pump, wait_until

    assert ctx.tmp is not None
    pdf = make_pdf(ctx.tmp / "page_nav.pdf", 3)
    viewer = PdfViewerWidget()
    viewer.set_pdf(pdf, cache_dir=ctx.tmp / "page_nav_thumbs")
    ok(
        "提取预览：右下角有共用 PageNav 组件",
        isinstance(viewer.page_nav, PageNav),
    )
    ok(
        "提取预览：等缩略图条目建好",
        wait_until(ctx.app, lambda: viewer.strip.count() == 3, timeout=15),
        f"count={viewer.strip.count()}",
    )
    pump(ctx.app, times=4)
    ok(
        "提取预览：加载后当前行落在第 1 页",
        viewer.strip.currentRow() == 0,
        f"row={viewer.strip.currentRow()}",
    )
    _assert_states(ok, "提取首页", viewer.page_nav, False, True)
    viewer.page_nav.next_button.click()
    ok(
        "提取预览：点下一页切到第 2 页",
        wait_until(ctx.app, lambda: viewer.strip.currentRow() == 1, timeout=10),
        f"row={viewer.strip.currentRow()}",
    )
    _assert_states(ok, "提取中间页", viewer.page_nav, True, True)
    viewer.page_nav.next_button.click()
    ok(
        "提取预览：点下一页到末页后禁用下一页",
        wait_until(
            ctx.app,
            lambda: viewer.strip.currentRow() == 2
            and not viewer.page_nav.next_button.isEnabled(),
            timeout=10,
        ),
        f"row={viewer.strip.currentRow()} "
        f"next={viewer.page_nav.next_button.isEnabled()}",
    )
    viewer.deleteLater()
    pump(ctx.app, times=2)


def _check_image_viewer(ctx, ok) -> None:
    from desktop.components.page_nav import PageNav
    from desktop.components.viewers import ImageViewerWidget
    from tests.selftests._context import pump

    assert ctx.tmp is not None
    paths = _tiny_images(ctx.tmp, 3)
    viewer = ImageViewerWidget()
    viewer.set_images(paths)
    ok(
        "检测/图片查看器：右下角有共用 PageNav 组件",
        isinstance(viewer.page_nav, PageNav),
    )
    _assert_states(ok, "图片查看器首页", viewer.page_nav, False, True)
    viewer.page_nav.next_button.click()
    pump(ctx.app, times=3)
    ok(
        "检测/图片查看器：点下一页切到第 2 张",
        viewer.strip.currentRow() == 1 and viewer.current_path() == paths[1],
        f"row={viewer.strip.currentRow()} path={viewer.current_path()}",
    )
    viewer.page_nav.next_button.click()
    pump(ctx.app, times=3)
    _assert_states(ok, "图片查看器末页", viewer.page_nav, True, False)
    viewer.page_nav.prev_button.click()
    pump(ctx.app, times=3)
    ok(
        "检测/图片查看器：点上一页回到第 2 张",
        viewer.strip.currentRow() == 1,
        f"row={viewer.strip.currentRow()}",
    )
    viewer.release_buffers()
    viewer.deleteLater()
    pump(ctx.app, times=2)


def _check_rembg_viewer(ctx, ok) -> None:
    from desktop.components.page_nav import PageNav
    from desktop.components.viewers import RembgPreviewWidget
    from tests.selftests._context import pump

    assert ctx.tmp is not None
    paths = _tiny_images(ctx.tmp, 3)
    viewer = RembgPreviewWidget(image_editable=False)
    viewer.set_images(paths, None)
    ok(
        "去底色预览：右下角有共用 PageNav 组件",
        isinstance(viewer.page_nav, PageNav),
    )
    _assert_states(ok, "去底色首页", viewer.page_nav, False, True)
    viewer.page_nav.next_button.click()
    pump(ctx.app, times=3)
    ok(
        "去底色预览：点下一页切到第 2 条",
        viewer.strip.currentRow() == 1,
        f"row={viewer.strip.currentRow()}",
    )
    viewer.page_nav.next_button.click()
    pump(ctx.app, times=3)
    _assert_states(ok, "去底色末页", viewer.page_nav, True, False)
    viewer.release_buffers()
    viewer.deleteLater()
    pump(ctx.app, times=2)


def _check_print_viewer(ctx, ok) -> None:
    from desktop.components.page_nav import PageNav
    from desktop.components.viewers import PrintPreviewWidget
    from tests.selftests._context import pump

    assert ctx.tmp is not None
    paths = _tiny_images(ctx.tmp, 3)
    viewer = PrintPreviewWidget(params_provider=lambda: {})
    viewer.set_entries([
        {"file": str(path), "label": path.stem} for path in paths
    ])
    pump(ctx.app, times=3)
    ok(
        "PDF排版预览：右下角有共用 PageNav 组件",
        isinstance(viewer.page_nav, PageNav),
    )
    _assert_states(ok, "PDF排版首页", viewer.page_nav, False, True)
    viewer.page_nav.next_button.click()
    pump(ctx.app, times=3)
    ok(
        "PDF排版预览：点下一页切到第 2 页",
        viewer.strip.currentRow() == 1,
        f"row={viewer.strip.currentRow()}",
    )
    viewer.page_nav.next_button.click()
    pump(ctx.app, times=3)
    _assert_states(ok, "PDF排版末页", viewer.page_nav, True, False)
    viewer.page_nav.prev_button.click()
    pump(ctx.app, times=3)
    ok(
        "PDF排版预览：点上一页回到第 2 页",
        viewer.strip.currentRow() == 1,
        f"row={viewer.strip.currentRow()}",
    )
    viewer.release_buffers()
    viewer.deleteLater()
    pump(ctx.app, times=2)


def run(ctx) -> None:
    from tests.selftests._context import ok

    _check_component(ok)
    _check_imposition(ctx, ok)
    _check_pdf_viewer(ctx, ok)
    _check_image_viewer(ctx, ok)
    _check_rembg_viewer(ctx, ok)
    _check_print_viewer(ctx, ok)
