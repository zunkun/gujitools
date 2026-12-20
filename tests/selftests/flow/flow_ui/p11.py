# -*- coding: utf-8 -*-
"""20. 画布滚动与元素移动（2026-12-20）

用户报障：「创建任务 bpmn 流程图编辑，如果超出范围，无法通过滚轮查看」。
这一章钉住三件事：

- 滚轮在画布上**必须能滚动外层容器**（纵向优先，纵向滚不动改横向）；
- 拖动节点时其他节点**不许跟着漂**（画布原点固定，不随包围盒重算）；
- 图变小（删除节点）后画布**要缩回去**，不留一大块空白。
"""

from __future__ import annotations

from typing import Any

from PySide6.QtCore import QPoint, QPointF, Qt
from PySide6.QtGui import QWheelEvent
from PySide6.QtWidgets import QApplication, QFrame, QScrollArea, QWidget
from PySide6.QtWidgets import QVBoxLayout


def _wheel(dy: int = -120, dx: int = 0,
           modifiers: Qt.KeyboardModifier = Qt.KeyboardModifier.NoModifier) -> QWheelEvent:
    return QWheelEvent(
        QPointF(80.0, 80.0), QPointF(80.0, 80.0),
        QPoint(0, 0), QPoint(dx, dy), Qt.MouseButton.NoButton,
        modifiers, Qt.ScrollPhase.NoScrollPhase, False,
    )


def _pump(app: QApplication, times: int = 3) -> None:
    for _ in range(times):
        app.processEvents()


def run(st: Any) -> None:
    from desktop.components.bpmn_editor_panel import BpmnEditorPanel
    from desktop.pages.createtask.page import CreateTaskPage
    from desktop.steps.bpmn_diagram import (
        KIND_END, KIND_START, KIND_TASK, DiagramFlow, DiagramNode, FlowDiagram,
    )
    from tests.selftests._context import ok

    app = st.app

    # ---------------------------------------------------------------- 滚轮
    page = CreateTaskPage(st.page.store)
    page.resize(900, 620)
    page.show()
    _pump(app)
    editor_panel = page.panel.editor_panel
    assert editor_panel is not None
    editor = editor_panel.editor()
    assert editor is not None
    for i in range(12):
        editor.add_node(name=f"滚动节点{i}", at=(200.0, 120.0 + i * 110.0))
    _pump(app)

    vbar = page.page_scroll.verticalScrollBar()
    ok("图撑高后外层页面出现纵向滚动范围（前提成立）",
       vbar.maximum() > 0, f"max={vbar.maximum()}")
    before = vbar.value()
    editor_panel.canvas().wheelEvent(_wheel(-120))
    _pump(app, 1)
    ok("画布上滚轮能滚动外层页面（不再被吞掉）",
       vbar.value() > before, f"{before} -> {vbar.value()}")

    # 纵向滚不动时必须改滚横向：造一张"很宽但不比视口高"的图
    wide = FlowDiagram(
        nodes=(DiagramNode("s", KIND_START, "开始"),
               DiagramNode("t", KIND_TASK, "步骤", stage="extract"),
               DiagramNode("e", KIND_END, "结束")),
        flows=(DiagramFlow("f1", "s", "t"), DiagramFlow("f2", "t", "e")),
        boxes={"s": (20.0, 40.0, 36.0, 36.0),
               "t": (2200.0, 30.0, 120.0, 70.0),
               "e": (2600.0, 40.0, 36.0, 36.0)},
    )
    host = QWidget()
    outer = QVBoxLayout(host)
    outer.setContentsMargins(0, 0, 0, 0)
    area = QScrollArea()
    area.setWidgetResizable(True)
    area.setFrameShape(QFrame.Shape.NoFrame)
    wide_panel = BpmnEditorPanel(wide, scroll=False)
    area.setWidget(wide_panel)
    outer.addWidget(area)
    host.resize(420, 520)
    host.show()
    _pump(app)
    wv = area.verticalScrollBar()
    wh = area.horizontalScrollBar()
    ok("横向超宽的图：纵向没有可滚范围、横向有（前提成立）",
       wv.maximum() == 0 and wh.maximum() > 0,
       f"vmax={wv.maximum()} hmax={wh.maximum()}")
    before_h = wh.value()
    wide_panel.canvas().wheelEvent(_wheel(-120))
    _pump(app, 1)
    ok("纵向滚不动时普通滚轮改滚横向（超宽图能用滚轮看全）",
       wh.value() > before_h, f"{before_h} -> {wh.value()}")
    host.close()
    host.deleteLater()

    # ------------------------------------------------- 拖动元素不带动别人
    diagram = editor_panel.diagram()
    leftmost = min(
        (n.id for n in diagram.nodes if n.id in diagram.boxes),
        key=lambda nid: diagram.boxes[nid][0],
    )
    others = [n.id for n in diagram.nodes
              if n.id != leftmost and n.id in diagram.boxes]
    assert others, "默认图里至少有两个节点"
    other = others[0]
    other_view = editor.rect_of(other)
    drag = editor.rect_of(leftmost)
    offset = QPointF(drag.center().x() - drag.left(),
                     drag.center().y() - drag.top())
    editor._drag_id = leftmost
    editor._moved = True
    editor._drag_offset = offset
    editor._move_node(QPointF(drag.center().x() + 120.0,
                              drag.center().y() + 40.0))
    _pump(app, 1)
    moved = editor.rect_of(leftmost)
    other_after = editor.rect_of(other)
    ok("拖动最左节点：鼠标位移 == 视图位移（原点固定，不整体漂）",
       abs((moved.left() - drag.left()) - 120.0) < 1.5
       and abs((moved.top() - drag.top()) - 40.0) < 1.5,
       f"{drag} -> {moved}")
    ok("拖动一个节点时**其他节点不会被带着走**",
       abs(other_after.left() - other_view.left()) < 0.01
       and abs(other_after.top() - other_view.top()) < 0.01,
       f"{other_view} -> {other_after}")
    editor._drag_id = None
    editor._finish_drag()

    # ------------------------------------------------------- 图变小要缩回
    tall = editor_panel.canvas().height()
    for node in list(editor.diagram().nodes):
        editor.remove_node(node.id)
    _pump(app, 4)
    ok("删光节点后画布高度缩回（不留一整块空白）",
       editor_panel.canvas().height() <= 400,
       f"h={editor_panel.canvas().height()} (before={tall})")

    page.close()
    page.deleteLater()
    _pump(app, 1)

