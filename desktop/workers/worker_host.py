# -*- coding: utf-8 -*-
"""WorkerHost：在拥有者 widget 内启动一次性后台 worker 线程并自动回收。"""

from __future__ import annotations

import time

from PySide6.QtCore import QObject, QThread

from typing import cast


class _SlotRelay(QObject):
    """主线程里的中继对象：把 worker 线程 emit 的参数转交闭包执行。

    PySide6 的两条坑决定了必须绕一道：

    - ``signal.connect(lambda)`` 是**直接连接**：lambda 没有接收者 QObject，
      Qt 判断不出它属于哪个线程，槽就跑在 emit 的（worker）线程里；
    - 给 lambda 加 ``Qt.QueuedConnection`` **也没用**：functor 连接的接收者
      被记成 sender 自己，事件照样排回 worker 线程。

    唯一可靠做法：让接收者成为**主线程里的 QObject**——``forward`` 是它的
    绑定方法，Qt 按接收者线程自动排队，于是闭包一定在主线程执行。
    """

    def __init__(self, parent, callback):
        """parent 须为主线程内的 QObject（通常就是宿主 widget）。"""
        super().__init__(parent)
        self._callback = callback

    def forward(self, *args):
        """接收 worker 发来的任意参数，转交构造时给的闭包（已在主线程）。"""
        self._callback(*args)


def connect_queued(owner, signal, slot, thread=None) -> QObject:
    """worker 信号 → 主线程闭包的**唯一正确写法**，返回中继对象。

    ⚠️ 直接 ``signal.connect(lambda ...)`` 会让闭包在 **worker 线程**执行。
    里面一旦碰 widget（``strip.set_item_icon``、``view.clear_image``、
    ``set_image``…），Qt 内部就在子线程启动定时器，控制台刷屏
    ``QBasicTimer::start: Timers cannot be started from another thread``
    （每张缩略图一条——用户报告的就是这个）。连到**宿主 QObject 的绑定
    方法**（``worker.finished.connect(self._ready)``）本来就安全，无需本
    助手；闭包 / lambda 一律走这里。

    owner 为宿主 widget（主线程），thread 给了就在线程结束时回收中继，
    避免长会话反复加载累积出一批中继对象。
    """
    relay = _SlotRelay(owner, slot)
    signal.connect(relay.forward)
    if thread is not None:
        # deleteLater 是 relay 自己的绑定方法 → 同样排队回主线程，安全
        thread.finished.connect(relay.deleteLater)
    return relay


#: 收尾等了超时、但**仍在运行**的线程。必须留引用：QThread 对象一旦在
#: "还在跑"的状态下被销毁，Qt 会直接 abort 整个进程
#: （`QThread: Destroyed while thread is still running`）。
_DETACHED_THREADS: list[QThread] = []


def _prune_detached_threads() -> None:
    """惰性剪枝：摘出去的线程**已经跑完**的从注册表移除。

    （2026-10-13「内存越来越大」补）：列表原本只 append 不移除，线程栈 +
    挂着的 worker（可能带图像缓冲）会在会话内永久驻留。线程结束时有
    ``finished → deleteLater`` 兜底析构，这里的剪枝把析构后的失效包装从
    列表里放掉，避免只进不出。C++ 对象已销毁的包装 ``isRunning`` 会抛
    ``RuntimeError``——那正是"可以放手"的信号。
    """
    alive: list[QThread] = []
    for thread in _DETACHED_THREADS:
        try:
            if thread.isRunning():
                alive.append(thread)
        except RuntimeError:
            pass  # C++ 对象已被 finished→deleteLater 销毁：放心丢
    _DETACHED_THREADS[:] = alive


def _thread_running(thread: QThread) -> bool:
    """线程是否还在跑；C++ 对象已被回收时按"没在跑"处理（不抛 RuntimeError）。"""
    try:
        return thread.isRunning()
    except RuntimeError:
        return False


def wait_detached(timeout_ms: int = 3000) -> list[QThread]:
    """等被摘出的线程自然跑完，最多 ``timeout_ms``；返回**仍在跑**的那些。

    退出路径专用（:func:`desktop.app.main`）：摘出的线程事后可能自己跑完，
    但若进程先走到解释器收尾，module 引用被清空 ⇒ QThread 运行中被析构 ⇒
    Qt abort（``QThread: Destroyed while thread is still running``，用户看到
    的就是"关程序时崩一下"）。调用方据返回值决定是否硬退（``os._exit``），
    等价于"不拆还有活干的线程，直接让进程结束"。
    """
    deadline = time.monotonic() + max(0, timeout_ms) / 1000.0
    pending: list[QThread] = []
    for thread in list(_DETACHED_THREADS):
        try:
            if not thread.isRunning():
                continue
            remain_ms = int(max(0.0, deadline - time.monotonic()) * 1000)
            if remain_ms > 0 and thread.wait(remain_ms):
                continue
            if thread.isRunning():
                pending.append(thread)
        except RuntimeError:  # C++ 侧已析构：不再算"在跑"
            pass
    _prune_detached_threads()
    return pending


def stop_thread(thread: QThread, timeout_ms: int, label: str) -> bool:
    """请线程收手并最多等 `timeout_ms`；等不到就**摘下来别让它被销毁**。

    返回 True 表示已结束。

    为什么不能只 `quit()+wait()+丢引用`（2026-09-26 审计）
        `quit()` 只结束线程的事件循环，打不断正在执行的槽。本项目里
        `PreviewWorker._render_all_thumbnails`（整本缩略图）与 `PreviewWorker`
        的单页渲染都是长阻塞循环，`HashWorker` 要算完整本 PDF 的 SHA-256
        （800MB 约 1~2s）。这些线程都 parent 在 widget 上，而项目的退出路径是
        「worker 线程仍在跑时先销毁 widget」→ QThread 对象被销毁 → Qt abort
        （用户看到的是"关程序时崩一下"）。等不到时的正确做法不是假装成功，
        而是把线程从父对象上摘下来、由模块级列表持有引用，让它自然跑完。
    """
    if thread is None or not _thread_running(thread):
        return True
    thread.quit()
    if timeout_ms > 0 and thread.wait(timeout_ms):
        return True
    # 0 = 「不等，直接摘出去」（关窗这类绝不能卡 GUI 的路径用）；超时同理。
    # 保命优先 —— 换父、留住引用，绝不让它在跑着的时候被析构
    _prune_detached_threads()
    _DETACHED_THREADS.append(thread)
    # ⚠️ 摘出必须留证据（2026-12-03 崩溃取证）：退出时出现
    #    `QThread: Destroyed while thread is still running` 时，这份面包屑
    #    能直接回答"是哪个线程没停下来、为什么没等到"。
    try:
        from utils.crash_log import breadcrumb

        name = thread.objectName() or label
        breadcrumb(f"[shutdown] {label}（{name}）未在 {timeout_ms}ms 内结束，"
                   f"已摘出父对象")
    except Exception:  # noqa: BLE001 - 取证不许影响收尾
        pass
    # 跑完后兜底析构（线程已停，销毁安全；连接随对象一起销毁），列表里的
    # 失效包装由下一次 stop_thread 的剪枝放掉——注册表不再只进不出。
    thread.finished.connect(thread.deleteLater)
    try:
        thread.setParent(None)
    except (RuntimeError, TypeError):  # 对象已在 C++ 侧销毁
        pass
    if timeout_ms > 0:
        print(f"[shutdown] {label} 未在 {timeout_ms}ms 内结束，已摘出父对象避免崩溃")
    return False


class WorkerHost:
    """Mixin：在拥有者 widget 内启动一次性后台 worker 线程。"""

    def _init_worker_host(self) -> None:
        self._threads: list[QThread] = []
        self._workers: list[QObject] = []

    def run_worker(self, factory, wire) -> None:
        """
        启动一次性 worker 线程并登记引用以便回收。

        factory() 负责造 worker，wire(worker, thread) 负责连信号；线程结束后
        worker **与 QThread 对象本身**都回收，避免长会话下线程对象堆积。

        ⚠️⚠️ **必须回收 QThread 本身**（2026-11-21 实测「内存越用越大」）：
        它的 parent 是本宿主（长寿命的 viewer / 详情页），只从 ``_threads``
        里移除**不会**析构 C++ 对象——parent 仍持有它。于是每翻一页、每批
        缩略图就永久留下一个 QThread（实测约 0.25MB/次），一本千页书滚一遍
        就是几百 MB，返回列表也不回落。
        """
        thread = QThread(cast(QObject, self))
        worker = factory()
        # 线程对象带上 worker 类名：Qt 的
        # ``QThread: Destroyed while thread '...' is still running`` 会原样打印，
        # 下次退出再 abort 时能一眼看出是哪个后台线程没收掉（2026-12-03 取证）。
        thread.setObjectName(type(worker).__name__)
        worker.moveToThread(thread)
        thread.started.connect(worker.run)
        wire(worker, thread)
        thread.finished.connect(worker.deleteLater)
        # thread.finished 由 worker 线程发出 → 排队回主线程再改引用表。
        # ⚠️ 必须把 thread 传给 connect_queued：让中继对象随线程结束一起
        #    回收，否则每起一个 worker 就多一个永驻的 _SlotRelay。
        connect_queued(self, thread.finished,
                       lambda *_: self._forget_worker(worker, thread), thread)
        self._threads = [t for t in self._threads if _thread_running(t)]
        self._threads.append(thread)
        # 持有引用，避免 worker 在线程启动前被垃圾回收
        self._workers.append(worker)
        thread.start()

    def _forget_worker(self, worker: QObject, thread: QThread) -> None:
        """线程结束（已在主线程）：移出引用表，并**销毁 QThread 对象本身**。"""
        from utils.crash_log import breadcrumb
        breadcrumb(f"回收QThread 0x{id(thread):x}")
        for container in (self._workers, self._threads):
            # 两个容器的元素类型不同（QObject / QThread），统一按 QObject 容器操作
            box = cast(list[QObject], container)
            if worker in box:
                box.remove(worker)
            if thread in box:
                box.remove(thread)
        # 线程已结束 ⇒ 此刻销毁是安全的（运行中析构会让 Qt abort，那条路走
        # stop_thread：摘出父对象、留着引用等它自然跑完）。
        try:
            thread.deleteLater()
        except RuntimeError:  # C++ 侧已销毁
            pass

    def shutdown_workers(self, wait_ms: int | None = None) -> None:
        """退出并等待所有后台线程，随后清空引用表。

        ``wait_ms``：等待上限（毫秒）；传 ``0`` = **不等**，把线程摘出去让它
        自然跑完（关窗这类绝不能让 GUI 卡住的路径用，见
        :meth:`ImageZoomDialog.closeEvent`）。不传沿用 ``SHUTDOWN_WAIT_MS``。

        先给每个 worker 发一次 `cancel()`（有的话）——批量缩略图那种长循环
        只有收到中止信号才会在页边界退出（见 `PreviewWorker.cancel`），
        不然 `wait` 注定超时、线程被摘出去后还在后台啃 GIL。
        等不到的线程交给 `stop_thread` 摘出父对象（否则 QThread 在运行中被销毁
        会让 Qt abort —— 见 `stop_thread` 的说明）。
        """
        timeout = self.SHUTDOWN_WAIT_MS if wait_ms is None else int(wait_ms)
        for worker in list(self._workers):
            cancel = getattr(worker, "cancel", None)
            if callable(cancel):
                try:
                    cancel()
                except Exception:  # noqa: BLE001 - 收尾尽力而为
                    pass
        for thread in list(self._threads):
            try:
                stop_thread(thread, timeout, "后台线程")
            except RuntimeError:
                # C++ 侧已析构（线程已结束、deleteLater 跑过）：无需再收
                pass
        self._threads.clear()
        self._workers.clear()

    #: 单个后台线程的收尾等待上限（毫秒）。长阻塞的渲染循环等不到就会被摘出去，
    #: 不让它带着父对象一起被析构。
    SHUTDOWN_WAIT_MS = 800
