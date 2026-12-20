# -*- coding: utf-8 -*-
"""任务目录布局与各类落点：产物目录、预览草稿、缩略图缓存、源文件副本。

从 ``desktop/store/tasks.py`` 拆出（2026-11-22）。落点的唯一事实来源仍是
``desktop.steps.ports``——这里只做路径推导，不读写业务数据。
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable

from desktop.steps import ports
from desktop.store.json_io import (
    owner_path, read_json, resolve_scoped_path, write_json, write_owner,
)
from desktop.store.tasks.base import TaskMixinBase
from desktop.utils.files import copy_file_atomic
from utils.file_utils import SOURCE_DOCUMENT_EXTS
from utils.rembg_algorithms import ALGORITHM_KEYS, REMBG_DEFAULT_ALGORITHM


class TaskLayoutMixin(TaskMixinBase):
    """任务目录布局、产物落点与缓存目录（路径推导）。"""

    if TYPE_CHECKING:
        # 宿主 TaskStore（或同级 Mixin）提供：只做类型声明，运行时零副作用。
        task_diagram: Callable[[str], Any]
        get_task: Callable[[str], dict | None]
        scoped_file_scope: Callable[[str, str | None], dict[str, str | None]]

    # ---------- 任务目录布局 ----------
    #: 合法任务号的形状：四位以上纯数字（由 `_next_task_no` 生成，如 0007）。
    _TASK_ID_RE = re.compile(r"^[0-9]{4,}$")

    #: 任务**状态侧车**目录（任务根下）名。
    #:
    #: 任务根以前散着十几个 ``*.json``（boxes/pages/print/sizes/runs/ui/
    #: rembg_*）+ 同名 ``.owner`` 标记，用户打开任务目录看到的第一屏全是
    #: 内部文件名（用户 2026-12-20：「希望程序任务目录整洁，文件和目录都
    #: 整洁」）。现在全部收进 ``state/``，任务根只留**看得懂的东西**：
    #: ``flow.bpmn``、源文件副本，以及 ``stages/`` 等产物目录。
    STATE_DIRNAME = "state"

    #: 需要搬进 ``state/`` 的侧车名（不含扩展名；按节点副本 ``~<节点>``
    #: 由 glob 一并覆盖）。``flow.bpmn`` 与源文件副本**不在此列**。
    _STATE_JSON_STEMS = (
        "boxes", "pages", "print", "sizes", "runs", "ui",
        "rembg_offsets", "rembg_algorithms", "rembg_live_params",
        "rembg_methods",
    )

    def state_dir(self, task_id: str) -> Path:
        """任务**状态侧车**目录：``tasks/<任务号>/state/``。

        ⚠️ **不自动创建**：任务目录被删掉后仍在跑的子进程回调不该把目录复活
        （与 ``write_json`` 的同一条纪律）。建任务 / 迁移时负责创建它。
        """
        return self.task_dir(task_id) / self.STATE_DIRNAME

    def state_path(self, task_id: str, name: str) -> Path:
        """某个状态侧车文件的路径：``tasks/<任务号>/state/<name>``。"""
        return self.state_dir(task_id) / name

    def migrate_state_layout(self) -> list[str]:
        """把散在任务根的旧侧车 JSON 搬进 ``state/``（**幂等**、只搬不删）。

        老任务（2026-12-20 之前建）的 ``boxes.json`` 等都在任务根。这里逐任务
        搬一次，返回搬动清单（给日志/自测用）：

        - 目标已存在 ⇒ 跳过（不覆盖；旧文件留在原地，用户确认后自己清）；
        - 搬 JSON 的同时把旁边的 ``*.owner`` 标记一起搬（它们是元数据，留下
          会变成根目录下的孤儿文件）；
        - 单个文件搬不动（占用/权限）⇒ 跳过，下次启动再试，绝不半途删。
        """
        moved: list[str] = []
        tasks_root = self.root / "tasks"
        if not tasks_root.is_dir():
            return moved
        for task_dir in sorted(tasks_root.iterdir()):
            if not task_dir.is_dir() or not self._TASK_ID_RE.match(task_dir.name):
                continue
            state = task_dir / self.STATE_DIRNAME
            try:
                state.mkdir(parents=True, exist_ok=True)
            except OSError:
                continue
            sources: list[Path] = []
            for stem in self._STATE_JSON_STEMS:
                sources.extend(task_dir.glob(f"{stem}.json"))
                sources.extend(task_dir.glob(f"{stem}~*.json"))
                sources.extend(task_dir.glob(f"{stem}.json.owner"))
                sources.extend(task_dir.glob(f"{stem}~*.json.owner"))
            for source in sources:
                target = state / source.name
                if not source.is_file() or target.exists():
                    continue
                try:
                    source.rename(target)
                except OSError:
                    continue
                moved.append(f"{task_dir.name}/{source.name}")
        return moved

    def task_dir(self, task_id: str) -> Path:
        """任务根目录：tasks/<任务号>。

        ⚠️ **必须校验形状**（2026-09-26 审计）：`task_id` 会被直接拼进路径，而
        `delete_task` 对它做 `rmtree`。`tasks.json` 就在用户的文档目录下、可被
        外部编辑或别的工具写坏，一旦出现 `"id": "..\\..\\somewhere"` 就会
        **越界删除任务目录之外的东西**。这里只认 `create_task` 生成的形状。
        """
        if not isinstance(task_id, str) or not self._TASK_ID_RE.match(task_id):
            raise ValueError(
                f"任务号形状非法：{task_id!r}（应为四位以上数字，如 0007）"
            )
        return self.root / "tasks" / task_id

    def stage_dir(self, task_id: str, stage: str) -> Path:
        """某阶段的输出目录：tasks/<任务号>/stages/<阶段>。"""
        return self.task_dir(task_id) / "stages" / stage

    # ---------- 产物落点（由 desktop.steps.ports 派生）----------
    def artifact(self, task_id: str, stage: str, port: str = "pages") -> Path:
        """某阶段某端口的产物绝对路径（**落点的唯一入口**）。

        ⚠️ 这四个 ``*_output_dir`` 方法以前各自写死了路径，是"加一步要改四处"
        的根源；现在它们都转调到这里，而落点表
        （:data:`desktop.steps.ports.STAGE_LOCATIONS`）是唯一事实来源。
        加一步 = 加一行表，不用动 store。
        """
        path = ports.artifact_path(self.task_dir(task_id), stage, port)
        if path is None:
            raise KeyError(f"阶段 {stage!r} 没有登记端口 {port!r} 的落点")
        return path

    def extract_output_dir(self, task_id: str) -> Path:
        """提取图片直接位于 stages/extract（无 PDF 名/嵌套子目录）。"""
        return self.artifact(task_id, "extract", "pages")

    def rembg_output_dir(self, task_id: str) -> Path:
        """步骤三成品图片目录（「执行去底色」产出，print 阶段从此取图）。"""
        return self.artifact(task_id, "rembg", "pages")

    def rembg_preview_dir(self, task_id: str, node_id: str | None = None,
                          primary_id: str | None = None) -> Path:
        """去底色「实时调整」的**草稿目录**（``tasks/<任务号>/preview/rembg[~节点]``）。

        ⚠️ 只在**本步还没成功执行过**时用（用户 2026-12-12 口径）：
        - 那时下游本来就没有输入，改参数算出的图只该在本步看，不能落进
          ``stages/rembg``（否则拼版 / 第四步会把它当正式产物）；
        - 也顺手不写 ``rembg_methods`` 侧车（``ports.rembg_methods_path`` 只认
          ``stages/`` 下的目录，草稿目录天然不命中，正好）。

        本步跑成功过之后，单张调整**直接覆盖正式成品**，本目录退休（查看器也
        不再传它，见 ``page_preview``）；全量执行开始时整体清空
        （见 ``RembgLiveMixin._drop_live_results``）。
        """
        if node_id:
            items = self.task_diagram(task_id).node_ids_of("rembg")
            primary_id = primary_id or (items[0] if items else None)
        name = ports.scoped_name("rembg", node_id, primary_id)
        return self.task_dir(task_id) / "preview" / name

    def clear_rembg_preview(self, task_id: str, node_id: str | None = None) -> None:
        """清空去底色的实时预览草稿（正式执行开始前调用；失败不抛）。"""
        shutil.rmtree(self.rembg_preview_dir(task_id, node_id), ignore_errors=True)

    def rembg_offsets_path(self, task_id: str, node_id: str | None = None,
                           primary_id: str | None = None) -> Path:
        """**逐张图片**阈值偏移的存储文件（黑名单法，只记非 0 的图片）。

        主节点沿用 ``rembg_offsets.json``；同一步骤的副本节点落
        ``rembg_offsets~<节点>.json``（与 ``boxes`` / ``pages`` 同一套命名）。
        """
        from desktop.steps import ports

        if node_id:
            items = self.task_diagram(task_id).node_ids_of("rembg")
            primary_id = primary_id or (items[0] if items else None)
        name = ports.scoped_name("rembg_offsets.json", node_id, primary_id)
        return resolve_scoped_path(self.state_dir(task_id) / name, node_id)

    def load_rembg_offsets(self, task_id: str, node_id: str | None = None,
                           primary_id: str | None = None) -> dict[str, int]:
        """读逐张偏移表 ``{页名: offset}``（只含非 0 项；坏文件当空表）。"""
        path = self.rembg_offsets_path(task_id, node_id, primary_id)
        data = read_json(path, {})
        if not isinstance(data, dict):
            return {}
        out: dict[str, int] = {}
        for key, value in data.items():
            try:
                offset = int(value)
            except (TypeError, ValueError):
                continue
            if offset:
                out[str(key)] = offset
        return out

    def rembg_offset(self, task_id: str, image_key: str,
                     node_id: str | None = None,
                     primary_id: str | None = None) -> int:
        """某张图片的阈值偏移（没记录过 = 0）。"""
        return int(self.load_rembg_offsets(
            task_id, node_id, primary_id
        ).get(str(image_key), 0))

    def save_rembg_offset(self, task_id: str, image_key: str, offset: int,
                          node_id: str | None = None,
                          primary_id: str | None = None) -> None:
        """记录某张图片的阈值偏移；**offset=0 就删掉这一项**（黑名单法）。

        ⚠️ 只在用户**确实改过**这张图时调用；整表很小，读改写即可，不要为它
        再造缓存。
        """
        path = self.rembg_offsets_path(task_id, node_id, primary_id)
        data = self.load_rembg_offsets(task_id, node_id, primary_id)
        image_key = str(image_key)
        value = int(offset)
        if value:
            data[image_key] = value
        else:
            data.pop(image_key, None)
        if not data:
            try:
                path.unlink(missing_ok=True)
                owner_path(path).unlink(missing_ok=True)
            except OSError:
                pass
            return
        if path.parent.exists():
            write_json(path, data)
            write_owner(path, node_id or primary_id)

    def rembg_algorithms_path(self, task_id: str, node_id: str | None = None,
                              primary_id: str | None = None) -> Path:
        """**逐张图片**去底色算法的存储文件（只记用户单独改过的图片）。

        主节点沿用 ``rembg_algorithms.json``；同一步骤的副本节点落
        ``rembg_algorithms~<节点>.json``（与 ``rembg_offsets`` 同一套命名）。
        """
        from desktop.steps import ports

        if node_id:
            items = self.task_diagram(task_id).node_ids_of("rembg")
            primary_id = primary_id or (items[0] if items else None)
        name = ports.scoped_name("rembg_algorithms.json", node_id, primary_id)
        return resolve_scoped_path(self.state_dir(task_id) / name, node_id)

    def load_rembg_algorithms(self, task_id: str, node_id: str | None = None,
                              primary_id: str | None = None) -> dict[str, str]:
        """读逐张算法表 ``{页名: 算法 key}``；坏文件/未知算法当没记录。"""
        path = self.rembg_algorithms_path(task_id, node_id, primary_id)
        data = read_json(path, {})
        if not isinstance(data, dict):
            return {}
        out: dict[str, str] = {}
        for key, value in data.items():
            algorithm = str(value or "")
            if algorithm in ALGORITHM_KEYS:
                out[str(key)] = algorithm
        return out

    def rembg_algorithm(self, task_id: str, image_key: str,
                        node_id: str | None = None,
                        primary_id: str | None = None) -> str:
        """某张图片单独指定的算法；没记录过 = 默认 Otsu。"""
        return str(self.load_rembg_algorithms(
            task_id, node_id, primary_id
        ).get(str(image_key), REMBG_DEFAULT_ALGORITHM))

    def save_rembg_algorithm(self, task_id: str, image_key: str, algorithm: str,
                             node_id: str | None = None,
                             primary_id: str | None = None) -> None:
        """记录某张图片的算法（用户确实在这张图上改过时才调用）。

        ⚠️ 与 offset 的「黑名单法」不同：这里**连默认值 otsu 也照存**。
        原因是算法没有"0 等价未设置"的哨兵——用户明确把某页设回 otsu 时，
        它必须继续留在表里，不能被后续的全局值覆盖。
        """
        if str(algorithm) not in ALGORITHM_KEYS:
            return
        path = self.rembg_algorithms_path(task_id, node_id, primary_id)
        data = self.load_rembg_algorithms(task_id, node_id, primary_id)
        data[str(image_key)] = str(algorithm)
        if path.parent.exists():
            write_json(path, data)
            write_owner(path, node_id or primary_id)

    def clear_rembg_page_params(self, task_id: str, node_id: str | None = None,
                                primary_id: str | None = None) -> None:
        """清空**逐张**去底色参数（阈值偏移表 + 逐张算法表 + 单页参数台账）。

        「更新图片去底色」开跑前调用（用户 2026-12-12：更新 = 按当前面板的算法
        覆盖整批，手动调过的逐张参数一并作废）。两张表都是"只有用户改过才有
        条目"的稀疏表，整表删掉即回到全 0 / 面板默认算法；删完不留空文件
        （与 ``save_rembg_offset`` 的"空表删文件"同一口径，别留一堆 `{}`）。
        失败静默：参数清不掉不该挡住整批执行（最坏结果只是这一轮沿用旧覆盖）。

        ``rembg_live_params``（单页实时调整的参数台账）一并清：整批重算会把
        每一页都按面板参数重写，台账里"某页是按旧参数算的"随之失效。
        """
        for path in (
            self.rembg_offsets_path(task_id, node_id, primary_id),
            self.rembg_algorithms_path(task_id, node_id, primary_id),
            self.rembg_live_params_path(task_id, node_id, primary_id),
        ):
            try:
                path.unlink(missing_ok=True)
                owner_path(path).unlink(missing_ok=True)
            except OSError:
                pass

    def rembg_live_params_path(self, task_id: str, node_id: str | None = None,
                               primary_id: str | None = None) -> Path:
        """**单页实时调整的参数台账**：``{页名: 该页成品是按哪份参数算的}``。

        主节点沿用 ``rembg_live_params.json``；同一步骤的副本节点落
        ``rembg_live_params~<节点>.json``（与 ``rembg_offsets`` 同一套命名）。

        为什么需要它（用户 2026-12-12 追问"切图会不会又去一遍底色"）：内存里
        的台账（``RembgLiveMixin._live_done``）一重启就没了，于是"这页是我刚才
        单张调出来的、参数没变"这件事只剩**上次全量执行**那份参数可比 —— 两边
        对不上就会白算一遍（结果一模一样，用户看到的是白闪 + 白等）。把这份
        快照落到任务目录里，切回这张图就能直接显示、不重算。
        """
        from desktop.steps import ports

        if node_id:
            items = self.task_diagram(task_id).node_ids_of("rembg")
            primary_id = primary_id or (items[0] if items else None)
        name = ports.scoped_name("rembg_live_params.json", node_id, primary_id)
        return resolve_scoped_path(self.state_dir(task_id) / name, node_id)

    def load_rembg_live_params(self, task_id: str, node_id: str | None = None,
                               primary_id: str | None = None) -> dict[str, dict]:
        """读单页参数台账 ``{页名: {参数键: 值}}``；坏文件/坏条目当没有。

        ⚠️ 这里**不校验具体键**（口径在 ``services.rembg_live`` 的那一份常量，
        store 不该复制一遍）：比对时宿主只取 ``PREVIEW_PARAM_KEYS`` 里的键，
        缺的键自然不等 ⇒ 最多白算一次、随后被新快照覆盖，不会算出错图。
        """
        path = self.rembg_live_params_path(task_id, node_id, primary_id)
        data = read_json(path, {})
        if not isinstance(data, dict):
            return {}
        out: dict[str, dict] = {}
        for key, value in data.items():
            if isinstance(value, dict):
                out[str(key)] = dict(value)
        return out

    def save_rembg_live_param(self, task_id: str, image_key: str, snapshot: dict,
                              node_id: str | None = None,
                              primary_id: str | None = None) -> None:
        """记下"这一页的成品是按 ``snapshot`` 这份参数算出来的"（失败静默）。

        与 offset/算法两张表的差别：那两张记的是**用户的选择**，这张记的是
        **成品的出处**——所以整批执行前要清、单页算成功才写。
        """
        try:
            cleaned = {
                str(key): value
                for key, value in (snapshot or {}).items()
                if value is None or isinstance(value, (str, int, float, bool))
            }
            if not cleaned:
                return
            path = self.rembg_live_params_path(task_id, node_id, primary_id)
            data = self.load_rembg_live_params(task_id, node_id, primary_id)
            data[str(image_key)] = cleaned
            if path.parent.exists():
                write_json(path, data)
                write_owner(path, node_id or primary_id)
        except (OSError, TypeError, ValueError):
            pass

    def clear_rembg_live_params(self, task_id: str, node_id: str | None = None,
                                primary_id: str | None = None) -> None:
        """清空单页参数台账（整批执行开始前调用；失败静默）。"""
        try:
            path = self.rembg_live_params_path(task_id, node_id, primary_id)
            path.unlink(missing_ok=True)
            owner_path(path).unlink(missing_ok=True)
        except OSError:
            pass

    def drop_rembg_live_param(self, task_id: str, image_key: str,
                              node_id: str | None = None,
                              primary_id: str | None = None) -> None:
        """删掉某一页的台账条目（那条记录不再可信时调用；空表删文件）。

        唯一调用方是"结果回来了但上屏/刷新失败"的兜底：此时盘上这条记录已经
        在说谎（它说"这页是按这份参数算的"，用户屏幕却不是），必须撤掉才能让
        下一次重算；顺手保持与 ``save_rembg_offset`` 一致的"空表不留空文件"。
        """
        try:
            data = self.load_rembg_live_params(task_id, node_id, primary_id)
            if data.pop(str(image_key), None) is None:
                return
            path = self.rembg_live_params_path(task_id, node_id, primary_id)
            if not data:
                path.unlink(missing_ok=True)
                owner_path(path).unlink(missing_ok=True)
                return
            write_json(path, data)
            write_owner(path, node_id or primary_id)
        except (OSError, TypeError, ValueError):
            pass

    def imposition_output_dir(self, task_id: str) -> Path:
        """「图片拼版」产出的成品拼版页图目录（列表顺序即页序）。

        拼版节点**生效**时（选择态为真且有拼版页），第四步「PDF排版」与它的
        待打印列表一律从这里取图；否则仍从 ``rembg_output_dir`` 取。
        """
        return self.artifact(task_id, "imposition", "pages")

    def print_output_pdf(self, task_id: str) -> Path:
        """print 阶段产物 print.pdf 的完整路径。"""
        return self.artifact(task_id, "print", "pdf")

    def stage_output_dir(self, task_id: str, stage: str,
                         node_id: str | None = None) -> Path:
        """返回某阶段（GUI）应写入的输出目录。

        rembg 返回成品图目录、print 返回 print.pdf 所在目录。
        """
        # detect 只检测不落盘，它的产物是坐标文件；若有参考缩略图放
        # thumbnails/detect（那是界面缓存，不是端口产物，故不在 ports 表里）。
        # ⚠️ 按**节点**取（B 方案）：同一步骤的多个「检测版框」节点各自一份
        #    标注图目录，互不覆盖（用户 2026-10-17：缩略图目录也按节点隔离）。
        if stage == "detect":
            return self.thumbnails_dir(task_id, "detect", node_id)
        return self.stage_dir(task_id, stage)

    def workset_dir(self, task_id: str) -> Path:
        """已废弃：检测/去底直接读 extract 输出目录，不再物化输入副本。

        仅为清理历史遗留目录保留（老版本任务目录下可能仍有 workset/）。
        """
        return self.task_dir(task_id) / "workset"

    def runs_config_dir(self, task_id: str) -> Path:
        """子进程执行配置（run-*.json / detect-config.json）。"""
        return self.task_dir(task_id) / "runs"

    def thumbnails_dir(self, task_id: str, name: str,
                       node_id: str | None = None) -> Path:
        """按**节点作用域**取一个缩略图缓存目录：``thumbnails/<名>[~<节点>]``。

        主节点/无节点 ⇒ ``thumbnails/<名>``（旧路径，**零迁移**）；副本节点 ⇒
        ``thumbnails/<名>~<节点>``。规则由 :func:`desktop.steps.ports.scoped_name`
        唯一给出，与产物落点（``stages/<阶段>~<节点>``）同一套——同一步骤有多个
        节点时各自的缩略图缓存互不覆盖（用户 2026-10-17：「缩略图目录也要
        按节点这样处理」）。
        """
        scope = self.scoped_file_scope(task_id, node_id)
        return (
            self.task_dir(task_id)
            / "thumbnails"
            / ports.scoped_name(name, scope["node_id"], scope["primary_id"])
        )

    def input_thumbnails_dir(self, task_id: str) -> Path:
        """**入口图片**的缩略图缓存：``thumbnails/input/``。

        用户 2026-10-17：流程第一个节点是「检测版框 / 图片去底色 / 图片拼版 /
        PDF排版」时，它的输入是用户直接放进 ``stages/input/`` 的那批图——此前
        左栏只能现解码原图（几千像素的扫描图）。现在**导入即按图键生成**到这份
        缓存里，左栏直接读小图。

        ⚠️ **不按节点分**：入口图片目录（``stages/input/``）是**整个任务共用**
        的（所有无上游的节点都回落到它），所以缓存也与它同作用域（任务级）。
        """
        return self.task_dir(task_id) / "thumbnails" / "input"

    def entry_thumb_path(self, task_id: str, image: Path | str) -> Path | None:
        """一张入口图片在 :meth:`input_thumbnails_dir` 里的缓存缩略图路径。

        没有缓存、或缓存比源图旧/体积像截断，一律返回 ``None``（调用方回落到
        真图解码）。按**图键**命名（``book_key``：文件名+大小+路径指纹）——入口
        图片名字五花八门，按序号会张冠李戴（与 ``thumb_cache_worker`` 同一规则）。
        """
        from desktop.utils.files import book_key
        from desktop.workers.thumb_cache_worker import cache_usable, stat_mtime

        target = self.input_thumbnails_dir(task_id) / f"{book_key(image)}.jpg"
        if not cache_usable(target, stat_mtime(image)):
            return None
        return target

    def print_manage_thumbnails_dir(self, task_id: str) -> Path:
        """PDF排版「管理图片」弹窗的缩略图缓存：``thumbnails/print_manage/``。

        这一份覆盖**待打印条目 + 已删除条目**（拼版成品、手动插入图、入口图、
        去底色成品都可能进来），按 ``book_key``（图文件路径指纹）命名。弹窗
        打开时只读这些小图，不再同步解码原图（用户 2026-11-02「弹窗打开慢」）。

        ⚠️ 删除图片的小图**不删**：「插入图片 → 删除恢复」还要显示它；哪些
        缩略图"在用"由 ``print.json`` 的 ``pages`` / ``deleted_pages`` 声明
        （就是用户说的"用配置文件表示"）。不按节点分：``print.json`` 本身按节点。
        """
        return self.task_dir(task_id) / "thumbnails" / "print_manage"

    def source_thumbnails_dir(self, task_id: str) -> Path:
        """源 PDF 页缩略图：导入即生成，PDF 预览直接复用，永不清理。

        ⚠️ **不按节点分**：它来自**源 PDF**（一本书一份），同一步骤的多个提取
        节点产出的页图同名同页号，共用这份按页号命名的缓存是正确且省事的。
        """
        return self.task_dir(task_id) / "thumbnails" / "source"

    def rembg_thumbnails_dir(self, task_id: str,
                             node_id: str | None = None) -> Path:
        """第四步缩略图缓存：去底色阶段随成品图一并生成，
        缩略条直接复用，不必每次现解码 6000px 的原图。

        ⚠️ 按**节点**取（B 方案）：两个「图片去底色」节点各有各的成品产物
        （``stages/rembg[~<节点>]``），缩略图缓存也跟着分（裸名 ``print`` /
        ``print~<节点>``），否则副本节点会命中主节点的缩略图（张冠李戴）。
        """
        return self.thumbnails_dir(task_id, "print", node_id)

    def imposition_thumbnails_dir(self, task_id: str,
                                  node_id: str | None = None) -> Path:
        """拼版页左列缩略图缓存（每页取第一张源图，``book_key`` 命名）。

        ⚠️ 与独立拼图页的 ``singletask/imposition/`` **各归各**（用户
        2026-10-04 明确「singletask 和 taskdetail 不是一回事」）：任务缓存
        随任务目录走，``delete_task`` 整体清理时一并清掉；两边只共用组件与
        ``ImageThumbCacheWorker``，**不共用缓存根**。
        """
        return self.thumbnails_dir(task_id, "imposition", node_id)

    def imposition_page_thumbs_dir(self, task_id: str,
                                   node_id: str | None = None) -> Path:
        """拼版**页面效果缩略图实体**目录：``tasks/<id>/thumbnails/imposition_pages/``。

        与 :meth:`imposition_thumbnails_dir`（页内**单张源图**的缩略图）
        不是一层：这里放按版面合成的**整页**实体，``page1.jpg`` 从第一页
        起数，映射数据（页号 ↔ 文件 ↔ 内容签名）在同目录 ``index.json``
        （用户 2026-10-09：「缩略图实体其实没有生成落地……组合成拼版图片
        应该另外放在一个目录中，直接按照 page1 page2 命名，注意做好映射
        数据」）。随任务目录走，``delete_task`` 一并清掉。

        ⚠️ 按**节点**取（B 方案）：两个「图片拼版」节点各有各的版面文档与
        合成产物，缩略图实体也跟着分（``imposition_pages[~<节点>]``）。
        """
        return self.thumbnails_dir(task_id, "imposition_pages", node_id)

    def copy_source_to_task(self, task_id: str, source_path: Path) -> Path:
        """导入时在任务目录下保留一份源文件副本（原子落地）。

        ⚠️ 复制本身可能是在**后台线程**里做的（见
        ``desktop/workers/serial_jobs.py``），而详情页/预览随时会来读这份
        副本，所以走 ``copy_file_atomic``：写 ``.part`` 再 ``os.replace``，
        别人不会读到半截 PDF。
        """
        target = self.task_dir(task_id) / source_path.name
        return copy_file_atomic(source_path, target)

    def source_copy_path(self, task_id: str) -> Path | None:
        """任务目录里的 PDF 备份路径；没有备份返回 None。

        ⚠️ 后续所有操作（详情页预览、extract 入参…）**都必须用它**，不能用
        ``task['source_path']``：源文件在用户磁盘上，会被移动/改名/删除，
        一走就「渲染失败」。备份随任务走，任务才是自包含的。
        """
        task_dir = self.task_dir(task_id)
        task = self.get_task(task_id)
        if task:
            candidate = task_dir / Path(str(task.get("source_path") or "")).name
            if candidate.is_file():
                return candidate
        # 兜底：源被改名过（文件名对不上）时，任务目录下唯一的源文件就是备份
        candidates = (
            sorted(
                (
                    path
                    for ext in SOURCE_DOCUMENT_EXTS
                    for path in task_dir.glob(f"*{ext}")
                ),
                key=lambda path: path.name,
            )
            if task_dir.exists()
            else []
        )
        return candidates[0] if candidates else None

    def ensure_source_copy(self, task_id: str) -> Path | None:
        """保证任务目录里有 PDF 备份；缺了就按索引里的 source_path 补一份。

        老任务（导入时复制失败）或备份被误删时靠它自愈；源也一起没了就
        返回 None，调用方负责提示。
        """
        existing = self.source_copy_path(task_id)
        if existing:
            return existing
        task = self.get_task(task_id)
        if not task:
            return None
        source = Path(str(task.get("source_path") or ""))
        if not source.is_file():
            return None
        try:
            return self.copy_source_to_task(task_id, source)
        except OSError:
            return None


