# -*- coding: utf-8 -*-
"""第二步人工干预自测：**框的类型是框自己的属性**，不随"还剩几个框"变化。

用户 2026-09-29 给的 6 条规则，逐条守：

1. 删掉其中一个框，**不改变其他框的类型**（类型按槽位存，不是按元素个数推的）；
2. 自己画的框按**中心位置**判左/右，移动后动态重算（拖过中线即换边）；
3. 用户显式选了「整幅」后，无论怎么移动/缩放都还是整幅；
4. 整幅**只能有一个框**：想再设一个 → 弹提示（对话框里可直接删除其他框）；
5. 整幅与左右半幅**互斥**：设整幅时若还有其他框 → 同一条提示；
6. 点类型按钮＝切换选中框的类型；没选中框时＝选中该类型的框。

全部是纯规则断言：不需要 YOLO，也不需要 worker 子进程（可在无界面环境跑）。
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, cast

from PySide6.QtCore import QObject, Signal

from desktop.pages.taskdetail.detect import DetectMixin

NAME = "detect_edit"
DEPENDS: list[str] = []
TITLE = "第二步人工干预（框类型）"


class _StoreStub:
    """最小 boxes.json：只保留宿主用到的几个方法。

    ⚠️ 按节点隔离的参数（``node_id`` / ``primary_id``）在这里被**吞掉**：本模块
    只服务"框类型规则"，不模拟多节点——那条契约由 ``multi_node`` 模块守
    （它跑真实 store，逐条验落点与读写互不串味）。替身一旦假装支持节点，
    它就变成了第二份实现，反而更容易漂移。
    """

    def __init__(self):
        self.data: dict = {}
        #: 人工指定的左右 ``{image_key: "left"|"right"}``（真实 store 存在
        #: boxes.json 的 ``side`` 字段）。⚠️ 这里**必须真支持**：上屏时
        #  ``_apply_boxes`` 要读它决定标签与面板高亮，缺了就看不出
        #  "第一次点击到底有没有生效"（用户 2026-10-17 报的两次点击问题）。
        self.sides: dict = {}

    def set_box_side_override(self, task_id, image_key, side, **_kw):
        if side in ("left", "right"):
            self.sides[image_key] = side
        else:
            self.sides.pop(image_key, None)

    def box_side_at(self, path, image_key):
        return self.sides.get(image_key)

    def boxes_path(self, task_id, **_kw):
        return Path(f"/t/{task_id}/boxes.json")

    def save_detect_boxes(self, task_id, image_key, boxes, origin="auto", **_kw):
        self.data[image_key] = {
            "boxes": [list(b) if b else None for b in boxes], "origin": origin,
        }

    def boxes_entry_at(self, path, image_key):
        entry = self.data.get(image_key)
        return (entry["boxes"], entry["origin"]) if entry else None

    def boxes_all_at(self, path):
        return {
            key: (entry["boxes"], entry["origin"])
            for key, entry in self.data.items()
        }

    def detect_boxes_entry(self, task_id, image_key):
        return self.boxes_entry_at(None, image_key)

    def detect_boxes_all(self, task_id):
        return self.boxes_all_at(None)


class _LabelStub:
    def __init__(self):
        self._text = ""

    def setText(self, text):
        self._text = text

    def text(self):
        return self._text


class _StripStub:
    """缩略图条的最小替身：统计明细点页码时宿主只用到 count/setCurrentRow。"""

    def __init__(self, rows: int = 4):
        self._rows = rows
        self.row = -1

    def count(self):
        return self._rows

    def setCurrentRow(self, row):  # noqa: N802 - Qt 命名
        self.row = int(row)


class _ViewerStub(QObject):
    """只实现宿主用到的方法，内部用**真实的 ImageView**（规则同源）。

    与真实 `ImageViewerWidget` 一样把 `selection_changed` 转发出来，
    这样"选中态变化 → 宿主回填面板"这条链在自测里也是真的走了一遍。
    """

    selection_changed = Signal(int)

    def __init__(self):
        super().__init__()
        from desktop.components.viewers.image_view import ImageView

        self.view = ImageView()
        self.view.selection_changed.connect(self.selection_changed.emit)
        self.info_label = _LabelStub()
        self.path = ""
        self.reference = None
        self.strip = _StripStub()

    def apply_boxes(self, boxes, size, info_text="", full=False, selected=-1):
        self.view.set_boxes(boxes, size, full=full, selected=selected)
        self.info_label.setText(info_text)

    def set_reference_boxes(self, boxes):
        self.reference = boxes

    def current_path(self):
        return self.path

    def box_full_mode(self):
        return self.view.full_mode

    def box_kinds(self):
        return self.view.box_kinds()

    def set_side_override(self, side, rerender=True):
        """把「用户指定的左/右」转给真实 ImageView（真实控件有这个 API）。

        ⚠️ 缺了它，``_apply_boxes`` 的 ``getattr`` 兜底会静默跳过 ⇒ 面板高亮
        永远按位置算，看不出"第一次点击到底生效没有"（用户 2026-10-17 报）。
        """
        self.view.set_side_override(side, rerender=rerender)

    def single_column(self):
        return self.view.single_column()

    def selected_index(self):
        return self.view.selected_index()

    def select_box(self, index):
        self.view.select_box(index)


class _PanelStub:
    def __init__(self):
        self.selection = None

    def set_box_selection(self, index, kind):
        self.selection = (index, kind)


class _StackStub:
    def __init__(self, panel):
        self._panel = panel

    def widget(self, _index):
        return self._panel


class _Host(DetectMixin):
    """把 DetectMixin 挂到一个最小宿主上（真实页面里这些由 page.py 提供）。"""

    def __init__(self, path: str, size: tuple[int, int], pages: int = 4):
        from desktop.components.detect_stats import DetectStatsWidget

        self.task_id = "t1"
        # 这些桩的属性类型与宿主声明不一致，用 setattr 绕过类级注解
        setattr(self, "store", _StoreStub())
        self.detect_cache: dict = {}
        setattr(self, "detect_viewer", _ViewerStub())
        setattr(self.detect_viewer, "path", path)
        setattr(self.detect_viewer, "strip", _StripStub(pages))
        # 与 view.py 的 _wire_detect_panel 同款接线：选中态变化回填面板
        self.detect_viewer.selection_changed.connect(self._on_box_selection_changed)
        self.control_stack = _StackStub(_PanelStub())
        self._panel = self.control_stack.widget(0)
        self.detect_stats = DetectStatsWidget()
        self._pages = [Path(f"/t/{i:04d}.png") for i in range(1, pages + 1)]
        self._size = size
        self.toasts: list = []

    # ---- 宿主回调/属性（真实页面里各自另有一份实现）----
    def panel_host_of_step(self, step: str):
        """取"某一步的面板"（真实页面在 ``page.py``；DetectMixin 只认这个入口）。

        ⚠️ DetectMixin 里**不再**出现 ``control_stack.widget(1|2)``：那是静态
        步骤表的下标，自定义流程下会读错面板、还会在流程里没有那一步时把
        面板构造出来。这个替身保留一个恒定返回的面板即可。
        """
        return getattr(self, "_panel", None)

    # ---- 节点寻址（B 方案，真实页面在 page.py 提供）----
    # 替身恒"没有节点"，于是所有按节点隔离的读写都落回**主节点那份旧路径**
    # （boxes.json），与改造前逐字节一致——本模块测的是框类型规则，不是多节点。
    def current_node(self):
        return None

    def node_of_stage(self, _stage):
        return None

    def _node_scope(self, _node_id=None):
        return {"node_id": None, "primary_id": None}

    def _size_node_for(self, _path_text):
        return None

    def _image_size_for(self, _path_text):
        return self._size

    def _manifest_paths(self):
        return list(self._pages)

    def _toast(self, kind, title, content):
        self.toasts.append((kind, title, content))

    def _refresh_reference_boxes(self):
        pass

    def _refresh_stats_now(self):
        """真实页面由 runner 提供（立即重算右侧统计）；替身什么都不用做。"""

    def window(self):
        return None

    def entry(self, key: str = "0001"):
        got = self.store.detect_boxes_entry("t1", key)
        return got[0] if got else None


def _dialog_stub(calls: dict):
    """替掉 qfluentwidgets.Dialog：记录标题/正文，按 calls["answer"] 返回。"""

    class _Btn:
        def setText(self, _text):
            pass

    class _Dialog:
        def __init__(self, title, text, parent=None):
            calls["title"] = title
            calls["text"] = text
            self.yesButton = _Btn()
            self.cancelButton = _Btn()

        def exec(self):
            return bool(calls.get("answer", False))

    return _Dialog


def _press(widget, point=(5, 5)) -> None:
    """在控件某点按下左键：落在框外 = 手绘新框，落在框内 = 选中。"""
    from PySide6.QtCore import QEvent, QPointF, Qt
    from PySide6.QtGui import QMouseEvent, QPixmap

    widget._boxes_editable = True
    widget._pixmap = QPixmap(2, 2)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress, QPointF(*point),
        Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier,
    )
    widget.mousePressEvent(event)


def _press_image(widget, ix: float, iy: float) -> None:
    """按控件**当前**的图片↔控件映射，点在图片坐标 (ix, iy) 上。"""
    _press(
        widget,
        (ix * widget._scale_x + widget._offset_x,
         iy * widget._scale_y + widget._offset_y),
    )


def _drag_new(widget, x1: float, y1: float, x2: float, y2: float) -> None:
    """在**图片坐标**里从 (x1, y1) 拖到 (x2, y2)，完整走一遍手绘新框的
    press → move → release（松手那一刻才判定"要不要这个框"）。"""
    from PySide6.QtCore import QEvent, QPointF, Qt
    from PySide6.QtGui import QMouseEvent, QPixmap

    def _pt(ix: float, iy: float) -> QPointF:
        return QPointF(
            ix * widget._scale_x + widget._offset_x,
            iy * widget._scale_y + widget._offset_y,
        )

    widget._boxes_editable = True
    # press 分支要求"有图"（真实界面里图一定在），否则连 new 都进不去
    widget._pixmap = QPixmap(2, 2)
    # ⚠️ 先把图片↔控件映射算稳定再取坐标：press 里还会 `_rerender()` 一次，
    #    若映射在 press 前后不同，"拖到的位置"与"按下时的起点"就不在同一坐标系里
    #    （实测会画出一个起点/终点都被换算错位的框）。
    widget._rerender()
    start, end = _pt(x1, y1), _pt(x2, y2)
    widget.mousePressEvent(QMouseEvent(
        QEvent.Type.MouseButtonPress, start,
        Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier,
    ))
    # 拖拽中间帧：验证橡皮筋（ghost）跟着走、不炸
    widget.mouseMoveEvent(QMouseEvent(
        QEvent.Type.MouseMove, end,
        Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier,
    ))
    widget.mouseReleaseEvent(QMouseEvent(
        QEvent.Type.MouseButtonRelease, end,
        Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
    ))


def run(ctx) -> None:  # noqa: ARG001 - 本模块自带夹具，不用共享 ctx
    from PySide6.QtCore import QSize

    from tests.selftests._context import ok

    from desktop.components.viewers.image_view import ImageView, box_styles
    from utils.box_geometry import half_sides, half_slots

    W, H = 1000, 800
    LEFT = [40, 100, 460, 700]
    RIGHT = [540, 100, 960, 700]
    FULL = [20, 40, 980, 760]
    SIZE = (W, H)

    # ---- 规则 2：半幅的左右由**中心位置**决定（与大小无关） ----
    ok("单框在左半 → 左框", half_sides([LEFT], SIZE) == ["left"])
    ok("单框在右半 → 右框", half_sides([RIGHT], SIZE) == ["right"])
    ok("单框横跨整幅仍按**中心**判（不看框宽）",
       half_sides([[0, 0, 999, 10]], SIZE) == ["left"])
    ok("两个框按中心排序：靠左的归左、另一个归右",
       half_sides([RIGHT, LEFT], SIZE) == ["right", "left"])

    # ---- 槽位：半幅**恒 2 槽**（形态与"还剩几个框"无关）----
    ok("半幅漏检一侧仍写回 2 槽（右侧）",
       half_slots([RIGHT], SIZE) == [None, RIGHT], str(half_slots([RIGHT], SIZE)))
    ok("半幅两框 → [左, 右]，顺序被整理",
       half_slots([RIGHT, LEFT], SIZE) == [LEFT, RIGHT])

    # ---- 规则 3：整幅是显式类型，不受位置/大小影响 ----
    names, colors = box_styles([FULL], SIZE, full=True)
    ok("整幅页的框命名「整幅」", names == ["整幅"], str(names))
    ok("整幅页的框用专用色（靛蓝 #4F46E5）",
       colors[0].name().lower() == "#4f46e5", colors[0].name())
    ok("整幅不按中心判左右（哪怕框只在左半）",
       box_styles([LEFT], SIZE, full=True)[0] == ["整幅"])

    # ---- 规则 2（控件侧）：拖过中线**立刻**换边 ----
    view = ImageView()
    view.set_boxes([LEFT], QSize(W, H), full=False)
    ok("框在左半 → 「左框」", view.box_kinds() == ["left"])
    view._boxes[0] = list(RIGHT)  # 等价于把它拖到右半
    ok("拖过中线后立刻变成「右框」（不必等宿主回写）",
       view.box_kinds() == ["right"], str(view.box_kinds()))

    # ---- 规则 4：整幅页只允许一个框；框满后点空白/框外静默（2026-12-28） ----
    full_view = ImageView()
    full_view.set_boxes([FULL], QSize(W, H), full=True)
    edits_full: list = []
    full_view.boxes_edited.connect(edits_full.append)
    ok("整幅页的框数上限为 1", full_view.max_boxes == 1, str(full_view.max_boxes))
    full_view.select_box(0)
    _press(full_view)
    ok("整幅页框满后点空白：不新增、不提交，静默取消选中（不再弹上限提示）",
       full_view._boxes == [FULL] and not edits_full
       and full_view.selected_index() == -1,
       f"boxes={full_view._boxes} edits={edits_full}")
    full_view.select_box(0)
    _press(full_view, point=(-20, -20))
    ok("整幅页框满后点图片外空白：同样静默（不新增、不报错）",
       full_view._boxes == [FULL] and not edits_full
       and full_view.selected_index() == -1,
       f"boxes={full_view._boxes} sel={full_view.selected_index()}")
    half_view = ImageView()
    half_view.set_boxes([LEFT, RIGHT], QSize(W, H), full=False)
    edits_half: list = []
    half_view.boxes_edited.connect(edits_half.append)
    ok("半幅页的框数上限为 2", half_view.max_boxes == 2)
    half_view.select_box(0)
    _press(half_view)
    ok("半幅页框满后点空白：不新增、不提交，静默取消选中（不再弹上限提示）",
       half_view._boxes == [LEFT, RIGHT] and not edits_half
       and half_view.selected_index() == -1,
       f"boxes={half_view._boxes} edits={edits_half}")
    _press_image(half_view, 100, 200)
    ok("点在已有框上仍会选中它", half_view.selected_index() == 0,
       str(half_view.selected_index()))

    # ---- 图片外空白拖动不算画框：不新增、不提示「太小」 ----
    outside = ImageView()
    outside.set_boxes([], QSize(W, H), full=False)
    outside_edits: list = []
    outside_tiny: list = []
    outside.boxes_edited.connect(outside_edits.append)
    outside.box_too_small.connect(outside_tiny.append)
    _drag_new(outside, -120, 80, -20, 300)
    ok("图片外空白拖动：不画框、不提交、不弹「太小」提示",
       outside._boxes == [] and not outside_edits and not outside_tiny,
       f"boxes={outside._boxes} edits={outside_edits} tiny={outside_tiny}")
    _drag_new(outside, -120, 80, 600, 600)   # 起点在图片外、拖动跨进图片也不算
    ok("从图片外起拖跨进图片：仍不算画框",
       outside._boxes == [] and not outside_edits and not outside_tiny,
       f"boxes={outside._boxes}")

    # ---- 手绘的框**太小就不生效**，并即时提示 ----
    # 判据是用户 2026-11-16 第二次定稿：宽 < 页宽×20% 或 < 100px、高 < 页高×20%
    # 或 < 100px，**满足一个就丢**。1000×800 页 → 至少 200×160。
    # ⚠️ 这条规则会把竖排窄列（150×700）也拦掉——用户明确要的（他的版框
    # 语义是"半栏/整栏大块"，第一稿"面积 0.15%"已被他推翻）。
    from utils.box_geometry import (
        MIN_BOX_SIDE_PX, MIN_BOX_SIDE_RATIO, box_too_small, min_box_sides,
    )

    ok("合格线 = max(页宽×20%, 100px) / max(页高×20%, 100px)（1000×800 → 200×160）",
       min_box_sides((1000, 800)) == (200, 160), str(min_box_sides((1000, 800))))
    ok("比例太松时 100px 兜底（400×300 页 → 100×100）",
       min_box_sides((400, 300)) == (100, 100), str(min_box_sides((400, 300))))
    ok("20×20 的框判「太小」", box_too_small([10, 10, 30, 30], (1000, 800)) is True)
    ok("60×60 的框判「太小」（高 60 < 160）",
       box_too_small([10, 10, 70, 70], (1000, 800)) is True)
    ok("300×200 的框不算太小（=合格线）",
       box_too_small([10, 10, 310, 210], (1000, 800)) is False)
    ok("窄而高的框（150×700）也拦（用户 2026-11-16 第二稿明确要拦）",
       box_too_small([10, 10, 160, 710], (1000, 800)) is True)
    ok("小页上 100px 绝对下限起作用（90 宽 < 100）",
       box_too_small([10, 10, 100, 150], (400, 300)) is True)
    ok("拿不到图幅尺寸时不拦（没有判据就不误杀）",
       box_too_small([10, 10, 30, 30], None) is False)

    mini = ImageView()
    mini.set_boxes([], QSize(W, H), full=False)
    tiny: list = []
    edits: list = []
    mini.box_too_small.connect(tiny.append)
    mini.boxes_edited.connect(edits.append)
    _drag_new(mini, 100, 100, 120, 120)          # 20×20：太小
    ok("画 20×20 的框：不入库", mini._boxes == [], str(mini._boxes))
    ok("画 20×20 的框：不提交（boxes_edited 不发，宿主不会存盘）",
       not edits, str(edits))
    min_w, min_h = min_box_sides((W, H))
    ok("画 20×20 的框：即时提示一句「太小」+ 本页最小尺寸（不啰嗦）",
       bool(tiny and tiny[0] == f"太小没有生效（本页至少 {min_w}×{min_h} 像素）"),
       str(tiny))
    _drag_new(mini, 200, 200, 520, 420)          # 320×220：两条都过线
    ok("画 320×220 的框：生效、被选中、并且提交了",
       mini._boxes == [[200, 200, 520, 420]] and mini.selected_index() == 0
       and len(edits) == 1, f"{mini._boxes} / {len(edits)}")
    ok("生效的那个框不会再报「太小」", len(tiny) == 1, str(tiny))

    # 只点一下（0×0 / 手抖 1~2px）→ 不算画框：静默忽略，不能提示「太小」
    # （用户 2026-11-22：「在页面点击一下，提示框太小，但是此时是 0x0 不应该提示，
    #   因为没有画框」）。
    clicks: list = []
    mini.box_too_small.connect(clicks.append)
    _drag_new(mini, 600, 500, 600, 500)
    ok("点一下（0×0）：不提示「太小」", not clicks, str(clicks))
    ok("点一下（0×0）：不入库，原框不受影响",
       mini._boxes == [[200, 200, 520, 420]], str(mini._boxes))
    _drag_new(mini, 600, 500, 602, 502)
    ok("手抖 2×2：同样当作没画框", not clicks, str(clicks))
    _drag_new(mini, 600, 500, 604, 504)
    ok("拖出 4×4：仍按「太小」提示（真画了框只是太小）",
       len(clicks) == 1 and mini._boxes == [[200, 200, 520, 420]], str(clicks))
    ok("判据常量没被人动过（20% / 100px）",
       MIN_BOX_SIDE_RATIO == 0.20 and MIN_BOX_SIDE_PX == 100,
       f"{MIN_BOX_SIDE_RATIO} / {MIN_BOX_SIDE_PX}")

    # ================= 宿主侧：入库形态与类型切换 =================
    host = _Host("/t/0001.png", SIZE)
    KEY = cast(Any, host.detect_viewer).path

    # 宿主收到「太小」→ 标题必须说清是「画框太小」（不串成其它提示）
    host.toasts.clear()
    host._on_box_too_small("太小没有生效（本页至少 200×160 像素）")
    ok("宿主收到「太小」→ 弹「画框太小」提示（标题不串到框数上限）",
       bool(host.toasts and host.toasts[-1][1] == "画框太小"),
       str(host.toasts))

    # 规则 1：删掉一个框，另一个框的类型不变
    host._store_slots(KEY, [LEFT, RIGHT], "manual")
    host.detect_viewer.select_box(0)
    host._delete_selected_box()
    ok("规则1：删掉左框后仍是半幅 2 槽，剩下的还是「右框」",
       host.entry() == [None, RIGHT]
       and host.detect_viewer.box_kinds() == ["right"], str(host.entry()))
    ok("规则1：删除不会把页面形态变成整幅",
       host.detect_viewer.box_full_mode() is False)

    # 规则 1/3：删光后重画 —— 按中心定左右，**不是**整幅（用户报的 bug）
    host._save_manual_boxes(KEY, [])
    host._save_manual_boxes(KEY, [LEFT])
    ok("删光后重画的第一个框是「左框」而不是「整幅」",
       host.entry() == [LEFT, None]
       and host.detect_viewer.box_kinds() == ["left"], str(host.entry()))
    host._save_manual_boxes(KEY, [RIGHT])
    ok("画在右半 → 「右框」", host.entry() == [None, RIGHT], str(host.entry()))

    # 规则 3：显式选「整幅」之后，移动/缩放都还是整幅
    host._save_manual_boxes(KEY, [FULL])
    host.detect_viewer.select_box(0)
    host._set_selected_box_kind("full")
    ok("单框页切「整幅」→ 1 槽 + 视图进入整幅模式",
       host.entry() == [FULL] and host.detect_viewer.box_full_mode() is True,
       str(host.entry()))
    moved = [[FULL[0] + 12, FULL[1] + 8, FULL[2] - 12, FULL[3] - 8]]
    host._save_manual_boxes(KEY, moved)
    ok("规则3：整幅框移动/缩放后仍然是「整幅」",
       host.entry() == moved and host.detect_viewer.box_kinds() == ["full"],
       str(host.entry()))

    # 规则 4/5：设整幅时若还有其他框 → 弹提示、可删除；取消则原样不动
    # 先切回半幅：整幅页在界面上根本画不出第二个框（max_boxes=1，见规则 4）
    host.detect_viewer.select_box(0)
    host._set_selected_box_kind("left")
    host._save_manual_boxes(KEY, [LEFT, RIGHT])
    ok("准备：半幅两框（整幅页画不出第二个框，只能从半幅切入）",
       host.entry() == [LEFT, RIGHT], str(host.entry()))
    host.detect_viewer.select_box(0)
    import qfluentwidgets

    calls: dict = {}
    original = qfluentwidgets.Dialog
    qfluentwidgets.Dialog = _dialog_stub(calls)
    try:
        calls["answer"] = False
        host._set_selected_box_kind("full")
        ok("规则5：还有别的框时设整幅 → 弹提示并写清其他框的类型",
           "整幅" in calls.get("title", "") and "「右框」" in calls.get("text", ""),
           str(calls))
        ok("规则5：用户取消 → 框原样不动（不静默删框）",
           host.entry() == [LEFT, RIGHT], str(host.entry()))
        calls["answer"] = True
        host.detect_viewer.select_box(0)
        host._set_selected_box_kind("full")
        ok("规则4/5：确认后只留当前框并设为整幅",
           host.entry() == [LEFT] and host.detect_viewer.box_full_mode() is True,
           str(host.entry()))
    finally:
        qfluentwidgets.Dialog = original

    # 规则 6：没选中框时点类型 = 选中该类型的框（并回填面板高亮）
    host._save_manual_boxes(KEY, [LEFT, RIGHT])
    host.detect_viewer.select_box(-1)
    host._set_selected_box_kind("right")
    ok("规则6：没选中框时点「右框」→ 选中右侧那个框",
       host.detect_viewer.selected_index() == 1,
       str(host.detect_viewer.selected_index()))
    ok("规则6：面板回填选中框的类型",
       host.control_stack.widget(1).selection == (1, "right"),
       str(host.control_stack.widget(1).selection))

    # 规则 6：页内没有该类型 → 只提示，不动任何框
    host._save_manual_boxes(KEY, [LEFT])
    host.detect_viewer.select_box(-1)
    host.toasts.clear()
    before = host.entry()
    host._set_selected_box_kind("full")
    ok("规则6：页内没有「整幅」框时点击 → 只提示、不改数据",
       bool(host.toasts and host.entry() == before), f"{host.toasts} / {host.entry()}")

    # 规则 6：点当前已经是的类型 → 幂等（不弹互斥框）
    host._save_manual_boxes(KEY, [LEFT, RIGHT])
    host.detect_viewer.select_box(0)
    host.toasts.clear()
    host._set_selected_box_kind("left")
    ok("规则6：点当前已是的类型 → 无变化、无提示",
       host.entry() == [LEFT, RIGHT] and not host.toasts, f"{host.toasts}")

    # 规则 2/6：半幅里点**另一侧** → 左右由位置决定，因此不写数据；
    # ⚠️ 也不再弹提示（用户 2026-10-17：指定左/右/半幅都不需要提示）——
    # 面板高亮已经显示真实类型，拖动跨过中线自然会换边。
    host.toasts.clear()
    host._set_selected_box_kind("right")
    ok("规则6：半幅里点另一侧 → 不弹提示（静默忽略）",
       not host.toasts, str(host.toasts))
    ok("规则6：点另一侧不修改框坐标", host.entry() == [LEFT, RIGHT], str(host.entry()))

    # 规则 6：整幅 → 半幅（切回来）
    host._save_manual_boxes(KEY, [LEFT])
    host.detect_viewer.select_box(0)
    host._set_selected_box_kind("full")     # 单框 → 直接切成整幅
    ok("准备：单框已切为整幅", host.detect_viewer.box_full_mode() is True)
    host._set_selected_box_kind("left")     # 整幅 → 半幅
    ok("规则6：从整幅切回半幅 → 2 槽、不再按整幅输出",
       host.entry() == [LEFT, None] and host.detect_viewer.box_full_mode() is False,
       str(host.entry()))

    # ---- 一次点击就要生效：side 必须**先写**、再上屏 ----
    # 用户 2026-10-17 报「第一下只把按钮点亮，等一小会点第二下才切换（有时还不成）」。
    # 旧实现先 `_store_slots`（内部 `_apply_boxes` 要读 side 决定标签/高亮）、
    # 后 `_write_side_override` ⇒ 第一次上屏读到的是**旧 side**，界面不动；
    # 第二次点击才读到上一次写进去的值。所以这里直接断言"一次就到位"。
    # ⚠️ 样本要让**位置判定与用户指定相反**，否则"按位置"恰好给出期望值，
    #    顺序 bug 会被掩盖（左半边的框指定成 right，按位置是 left）。
    LEFTISH = [80, 100, 480, 1300]
    host.detect_cache[KEY] = [LEFTISH]
    host.box_commit(KEY, [None, LEFTISH], select_box=LEFTISH, side="right")
    ok("一次 box_commit 就上屏成指定侧（位置与指定相反也算数）",
       host.detect_viewer.box_kinds() == ["right"],
       str(host.detect_viewer.box_kinds()))
    host.box_commit(KEY, [LEFTISH, None], select_box=LEFTISH, side="left")
    ok("同一页一次切到另一侧也立刻生效（标签与槽位同一次到位）",
       host.detect_viewer.box_kinds() == ["left"],
       str(host.detect_viewer.box_kinds()))

    # ---- 整页模式已随 area 一起移除（2026-10-22）：不再有整页兜底框 ----
