# -*- coding: utf-8 -*-
"""子任务**非模态预览窗**的开关集合（创建任务页与任务流程页共用）。

## 为什么抽出来

两个页面各有一份一模一样的四十行：开窗 / 已开就前置 / 关窗后从字典摘掉 /
离开页面全部关掉。复制粘贴的代价不是行数，而是**规则会分叉**——例如
"同一任务不重复开""关掉的窗口不要留在字典里""离开页面别让窗飘着"，改一边
忘一边就会变成两个页面行为不一致（历史 bug：创建页关了窗，流程页还留着）。

## 边界（为什么工厂是参数不是 import）

本组件**不 import 任何页面**：打开什么窗口由宿主给 ``factory``（
``Callable[[任务号], QWidget]``）。这样 ``components`` 不会反向依赖
``pages``，创建页与流程页共用同一份实现，将来 BPM 里别的页面也能直接用。
"""

from __future__ import annotations

from typing import Any, Callable


class PreviewWindowManager:
    """按任务号管理一批非模态预览窗。

    :param factory: ``task_id -> 窗口对象``。窗口需支持 ``show`` / ``isVisible``
        / ``raise_`` / ``activateWindow`` / ``close``（``QWidget`` 子类即可）。
        ⚠️ 窗口必须 ``WA_DeleteOnClose``（项目里的 ``TaskPreviewDialog`` 已是），
        本类靠 ``destroyed`` 信号把它从字典里摘掉。
    :param parent_widget: 交给 ``destroyed`` 槽做"宿主还活着吗"的判据。
    """

    def __init__(self, factory: Callable[[str], Any], parent_widget: Any = None):
        self._factory = factory
        self._owner = parent_widget
        self._windows: dict[str, Any] = {}

    # ------------------------------------------------------------ 查询
    @property
    def windows(self) -> dict[str, Any]:
        """当前开着（或已创建）的窗口快照（``{任务号: 窗口}``）。"""
        return dict(self._windows)

    def get(self, task_id: str):
        return self._windows.get(task_id)

    def __len__(self) -> int:
        return len(self._windows)

    def __contains__(self, task_id: object) -> bool:
        return task_id in self._windows

    def __eq__(self, other: object) -> bool:
        """兼容旧写法 ``page._previews == {}``（直接与字典比"空不空"）。"""
        if isinstance(other, dict):
            return self._windows == other
        return NotImplemented

    # ------------------------------------------------------------ 动作
    def open(self, task_id: str):
        """开（或前置）窗口；任务号为空返回 ``None``。

        - 已经开着 ⇒ ``raise_`` + ``activateWindow``，**不**叠第二个窗口；
        - 底层对象已被销毁（关窗后 ``WA_DeleteOnClose``）⇒ 当没有，重开一个。
        """
        if not task_id:
            return None
        existing = self._windows.get(task_id)
        if existing is not None:
            try:
                if existing.isVisible():
                    existing.raise_()
                    existing.activateWindow()
                    return existing
            except RuntimeError:      # 底层对象已被销毁：当没有，重开一个
                self._windows.pop(task_id, None)
        window = self._factory(task_id)
        if window is None:
            return None
        self._windows[task_id] = window
        self._watch(task_id, window)
        window.show()
        return window

    def close_all(self) -> None:
        """关掉全部窗口（离开宿主页面 / 重置表单时用）。"""
        for window in list(self._windows.values()):
            try:
                window.close()
            except RuntimeError:      # 已经销毁
                pass
        self._windows.clear()

    # ------------------------------------------------------------ 内部
    def _watch(self, task_id: str, window: Any) -> None:
        """窗口销毁时从字典摘掉（避免抱着已释放的 C++ 对象）。"""
        try:
            window.destroyed.connect(
                lambda *_args, _tid=task_id: self._windows.pop(_tid, None)
            )
        except (AttributeError, RuntimeError):
            # 没有 destroyed 信号的假对象（自测替身）：不挂生命周期也能用
            pass


__all__ = ["PreviewWindowManager"]
