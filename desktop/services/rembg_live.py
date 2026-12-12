# -*- coding: utf-8 -*-
"""去底色参数实时调整的**单页重算**。

用户口径（2026-12-12，取代 2026-11-04 那版）——落点看**本步跑成功过没有**：

- 已经成功执行过 ⇒ 单页结果**直接覆盖** ``stages/rembg[~节点]/<页名>.png``
  （加刷第四步缩略图与 ``rembg_methods`` 侧车）。这就是"更新这一页"：
  切到下一步 / 拼版看到的是同一份新图；
- 还没成功执行过 ⇒ 只落 ``tasks/<任务号>/preview/rembg[~节点]/<页名>.png``
  （草稿，见 ``store.rembg_preview_dir``）：下游此时本来就没有输入（"上一步
  执行，下一步才有数据"），也不该冒出半套没人执行过的图。

落点由宿主（``pages/taskdetail/rembg_live.py::_live_output_dir``）决定，本模块
只负责"给它一个目录就按同一口径算 + 写"。

计算口径与正式阶段同源（``utils.rembg_page`` + ``utils.save_white_as_transparent``）。
"""

from __future__ import annotations

import os
from io import BytesIO
from pathlib import Path

from desktop.utils.files import THUMBNAIL_EDGE
from utils.file_utils import write_bytes_atomic

#: 影响去底色结果的参数键（实时预览"这份参数算过了没有"的快照口径）。
#:
#: ⚠️ **只能有这一份**（2026-11-21）：任务流程第三步（``pages/taskdetail/
#: rembg_live.py``）与独立功能页（``modules/rembg/live.py``）都用它判断要不要
#: 重算。两处各写一份的话，某天给面板加了参数、只改了一处，那一处就会"面板变了
#: 但预览不变"——用户看到的是参数不生效。
REMBG_PREVIEW_PARAM_KEYS: tuple[str, ...] = (
    "algorithm", "window", "k",
    "type", "offset", "seal", "sealcolor", "sealarea", "sealmin_sat",
    "blur", "feather",
    # 取样倍数（用户 2026-12-01）：面板「预处理 → 取样倍数」，1=不取样。
    # 正式执行与预览都直接读面板的这份参数，快照口径必须一致。
    "sample",
)


def _rgb_of(final_arr):
    """去底结果 → ``(H, W, 3)`` RGB 数组（透明 PNG 编码的输入形状）。"""
    import numpy as np

    if final_arr.ndim == 3:
        return final_arr[:, :, :3]
    return np.repeat(final_arr[:, :, None], 3, axis=2)


def _save_thumb(rgb, name: str, thumb_dir: Path) -> None:
    """顺手刷新第四步缩略条用的小图（256px JPEG，白底）。

    与 ``desktop.stages.rembg_stage._save_thumb`` 同一规格（第四步的
    ``_print_thumb_provider`` 按 ``mtime 不旧于成品图`` 判有效，不刷新的话它
    会回落整幅解码）。失败**静默跳过**：缩略图是纯加速件。
    """
    from PIL import Image

    try:
        small = Image.fromarray(rgb, "RGB")
        small.thumbnail((THUMBNAIL_EDGE, THUMBNAIL_EDGE))
        buf = BytesIO()
        small.save(buf, format="JPEG", quality=80)
        write_bytes_atomic(thumb_dir / f"{name}.jpg", buf.getvalue())
    except Exception:  # noqa: BLE001 - 加速件不许拖垮主流程
        pass


def render_page(image_path: str, args: dict, out_dir: str | Path,
                thumb_dir: str | Path | None = None) -> str:
    """单页整图去底色 → 写草稿（``out_dir``），返回结果路径。

    ⚠️ 写入走「同目录 ``.part`` + ``os.replace``」：草稿会被当前查看器读到，
    直接 ``Image.save`` 会让人读到半截 PNG。``.part`` 后缀不在
    ``IMAGE_SUFFIXES`` 里，也不会被当成一页。

    ``thumb_dir``：仅正式产物目录才传（第四步缩略图属于下游数据，草稿不写）；
    ``rembg_methods`` 侧车同理——草稿目录不是 ``stages/`` 下的目录，
    ``rembg_methods_path`` 返回 None，天然不写。
    """
    import utils
    from functions.rembg import load_rgb_and_gray

    out_path_dir = Path(out_dir)
    out_path_dir.mkdir(parents=True, exist_ok=True)

    input_path = Path(image_path)
    algorithm = str(args.get("algorithm", "otsu"))
    offset = int(args.get("offset", 0))
    img_arr, gray_arr = load_rgb_and_gray(input_path)
    threshold = _shared_threshold_for(input_path, gray_arr, algorithm, args)
    final_arr = utils.rembg_page(
        img_arr,
        gray_arr,
        algorithm=algorithm,
        offset=offset,
        window=int(args.get("window", 25)),
        k=float(args.get("k", 0.2)),
        threshold=threshold,
        img_type=int(args.get("type", 1)),
        enable_seal=bool(args.get("seal", False)),
        seal_color=bool(args.get("sealcolor", False)),
        seal_area=int(args.get("sealarea", 80)),
        seal_min_sat=int(args.get("sealmin_sat", 50)),
        blur=int(args.get("blur", 0)),
        feather=int(args.get("feather", 0)),
        sampling=int(args.get("sample", 1)),
    )
    rgb = _rgb_of(final_arr)
    out_path = out_path_dir / f"{Path(image_path).stem}.png"
    part = out_path.with_name(out_path.name + ".part")
    # 草稿只给本步骤屏幕显示用（像素与正式产物一致，编码不追求最小）：
    # 羽化会让结果出现大量灰阶，最高压缩级别在这类图上要慢 30% 以上，
    # 拖慢"改参数 → 预览"的响应；压到 1 级明显更快且像素不变。
    utils.save_white_as_transparent(rgb, part, compress_level=1)
    os.replace(part, out_path)
    if thumb_dir:
        _save_thumb(rgb, Path(image_path).stem, Path(thumb_dir))
    _record_method(out_path_dir, Path(image_path).stem, str(args.get("algorithm", "otsu")))
    return str(out_path)


def _shared_threshold_for(image_path: Path, gray, algorithm: str,
                          args: dict) -> int | None:
    """实时预览的**同页共享阈值**；不适用（无上游 detect / 局部算法 / 单图）返回 None。

    与全量执行同一规则：最近上游 detect 的 ``boxes.json`` 提交计划里同一源页的
    左右裁图合成一组，非占位成员合并统计；占位图不参与统计，但用组阈值出图。
    """
    boxes_path = args.get("_boxes_path")
    if not boxes_path:
        return None
    from desktop.services.rembg_groups import group_of
    from utils.rembg_algorithms import (
        LOCAL_ALGORITHM_KEYS,
        THRESHOLD_MAX,
        THRESHOLD_MIN,
        get_algorithm,
    )

    if algorithm in LOCAL_ALGORITHM_KEYS:
        return None
    import utils

    try:
        files = utils.collect_image_files(image_path.parent, False)
    except Exception:  # noqa: BLE001 - 读目录失败就退回逐图
        return None
    group = group_of(files, image_path, boxes_path)
    if len(group) < 2:
        return None

    algorithms = {
        str(key): str(value)
        for key, value in (args.get("algorithms") or {}).items()
    }

    def algo_of(member) -> str:
        return str(algorithms.get(member.label, algorithm))

    current = next((m for m in group if Path(m.path) == image_path), None)
    # 占位图不套用组阈值：它自己单独计算（用户 2026-10-25）。
    if current is None or current.placeholder or algo_of(current) != algorithm:
        return None
    real = [m for m in group if not m.placeholder]
    keys = {algo_of(m) for m in real}
    if len(keys) != 1:
        return None
    shared_algorithm = next(iter(keys))
    if shared_algorithm != algorithm or shared_algorithm in LOCAL_ALGORITHM_KEYS:
        return None

    grays = []
    for member in real:
        if Path(member.path) == image_path:
            grays.append(gray)
            continue
        try:
            from functions.rembg import load_rgb_and_gray

            _image, sibling_gray = load_rgb_and_gray(Path(member.path))
            grays.append(sibling_gray)
        except Exception:  # noqa: BLE001 - 对侧读不到就只用现有成员
            continue
    if not grays:
        return None
    blur = int(args.get("blur", 0))
    try:
        # 组阈值与逐页掩码必须吃**同一份预处理后的灰度**（与全量执行同口径），
        # 否则预览里的同页左右裁图会与正式产物对不齐。
        base = get_algorithm(shared_algorithm).shared_threshold([
            utils.preprocess_gray(member_gray, blur)
            for member_gray in grays
        ])
    except Exception:  # noqa: BLE001 - 合并失败退回逐图
        return None
    if base is None:
        return None
    offset = int(args.get("offset", 0))
    return min(max(int(base) + offset, THRESHOLD_MIN), THRESHOLD_MAX)


def _record_method(out_dir: Path, stem: str, algorithm: str) -> None:
    """把这一页实际使用的算法写进 ``rembg_methods`` 侧车（失败静默）。

    ⚠️ 只对**正式产物目录**有效：``rembg_methods_path`` 只认 ``stages/`` 下的
    目录，草稿目录（``tasks/<任务号>/preview/...``）返回 None ⇒ 预览不会冒充
    "正式执行记录"（用户 2026-11-04）。
    """
    try:
        from desktop.steps.ports import rembg_methods_path
        from desktop.store.json_io import read_json, write_json

        path = rembg_methods_path(out_dir)
        if path is None:
            return
        data = read_json(path, {})
        if not isinstance(data, dict):
            data = {}
        data[str(stem)] = str(algorithm)
        write_json(path, data)
    except Exception:  # noqa: BLE001 - 记录不是主流程
        pass
