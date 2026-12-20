# -*- coding: utf-8 -*-
"""BPMN **编辑器面板**：工具栏 + 可滚动画布 + 选中状态行。

## 为什么单独一个控件

用户 2026-10-05 的反馈：

> 流程编辑现在还无法做到编辑流程，元素添加，选择，两个任务关联等

根因是 :class:`~desktop.components.bpmn_editor.BpmnEditor` **只有画布**——
``ask_add_node`` / ``ask_delete_selected`` 这些动作早就写好了，但**没有任何
按钮去调它们**（死代码）。本模块把"动作"摆成看得见的按钮：

==========================  ==========================================
添加步骤                      点方块直接选一个步骤接上流程（能被运行时认出来）
删除                          删选中的节点或连线
自动排版                      整图分层铺开，连线按新坐标重算
恢复默认                      整图回到默认模板（给了 reset_factory 才有）
==========================  ==========================================

⚠️ **「连线」「重命名」按钮已撤**（用户 2026-11-17：连线拖节点边上的
圆点就够、改名**双击节点**就行，按钮是多余的）。选中连线后仍可「删除」。

⚠️ **没有「添加判断」**（用户 2026-10-08）：

> 其实根本就没有判断这个组件，只有「是否拼版」这个特殊的判断组件，
> 也就是说是否拼版依附拼版，因此删除左侧的判断 gateway、顶部的添加判断按钮

图上那个网关是「图片拼版」的附属图形（是否拼版是那一步的属性），只能随
模板文件来；删掉「图片拼版」时它跟着删
（:func:`desktop.steps.ports.orphaned_gateway_ids`）。

画布外面套滚动区，并把画布的**下限**跟着视口走（否则图很小时没地方拖节点）。

⚠️ 本控件不做落盘：宿主拿 :meth:`diagram` 交给 store 写 ``flow.bpmn``。
"""

from __future__ import annotations

from copy import deepcopy

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFrame, QHBoxLayout, QScrollArea, QVBoxLayout, QWidget

from qfluentwidgets import CaptionLabel, PushButton, ToolButton
from qfluentwidgets import FluentIcon as FIF

from desktop import ui
from desktop.components.bpmn_editor import BpmnEditor
from desktop.components.bpmn_view import BpmnView
from desktop.steps import ports
from desktop.steps.bpmn_diagram import FlowDiagram
from desktop.ui import theme as T

#: 画布下方最少留多少高度（面板很矮时也别把图压成一条缝）
MIN_CANVAS_HEIGHT = 320


class BpmnEditorPanel(QWidget):
    """工具栏 + 画布 的组合控件。

    :param editable: ``False`` = 只读（不建工具栏，画布换成
        :class:`~desktop.components.bpmn_view.BpmnView`）。
    """

    #: 图被改动
    diagram_changed = Signal()

    def __init__(self, diagram: FlowDiagram, parent=None, *,
                 editable: bool = True, reset_factory=None,
                 scroll: bool = True):
        """
        :param reset_factory: 无参可调用，返回一张"默认流程"的**新图**。给了就
            在工具栏右侧出「恢复默认」——用户把节点删光了也能一键回到起点
            （用户 2026-10-05："他可能有些节点不需要，删了就行了，**可以恢复**"）。
            不给就没有这个按钮（详情页看流程时不需要）。
        :param scroll: ``True`` = 画布自带滚动条（详情页 / 流程弹窗那种"固定高
            的窗体里看图"）；``False`` = **画布整张铺开、高度跟着内容走**，滚动
            交给外层页面（用户 2026-11-18："创建任务页面 y 轴也可以显示滚轮，
            因此底部画布不需要滚轮，直接完整展示就行"）。
        """
        super().__init__(parent)
        self._editable = editable
        self._scrollable = bool(scroll)
        # ⚠️ **必须复制一份再用**：画布的编辑动作是**原地改**这张图的（节点/连线
        # 直接替换与增删）。而 ``TaskStore.task_diagram()`` 现在带解析缓存、返回
        # 的是**同一个对象**——直接交给编辑器会把缓存里的图改脏：用户改了又点
        # 「关闭」，磁盘还是旧流程，详情页却永远显示编辑到一半的样子（缓存按
        # 文件指纹命中，文件没变就永远不会自愈）。编辑器只该动草稿，保存时才
        # 经 ``save_task_diagram`` 写回。
        self._diagram = deepcopy(diagram)
        self._reset_factory = reset_factory
        #: 给新节点取名字时参考的图（惰性读默认模板，见 _name_source）
        self._template: FlowDiagram | None = None
        self._canvas: BpmnEditor | BpmnView
        self._build_ui()

    # ------------------------------------------------------------ 构建
    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(T.SPACE_SM)

        self.toolbar: QWidget | None = None
        if self._editable:
            self.toolbar = self._build_toolbar()
            root.addWidget(self.toolbar)

        # ---- 画布区 ----
        # ⚠️ 左侧的「固定节点面板」（拖拽加节点）已撤（用户 2026-11-17：
        #    "左側這塊區域不需要了"）——加步骤统一走工具栏「添加步骤」的
        #    方块弹窗（:meth:`BpmnEditor.ask_add_node`），入口只有一个。
        self._scroll: QScrollArea | None = None
        if self._editable:
            canvas = BpmnEditor(self._diagram, name_source=self._name_source())
            canvas.diagram_changed.connect(self._on_changed)
            canvas.selection_changed.connect(lambda _=None: self._sync_status())
            canvas.flow_selection_changed.connect(lambda _=None: self._sync_status())
            self._canvas = canvas
        else:
            self._canvas = BpmnView(self._diagram)

        if self._scrollable:
            self._scroll = QScrollArea()
            self._scroll.setWidgetResizable(False)
            self._scroll.setFrameShape(QFrame.Shape.NoFrame)
            # ⚠️ 编辑态用**左上对齐**（不是居中）：拖动时鼠标坐标直接映射到画布
            #    坐标，居中会在不同窗口尺寸下产生不同的偏移，手感飘。
            self._scroll.setAlignment(
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
            )
            if self._editable:
                self._scroll.viewport().installEventFilter(self)
            self._scroll.setWidget(self._canvas)
            self._scroll.setMinimumHeight(MIN_CANVAS_HEIGHT)
            root.addWidget(self._scroll, 1)
        else:
            # 不滚动：画布**整张铺开**（高度＝内容高度，不足则补到 MIN），滚动
            # 由外层页面负责。⚠️ 画布自身的 sizePolicy 是 Minimum/Fixed 且
            # min=max，所以这里给多少它就画多少，不会把页面撑出多余空白。
            root.addWidget(self._canvas, 0)
            # 只有编辑态才有 set_canvas_floor（只读画布按内容自动定高）
            floor_editor = self.editor()
            if floor_editor is not None:
                floor_editor.set_canvas_floor(*self._canvas_floor())

        self.status = CaptionLabel("")
        ui.apply_to(self.status, T.SIZE_CAPTION, color=T.INK_FAINT)
        root.addWidget(self.status)

        self._sync_status()
        self._sync_floor()

    def _name_source(self) -> FlowDiagram:
        """给新节点取名字时参考的图（默认模板，缓存一次）。

        取的是"本工具认定的叫法"（例如 ``print`` 那格叫「PDF排版」），
        免得新拖进来的节点与流程图里已有的节点重名。
        """
        if self._template is None:
            from desktop.steps.scheduler import load_default_diagram

            self._template = load_default_diagram()
        return self._template

    def _build_toolbar(self) -> QWidget:
        bar = QWidget()
        row = QHBoxLayout(bar)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(T.SPACE_SM)

        self.add_button = PushButton("添加步骤")
        self.add_button.setIcon(FIF.ADD)
        self.add_button.setToolTip("点开方块面板，选一个步骤加到流程里")
        self.add_button.clicked.connect(self._on_add)
        row.addWidget(self.add_button)

        self.delete_button = PushButton("删除")
        self.delete_button.setIcon(FIF.DELETE)
        self.delete_button.setToolTip("删除选中的节点或连线（Delete 键同效）")
        self.delete_button.clicked.connect(self._on_delete)
        row.addWidget(self.delete_button)

        row.addStretch()
        self.layout_button = PushButton("自动排版")
        self.layout_button.setIcon(FIF.LAYOUT)
        self.layout_button.setToolTip(
            "按流程顺序一键整理布局（节点位置与连线走线都会重排）")
        self.layout_button.clicked.connect(self._on_auto_layout)
        row.addWidget(self.layout_button)
        self.reset_button: PushButton | None = None
        if self._reset_factory is not None:
            self.reset_button = PushButton("恢复默认")
            self.reset_button.setIcon(FIF.ROTATE)
            self.reset_button.setToolTip("把流程恢复成默认的那份（会丢掉本次改动）")
            self.reset_button.clicked.connect(self._on_reset)
            row.addWidget(self.reset_button)
        self.fit_button = ToolButton(FIF.FIT_PAGE)
        self.fit_button.setToolTip("按内容重新收紧画布")
        self.fit_button.clicked.connect(self._on_fit)
        row.addWidget(self.fit_button)
        return bar

    # ------------------------------------------------------------ 对外
    def diagram(self) -> FlowDiagram:
        return self._canvas.diagram()

    def canvas(self):
        return self._canvas

    def editor(self) -> BpmnEditor | None:
        if not self._editable:
            return None
        canvas = self._canvas
        # 编辑态下 _canvas 恒为 BpmnEditor（见 _build_ui 的两个分支）
        assert isinstance(canvas, BpmnEditor)
        return canvas

    # ------------------------------------------------------------ 事件
    def eventFilter(self, obj, event):  # noqa: N802 - Qt 命名
        """视口尺寸变了就同步画布下限（否则缩窗口后没地方拖节点）。"""
        if (
            self._scroll is not None
            and obj is self._scroll.viewport()
            and event.type() == event.Type.Resize
        ):
            self._sync_floor()
        return super().eventFilter(obj, event)

    def showEvent(self, event) -> None:  # noqa: N802
        super().showEvent(event)
        self._sync_floor()

    def _canvas_floor(self) -> tuple[float, float]:
        """**不滚动**模式的画布下限：内容尺寸，高度不足 ``MIN_CANVAS_HEIGHT``
        就补到它。

        宽度取内容宽（不拉满面板）：画布不滚动了，宽了下不来就该让外层页面
        横向出滚动条，而不是把图裁掉。
        """
        width, height = self._canvas.content_size()
        return float(width), float(max(height, MIN_CANVAS_HEIGHT))

    def _sync_floor(self) -> None:
        editor = self.editor()
        if editor is None:
            return
        if self._scroll is not None:
            viewport = self._scroll.viewport().size()
            editor.set_canvas_floor(viewport.width(), viewport.height())
        else:
            editor.set_canvas_floor(*self._canvas_floor())

    def _on_fit(self) -> None:
        """收紧画布：把下限复位到视口，再让内容决定尺寸。"""
        self._sync_floor()
        self._canvas.update()

    def _on_reset(self) -> None:
        """恢复默认：**换一张新图**（不改旧对象，避免"恢复"后又被人拿旧引用改）。"""
        if self._reset_factory is None:
            return
        fresh = self._reset_factory()
        if fresh is None or not getattr(fresh, "nodes", None):
            return
        self._diagram = fresh
        self._canvas.set_diagram(fresh)
        self._sync_floor()
        self._sync_status()
        self.diagram_changed.emit()

    def _on_changed(self) -> None:
        # ⚠️ 不滚动模式（创建任务页）里画布下限 = 内容尺寸：删节点/换图后
        #    必须重设下限，否则画布只增不减（图上早没东西了，页面还留着一大块
        #    空白，滚动条也按旧高度算）。滚动模式的下限是视口，不用动。
        if not self._scrollable:
            self._sync_floor()
        self._sync_status()
        self.diagram_changed.emit()

    # ------------------------------------------------------------ 工具栏动作
    def _on_add(self) -> None:
        editor = self.editor()
        if editor is not None:
            editor.ask_add_node()

    def _on_auto_layout(self) -> None:
        """整图自动排版（分层铺开 + 连线按新坐标重算）。"""
        editor = self.editor()
        if editor is not None:
            editor.auto_layout()

    def _on_delete(self) -> None:
        editor = self.editor()
        if editor is not None:
            editor.ask_delete_selected()

    # ------------------------------------------------------------ 状态行
    def _sync_status(self) -> None:
        """选中状态 + 操作提示。这一段是"选择有意义"的关键：

        以前选中只换个边框色，用户不知道选中能干什么。这里把"选中了什么、
        能做什么"直接写出来。
        """
        if not self._editable:
            self.status.setText("")
            self._sync_buttons(False, False)
            return
        editor = self.editor()
        assert editor is not None
        flow_id = editor.selected_flow()
        node_id = editor.selected()
        if flow_id:
            flow = next((f for f in editor.diagram().flows if f.id == flow_id), None)
            source = editor.diagram().node(flow.source) if flow else None
            target = editor.diagram().node(flow.target) if flow else None
            text = (f"已选中连线：{source.name if source else '?'} → "
                    f"{target.name if target else '?'}（可「删除」）")
        elif node_id:
            item = editor.diagram().node(node_id)
            name = item.name if item else node_id
            stage = getattr(item, "stage", None)
            if item is not None and (item.is_gateway or item.is_event):
                text = f"已选中「{name}」（图形元素，不占运行步骤）"
            elif stage:
                # ⚠️ 用户 2026-11-18：这里以前直接印阶段 key（`rembg`/`extract`），
                #    状态行上只剩英文，与界面其它地方的中文名（流程图节点名、
                #    步骤条）对不上。阶段的中文名唯一走 ``ports.stage_label``。
                text = f"已选中步骤「{name}」——运行阶段：{ports.stage_label(stage)}"
            else:
                text = (f"已选中步骤「{name}」——未被识别为运行步骤，"
                        f"改成已知阶段名即可参与运行")
        elif editor.link_mode():
            text = "连线模式：点起点节点，再点终点节点"
        else:
            text = ("按住节点边上的圆点拖到目标节点即可连线；拖动节点排版"
                    "（挂在它旁边的注释会跟着走），注释也可以单独拖动；"
                    "点「自动排版」一键整理；点空白处可选中连线；双击节点改名")
        self.status.setText(text)
        self._sync_buttons(bool(node_id), bool(flow_id or node_id))

    def _sync_buttons(self, has_node: bool, has_any: bool) -> None:
        if not self._editable:
            return
        self.delete_button.setEnabled(has_any)
        self.add_button.setEnabled(True)


__all__ = ["BpmnEditorPanel", "MIN_CANVAS_HEIGHT"]
