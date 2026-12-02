"""YOLO ONNX 检测封装：模型加载与页面内容框检测。

此模块封装了 YOLO 目标检测模型的使用，提供两个核心功能：

1. **模型加载** (`load_yolo_model`)
   延迟加载 + 模块级单例 + 双重检查锁，确保多线程下模型只加载一次。
   权重文件：`static/weights/` 下由 `utils.data_package.resolve_weights` 选出的
   **生效那一份**（目录里可同时存在 `bookcontent.onnx` 与多个
   `bookcontent-v<版本>.onnx`，只有一份生效；一份都没有时自动联网下载最新）。

   推理后端是 **ONNX Runtime（CPU）**，不再依赖 torch / ultralytics：
   打包产物只带 onnxruntime，启动与加载都快得多，也不再需要 GPU 相关探测。

2. **页面内容框检测** (`detect_content_boxes`)
   生效权重是**两类**模型，两类对一页而言互斥：

   - ``harfcontent``（半幅，即原 `bookcontent` 改名）——双栏排版中的**一栏**。
     双页扫描时一页出左右两栏，故按检测框水平中心与图像中线的关系分为
     left / right 两组，供 crop / cropremove 使用；
   - ``fullcontent``（整幅）——整页只有一个内容区（单页排版）。它**只有
     一个框**，不参与左右分割，否则会被中线误判成某一半。

   ⚠️ **类别名决定路由，不靠几何猜**：`harfcontent` 的框宽实测约 43%、
   `fullcontent` 约 95%，但单栏书的 ``harfcontent`` 框也可能横跨整幅
   （实测最宽 98.5%）。用宽度阈值区分二者并不可靠，所以一律按模型的
   **类别号**路由（类别号由 `model.names` 按**类名**解析，见
   :func:`_content_class_ids`）。

   模型偶尔会在同一页同时给出两类（实测把推理尺寸调到 1280 时会出现
   「整幅-半幅-整幅-半幅」四个框），因此检测后按**互斥规则**强制消解
   （见 :func:`resolve_content_boxes`）：窄整幅剔除 → 双半幅压制整幅 →
   单半幅与整幅比置信度。返回结果保证两类互斥，`notes` 说明触发了哪条规则。

左右分割算法（仅对半幅）:
    以图像宽度一半为分界线，检测框中心 cx < w/2 归入 left，否则归入 right。
    每组按面积降序排序，调用方取 [0] 即可获得最大候选框。
"""

import ast
import os
import threading
import time
from pathlib import Path
from typing import Dict, List, NamedTuple, Tuple

import cv2
import numpy as np

# pylint: disable=no-member  # cv2 是 C 扩展，pylint 静态分析认不出 resize 等成员

# ---------------------------------------------------------------- 推理常量
#: ONNX 模型默认输入边长（训练时 imgsz=640）。模型若是动态输入，就按这个尺寸
#: 做 letterbox；静态输入则直接采用模型自带的 H/W。
DEFAULT_IMGSZ = 640

#: 模型原始输出的置信度阈值（与 ultralytics 预测默认值一致）。
CONF_THRESHOLD = 0.25

#: NMS 的 IoU 阈值（与 ultralytics 预测默认值一致）。
IOU_THRESHOLD = 0.7

#: letterbox 填充色（YOLO 训练/推理约定的灰底）。
PAD_VALUE = 114

#: 内容类别名。生效权重的 `names` 就是这两个，
#: 但这里只用于**按名解析类别号**（见 :func:`_content_class_ids`），
#: 不假设它们在 `names` 里的下标顺序。
CONTENT_CLASS_HARF = "harfcontent"
CONTENT_CLASS_FULL = "fullcontent"

# 模块级单例：已加载的 ONNX 模型实例
_YOLO_MODEL = None
# 线程锁：保护多线程下的首次加载
_YOLO_LOCK = threading.Lock()
#: 本进程**实际执行加载**时花掉的秒数（未加载过为 0.0）。
#: 用它的调用方（常驻服务）要把这笔开销单独报出来——它必须能被单独计时，
#: 否则会落到"第一张图"的耗时里，看起来像某一张特别慢。
_LOAD_SECONDS = 0.0


def model_path() -> Path:
    """**当前生效**的 YOLO 权重路径（解析规则只此一处）。

    权重路径同时被三处用到——真正加载模型、给用户打印、以及常驻 YOLO 服务的
    身份指纹（见 `functions/yolo_service.py`）。三处各写一遍候选列表迟早会
    漂移，所以统一收在这里。

    ⚠️ 权重目录里可能同时躺着 ``bookcontent.onnx`` 与 ``bookcontent-v105.onnx``：
    到底是哪一份由 ``utils/data_package.resolve_weights`` 按 sidecar 判定
    （多个权重只有一个生效），这里**不写死文件名**。

    返回:
        生效权重文件的绝对路径（绝对路径形态见 ``utils.data_package``）。

    异常:
        FileNotFoundError: 权重目录里一份可用权重都没有（安装损坏 / 用户清空了
            目录）。此时调用方（:func:`load_yolo_model`）会尝试联网补齐。
    """
    # ⚠️ 路径口径**不在这里**：权重目录/文件名/生效判定由 ``utils.data_package``
    #    统一负责（那份 sidecar 的版本记录也放在同一个目录旁，两处各写一份
    #    ``static/weights`` 迟早漂移）。
    from utils.data_package import LOCAL_WEIGHTS_NAME, resolve_weights, weights_dir

    resolved = resolve_weights()
    if resolved is None:
        raise FileNotFoundError(
            "未找到可用的 YOLO 模型权重：权重目录里既没有 bookcontent.onnx，\n"
            "也没有任何 bookcontent-v<版本>.onnx。\n"
            f"  权重目录：{weights_dir()}\n"
            f"（生效文件由 {weights_dir() / 'bookcontent.version.json'} 的 name 指定；"
            f"该文件缺失时回退 {LOCAL_WEIGHTS_NAME}。）"
        )
    if resolved.suffix.lower() != ".onnx":
        raise FileNotFoundError(
            f"当前生效权重不是 ONNX 模型：{resolved.name}\n"
            "本版本已改用 ONNX Runtime（CPU）推理，请把 bookcontent-v<版本>.onnx "
            f"放进权重目录：{weights_dir()}"
        )
    return resolved


#: 上次打印的下载进度档位（25% 一档）；只用于命令行刷进度，避免每 64KB 刷一行。
_LAST_DOWNLOAD_BUCKET = -1


def _print_download_progress(written: int, total: int) -> None:
    """把权重下载进度按 25% 一档打到 stdout。

    ⚠️ 只在串行路径（CLI / 常驻服务加载）用：这段输出落到终端或服务日志里，
    让用户看到"在下，不是卡死"。桌面端有自己的进度窗，不走这里。
    """
    global _LAST_DOWNLOAD_BUCKET
    if not total:
        return
    bucket = min(4, int(written * 4 / total))
    if bucket != _LAST_DOWNLOAD_BUCKET:
        _LAST_DOWNLOAD_BUCKET = bucket
        print(f"  权重下载进度 {bucket * 25}%")


def _resolve_or_fetch_weights() -> Path:
    """解析生效权重；**一份都没有**时联网下载最新（用户 2026-10-22 的最后一级退路）。

    ⚠️ 只在本机缺权重时才打网络：正常情况下 :func:`model_path` 是纯本地判断，
    绝不会因为"也许有新版本"去连网。
    ⚠️ ``GUJI_NO_WEIGHTS_DOWNLOAD=1`` 可关掉这条退路（离线环境/自测），此时保持
    原来的 FileNotFoundError 语义。
    """
    try:
        return model_path()
    except FileNotFoundError:
        if os.environ.get("GUJI_NO_WEIGHTS_DOWNLOAD"):
            raise

    from utils.data_package import WeightsDownloadError, ensure_weights_online

    global _LAST_DOWNLOAD_BUCKET
    _LAST_DOWNLOAD_BUCKET = -1
    print("未找到本地模型权重，正在从数据包仓库下载最新权重…")
    try:
        path = ensure_weights_online(on_progress=_print_download_progress)
    except (WeightsDownloadError, OSError) as exc:
        raise FileNotFoundError(
            "未找到本地 YOLO 模型权重，且联网下载失败"
            f"（{exc}）。\n"
            "请检查网络后重试；桌面端也可从菜单「帮助 → 检查数据包」手动更新，"
            "或直接把 bookcontent.onnx 放进权重目录。"
        ) from exc
    print(f"权重已就绪: {path}")
    return path


def is_model_loaded() -> bool:
    """本进程是否已加载过 YOLO（常驻服务用它对外汇报，便于确认复用）。"""
    return _YOLO_MODEL is not None


def load_seconds_used() -> float:
    """本进程**实际执行**加载模型时花掉的秒数；没加载过则为 0.0。

    调用方（常驻服务）据此把这笔开销**单独报一次**，而不是算进某一张图的
    检测耗时——"第一张图要 5 秒"看起来像图的问题，其实是模型在加载。
    """
    return _LOAD_SECONDS


def _static_input_hw(shape) -> Tuple[int, int] | None:
    """取 ONNX 输入的静态 ``(高, 宽)``；动态维度（字符串）返回 ``None``。"""
    dims = list(shape or ())
    if len(dims) != 4:
        return None
    height, width = dims[2], dims[3]
    if isinstance(height, int) and isinstance(width, int) and height > 0 and width > 0:
        return height, width
    return None


def _read_class_names(session) -> Dict[int, str]:
    """从 ONNX 元数据读类名映射；读不到时退回项目固定的两类顺序。"""
    try:
        meta = session.get_modelmeta().custom_metadata_map or {}
        raw = meta.get("names")
    except Exception:  # noqa: BLE001 - 元数据缺失不影响推理
        raw = None
    if raw:
        try:
            parsed = ast.literal_eval(raw)
            if isinstance(parsed, dict):
                return {int(k): str(v) for k, v in parsed.items()}
            if isinstance(parsed, (list, tuple)):
                return {i: str(v) for i, v in enumerate(parsed)}
        except (ValueError, SyntaxError, TypeError):
            pass
    return {0: CONTENT_CLASS_HARF, 1: CONTENT_CLASS_FULL}


def _letterbox(image_bgr: np.ndarray, new_hw: Tuple[int, int]):
    """等比缩放 + 灰底填充到 ``new_hw``，返回 ``(画布, 缩放比, 左侧填充, 顶部填充)``。"""
    height, width = image_bgr.shape[:2]
    new_h, new_w = new_hw
    ratio = min(new_h / height, new_w / width)
    resized_w = max(1, int(round(width * ratio)))
    resized_h = max(1, int(round(height * ratio)))
    if (resized_w, resized_h) != (width, height):
        image_bgr = cv2.resize(
            image_bgr, (resized_w, resized_h), interpolation=cv2.INTER_LINEAR
        )
    pad_w = new_w - resized_w
    pad_h = new_h - resized_h
    left = pad_w // 2
    top = pad_h // 2
    canvas = cv2.copyMakeBorder(
        image_bgr, top, pad_h - top, left, pad_w - left,
        cv2.BORDER_CONSTANT, value=(PAD_VALUE, PAD_VALUE, PAD_VALUE),
    )
    return canvas, ratio, left, top


def _nms_single_class(boxes: np.ndarray, scores: np.ndarray, threshold: float) -> List[int]:
    """单类别 NMS，返回保留下来的**下标**（相对传入数组）。"""
    x1, y1, x2, y2 = (boxes[:, i] for i in range(4))
    areas = np.maximum(0.0, x2 - x1) * np.maximum(0.0, y2 - y1)
    order = scores.argsort()[::-1]
    keep: List[int] = []
    while order.size:
        current = int(order[0])
        keep.append(current)
        if order.size == 1:
            break
        rest = order[1:]
        xx1 = np.maximum(x1[current], x1[rest])
        yy1 = np.maximum(y1[current], y1[rest])
        xx2 = np.minimum(x2[current], x2[rest])
        yy2 = np.minimum(y2[current], y2[rest])
        inter = np.maximum(0.0, xx2 - xx1) * np.maximum(0.0, yy2 - yy1)
        union = areas[current] + areas[rest] - inter
        iou = inter / np.maximum(union, 1e-9)
        order = rest[iou <= threshold]
    return keep


def _nms(
    boxes: np.ndarray, scores: np.ndarray, classes: np.ndarray, threshold: float
) -> List[int]:
    """按类别分别做 NMS（与 ultralytics 默认的 class-aware NMS 一致）。"""
    keep: List[int] = []
    for cls in np.unique(classes):
        index = np.nonzero(classes == cls)[0]
        local = _nms_single_class(boxes[index], scores[index], threshold)
        keep.extend(int(index[i]) for i in local)
    keep.sort(key=lambda i: float(scores[i]), reverse=True)
    return keep


class OnnxYoloModel:
    """ONNX Runtime（CPU）推理封装，对外保持与旧 YOLO 模型同形的 ``names``。

    :meth:`raw_boxes` 返回与 :func:`resolve_content_boxes` 约定一致的原始框
    列表 ``[(cls_id, conf, x1, y1, x2, y2), …]``，已经完成 letterbox 还原与 NMS。
    """

    def __init__(self, weights: Path):
        import onnxruntime as ort  # noqa: PLC0415 - 延迟导入，保持 utils 轻量

        options = ort.SessionOptions()
        options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        self._session = ort.InferenceSession(
            str(weights),
            sess_options=options,
            providers=["CPUExecutionProvider"],
        )
        inputs = self._session.get_inputs()
        if not inputs:
            raise RuntimeError(f"ONNX 模型没有输入：{weights}")
        self._input_name = inputs[0].name
        self._input_hw = _static_input_hw(inputs[0].shape)
        self.names = _read_class_names(self._session)

    def warm_up(self) -> None:
        """跑一次空推理，把首次推理的惰性初始化坐实（多线程下不会重复初始化）。"""
        height, width = self._input_hw or (DEFAULT_IMGSZ, DEFAULT_IMGSZ)
        blob = np.zeros((1, 3, height, width), dtype=np.float32)
        self._session.run(None, {self._input_name: blob})

    def raw_boxes(
        self,
        image_bgr: np.ndarray,
        conf_threshold: float = CONF_THRESHOLD,
        iou_threshold: float = IOU_THRESHOLD,
    ) -> List[tuple]:
        """执行一次推理，返回 ``[(类别号, 置信度, x1, y1, x2, y2), …]``。"""
        height, width = image_bgr.shape[:2]
        input_hw = self._input_hw or (DEFAULT_IMGSZ, DEFAULT_IMGSZ)
        canvas, ratio, pad_x, pad_y = _letterbox(image_bgr, input_hw)

        blob = canvas[:, :, ::-1].transpose(2, 0, 1)
        blob = np.ascontiguousarray(blob, dtype=np.float32) / 255.0
        outputs = self._session.run(None, {self._input_name: blob[None, ...]})
        pred = np.asarray(outputs[0])
        if pred.ndim == 3:
            pred = pred[0]

        # ONNX 导出一般是 (通道, 锚点)，个别版本是 (锚点, 通道)；按通道数判定。
        channels = 4 + max(1, len(self.names))
        if pred.shape[0] == channels and pred.shape[1] != channels:
            pred = pred.T
        if pred.shape[0] == 0 or pred.shape[1] < 5:
            return []

        scores = pred[:, 4:]
        classes = scores.argmax(axis=1)
        confidences = scores.max(axis=1)
        selected = np.nonzero(confidences >= conf_threshold)[0]
        if selected.size == 0:
            return []

        centers = pred[selected, :2]
        sizes = pred[selected, 2:4]
        xy1 = centers - sizes / 2.0
        xy2 = centers + sizes / 2.0
        boxes = np.concatenate([xy1, xy2], axis=1)

        # letterbox 还原：先减填充、再除缩放比，最后夹回原图范围。
        boxes[:, [0, 2]] = (boxes[:, [0, 2]] - pad_x) / ratio
        boxes[:, [1, 3]] = (boxes[:, [1, 3]] - pad_y) / ratio
        boxes[:, [0, 2]] = boxes[:, [0, 2]].clip(0, width)
        boxes[:, [1, 3]] = boxes[:, [1, 3]].clip(0, height)

        selected_classes = classes[selected]
        selected_confidences = confidences[selected]
        keep = _nms(boxes, selected_confidences, selected_classes, iou_threshold)
        return [
            (
                int(selected_classes[i]),
                float(selected_confidences[i]),
                float(boxes[i, 0]),
                float(boxes[i, 1]),
                float(boxes[i, 2]),
                float(boxes[i, 3]),
            )
            for i in keep
        ]


def load_yolo_model() -> OnnxYoloModel:
    """延迟加载 ONNX 模型并返回单例实例。

    使用双重检查锁定（double-checked locking）确保线程安全：
    先无锁检查 → 再加锁检查 → 最后加载，避免每次调用都竞争锁。

    ⚠️ 单例只保证**进程内**复用。跨进程复用模型要靠常驻服务
    （`functions/yolo_service.py`）——每次点「检测」都是新的 worker 子进程，
    进程一退模型就没了，这里再单例也救不了第二次调用。

    返回:
        :class:`OnnxYoloModel` 实例（CPU 推理）。

    异常:
        FileNotFoundError: 权重目录里一份 ONNX 权重都没有，**且**联网补齐也失败
            （见 :func:`_resolve_or_fetch_weights`）。
    """
    global _YOLO_MODEL
    if _YOLO_MODEL is not None:
        return _YOLO_MODEL

    with _YOLO_LOCK:
        if _YOLO_MODEL is not None:
            return _YOLO_MODEL

        # 权重路径先解析（很快；本机缺权重时会联网补齐），这样"正在加载"能
        # **先**打出来——用户在接下来那几秒里至少知道程序在干什么。
        resolved = _resolve_or_fetch_weights()
        print(f"正在加载 ONNX 模型: {resolved}")

        started = time.perf_counter()
        _YOLO_MODEL = OnnxYoloModel(resolved)
        loaded_at = time.perf_counter()
        # 在**加载锁内、单线程**先跑一次空推理，把首次推理的惰性初始化坐实。
        _YOLO_MODEL.warm_up()
        elapsed = time.perf_counter() - started
        # 记下来供调用方单独报出（常驻服务把它回给客户端，见 load_seconds_used）：
        # 忘了这一句，服务就会永远报"加载 0 秒"，客户端于是以为模型早就在内存里，
        # 日志里那句"加载 ONNX 模型完成: 用时 X s"再也不会出现。
        global _LOAD_SECONDS
        _LOAD_SECONDS = elapsed
        print(
            f"加载 ONNX 模型完成: 用时 {elapsed:.1f} s"
            f"（创建会话 {loaded_at - started:.1f} s，"
            f"预热 {elapsed - (loaded_at - started):.1f} s，"
            f"推理设备 CPU）"
            "；同一进程内后续检测直接复用"
        )
        return _YOLO_MODEL


#: 规则1：整幅(fullcontent)框宽必须 **>** 图像宽度 × 该比例，否则视为失败检测剔除。
#: 依据：fullcontent 的语义就是「整幅内容区」——宽度不到七成的框不可能是整幅。
#: 实测：训练集里真整幅框宽 p5=88%（均值 95%），而模型误判出来的「窄整幅」
#: 只有 ~45%（一栏的宽度），70% 正好卡在两者之间。
#: 该规则与参考实现 `gujitrain/test/predict_bookcontent.py` 的
#: ``FULL_MIN_WIDTH_RATIO`` 一致。
FULL_MIN_WIDTH_RATIO = 0.70


class ContentBoxes(NamedTuple):
    """一页的内容框检测结果（**已按互斥规则消解**），按类别分流。

    属性:
        left_boxes: 半幅框中中心在中线左侧的（面积降序）。
        right_boxes: 半幅框中中心在中线右侧的（面积降序）。
        full_boxes: 整幅框（面积降序，至多一个）。
        notes: 互斥消解**实际触发**的规则说明（人读，供调用方打日志）；
            没有触发任何规则时为空元组。消解之后两类必然互斥，
            因此 left/right 与 full 不会同时非空。

    每个 box = ``(x1, y1, x2, y2, area, conf)``，坐标为整数像素值。
    """

    left_boxes: List[tuple]
    right_boxes: List[tuple]
    full_boxes: List[tuple]
    notes: Tuple[str, ...] = ()


def _content_class_ids(model: object) -> Tuple[int, int]:
    """从模型 ``names`` 里解析 ``(harfcontent_id, fullcontent_id)``。

    ⚠️ 按**类名**解析而不是写死 0/1：训练 yaml 里 `names` 的顺序将来若调整，
    这里的路由仍然正确。某个类名在 `names` 里不存在时返回 ``-1``（永不匹配），
    于是单类模型也能正确退化：只有 harfcontent 的模型不会产出整幅框，反之亦然。

    只有**拿不到任何 names 信息**时（老权重没有 names）才退回 ``(0, 1)``——
    与当前 `data/bookcontent/bookcontent.yaml` 的顺序一致。
    """
    names = getattr(model, "names", None)
    if isinstance(names, dict):
        index = {str(v): int(k) for k, v in names.items()}
    elif isinstance(names, (list, tuple)):
        index = {str(v): i for i, v in enumerate(names)}
    else:
        index = {}
    if not index:
        return 0, 1
    return index.get(CONTENT_CLASS_HARF, -1), index.get(CONTENT_CLASS_FULL, -1)


def _split_by_center(boxes: List[tuple], mid_x: float):
    """按框的水平中心把一组框分成左右两组（cx < mid_x 归左）。"""
    left, right = [], []
    for box in boxes:
        cx = (box[0] + box[2]) / 2.0
        (left if cx < mid_x else right).append(box)
    return left, right


def resolve_content_boxes(
    raw_boxes, img_w: float, harf_id: int, full_id: int
) -> Tuple[List[tuple], List[tuple], List[tuple], Tuple[str, ...]]:
    """按**互斥规则**消解 harfcontent / fullcontent，返回 (left, right, full, notes)。

    与参考实现 `gujitrain/test/predict_bookcontent.py::resolve_boxes` **同规则**
    （规则顺序即优先级）：

    1. **窄整幅剔除**：整幅框宽必须 > ``img_w × FULL_MIN_WIDTH_RATIO``（0.70），
       否则判为失败检测直接剔除；
    2. **双半幅压制整幅**：harfcontent ≥ 2 个 → 整幅框一律不存在（全删）——
       两栏都检出来了，整幅一定是错的；
    3. **单半幅与整幅比置信度**：harfcontent 恰好 1 个 → 取置信度最高的整幅框
       与它比，整幅**严格更高**才留整幅（平局留半幅）；没有 harfcontent 时
       整幅原样保留。

    参数:
        raw_boxes: 模型原始输出 ``[(cls_id, conf, x1, y1, x2, y2), …]``，未过滤。
        img_w: 图像宽度（规则1 的基准）。
        harf_id / full_id: 两类各自的类别号；``-1`` 表示该类不存在。

    返回:
        ``(left_boxes, right_boxes, full_boxes, notes)``。前三个均为面积降序的
        ``(x1,y1,x2,y2,area,conf)``；``notes`` 是消解说明（人读，只含**真的触发**
        的规则）。

    ⚠️ 「两类互斥」是就**已登记的两个类别**而言的：未知类别（将来若再添类别）
    一律按半幅处理、且**不参与**上述三条规则的计数与置信度比较——既不丢框，
    也不会让它误压制整幅框。真出现第三类时，应把它当作新的语义在
    `PageBoxes` / 槽位约定里显式建模，而不是靠这里兜底。
    """
    half, full_valid, others = [], [], []
    narrow_full = 0
    for cls, conf, x1, y1, x2, y2 in raw_boxes:
        area = (x2 - x1) * (y2 - y1)
        item = (int(x1), int(y1), int(x2), int(y2), area, float(conf))
        if cls == full_id:
            # 规则1：整幅框必须够宽，否则是"把某一栏误判成整幅"
            if (x2 - x1) / img_w > FULL_MIN_WIDTH_RATIO:
                full_valid.append(item)
            else:
                narrow_full += 1
        elif cls == harf_id:
            half.append(item)
        else:
            others.append(item)

    notes: List[str] = []
    if narrow_full:
        notes.append(
            f"剔除{narrow_full}个整幅框(宽≤{int(FULL_MIN_WIDTH_RATIO * 100)}%)"
        )

    kept_half, kept_full = half, full_valid
    if len(half) >= 2:
        # 规则2：两栏都出来了，整幅一定是错的
        kept_full = []
        if full_valid:
            notes.append(
                f"剔除{len(full_valid)}个整幅框(与{len(half)}个半幅框冲突)"
            )
    elif len(half) == 1:
        # 规则3：只剩一个半幅时，与置信度最高的整幅比置信度（整幅须**严格更高**）
        if full_valid:
            best_full = max(full_valid, key=lambda b: b[5])
            if best_full[5] > half[0][5]:
                kept_half = []
                notes.append(
                    f"剔除半幅框(置信度{half[0][5]:.2f}<整幅{best_full[5]:.2f})"
                )
            else:
                kept_full = []
                notes.append(
                    f"剔除{len(full_valid)}个整幅框"
                    f"(最高{best_full[5]:.2f}≤半幅{half[0][5]:.2f})"
                )

    # 我们的槽位只需要**一个**整幅框：多个有效整幅时取面积最大者（参考实现
    # 会把它们全留下并计入统计，本项目的下游只有一个整幅槽位）。
    if len(kept_full) > 1:
        kept_full = [max(kept_full, key=lambda b: b[4])]

    mid_x = img_w / 2.0
    left, right = _split_by_center(kept_half + others, mid_x)
    left.sort(key=lambda b: b[4], reverse=True)
    right.sort(key=lambda b: b[4], reverse=True)
    full = sorted(kept_full, key=lambda b: b[4], reverse=True)
    return left, right, full, tuple(notes)


def detect_content_boxes(image_bgr: np.ndarray, model: object) -> ContentBoxes:
    """使用 YOLO（ONNX Runtime）检测页面内容框，按类别分流并按**互斥规则消解**。

    算法:
    1. 模型推理，取全部框的 ``(类别, 置信度, 坐标)``；
    2. 按类别号分流（``fullcontent`` 与其余分开）；
    3. 调用 :func:`resolve_content_boxes` 消解两类冲突（窄整幅剔除、双半幅压制
       整幅、单半幅与整幅比置信度），保证返回结果**两类互斥**；
    4. 半幅框按中线分左右，各组按面积降序（最大框排在 [0]）。

    参数:
        image_bgr: BGR 格式图像（cv2 读取的默认格式）。
        model: :class:`OnnxYoloModel` 实例。

    返回:
        :class:`ContentBoxes`（已消解；`notes` 说明触发了哪条规则）。
    """
    width = image_bgr.shape[1]
    raw_boxes = model.raw_boxes(image_bgr)  # type: ignore[attr-defined]
    harf_id, full_id = _content_class_ids(model)
    left, right, full, notes = resolve_content_boxes(
        raw_boxes, width, harf_id, full_id
    )
    return ContentBoxes(left, right, full, notes)
