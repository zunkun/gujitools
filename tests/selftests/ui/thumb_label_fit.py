# -*- coding: utf-8 -*-
"""缩略图条**页码文字行**自测：字号再大也不能把文字裁掉半行。

用户 2026-11-29（截图）：

> 这个文字高度不正确，只显示了一半高度

根因：文字区是 QStyledItemDelegate 按 ``option.decorationSize``（= 视图
``iconSize``，恒为 116×156）往下推出来的，条目本身却是逐条按图定高的——两边
一旦对不上（字体变大、样式表 padding、Qt 版本差异），文字区就只剩几个像素，
Qt 从底部把字裁掉，看起来就是"文字只剩上半截"。

修法：``ThumbStrip`` 改自绘（``_ThumbDelegate``），文字行高度由
:func:`label_band` 按**字体行高**给，与条目高度用同一个函数。

断言线（都按**渲染出来的像素**核，不看实现）：

1. 各种字号下，文字墨迹都完整落在文字行内（不碰行底 ⇒ 没被裁）；
2. 文字行高度 ≥ 字体行高（留白永远够）；
3. 条目高度 = 图标高 + 文字行 + 上下留白（不多不少，不留空行也不挤字）；
4. 页码文案是**阿拉伯数字**的 ``page_label``（「第1页」「第19页」）；
5. **选中**时页码不能消失、并且有一条可见的选中框（用户 2026-11-29
   「选中第二页，第XX页不显示了」+「所有步骤缩略图，选中是否有一个方框」）；
6. 选中框**框得比图片大一圈**：图片上沿离条目上沿有留白（用户 2026-11-29
   「蓝色框顶部没有完全套住图片，顶部要比图片高」）。
"""

from __future__ import annotations

NAME = "thumb_label_fit"
DEPENDS: list[str] = []
TITLE = "缩略图页码文字行（不许裁半行 / 选中不许消失）"


def run(ctx) -> None:
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QColor, QFont, QImage, QPixmap
    from PySide6.QtWidgets import QVBoxLayout, QWidget

    from desktop.components.viewers.thumb_strip import (
        ITEM_PAD, ITEM_PAD_TOP, SELECT_BORDER, ThumbStrip, label_band,
        thumb_item_height,
    )
    from desktop.services.imposition import page_label
    from desktop.ui import theme as T
    from tests.selftests._context import ok

    app = ctx.app

    def page_image(w: int, h: int) -> QImage:
        image = QImage(w, h, QImage.Format.Format_RGB32)
        image.fill(QColor("#ffffff"))
        return image

    def ink_rows(pixmap: QPixmap) -> tuple[int | None, int | None]:
        """一段图形里"有墨"的最上/最下行号（浅底上的深字）。"""
        image = pixmap.toImage()
        rows = [
            y for y in range(image.height())
            if any(image.pixelColor(x, y).lightness() < 120
                   for x in range(image.width()))
        ]
        return (min(rows), max(rows)) if rows else (None, None)

    host = QWidget()
    host.resize(180, 900)
    layout = QVBoxLayout(host)
    layout.setContentsMargins(0, 0, 0, 0)
    strip = ThumbStrip()
    layout.addWidget(strip)
    host.show()
    app.processEvents()

    # 竖开本 / 横幅 / 方图各一张：条目高度会因此不同，文字行必须仍然完整
    sizes = [(1000, 1400), (1400, 1000), (1000, 700)]
    shown_h = [
        QPixmap.fromImage(page_image(w, h)).scaled(
            ThumbStrip.ICON_SIZE, Qt.AspectRatioMode.KeepAspectRatio
        ).height()
        for w, h in sizes
    ]
    for row, (w, h) in enumerate(sizes):
        strip.add_page_item(page_label(row), f"/x/{row}.png")
        strip.set_item_icon(row, page_image(w, h), f"/x/{row}.png",
                            page_label(row))
    strip.scheduleDelayedItemsLayout()
    for _ in range(6):
        app.processEvents()

    ok("页码文案是阿拉伯数字的「第N页」（与拼版/PDF排版同一口径）",
       [strip.item(r).text() for r in range(3)]
       == [page_label(r) for r in range(3)]
       == ["第1页", "第2页", "第3页"],
       str([strip.item(r).text() for r in range(3)]))

    band = label_band(strip.fontMetrics())
    ok("文字行不低于字体行高（留白永远够）",
       band >= strip.fontMetrics().height(), f"{band}")
    ok("条目高度 = 图标高 + 文字行 + 上下留白（不留空行、不挤文字）",
       all(strip.item(r).sizeHint().height()
           == thumb_item_height(shown_h[r], strip.fontMetrics())
           for r in range(3)),
       str([strip.item(r).sizeHint().height() for r in range(3)]))

    # ---- 逐字号核对"文字有没有被裁" ----
    # 字号远远大于默认值时最容易露馅（半行裁切就是这时出现的）
    base_font = QFont(strip.font())
    for px in (13, 20, 28):
        font = QFont(strip.font())
        font.setPixelSize(px)
        strip.setFont(font)
        band = label_band(strip.fontMetrics())
        for row in range(3):
            strip.item(row).setSizeHint(strip._item_hint(shown_h[row]))
        strip.scheduleDelayedItemsLayout()
        for _ in range(6):
            app.processEvents()

        for row in range(3):
            rect = strip.visualItemRect(strip.item(row))
            band_rect = rect.adjusted(0, rect.height() - band, 0, 0)
            pix = strip.viewport().grab(band_rect)
            # grab 回来的是**设备像素**（高分屏下是逻辑像素的 dpr 倍），
            # 判据统一换算成设备像素再比，免得在 2x 屏上误判"被裁"
            dpr = pix.devicePixelRatioF() or 1.0
            top, bottom = ink_rows(pix)
            ok(f"字号 {px}：第 {row + 1} 条页码完整落在文字行内（没被裁）",
               top is not None and top >= 0
               and bottom is not None and bottom <= pix.height() - max(2.0, 2 * dpr),
               f"band={band} 墨迹=[{top},{bottom}]/{pix.height()} px")

    # ---- 选中态：页码不许"消失"，且必须有看得见的选中框 ----
    strip.setFont(base_font)
    for row in range(3):
        strip.item(row).setSizeHint(strip._item_hint(shown_h[row]))
    strip.scheduleDelayedItemsLayout()
    for _ in range(6):
        app.processEvents()
    strip.setCurrentRow(1)
    for _ in range(4):
        app.processEvents()

    rect = strip.visualItemRect(strip.item(1))
    band = label_band(strip.fontMetrics())
    band_rect = rect.adjusted(0, rect.height() - band, 0, 0)
    band_img = strip.viewport().grab(band_rect).toImage()
    lums = [
        band_img.pixelColor(x, y).lightness()
        for y in range(band_img.height())
        for x in range(band_img.width())
    ]
    # 选中时页码原先取 HighlightedText（白）→ 浅色选中底上"消失"（对比≈0）。
    # 现在文字用 Text 色，深字落到浅底上：最亮与最暗相差必然很大。
    ok("选中时页码仍然清晰（不是白字落在浅底上）",
       bool(lums) and max(lums) - min(lums) > 90,
       f"对比={max(lums) - min(lums) if lums else 'n/a'}")

    # 选中框：条目四周应有**主题色**（= 图片拼版那套青绿）像素，2px 圆角边框。
    # 用户 2026-11-29：「图片拼版选中框和背景是软件系统绿色配色，将其他步骤
    # 也都改成一样的绿色」——所以这里比的是 theme.ACCENT，不是系统 Highlight。
    accent = QColor(T.ACCENT)
    item_img = strip.viewport().grab(rect).toImage()
    accent_like = 0
    for y in range(item_img.height()):
        for x in range(item_img.width()):
            color = item_img.pixelColor(x, y)
            if (abs(color.red() - accent.red())
                    + abs(color.green() - accent.green())
                    + abs(color.blue() - accent.blue()) < 90):
                accent_like += 1
    ok("选中项有可见的方框，配色是主题青绿（与图片拼版一致）",
       accent_like >= max(60, rect.width() // 2),
       f"主题色像素={accent_like}")

    # 直接核**边框本身的颜色**：条目上边中点应是 theme.ACCENT（青绿），
    # 不是系统高亮蓝。这比"数蓝色像素"可靠——青绿边框的抗锯齿角与系统蓝
    # (#308cc6) 数值上很接近，按色距反证会误判。
    def _near(color, target, tol: int) -> bool:
        return (abs(color.red() - target.red())
                + abs(color.green() - target.green())
                + abs(color.blue() - target.blue())) <= tol

    # grab 回来的图可能是逻辑尺寸也可能是设备尺寸（各平台/版本不一致），
    # 所以按"实际高 / 条目逻辑高"换算，别信 devicePixelRatio。
    scale = item_img.height() / max(rect.height(), 1)
    mid_x = min(int(item_img.width() / 2), item_img.width() - 1)

    def _pixel(y_logical: float):
        y = min(max(int(round(y_logical * scale)), 0), item_img.height() - 1)
        return item_img.pixelColor(mid_x, y)

    top_rows = max(2, int(round((SELECT_BORDER + 1) * scale)))
    edge_like = sum(
        1
        for y in range(top_rows)
        for x in range(item_img.width())
        if _near(item_img.pixelColor(x, y), accent, 90)
    )
    ok("选中框边框就是主题青绿（与图片拼版同一套配色）",
       edge_like >= max(8, item_img.width() // 4),
       f"顶部 {top_rows} 行内的主题色像素={edge_like}，期望≈{accent.name()}")

    # 框要比图片大一圈：图片上沿离条目上沿至少 ITEM_PAD_TOP——留白区内应是
    # **主色浅底**（ACCENT_SOFT，不是图片的白），再往下才轮到图片。用户
    # 2026-11-29 两次反馈：先「顶部要比图片高」，再「padding-top 再多一点」。
    def _is_white(y_logical: float) -> bool:
        c = _pixel(y_logical)
        return c.red() > 245 and c.green() > 245 and c.blue() > 245

    pad_band = _pixel(ITEM_PAD_TOP - 3)
    ok("选中框顶部留白够，且留白是主色浅底（框把图套在里面）",
       _near(pad_band, QColor(T.ACCENT_SOFT), 60) and _is_white(ITEM_PAD_TOP + 3),
       f"留白色={pad_band.name()} 期望≈{QColor(T.ACCENT_SOFT).name()}；"
       f"图片点 y={ITEM_PAD_TOP + 3} 应白")
    ok("顶部留白比左右更宽（padding-top 单独加量）",
       ITEM_PAD_TOP > ITEM_PAD, f"top={ITEM_PAD_TOP} side={ITEM_PAD}")

    # 条宽必须容得下「条目 + 左右 spacing」，否则会挤出一条横向滚动条
    # （2026-11-29 截图底部那条细灰条）。竖向滚动条已经占掉一截宽度，
    # 所以判据看的是**视口**而不是控件宽。
    strip.scheduleDelayedItemsLayout()
    for _ in range(4):
        app.processEvents()
    item_rect = strip.visualItemRect(strip.item(0))
    ok("缩略图条没有横向滚动条（条宽容得下条目 + 左右间距）",
       strip.horizontalScrollBar().maximum() == 0
       and item_rect.right() < strip.viewport().width(),
       f"hbar max={strip.horizontalScrollBar().maximum()} "
       f"item.right={item_rect.right()} viewport={strip.viewport().width()}")

    strip.deleteLater()
    host.deleteLater()
