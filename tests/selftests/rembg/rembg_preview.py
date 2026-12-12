# -*- coding: utf-8 -*-
"""第三步（去底色）预览的**显示源解析**自测——不依赖 extract/rembg 管道。

为什么要单独一个模块：管道级断言在 ``rembg.py``，但它 ``DEPENDS=["detect"]``
→ 一路依赖到 ``extract`` 的真实子进程，**跑不了管道的环境里整条都跳过**。
于是第三步的"显示哪张图"这段逻辑长期没有可执行的护栏——2026-09-24 把区域
规则抽成 ``_resolve_source()`` 时漏改一处 ``result_img``，``_load_display``
直接 ``NameError``（预览永远停在"正在加载…"），全部护栏照样绿。

本模块用**临时图片 + 注入的 provider** 直接驱动 `_load_display`，不碰管道。
⚠️ provider 必须经 ``set_images(...)`` 传进去：``set_images`` 会把三个
provider 一律赋成入参（默认 None），先在控件上设、再调 set_images 会被清掉。

断言线：
1. 无去底色结果 + 「去底色结果」形态 → 回落原图，说明文案点明"尚未生成"；
2. 有去底色结果 → 取结果图；
3. 切到「原图」形态 → 即使有结果也显示原图；
4. 单框条目 → 区域参数是「该框 + border」；
5. 双框页 → 两条条目（每框一条），各自带自己的框；
6. 区域参数抛异常 → 提示「区域计算失败」，且**不抛**出去；
7. 图片不存在 → 提示「暂无图片」，且**不抛**出去；
8. 放大弹窗与主预览**同源**：源不存在时 `_zoom_target` 也返回 None；
9. 反复切换形态/重载/刷新都不得抛异常（本次回归的形态）；
10. 图片边缘的虚线只在去底色页画；
11. **切图不闪**（用户 2026-12-12）：换页只解码一次、不清画布；屏幕上已经
    就是那份像素时连解码都不发；结果文件被覆盖时必须重载（判据不能挡住新图）。
"""

from __future__ import annotations

import tempfile
from pathlib import Path

NAME = "rembg_preview"
DEPENDS: list[str] = []
TITLE = "第三步预览显示源"

BOX_L = [10, 20, 300, 700]
BOX_R = [320, 20, 590, 700]


def run(ctx) -> None:
    from PySide6.QtGui import QColor, QImage

    from desktop.components.viewers.rembg_viewer import RembgPreviewWidget
    from tests.selftests._context import ok, pump

    app = ctx.app
    tmp = Path(tempfile.mkdtemp(prefix="guji_rembg_preview_"))

    src = tmp / "src" / "1.png"
    src.parent.mkdir()
    image = QImage(600, 800, QImage.Format.Format_RGB32)
    image.fill(QColor("#ffffff"))
    image.save(str(src))

    result_dir = tmp / "rembg"
    result_dir.mkdir()
    result = result_dir / "1.png"          # 与源同名 → 会被认成"该页的结果"
    result_image = QImage(600, 800, QImage.Format.Format_RGB32)
    result_image.fill(QColor("#f0e8d8"))
    result_image.save(str(result))
    no_result_dir = tmp / "no_such_dir"    # 目录不存在 = 还没有结果

    def providers(border=None, boxes=(BOX_L, BOX_R)):
        """provider 与控件一起给（set_images 会把它们原样装到控件上）。"""
        return (lambda _p: list(boxes), lambda: border)

    def load(rembg_dir, pair=(None, None), paths=(src,)):
        """装清单 + 驱动一次显示；异常必须冒出来，才能被本模块抓住。"""
        widget = RembgPreviewWidget()
        widget.set_images(
            list(paths), rembg_dir,
            boxes_provider=pair[0], border_provider=pair[1],
        )
        widget._load_display()  # 显式再来一次：这是出过 NameError 的那个入口
        pump(app, times=4)
        return widget

    # ---- 1. 没有去底色结果：回落原图 + 明确文案 ----
    widget = load(no_result_dir, providers())
    ok("没有结果时回落到原图并加载成功", widget.view.has_image, widget.view.text())
    ok("没有结果时说明文案点明「尚未执行去底色」",
       "尚未执行去底色" in widget.toggle_caption.text(),
       widget.toggle_caption.text())
    ok("没有结果时放大弹窗仍可取源（显示原图）",
       widget._zoom_target(0) is not None, "")
    widget.deleteLater()

    # ---- 2. 有结果：取结果图 ----
    widget = load(result_dir, providers())
    ok("有结果时加载成功", widget.view.has_image, "")
    ok("有结果时说明文案是「去底色结果」",
       widget.toggle_caption.text().startswith("去底色结果"),
       widget.toggle_caption.text())
    target = widget._zoom_target(0)
    ok("有结果时放大弹窗取到同一条目",
       target is not None and target.stem == "1", "")

    # ---- 3. 切到「原图」形态：有结果也显示原图 ----
    widget._set_mode("original")
    pump(app, times=4)
    ok("切到原图形态后加载成功且文案是「原图」",
       widget.view.has_image and widget.toggle_caption.text().startswith("原图"),
       widget.toggle_caption.text())
    widget.deleteLater()

    # ---- 4/5. 区域参数：单框条目各自带自己的框 ----
    widget = load(result_dir, providers(border="5"))
    entry = widget._entries[0]
    source, effect, has_result, _error = widget._resolve_source(entry)
    ok("单框条目：区域参数=该框 + border",
       effect == {"boxes": [entry["box"]], "border": "5"},
       f"{effect} / entry.box={entry['box']}")
    ok("能取到结果图（结果优先）", has_result and source == result,
       str(source))
    widget.deleteLater()

    widget = load(result_dir, providers(border=None))
    ok("双框页 → 两条条目（每框一条）", len(widget._entries) == 2,
       str([e["label"] for e in widget._entries]))
    _source, effect, _has, _err = widget._resolve_source(widget._entries[0])
    ok("每条条目的区域参数只带自己的框",
       len(effect["boxes"]) == 1 and effect["border"] is None, str(effect))
    widget.deleteLater()

    # ---- 6. 区域参数抛异常：提示而非崩溃 ----
    def boom():
        raise ValueError("参数填了一半")

    widget = load(result_dir, (lambda _p: [BOX_L, BOX_R], boom))
    ok("区域参数异常时给出提示且不抛异常",
       "区域计算失败" in widget.view.text(), widget.view.text())
    ok("区域参数异常时放大弹窗不给源（与主预览一致）",
       widget._zoom_target(0) is None, "")
    widget.deleteLater()

    # ---- 7. 图片不存在：提示而非崩溃 ----
    widget = load(result_dir, providers(), paths=(tmp / "missing.png",))
    ok("源图不存在时给出提示且不抛异常",
       "暂无图片" in widget.view.text(), widget.view.text())
    ok("源图不存在时放大弹窗不给源", widget._zoom_target(0) is None, "")
    widget.deleteLater()

    # ---- 9. 回归形态：反复切换形态/重载/刷新不得抛异常 ----
    widget = load(result_dir, providers())
    crashed = None
    try:
        for mode in ("original", "result", "original"):
            widget._set_mode(mode)
            pump(app, times=3)
        widget.set_images([src], result_dir)   # 清单未变 → 走"只重载"分支
        pump(app, times=3)
        widget.refresh_display()               # 区域参数变化后的刷新入口
        pump(app, times=3)
    except Exception as exc:  # noqa: BLE001
        crashed = f"{type(exc).__name__}: {exc}"
    ok("反复切换形态/重载/刷新都不抛异常（NameError 形态的回归）",
       crashed is None, crashed or "")
    widget.deleteLater()

    # ---- 10. 图片边缘的虚线（用户 2026-10-23）----
    # 去底色成品是透明底，与浅色画布几乎同色 → 必须在图片边缘勾一圈虚线，
    # 否则用户看不出页面边界。这里做**像素级**验证：沿四条边扫一条窄带，
    # 数「接近虚线灰」的像素；关掉开关后必须一个都没有。
    from desktop.components.viewers.image_view import ImageView

    plain = ImageView()
    ok("普通大图默认不画边缘虚线（检测/提取页不受影响）",
       plain._edge_dashed is False, str(plain._edge_dashed))
    plain.deleteLater()

    def _dash_pixels(widget) -> int:
        """四条边各扫 3 像素宽的一条窄带，数虚线灰的像素。"""
        pix = widget.view.pixmap()
        if pix is None or pix.isNull():
            return -1
        img = pix.toImage()
        w, h = img.width(), img.height()
        target = QColor("#8b949e")

        def is_dash(x: int, y: int) -> bool:
            color = img.pixelColor(x, y)
            return (abs(color.red() - target.red()) < 40
                    and abs(color.green() - target.green()) < 40
                    and abs(color.blue() - target.blue()) < 40)

        count = 0
        for y in range(min(3, h)):
            count += sum(1 for x in range(w) if is_dash(x, y))
        for y in range(max(0, h - 3), h):
            count += sum(1 for x in range(w) if is_dash(x, y))
        for x in range(min(3, w)):
            count += sum(1 for y in range(h) if is_dash(x, y))
        for x in range(max(0, w - 3), w):
            count += sum(1 for y in range(h) if is_dash(x, y))
        return count

    widget = load(result_dir, providers())
    ok("去底色预览默认开启图片边缘虚线", widget.view._edge_dashed is True)
    widget.resize(640, 900)
    pump(app, times=2)
    widget.view._rerender()   # 隐藏控件不一定收 resizeEvent，显式重绘一次
    pump(app, times=2)
    dashed = _dash_pixels(widget)
    ok("边缘确实画了虚线（有灰色虚线像素）", dashed > 10, str(dashed))
    widget.view.set_edge_dashed(False)
    pump(app, times=3)
    solid = _dash_pixels(widget)
    ok("关掉开关后边缘不再有虚线像素", solid == 0, str(solid))
    widget.deleteLater()

    # ---- 11. 切图不闪（用户 2026-12-12）----
    # 现象：点左侧缩略图换一张，中间大图先白一下再上图；有时还白两次。
    # 根因：``_load_display`` 每次都 ``clear_image("正在加载…")`` 之后再异步解码；
    # 加上切页时参数回填又触发一次 reload。这里钉住三件事：
    #   ① 换页只解码**一次**、不清画布；
    #   ② 屏幕上已经就是那份像素 ⇒ 连解码都不发（切回同一页不重复渲）；
    #   ③ 结果文件被同名覆盖（mtime/大小变了）⇒ 必须重载（判据不能挡住新图）。
    import desktop.components.viewers.rembg_viewer.core as viewer_core

    src2 = tmp / "src" / "2.png"
    image2 = QImage(600, 800, QImage.Format.Format_RGB32)
    image2.fill(QColor("#ffffff"))
    image2.save(str(src2))
    (result_dir / "2.png").write_bytes(result.read_bytes())

    decoded: list[str] = []

    class _CountingWorker(viewer_core.PreviewWorker):
        """记下每一次大图解码请求（构造 = 真要解一次图）。"""

        def __init__(self, *args, **kwargs):
            decoded.append(str(args[0] if args else kwargs.get("path")))
            super().__init__(*args, **kwargs)

    real_worker = viewer_core.PreviewWorker
    viewer_core.PreviewWorker = _CountingWorker
    widget = load(result_dir, providers(None, ()), paths=(src, src2))
    clears: list[str] = []
    original_clear = widget.view.clear_image

    def _clear_spy(text: str = "无预览") -> None:
        clears.append(text)
        original_clear(text)

    widget.view.clear_image = _clear_spy
    try:
        ok("（前置）两页清单都建了条目", len(widget._entries) == 2,
           str([e["label"] for e in widget._entries]))
        decoded.clear()
        widget._select_image(1, str(src2))
        pump(app, times=6)
        ok("换一张图只解码一次（不再同一张渲两遍）",
           len(decoded) == 1, str(decoded))
        ok("⚠️ 换图不清画布（不再先刷成『正在加载…』再上图 = 用户看到的闪）",
           clears == [], str(clears))
        ok("切到的那页确实上屏了",
           widget.view.has_image and widget.view.pixmap() is not None,
           widget.view.text())
        decoded.clear()
        widget._load_display()          # 同一个源、同一份参数再刷一次
        pump(app, times=3)
        ok("屏幕上的像素就是它 ⇒ 不重复解码（切回同一页不白渲）",
           decoded == [], str(decoded))
        # 同名覆盖（单页实时去底色的落点就是这么写的）：必须重载
        new_result = QImage(300, 400, QImage.Format.Format_RGB32)
        new_result.fill(QColor("#d0e0ff"))
        new_result.save(str(result_dir / "2.png"))
        decoded.clear()
        widget._load_display()
        pump(app, times=6)
        ok("结果文件被覆盖 ⇒ 重载一次（缓存判据不能挡住新图）",
           len(decoded) == 1, str(decoded))
    finally:
        viewer_core.PreviewWorker = real_worker
        try:
            del widget.view.clear_image       # 撤掉实例上的探针，恢复类方法
        except AttributeError:
            pass
        widget.deleteLater()
