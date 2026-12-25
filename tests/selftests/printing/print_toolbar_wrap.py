# -*- coding: utf-8 -*-
"""PDF排版预览顶部工具栏的窄宽自适应守卫（用户 2026-12-25 截图）。

背景：预览区顶部一行是「版面编辑 / 打印效果 / 原图」分段开关 +「撤销本页
修改 / 下载本页图片 / 打印本页」三颗按钮。原来是硬塞在一条 QHBoxLayout 里：
窗口/预览区一窄（1440 宽的机器上右侧控制面板一宽就发生，1366×768 @125%
这类逻辑宽 ~1092 的屏更明显）整行宽度小于控件最小宽之和，按钮与文字互相叠在
一起。

要求：
1. 宽屏（一行放得下）行为不变：开关贴左、三颗动作按钮贴右同一行；
2. 窄屏不叠字：放不下的动作按钮折到下一行并**左对齐**（与上方开关同左缘，
   用户 2026-12-25 要求），每个控件都保持自然尺寸，且折行后占用的高度把下方
   说明文字一起推下去（heightForWidth 生效）；
3. 布局自身的最小宽度只取单个最宽控件，不再索取整行宽度。
"""

NAME = "print_toolbar_wrap"
DEPENDS: list[str] = []
TITLE = "PDF排版预览顶部工具栏窄宽折行"


def _app():
    from PySide6.QtWidgets import QApplication

    return QApplication.instance()


def _assert_clean(widget, controls, width: int) -> None:
    """把控件缩到指定宽度后：无重叠、无压缩、都在控件内，且不压住说明行。"""
    from tests.selftests._context import ok, pump

    purpose = f"宽度 {width}"
    widget.resize(width, 640)
    pump(_app(), 4)
    actual = widget.width()
    rects = [(c, c.geometry()) for c in controls]

    ok(f"{purpose}（实际 {actual}）：四个控件都完整落在预览控件内",
       all(widget.rect().contains(r) for _, r in rects),
       ", ".join(f"{type(c).__name__}={r.getRect()}" for c, r in rects))
    ok(f"{purpose}：每个控件都保持自然宽度（不被压到叠字）",
       all(r.width() >= c.sizeHint().width()
           and r.height() >= c.sizeHint().height()
           for c, r in rects),
       ", ".join(
           f"{type(c).__name__}={r.width()}x{r.height()}"
           f"<{c.sizeHint().width()}x{c.sizeHint().height()}"
           for c, r in rects
           if r.width() < c.sizeHint().width()
           or r.height() < c.sizeHint().height()
       ))
    overlaps = []
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            if rects[i][1].intersects(rects[j][1]):
                overlaps.append((i, j))
    ok(f"{purpose}：控件两两不重叠", not overlaps, str(overlaps))
    # 说明行 / 画布在工具栏下方：折出来的第二、三行不能盖到它们身上
    caption_top = widget.caption.geometry().top()
    lowest = max(r.bottom() for _, r in rects)
    ok(f"{purpose}：折行后说明行被推下去（heightForWidth 生效）",
       caption_top > lowest,
       f"caption_top={caption_top} lowest_control_bottom={lowest}")


def run(ctx) -> None:
    from tests.selftests._context import ok, pump

    from desktop.components.viewers.print_preview import PrintPreviewWidget
    from desktop.ui.wrap_row import WrapRowLayout

    widget = PrintPreviewWidget()
    try:
        widget.show()
        pump(_app(), 3)
        row = (
            widget.layout().itemAt(0).layout().itemAt(1)
            .layout().itemAt(0).layout()
        )
        ok("预览顶部工具栏改用 WrapRowLayout（可折行）",
           isinstance(row, WrapRowLayout), str(type(row)))
        controls = (
            widget.toggle,
            widget.reset_layout_button,
            widget.export_image_button,
            widget.print_button,
        )
        one_row_width = (
            sum(c.sizeHint().width() for c in controls)
            + row._spacing * (len(controls) - 1)
        )
        ok("布局最小宽度不索取整行宽度（只取单个最宽控件）",
           row.minimumSize().width() < one_row_width
           and row.minimumSize().width()
           == max(c.minimumSizeHint().width() for c in controls),
           f"row_min={row.minimumSize().width()} one_row={one_row_width}")

        # ---- 1. 宽屏：一行放得下 → 开关贴左、三颗按钮贴右同排 ----
        _assert_clean(widget, controls, 1000)
        toggle_r = widget.toggle.geometry()
        btn_rects = [c.geometry() for c in controls[1:]]
        ok("宽屏：开关与三颗按钮同一行（纵向居中一致）",
           all(abs(r.center().y() - toggle_r.center().y()) <= 1
               for r in btn_rects),
           str([r.getRect() for r in btn_rects]))
        ok("宽屏：开关贴左、按钮依次靠右",
           toggle_r.left() < btn_rects[0].left()
           and btn_rects[0].left() < btn_rects[1].left() < btn_rects[2].left()
           and btn_rects[-1].right() <= widget.width() - 1,
           str(toggle_r.getRect()))

        # ---- 2. 窄屏：开关一行、按钮整体折到下一行（仍贴右） ----
        # 700 时可用宽度约 540：整行 658 放不下，但三颗按钮（390）放得下
        _assert_clean(widget, controls, 700)
        toggle_r = widget.toggle.geometry()
        btn_rects = [c.geometry() for c in controls[1:]]
        ok("窄屏：动作按钮整体折到下一行（开关独占第一行）",
           all(r.top() > toggle_r.bottom() for r in btn_rects),
           f"toggle={toggle_r.getRect()} btns={[r.getRect() for r in btn_rects]}")
        ok("窄屏：折行后按钮左对齐（与开关同左缘）且顺序不变",
           btn_rects[0].left() == toggle_r.left()
           and btn_rects[0].left() < btn_rects[1].left() < btn_rects[2].left(),
           f"toggle_left={toggle_r.left()} "
           f"btns={[r.getRect() for r in btn_rects]}")
        ok("窄屏：折行后三颗按钮同排",
           len({r.center().y() for r in btn_rects}) == 1,
           str([r.getRect() for r in btn_rects]))

        # ---- 3. 最窄支持宽度：按钮再折成多排也不能互相压住 ----
        _assert_clean(widget, controls, 494)
        btn_rects = [c.geometry() for c in controls[1:]]
        tops = {r.top() for r in btn_rects}
        ok("极窄：按钮按可用宽度继续折行（出现多排）",
           len(tops) >= 2, str([r.getRect() for r in btn_rects]))
        # 每一排最左那颗按钮与开关左缘对齐
        anchor_left = widget.toggle.geometry().left()
        ok("极窄：折出来的每一排都左对齐（同左缘）",
           all(
               min(r.left() for r in btn_rects if r.top() == top) == anchor_left
               for top in tops
           ),
           f"left={anchor_left} btns={[r.getRect() for r in btn_rects]}")
    finally:
        widget.close()
        widget.deleteLater()
