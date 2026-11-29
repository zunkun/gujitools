# -*- coding: utf-8 -*-
"""独立「检测文本框」模块页自测（用户 2026-10-03 提的三件事）。

不跑 YOLO、不起子进程——全部是控件接线与纯函数断言，所以本机缺
``ultralytics``/权重时也能跑（`detect` / `detect_shared` 那两个用例才需要）。

守护三件事：

1. **手绘 + 框类型控件真的摆出来了、且接上线**——此前本页把整个
   ``DetectPanel`` 藏了，用户手画完的框**没法标成左框/右框/整幅**，
   也就没法与任务流程第二步得到同样的产物；
2. **两个导出出口**都在，且「导出标注图」先选目录、目录非空才问覆盖；
3. **槽位约定**：人工干预后的结果仍走 ``utils.box_geometry``（半幅 2 槽 /
   整幅 1 槽），本页不自己数框。
"""

from __future__ import annotations

from pathlib import Path

NAME = "detect_module_page"
DEPENDS: list[str] = ["modules_shell"]
TITLE = "独立检测模块页（手绘 / 框类型 / 导出）"

W, H = 1000, 800
LEFT = [40, 100, 460, 700]
RIGHT = [540, 100, 960, 700]
FULL = [20, 40, 980, 760]


def _png(path: Path, width: int = W, height: int = H) -> Path:
    """造一张纯色 PNG（``cv2`` 在本用例里首次被 import 是允许的）。"""
    import numpy as np
    import utils

    utils.imwrite(path, np.full((height, width, 3), 240, dtype="uint8"))
    return path


def run(ctx) -> None:  # noqa: ARG001 - 用自己的夹具，不共享 ctx 的窗口
    from PySide6.QtWidgets import QFileDialog

    from desktop.modules.detect.page import DetectModulePage
    from tests.selftests._context import ok

    tmp = Path(ctx.tmp) / "detect_module"
    tmp.mkdir(parents=True, exist_ok=True)
    page = DetectModulePage()
    try:
        _check_controls(page, ok)
        _check_drawing(page, tmp, ok)
        _check_mode_and_reuse(page, tmp, ok, ctx)
        _check_step_job_and_throttle(page, ok, ctx)
        _check_export_annotated(page, tmp, QFileDialog, ok, ctx)
        _check_export_json(page, tmp, ok)
    finally:
        page.shutdown_workers()
        page.deleteLater()


def _check_controls(page, ok) -> None:
    """① 共享面板摆出来了、框类型控件来自面板、导出按钮存在、动作区在底部。"""
    panel = page.control.panel
    # ⚠️ 判**没有被显式隐藏**（isHidden 只看控件自身）：页面初始工作区整体
    #    收起（show_workspace(False)），isVisibleTo(page) 那时恒为 False，
    #    没法用来判"面板摆没摆"。
    ok("DetectPanel 与主任务第二步共用同一实例类（面板一改单任务同步变）",
       panel is not None and not panel.isHidden()
       and type(panel).__name__ == "DetectPanel", str(panel))
    ok("摆出「选中框类型」分段控件（实体是面板里那个，不是手抄副本）",
       hasattr(page, "box_kind") and page.box_kind is panel.box_kind,
       str(page.box_kind))
    ok("分段控件四项：左框/右框/半幅/整幅（半幅挨着左右、排在整幅前）",
       [label for _key, label in page.box_kind._items]
       == ["左框", "右框", "半幅", "整幅"],
       str(page.box_kind._items))
    ok("「半幅」是第三项（用户 2026-10-17：半幅要在整幅前面）",
       page.box_kind._items[2] == ("half", "半幅"), str(page.box_kind._items))
    ok("摆出「删除选中框」按钮", hasattr(page, "delete_box"))
    ok("没选中框时删除按钮禁用（点不动）",
       page.delete_box.isEnabled() is False)
    ok("摆出「导出标注图」按钮", hasattr(page, "annotated_button"))
    ok("摆出「导出坐标 JSON」按钮", hasattr(page, "export_button"))
    # 没框时两个导出都不该能点（导出一批没画的图没有意义）
    ok("无框时两个导出按钮都禁用",
       not page.annotated_button.isEnabled()
       and not page.export_button.isEnabled())
    # ---- 底部动作区（用户 2026-11-17：输出目录/执行/中断恒在控制面板底部）----
    control_layout = page.control.layout()
    ok("底部动作区是控制列的最后一项（宿主加东西只能在它上面长）",
       control_layout.count() > 0
       and control_layout.itemAt(control_layout.count() - 1).widget()
       is page.control._bottom,
       str(control_layout.count()))
    box = page.control._bottom.layout()
    items = [box.itemAt(i).widget() for i in range(box.count())]
    ok("底部动作区顺序：输出目录 → 进度 → 执行行 → 查看处理文件",
       items[:4] == [page.control.out_button, page.control.progress_row,
                     page.control.run_button.parentWidget(),
                     page.control.view_output_button],
       str([type(i).__name__ for i in items]))
    widgets = [control_layout.itemAt(i).widget() for i in range(control_layout.count())]
    ok("导出块与导出进度排在底部动作区之前（执行/中断不被挤离底部）",
       widgets.index(page.annotated_button.parentWidget())
       < widgets.index(page.control._bottom)
       and widgets.index(page.export_progress)
       < widgets.index(page.control._bottom),
       str([type(w).__name__ for w in widgets]))
    ok("参数面板与底部动作区之间有弹性空白（动作区贴控制列最底）",
       widgets.count(page.control._flex) == 1
       and widgets.index(page.control._flex) == len(widgets) - 2,
       str([type(w).__name__ for w in widgets]))
    # ---- 整个「导出」分类随 YOLO 开关显隐（用户 2026-11-17）----
    # ⚠️ 直接改 item.value（不落盘，与 dev_yolo 同规矩）；收工恢复原值。
    from desktop.settings.config import app_config

    cfg = app_config()
    prev = bool(cfg.yoloAnnotation.value)
    holder = page.annotated_button.parentWidget()
    cfg.yoloAnnotation.value = False
    ok("YOLO 关 → 整个「导出」分类收起（三颗一起藏）",
       holder.isHidden() and not page.annotated_button.isVisibleTo(page)
       and not page.export_button.isVisibleTo(page)
       and page.yolo_button.isHidden(),
       f"holder={holder.isHidden()}")
    cfg.yoloAnnotation.value = True
    ok("YOLO 开 → 整个「导出」分类出现",
       not holder.isHidden() and not page.yolo_button.isHidden(), "")
    cfg.yoloAnnotation.value = prev
    # prev 与上一行同值时 setValue 不发信号，兜底刷一次显隐
    page._sync_yolo_button()


def _check_drawing(page, tmp: Path, ok) -> None:
    """② 手绘 → 存槽位 → 改类型 → 删框，整条链接线。"""
    image = _png(tmp / "0001.png")
    images = tmp / "images"
    images.mkdir(exist_ok=True)
    target = _png(images / "0001.png")
    target2 = _png(images / "0002.png")
    image.unlink(missing_ok=True)

    page.control.set_source(images)
    page.viewer.set_images([target, target2])
    from desktop.services.imposition import page_label

    labels = [page.viewer.strip.item(i).text()
              for i in range(page.viewer.strip.count())]
    ok("检测页缩略图标签复用 PDF 排版页码格式",
       labels == [page_label(0), page_label(1)], str(labels))
    label_item = page.viewer.strip.item(0)
    ok("检测页中文页码文字行按字体高度留足空间",
       label_item is not None
       and label_item.sizeHint().height()
       >= page.viewer.strip.ICON_SIZE.height()
       + page.viewer.strip.fontMetrics().height() + 8,
       f"height={label_item.sizeHint().height()}, "
       f"font={page.viewer.strip.fontMetrics().height()}")
    page._on_page_changed(0, str(target))
    ok("给了源之后操作界面显形", page.workspace_shown() is True)

    # --- 手绘一个框（走真实的 ImageView 事件链，而不是直接塞数据）---
    view = page.viewer.view
    from PySide6.QtCore import QEvent, QPointF, Qt
    from PySide6.QtGui import QMouseEvent, QPixmap

    from utils.box_geometry import is_full_content

    view.set_boxes_editable(True)
    view._pixmap = QPixmap(400, 320)
    view._image_size = view._image_size or __import__(
        "PySide6.QtCore", fromlist=["QSize"]
    ).QSize(W, H)

    def press(ix, iy):
        view.mousePressEvent(QMouseEvent(
            QEvent.Type.MouseButtonPress,
            QPointF(ix * view._scale_x + view._offset_x,
                    iy * view._scale_y + view._offset_y),
            Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier,
        ))

    def release(ix, iy):
        view.mouseReleaseEvent(QMouseEvent(
            QEvent.Type.MouseButtonRelease,
            QPointF(ix * view._scale_x + view._offset_x,
                    iy * view._scale_y + view._offset_y),
            Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier,
        ))

    press(*LEFT[:2])
    release(*LEFT[2:])
    ok("手绘一个框后存成半幅 2 槽（形态靠槽数编码）",
       page._boxes.get("0001") == [LEFT, None],
       str(page._boxes.get("0001")))
    ok("手绘后原点记为 manual（不被后续自动检测覆盖）",
       page._origins.get("0001") == "manual", str(page._origins.get("0001")))
    ok("有框了 → 两个导出按钮解禁",
       page.export_button.isEnabled() and page.annotated_button.isEnabled())
    ok("手绘后自动选中新画的框（可直接改类型）",
       page.viewer.selected_index() == 0, str(page.viewer.selected_index()))
    ok("选中态回填到类型控件（不递归触发切换）",
       page.box_kind.current() == "left", str(page.box_kind.current()))

    # --- 改类型：整幅 → 2 槽（按中心位置定左右）---
    page._on_box_kind_changed("full")
    ok("单框切成整幅 → 1 槽",
       page._boxes.get("0001") == [LEFT], str(page._boxes.get("0001")))
    ok("切成整幅后确实是整幅形态", is_full_content(page._boxes.get("0001")))
    page._on_box_kind_changed("left")
    ok("整幅切回半幅 → 2 槽（左半的框落左槽）",
       page._boxes.get("0001") == [LEFT, None], str(page._boxes.get("0001")))

    # --- 删框 → 空表，且删除按钮随后禁用 ---
    page.viewer.select_box(0)
    page._delete_selected_box()
    ok("删框后该页没有槽位了", not page._boxes.get("0001"),
       str(page._boxes.get("0001")))
    ok("删光后导出按钮回到禁用", not page.export_button.isEnabled())
    ok("删框后没有选中，类型控件三段都不高亮",
       page.box_kind.current() == "", str(page.box_kind.current()))

    # --- 没选中框时点类型 = 选中该类框（用户 2026-09-29 要求 6）---
    page._boxes["0001"] = [LEFT, RIGHT]
    page._apply_boxes(str(target))
    page.viewer.select_box(-1)
    page._on_box_kind_changed("right")
    ok("没选中时点「右框」→ 选中右侧那个框",
       page.viewer.selected_index() == 1, str(page.viewer.selected_index()))


def _check_mode_and_reuse(page, tmp: Path, ok, ctx) -> None:
    """② 识别方式与「自动使用上一个文本框标注」（与任务流程第二步同口径）。

    人工标注 = **不调 YOLO** ⇒ 执行按钮隐藏（详情页 ``_sync_detect_mode_ui``
    的单机版）；沿用上一页标注 = 上一页有真框 + 本页零框才整份带过来。
    """
    images = tmp / "images"
    page_a = images / "0001.png"
    page_b = images / "0002.png"
    # _apply_boxes 要按真实文件读原始尺寸（QImageReader），先落两张图
    if not page_b.is_file():
        _png(page_b)
    assert page_a.is_file(), "前置段落应已造出 0001.png"

    # ---- 自动识别（默认）：执行按钮显示 ----
    ok("默认是自动识别", page._detect_mode == "auto", str(page._detect_mode))
    ok("自动识别下执行按钮显示（走 YOLO 那条批量检测）",
       not page.control.run_button.isHidden(), "")

    # ---- 切人工标注：执行按钮隐藏、沿用勾选框出现 ----
    # ⚠️ 走**面板**的切换入口（真实用户链路）：面板先同步自己的显隐，再发
    #    mode_changed 让页面藏执行按钮。直接调页面处理器会绕过面板同步。
    # ⚠️ 真实点击的顺序：分段控件先更新 current、再发 current_changed。
    #    两步分开做（set_current 不发信号，_on_mode_changed 才是槽）。
    page.control.panel.mode.set_current("manual")
    page.control.panel._on_mode_changed("manual")
    ok("人工标注下执行按钮隐藏（完全不调 YOLO，同详情页口径）",
       page.control.run_button.isHidden(), "")
    ok("人工标注下「自动使用上一个文本框标注」勾选框出现",
       not page.control.panel.reuse_prev.isHidden(), "")
    ok("人工标注下中断按钮仍可用显隐（只是不执行检测）",
       not page.control.cancel_button.isHidden(), "")

    # ---- 沿用上一页标注：上一页有真框 + 本页零框 → 整份带过来 ----
    page._boxes["0001"] = [LEFT, RIGHT]
    page._origins["0001"] = "manual"
    page._boxes.pop("0002", None)
    page._last_page_key = "0001"
    page._on_page_changed(1, str(page_b))
    ok("上一页有真框 + 本页零框 → 框整份带过来",
       page._boxes.get("0002") == [LEFT, RIGHT], str(page._boxes.get("0002")))
    ok("带过来的框记 manual（后续自动检测不许覆盖）",
       page._origins.get("0002") == "manual", str(page._origins.get("0002")))

    # ---- 本页已画过 → 不覆盖 ----
    page._boxes["0002"] = [FULL]
    page._origins["0002"] = "manual"
    page._last_page_key = "0001"
    page._on_page_changed(1, str(page_b))
    ok("本页已有框 → 沿用不动它（不覆盖用户画过的框）",
       page._boxes.get("0002") == [FULL], str(page._boxes.get("0002")))

    # ---- 关掉沿用 → 不带 ----
    page._boxes.pop("0002", None)
    page._origins.pop("0002", None)
    page._reuse_prev = False
    page._last_page_key = "0001"
    page._on_page_changed(1, str(page_b))
    ok("取消勾选「沿用上一页」→ 本页保持零框",
       not page._boxes.get("0002"), str(page._boxes.get("0002")))
    page._reuse_prev = True

    # ---- 参照页是紧邻上一页：连切两页空页，第三页不该拿到第一页的框 ----
    page._boxes.pop("0002", None)
    page._boxes["0001"] = [LEFT, RIGHT]
    page._last_page_key = "0002"   # 模拟已经切过一张零框页
    page._on_page_changed(1, str(page_b))
    ok("参照页是紧邻上一页（连切空页不拿到更早页的框）",
       not page._boxes.get("0002"), str(page._boxes.get("0002")))

    # ---- 切回自动识别：执行按钮恢复、本页零框不再自动带框 ----
    page.control.panel.mode.set_current("auto")
    page.control.panel._on_mode_changed("auto")
    ok("切回自动识别 → 执行按钮恢复显示",
       not page.control.run_button.isHidden(), "")
    page._boxes.pop("0002", None)
    page._last_page_key = "0001"
    page._on_page_changed(1, str(page_b))
    ok("自动识别下切页不带框（沿用是人工标注专属行为）",
       not page._boxes.get("0002"), str(page._boxes.get("0002")))
    # 清掉测试期间留下的框，别污染后续段落
    page._boxes.pop("0002", None)
    page._origins.pop("0002", None)
    page._last_page_key = None


def _check_step_job_and_throttle(page, ok, ctx) -> None:
    """⑤ 执行内核复用共用循环 + 逐页事件不再每页全表重算（用户 2026-10-20）。

    两件事在**同一段**里钉，因为它们的交汇点就是 ``_on_step_event``：
    内核必须走 ``run_detect_pages``（与任务流程第二步同一份实现），
    而事件回填要能接住逐页结果、又**不能**每页触发一次 O(N²) 的整本书重算。
    """
    from desktop.steps.kernel import CallableJob
    from tests.selftests._context import pump

    app = ctx.app

    # ---- 5a. 注入的 job 是"共用逐页循环"那份 ----
    job = page.step_job()
    ok("step_job() 返回可调用 job（覆盖 StepControl 默认命令 job）",
       callable(job), str(job))
    ok("步进控件用的是注入的 CallableJob（不是 job_for 的命令 job）",
       isinstance(page.control.kernel._job, CallableJob),
       str(type(page.control.kernel._job)))

    # ---- 5b. 逐页事件不每页全表重算（用户 2026-10-20：1000 页时 O(N²)）----
    seen: list[tuple[str, str]] = []
    real_event = page._on_step_event

    def _spy(name: str, payload) -> None:
        seen.append((name, str((payload or {}).get("image", ""))))
        real_event(name, payload)

    page._on_step_event = _spy                       # type: ignore[method-assign]

    layout_calls: list[int] = []
    real_layout = page._refresh_book_layout

    def _count_layout() -> None:
        layout_calls.append(1)
        real_layout()

    page._refresh_book_layout = _count_layout      # type: ignore[method-assign]
    try:
        # 直接喂 100 个事件（模拟逐页结果回来）：每次只标脏 + 起 300ms 节流
        for i in range(100):
            page._on_step_event(
                "page_boxes", {"image": f"loop{i:03d}", "left": [0, 0, 10, 10],
                               "right": None, "full": None}
            )
        ok("100 页结果全部被接住（逐页事件不丢）",
           len([1 for n, _i in seen if n == "page_boxes"]) == 100, str(len(seen)))
        ok("100 次逐页事件期间一次都没重算（全部攒着等节流到期）",
           not layout_calls, str(len(layout_calls)))
        ok("期间脏标记已置起、定时器在跑",
           page._layout_dirty and page._layout_timer.isActive(), "")

        pump(app, times=8, interval=0.05)
        ok("节流到期后**一次**重算整本书形态（O(N²) 被压成 O(N)）",
           len(layout_calls) == 1 and not page._layout_dirty,
           f"重算 {len(layout_calls)} 次")
    finally:
        page._on_step_event = real_event             # type: ignore[method-assign]
        page._refresh_book_layout = real_layout      # type: ignore[method-assign]
        for i in range(100):
            page._boxes.pop(f"loop{i:03d}", None)
            page._origins.pop(f"loop{i:03d}", None)

    # ---- 5c. 收尾：立即重算这条路仍在（换源/检测收尾用它）----
    page._mark_layout_dirty()
    page._refresh_layout_now()
    ok("_refresh_layout_now 停掉节流并立即算（错一拍就是错的时刻用）",
       not page._layout_dirty and not page._layout_timer.isActive(), "")

    # ---- 5d. 内核确实挂在共用逐页循环上（源码级守卫，防再次各写一份）----
    import inspect

    src = inspect.getsource(type(page)._run_detect_job)
    ok("执行内核调用 run_detect_pages（与任务流程第二步同一份实现）",
       "run_detect_pages(" in src, src[:0] or "没找到调用")


def _check_export_annotated(page, tmp: Path, QFileDialog, ok, ctx) -> None:
    """③ 导出标注图：先选目录 → 目录非空才问覆盖 → 真的写出 PNG。"""
    from desktop.services.detect_export import annotated_name

    # 一个框都没有 → 不该进入选目录流程
    asked: list = []
    original = QFileDialog.getExistingDirectory
    QFileDialog.getExistingDirectory = staticmethod(
        lambda *a, **k: (asked.append(a[1]), "")[1]
    )
    try:
        page._boxes.clear()
        page._sync_export_buttons()
        page.export_annotated_images()
        ok("没有框时不弹目录选择（先在界面上说清楚）", asked == [], str(asked))
        ok("没有框时标注图按钮是禁用的",
           page.annotated_button.isEnabled() is False)
    finally:
        QFileDialog.getExistingDirectory = original

    # 造一页带框的图，导出到一个**还不存在**的目录 → 不问覆盖，直接写
    images = tmp / "images"
    source = _png(images / "0001.png")
    page._boxes["0001"] = [LEFT, RIGHT]
    page._origins["0001"] = "auto"
    out_dir = tmp / "annotated_new"

    asked.clear()
    QFileDialog.getExistingDirectory = staticmethod(
        lambda *a, **k: (asked.append(a[1]), str(out_dir))[1]
    )
    confirmed: list = []

    class _Box:
        """替掉 qfluentwidgets.MessageBox：记录一次确认。"""

        def __init__(self, title, content, parent=None):
            confirmed.append((title, content))
            self.yesButton = self
            self.cancelButton = self

        def setText(self, _text):
            pass

        def exec(self):
            return True

    import qfluentwidgets

    original_box = qfluentwidgets.MessageBox
    try:
        qfluentwidgets.MessageBox = _Box
        page.export_annotated_images()
        # 等导出线程收尾
        from tests.selftests._context import wait_until

        done = wait_until(ctx.app, lambda: not page._export_kernel.busy(), timeout=60)
        ok("导出线程正常结束", done, "线程仍在跑")
        ok("目录不存在 → 不问覆盖", confirmed == [], str(confirmed))
        ok("确实弹过目录选择（用户要求「导出的时候提示选择输出目录」）",
           len(asked) == 1, str(asked))
        expected = out_dir / annotated_name(source)
        ok("标注图写出来了", expected.is_file(), str(expected))
        ok("标注图非空（真的画了框）",
           expected.is_file() and expected.stat().st_size > 0)
    finally:
        qfluentwidgets.MessageBox = original_box

    # 目录**已存在且非空** → 必须问一次覆盖
    asked.clear()
    confirmed.clear()
    QFileDialog.getExistingDirectory = staticmethod(
        lambda *a, **k: (asked.append(a[1]), str(out_dir))[1]
    )
    try:
        qfluentwidgets.MessageBox = _Box
        page.export_annotated_images()
        from tests.selftests._context import wait_until

        wait_until(ctx.app, lambda: not page._export_kernel.busy(), timeout=60)
        ok("目录已存在且非空 → 问是否覆盖", len(confirmed) == 1, str(confirmed))
        ok("覆盖确认写清了「覆盖」二字",
           confirmed and "覆盖" in confirmed[0][0], str(confirmed))
    finally:
        qfluentwidgets.MessageBox = original_box
        QFileDialog.getExistingDirectory = original

    # 取消覆盖 → 一个文件都不该动
    asked.clear()
    before = sorted(p.name for p in out_dir.iterdir())
    stamp = (out_dir / annotated_name(source)).stat().st_mtime_ns

    class _CancelBox(_Box):
        def exec(self):
            return False

    QFileDialog.getExistingDirectory = staticmethod(
        lambda *a, **k: (asked.append(a[1]), str(out_dir))[1]
    )
    try:
        qfluentwidgets.MessageBox = _CancelBox
        page.export_annotated_images()
        ok("取消覆盖 → 不启动导出（也不弹第二次目录选择）",
           len(asked) == 1, str(asked))
        ok("取消覆盖 → 目录内容未变",
           sorted(p.name for p in out_dir.iterdir()) == before)
        ok("取消覆盖 → 没有覆写已有标注图",
           (out_dir / annotated_name(source)).stat().st_mtime_ns == stamp)
    finally:
        qfluentwidgets.MessageBox = original_box
        QFileDialog.getExistingDirectory = original


def _check_export_json(page, tmp: Path, ok) -> None:
    """④ 坐标 JSON 仍按任务流程那套格式写（与 boxes.json 逐字段一致）。"""
    import json

    out_dir = tmp / "json_out"
    page.control.set_output(out_dir)
    page._boxes.clear()
    page._boxes["0001"] = [LEFT, RIGHT]
    page._origins["0001"] = "manual"
    page.export_boxes()
    target = out_dir / "boxes.json"
    ok("坐标 JSON 写到输出目录", target.is_file(), str(target))
    if target.is_file():
        data = json.loads(target.read_text(encoding="utf-8"))
        entry = data.get("0001") or {}
        ok("JSON 顶层键是页名去后缀", "0001" in data, str(list(data)))
        ok("字段是 boxes/origin/updated_at（与任务流程一致）",
           set(entry) == {"boxes", "origin", "updated_at"}, str(list(entry)))
        ok("boxes 存的是槽位（保留 None 占位）",
           entry.get("boxes") == [LEFT, RIGHT], str(entry.get("boxes")))
        ok("origin 记为 manual", entry.get("origin") == "manual",
           str(entry.get("origin")))


__all__ = ["NAME", "DEPENDS", "TITLE", "run"]
