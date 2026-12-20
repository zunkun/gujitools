# -*- coding: utf-8 -*-
"""TaskStore：任务、阶段、页面标注的统一文件存储入口。"""

from __future__ import annotations

from pathlib import Path

from desktop.utils.files import guji_data_dir
from desktop.store.annotations import AnnotationMixin
from desktop.store.drafts import DraftMixin
from desktop.store.imposition import ImpositionMixin
from desktop.store.pages import PageManifestMixin
from desktop.store.runs import RunMixin
from desktop.store.tasks import TaskMixin
from desktop.store.ui_state import UIStateMixin


class TaskStore(
    TaskMixin, RunMixin, PageManifestMixin, AnnotationMixin, DraftMixin,
    ImpositionMixin, UIStateMixin,
):
    """唯一数据入口：组合任务/运行/页面/标注/暂存/拼版/界面状态七个 Mixin，
    统一读写文件存储。

    数据根目录下含 tasks/（每任务一子目录）及各 JSON 清单
    （tasks.json 等）。每个任务目录下：``flow.bpmn``、源文件副本、``state/``
    （全部状态侧车 JSON：boxes/pages/print/sizes/runs/ui/rembg_*，按节点副本
    带 ``~<节点>``，旁边是同名 ``.owner`` 标记）、``stages/``（产物）、
    ``drafts/``（用户改过但未执行的参数暂存 + ``drafts/imposition.json``）、
    ``preview/``（实时预览草稿）与 ``thumbnails/``（全部缩略图缓存）。

    ⚠️ **任务根不放内部 JSON**（用户 2026-12-20：「希望程序任务目录整洁，
    文件和目录都整洁」）。老任务在 :meth:`~TaskMixin.migrate_state_layout`
    里一次性搬进 ``state/``。

    ⚠️ 索引里 ``source_path`` **可以是空串**（创建任务时 PDF 非必需，
    用户 2026-10-06）——那种任务叫「空壳任务」，之后用
    :meth:`TaskMixin.set_task_source` 补选。取路径的代码**不能**只判
    ``exists()``：``Path("")`` 是 ``"."``（当前目录），恒"存在"。
    """

    def __init__(self, root: Path | None = None):
        """初始化数据根。

        root 省略时默认用 guji_data_dir()（默认 ~/Documents/gujitools，可在设置页
        改）；传入自定义 root 主要用于测试隔离。构造时确保 tasks/ 存在，并把
        老任务散在根上的状态侧车搬进 ``state/``（幂等、失败只跳过）。
        """
        self.root = root or guji_data_dir()
        (self.root / "tasks").mkdir(parents=True, exist_ok=True)
        try:
            self.migrate_state_layout()
        except Exception:  # noqa: BLE001 - 迁移失败不该拦住程序启动
            pass
