# -*- coding: utf-8 -*-
"""任务列表 / 详情页的切换与预热。"""

from __future__ import annotations

import threading

from PySide6.QtCore import QObject, QProcess, QTimer, Signal
from PySide6.QtWidgets import QApplication

#: 真正构造页面前的空闲门槛（秒）：用户正在点/打字就先别动，免得抢他的响应
BUILD_IDLE_SECONDS = 1.0
#: 界面忙时多久后重试构造（毫秒）
BUILD_RETRY_MS = 400
#: 详情页预热在后台队列里最多占多久（秒）。
#: 正常 1~3 秒就完成（导入 0.7s + 停手 1s 后构造 0.3s）；用户一直有操作时
#: 构造会一直重试，队列不能陪它无限等——超过这个时长就放行下一件（YOLO /
#: 字体扫描），预热自己在空闲档口继续补建。
DETAIL_PREWARM_TIMEOUT_S = 15.0


def _gui_allows_build() -> bool:
    """现在适合在主线程上干一段 200~300ms 的活吗（无模态、用户已停手）。

    ⚠️ 没有 ``_input_watch``（离屏自测、CLI）时直接放行——自测里要的是确定性，
    不该因为"没有输入监视器"就永远不预热。
    """
    app = QApplication.instance()
    if app is None:
        return True
    if app.activeModalWidget() is not None:
        return False
    watch = getattr(app, "_input_watch", None)
    if watch is None:
        return True
    return watch.idle_seconds() >= BUILD_IDLE_SECONDS


class DetailPrewarmer(QObject):
    """详情页预热：**后台导入** + **空闲时构造**，主线程零长阻塞。

    为什么拆两段（2026-11-29 用户「详情页预热也优化下」）
    ----------------------------------------------------
    原来的预热是「启动 +3s 在主线程 ``import`` + ``构造``」，一次吃掉
    **700~880ms** 的硬冻结（``QTimer`` 心跳实测），用户看到的就是"窗口出来了、
    然后卡一下"。而这两件事的性子完全不同：

    - **导入**（``desktop.pages.taskdetail`` 实测 400~700ms）：只解字节码、建类
      对象，**不碰任何控件**，放后台线程是安全的——实测导入期间主线程心跳最大
      停顿仅 ~60ms（GIL 每 5ms 让出一次，界面照常绘制），而放主线程时是一次
      **700ms 硬冻结**；
    - **构造**（``TaskDetailPage`` 实测 300~320ms）：Qt 控件必须在主线程建，
      绕不过去。所以只挑**用户已停手 ≥1s 且无模态窗**的时刻做，一次会话做一次。

    结果与"用户点进任务时才建"完全一致；预热只是抢在用户前面把那笔账付掉。
    用户抢先点进任务时，``_ensure_detail_page`` 照旧当场建（此时模块已导入完，
    只剩 260ms）——预热从不是必经路径。
    """

    #: 后台导入结束（True=成功）。跨线程发射 → 排队回主线程执行
    _imported = Signal(bool)

    def __init__(self, build_page, is_built, parent=None):
        """:param build_page: 主线程回调，真正把页面建出来（含首面板）。
        :param is_built: 无参回调，页面是否已经存在（用户可能抢先建了）。
        """
        super().__init__(parent)
        self._build_page = build_page
        self._is_built = is_built
        self._import_thread_started = False
        self._build_scheduled = False
        #: 这件事是否已经"有结论"（建好了 / 或在后台收不了场了）。
        #: 队列靠它判断「详情页预热」这件活能不能让位给下一件。
        self._settled = False
        self._imported.connect(self._on_imported)

    def start(self) -> None:
        """排一次预热（幂等：导入线程只起一次、构造只排一次）。"""
        if self._is_built():
            self._settled = True
            return
        if self._import_thread_started:
            return
        self._import_thread_started = True
        threading.Thread(
            target=self._import_in_background, name="detail-prewarm-import",
            daemon=True,
        ).start()

    def is_settled(self) -> bool:
        """预热是否已有结论（页面建好，或导入失败放弃）。

        ⚠️ **不包含**"还在等用户停手"这段：构造要等 1 秒无输入，这期间
        队列会一直等它（正常只有一两秒）。等太久由队列的超时放行兜底。
        """
        return self._settled or self._is_built()

    # ------------------------------------------------------------ 后台导入
    def _import_in_background(self) -> None:
        """线程里只做导入；**绝不**在此创建任何 QWidget。"""
        try:
            from desktop.pages import TaskDetailPage  # noqa: F401 - 只为导入
            ok = True
        except Exception:  # noqa: BLE001 - 导入失败留给正常路径去报错
            ok = False
        if not ok:
            self._settled = True   # 导入都失败，预热这件事就别占队列了
        self._imported.emit(ok)

    # ------------------------------------------------------------ 主线程构造
    def _on_imported(self, ok: bool) -> None:
        if not ok or self._build_scheduled or self._is_built():
            return
        self._build_scheduled = True
        QTimer.singleShot(0, self._try_build)

    def _try_build(self) -> None:
        # ⚠️ 整体包 try：退出时这个定时器可能还挂着，而壳层对象已经被 Qt 析构，
        #    访问 self 会抛 RuntimeError（"Internal C++ object already deleted"）。
        #    预热本来就是锦上添花，任何异常都咽掉。
        try:
            if self._is_built():
                self._settled = True
                return
            if not _gui_allows_build():
                # 用户正在操作：让出去，等下一拍再看（每 400ms 查一次，成本可忽略）
                QTimer.singleShot(BUILD_RETRY_MS, self._try_build)
                return
            self._build_page()
            self._settled = True
        except Exception:  # noqa: BLE001 - 预热失败不影响用户点进去
            self._settled = True


class TaskPagesMixin:
    """任务列表页与惰性详情页的切换。"""

    def show_tasks(self) -> None:
        """切回任务列表页并刷新列表。

        ⚠️ 不去手动 ``setCurrentItem``：切页会触发 ``pages.currentChanged``
        → :meth:`_sync_nav_to_page` 统一同步高亮，单点维护不易漏。
        """
        # 返回列表：详情页是**常驻实例**（下次还要复用），但预览区那些
        # 大图/缩略图位图没必要留在内存里（用户 2026-11-21「离开就释放」）。
        # 释放的是可重建的位图；清单、当前页、暂存在离开前已落盘。
        if self._detail_page is not None:
            self._detail_page.release_stage_buffers()
        self.pages.setCurrentWidget(self.list_page)
        self.list_page.refresh()

    @property
    def detail_page(self):
        """任务详情页（惰性构造）。

        保留这个名字：``tests/selftests/_context.py``
        按 ``window.detail_page`` 取页面来操作控件（原来在 MainWindow 上，
        现在壳层转发一层，外部契约不变）。
        """
        return self._ensure_detail_page()

    def _ensure_detail_page(self):
        """首次需要时建详情页、挂进栈并接「返回」信号（同 app.py 原实现）。"""
        if self._detail_page is None:
            from desktop.pages import TaskDetailPage

            page = TaskDetailPage(self.store)
            page.back_requested.connect(self.back_to_list)
            # 详情页页头「查看/编辑流程」→ **切到流程编辑页**（不再是弹窗）
            page.flow_edit_requested.connect(self.open_flow)
            self.pages.addWidget(page)
            self._detail_page = page
        return self._detail_page

    def _on_aggregate_ready(self, task_id: str) -> None:
        """聚合汇集完成：详情页正开着这个任务就重载一次。

        ⚠️ 只在**同一任务**上重载：用户可能已经切去别的任务/别的页面，这时
        抢着切回详情页是打扰。重载走 ``set_task``（它会复位各阶段面板并重读
        页面清单），与"重新点进这一行"完全等价。
        """
        page = self._detail_page
        if page is None:
            return
        if getattr(page, "task_id", None) != task_id:
            return
        page.set_task(task_id)

    def prewarm_detail_page(self) -> None:
        """预构造详情页：**登记到后台队列**，由队列挑空闲档口跑。

        用户点进任务之前，把"进页面要付的两笔钱"提前付掉：
        ① 模块导入（≈700ms，后台线程，主线程无感）；
        ② 页面构造 + 首面板（≈280ms，主线程，但只在用户停手 ≥1s 时做）。

        ⚠️ **为什么还要排个队**（用户 2026-11-29）：启动后同时有三件后台活
        （详情页预热 / YOLO 预热 / 字体扫描），各排各的就会撞在一起抢 CPU 与
        磁盘。现在统一走 ``desktop.services.background_tasks``，详情页预热排
        第一，跑完才轮到 YOLO，最后才是字体扫描 —— 同一时刻只有一件在跑。

        页面已经建好时只补一次首面板（幂等，20ms 级）——「刚导入完」那条
        入口（``list_page.import_queued``）走的就是这条，这种补建没必排队。
        """
        if self._detail_page is not None:
            self._warm_first_panel()
            return
        if self._detail_prewarmer is None:
            self._detail_prewarmer = DetailPrewarmer(
                self._build_detail_page_now,
                lambda: self._detail_page is not None,
                self,
            )
        from desktop.services.background_tasks import (  # noqa: PLC0415
            PRIORITY_DETAIL_PREWARM,
            submit,
        )

        warmer = self._detail_prewarmer
        submit(
            key="detail-prewarm",
            label="详情页预热",
            priority=PRIORITY_DETAIL_PREWARM,
            start=warmer.start,
            is_done=self.detail_prewarm_done,
            timeout_s=DETAIL_PREWARM_TIMEOUT_S,
        )

    def detail_prewarm_done(self) -> bool:
        """详情页预热是否已有结论（队列用它决定让不让位）。"""
        if self._detail_page is not None:
            return True
        warmer = self._detail_prewarmer
        return warmer is not None and warmer.is_settled()

    def _build_detail_page_now(self) -> None:
        """主线程上建详情页 + 首面板（预热与"用户点进来"共用同一条路径）。"""
        self._ensure_detail_page()
        self._warm_first_panel()

    def _warm_first_panel(self) -> None:
        """把**流程第一步**的面板建出来（用户一进去看到的就是它）。

        ⚠️ 按 **step key** 查，不写死 ``widget(0)``：预热的是"用户最先会看到的
       那一步"，自定义流程第一步可以是「检测文本框」而不是「提取图片」
        （``widget(0)`` 恒是**静态步骤表**的第一格）。没有任务时
        ``panel_host_of_step`` 走默认流程兜底，行为与旧写法一致。
        """
        page = self._ensure_detail_page()
        step = page.flow_entry_step()
        first = page.panel_host_of_step(step) if step else None
        if first is None:
            return
        if hasattr(first, "peek") and first.peek() is None:
            first.panel  # noqa: B018 - 触发构造，返回值不用

    def open_detail(self, task_id: str) -> None:
        """打开某个任务的详情页（行为与 ``app.py::_open_detail`` 一致）。

        ⚠️ 顺带把「PDF 渲染子进程池」**预热**一次（见
        ``pdf_render_service.prewarm``）：那套池首次建起来要 ~1.5s，不预热就
        会砸在"用户看到的第一张缩略图"上。预热在后台线程做、幂等、不阻塞。
        """
        self._prewarm_pdf_renderer()
        page = self._ensure_detail_page()
        if page.set_task(task_id):
            self.pages.setCurrentWidget(page)
        else:
            busy = page.running_stage is not None or (
                page.process is not None
                and page.process.state() != QProcess.ProcessState.NotRunning
            )
            if busy:
                self.pages.setCurrentWidget(page)
            # ⚠️⚠️ **别静默丢**（2026-10-06 用户报障"编辑流程后顶部流程图没更新"）：
            #    ``set_task`` 返回 False 的原因只有两个——任务不存在，或**正在
            #    跑步骤**（见 ``set_task`` 开头的守卫）。前一种已由 ``get_task``
            #    兜住，后一种**原来什么都不做**：用户从流程页保存回来，被留在流程
            #    页上，详情页的步骤条还是旧流程；等他"重新进入"才更新，全然不知
            #    刚才那次保存其实没落到界面上。这里明确提示，并把详情页显示出来
            #    （至少让他看到旧流程 + 一句解释，而不是停在流程编辑页）。
            #⚠️ 不弹 MessageBox 打断，直接把详情页切出来 + toast 说明。
            self.pages.setCurrentWidget(page)
            if not busy:
                page._toast(
                    "info", "流程已保存",
                    "本任务的流程已保存，但详情页未能重载（请稍后重进任务查看）。",
                )
            self.list_page.refresh()

    def _prewarm_pdf_renderer(self) -> None:
        """把 PDF 渲染子进程池预热一次（幂等；失败无害）。

        ⚠️ 延迟导入：``pdf_render_service`` 在**首次真要渲染**时才 import
        pymupdf 相关的东西，这里只碰它的池（不影响启动路径的导入量）。
        """
        if self._render_prewarmed:
            return
        self._render_prewarmed = True
        try:
            from desktop.workers import pdf_render_service

            pdf_render_service.prewarm()
        except Exception:  # noqa: BLE001 - 预热是加速，失败就按需建池
            pass

    def back_to_list(self) -> None:
        """详情页「返回」→ 切回列表并刷新。"""
        self.show_tasks()
