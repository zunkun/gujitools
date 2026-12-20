# -*- coding: utf-8 -*-
"""第三步「改参数 / 翻页实时调整当前页」自测。

用户口径（2026-12-12，取代 2026-11-04 那版）——落点看**本步跑成功过没有**：

1. **已经成功执行过** ⇒ 单张调整**直接覆盖** ``stages/rembg[~节点]/<页名>.png``：
   这就是"更新这一页"，切到下一步 / 拼版看到的必须是同一份新图；顺带刷新
   第四步缩略图与 ``rembg_methods`` 侧车。此时 ``preview/rembg`` 不再参与显示。
2. **还没成功执行过** ⇒ 仍旧只写草稿 ``preview/rembg[~节点]/``（下游此时本来
   就没有输入，不该冒出半套没人执行过的图）。

「图片去底色」跑成功过一次之后，主按钮改叫「更新图片去底色」；再点它 =
**覆盖式**整批重跑，执行前弹确认，确认后逐张调过的参数（阈值偏移 / 算法）
一并作废，全部按当前面板的算法重算。

本模块钉住：

1. 改参数触发防抖（不是每拖一格就重算）；
2. 防抖到期只算**当前页**，结果覆盖**正式成品**，草稿目录不再写；
3. 这份参数已经算过 ⇒ 不再重算；
4. 逐张 offset 记录（黑名单法）；切图按当前参数补算（已是最新则跳过）；
5. 改算法 / 改回去都会重算并再次覆盖正式成品；
6. 按钮文案随"跑成功过"变「更新图片去底色」；更新前弹确认：
   - 拒绝 ⇒ 什么都不动（逐张参数保留）；
   - 确认 ⇒ 逐张参数清空、执行参数里的两张覆盖表都是空的。
7. **单页台账落盘**（用户 2026-12-12「参数不变不用二次去底色」）：内存台账
   清掉（等价重启）后仍认账——参数没变就不再重算、成品 mtime 不动；
8. **收单只刷完成的那一页**：目标页不是当前页时不整条重刷大图（不白闪）。
"""

NAME = "rembg_live"
DEPENDS: list[str] = ["rembg"]
TITLE = "去底色实时调整"

import time
from pathlib import Path


def _wait(app, cond, timeout: float = 25.0) -> bool:
    """驱动事件循环直到 cond 成立或超时。"""
    deadline = time.time() + timeout
    while time.time() < deadline:
        app.processEvents()
        if cond():
            return True
        time.sleep(0.05)
    return cond()


def _mtime(path: Path) -> int | None:
    return path.stat().st_mtime_ns if path.is_file() else None


def _panel_args_with_context(d, panel) -> dict:
    """面板参数 + 实时派发注入的上下文键（boxes/algorithms）。

    实时派发（``_maybe_run_live_preview`` → ``_dispatch_live_job``）会在面板
    参数之外注入 boxes/algorithms；台账快照取的是**注入后**的参数，测试比对时
    必须带上同一套才对得齐。
    """
    return panel.get_args()


def run(ctx) -> None:
    from desktop.store.json_io import read_json
    from desktop.utils.files import list_stage_images
    from tests.selftests._context import ok, pump

    app, d, repo = ctx.app, ctx.d, ctx.repo
    tid = ctx.tid

    d.set_task(tid)
    node = d.node_of_stage("rembg")
    # 起点干净：草稿目录清空（可能是上一个模块/上一次运行留下的）
    repo.clear_rembg_preview(tid, node)
    d._select_stage(2)
    pump(app, times=6)
    # 进这一步可能已经起了一单（面板参数与盘上成品不一致时补算），先等它落定，
    # 否则下面取的 mtime 基准随时会被它改掉。
    _wait(app, lambda: d._live_busy is False, timeout=60)
    d._live_timer.stop()

    panel = d.control_stack.widget(2)
    entry_path = d.rembg_viewer.current_entry_path()
    ok("（前置）第三步有可调整的当前页", entry_path is not None, str(entry_path))
    if not entry_path:
        return
    stem = Path(entry_path).stem
    out_dir = Path(repo.rembg_output_dir(tid))
    formal = out_dir / f"{stem}.png"
    preview_dir = Path(repo.rembg_preview_dir(tid, node))
    preview = preview_dir / f"{stem}.png"
    ok("（前置）正式成品存在", formal.is_file(), str(formal))
    if not formal.is_file():
        return
    # 本模块的**前提**就是"这一步已经跑成功过"（DEPENDS 的 rembg 模块执行过），
    # 新口径的一切都建立在它上面。
    ok("（前置）本步已经成功执行过（落点判据的前提）",
       d._rembg_stage_completed() is True, str(d._rembg_stage_completed()))
    ok("主按钮改叫『更新图片去底色』（跑成功过 ⇒ 再点就是覆盖）",
       d.run_button.text() == "更新图片去底色", d.run_button.text())

    thumb = repo.rembg_thumbnails_dir(tid, node) / f"{stem}.jpg"
    pages_before = sorted(p.name for p in list_stage_images(out_dir))
    methods_path = repo.state_dir(tid) / "rembg_methods.json"
    methods_before = read_json(methods_path, {})
    # 清掉可能残留的逐张偏移，保证起点是 0（黑名单法：0 = 无记录）。
    scope = d._node_scope(d.current_node())
    repo.save_rembg_offset(tid, stem, 0, **scope)
    d._apply_current_image_offset()
    d._live_done.clear()
    pump(app, times=2)
    formal_mtime_before = formal.stat().st_mtime_ns
    thumb_mtime_before = _mtime(thumb)

    # ---- 1. 改参数 → 防抖 ----
    d._live_timer.stop()
    old_offset = panel.offset.value()
    panel.offset.setValue(old_offset + 17)
    pump(app, times=1, interval=0.0)
    ok("改 offset 触发防抖计时（不是每拖一格都重算）",
       d._live_timer.isActive())

    # ---- 2. 防抖到期只算当前页、覆盖正式成品（草稿目录不再写）----
    d._live_timer.stop()
    d._maybe_run_live_preview()
    _wait(app, lambda: stem in d._live_done, timeout=25)
    ok("实时调整只算当前页", len(d._live_done) == 1, str(d._live_done))
    ok("这一单写的是正式成品（_live_formal）", d._live_formal is True,
       str(d._live_formal))
    ok("⚠️ 正式成品已被这一页的新结果覆盖（mtime 变新）",
       formal.stat().st_mtime_ns > formal_mtime_before, str(formal))
    ok("草稿目录里没有这张图（跑成功过之后不再写草稿）",
       not preview.is_file(), str(preview))
    # 与「按当前面板参数跑一遍」的产物**逐字节相等** ⇒ 面板参数（含这张图自己的
    # offset）确实落进了成品。⚠️ 不能只比"字节变了没有"：纯黑白页换个阈值可能
    # 输出完全一样，那样会把"已经写对了"误判成失败。
    from desktop.services.rembg_live import render_page

    # 参考产物必须与实时任务带**同一套上下文**（上游 detect 的 boxes.json +
    # 逐张算法表）：同页左右裁图合并阈值时，少传任一项都会算出不同阈值。
    ref_args = panel.get_args()
    _boxes_path = d.store.nearest_boxes_path(
        tid, node, d.imposition_effective()
    )
    if _boxes_path is not None:
        ref_args["_boxes_path"] = str(_boxes_path)
    ref_args["algorithms"] = d.store.load_rembg_algorithms(tid, **scope)
    ref = Path(render_page(
        str(entry_path), ref_args, ctx.tmp / "rembg_live_ref"
    ))
    ok("成品内容 == 当前面板参数的结果（offset 已落实）",
       ref.read_bytes() == formal.read_bytes(), f"{ref} vs {formal}")
    ok("查看器显示的就是这份正式成品",
       d.rembg_viewer._result_full_image() == formal,
       str(d.rembg_viewer._result_full_image()))
    ok("该条目解析到去底色结果",
       d.rembg_viewer._resolve_source(d.rembg_viewer._entries[0])[2] is True,
       str(d.rembg_viewer._resolve_source(d.rembg_viewer._entries[0])))
    ok("正式成品目录没有多出/少掉页面（.part 临时文件已原子改名）",
       sorted(p.name for p in list_stage_images(out_dir)) == pages_before
       and not list(out_dir.glob("*.part")),
       str(sorted(p.name for p in out_dir.iterdir())))
    ok("⚠️ 第四步缩略图跟着刷新（成品换了，缩略条不能还贴旧图）",
       _mtime(thumb) is not None and _mtime(thumb) > thumb_mtime_before,
       f"thumb={thumb}")
    ok("⚠️ rembg_methods 侧车记下这一页的算法（正式产物口径一致）",
       read_json(methods_path, {}).get(stem)
       == str(panel.get_args().get("algorithm")),
       str(read_json(methods_path, {})))
    # 第四步取图**路径不变**（还是同一个正式文件），但内容已经是新的——这就是
    # 「下游看到的是更新后的图」的实现方式（下游只认这个目录）。
    entries_now, _doc = d._print_entries()
    mine = next((e for e in entries_now if Path(e["file"]).stem == stem), None)
    ok("⚠️ 第四步取图指向同一份（已被覆盖的）成品文件",
       mine is not None and Path(mine["file"]) == formal,
       f"mine={None if mine is None else mine['file']} n={len(entries_now)}")

    # ---- 3. 这份参数已经算过 → 不再重算 ----
    token_before = d._live_token
    formal_mtime = formal.stat().st_mtime_ns
    d._live_timer.stop()
    d._maybe_run_live_preview()
    pump(app, times=2)
    ok("同一份参数 ⇒ 不再重算",
       d._live_token is token_before
       and formal.stat().st_mtime_ns == formal_mtime)

    # ---- 4. 逐张 offset 记录（黑名单法）----
    d._flush_pending_offset()
    ok("这张图的 offset 已记录",
       repo.rembg_offset(tid, stem, **scope) == old_offset + 17,
       str(repo.load_rembg_offsets(tid, **scope)))
    entries = d.rembg_viewer._entries
    ok("（前置）至少两张图片可切换", len(entries) >= 2, str(len(entries)))
    if len(entries) >= 2:
        other_path = entries[1]["path"]
        other_stem = Path(other_path).stem
        other_formal = out_dir / f"{other_stem}.png"
        other_mtime = _mtime(other_formal)
        d.rembg_viewer._select_image(1, other_path)
        pump(app, times=6)
        ok("切到别的图片：offset 回到它自己的值（默认 0）",
           panel.offset.value() == 0, str(panel.offset.value()))
        ok("切图不触发二次去底色（它的成品就是当前参数）",
           other_stem not in d._live_done, str(sorted(d._live_done)))
        ok("切图也不动那张图的成品",
           _mtime(other_formal) == other_mtime, str(other_formal))
        d.rembg_viewer._select_image(0, entry_path)
        pump(app, times=6)
        ok("切回原图：恢复它记录的 offset",
           panel.offset.value() == old_offset + 17, str(panel.offset.value()))
        ok("切回原图：显示的仍是它自己的成品",
           d.rembg_viewer._result_full_image() == formal,
           str(d.rembg_viewer._result_full_image()))

        # ---- 4b. 逐张算法：改下拉 → 实时重算 → 落盘 → 切页回落 ----
        panel.algorithm.setCurrentIndex(panel.algorithm.findData("sauvola"))
        pump(app, times=1, interval=0.0)
        ok("改算法触发实时预览防抖", d._live_timer.isActive())
        d._live_timer.stop()
        sauvola_mtime = formal.stat().st_mtime_ns
        d._maybe_run_live_preview()
        _wait(app, lambda: (d._live_done.get(stem) or {}).get("algorithm")
              == "sauvola", timeout=40)
        d._flush_pending_offset()
        ok("选中算法后实时重算用的是新算法",
           (d._live_done.get(stem) or {}).get("algorithm") == "sauvola",
           str(d._live_done.get(stem)))
        ok("正式成品按新算法重写了（mtime 再变新）",
           formal.stat().st_mtime_ns > sauvola_mtime, str(formal))
        ok("逐张算法已落盘（只记当前这张图）",
           repo.rembg_algorithm(tid, stem, **scope) == "sauvola"
           and repo.rembg_algorithm(tid, other_stem, **scope) == "otsu",
           str(repo.load_rembg_algorithms(tid, **scope)))
        d.rembg_viewer._select_image(1, other_path)
        pump(app, times=6)
        ok("切到没单独设过算法的页：回落默认 Otsu",
           panel._combo_value(panel.algorithm) == "otsu",
           str(panel._combo_value(panel.algorithm)))
        d.rembg_viewer._select_image(0, entry_path)
        pump(app, times=6)
        ok("切回原图：恢复它记录的算法",
           panel._combo_value(panel.algorithm) == "sauvola",
           str(panel._combo_value(panel.algorithm)))

        # 收尾：算法回 Otsu 也**会**重写成品（用完的夹具必须还原成默认样子，
        # 否则后续模块拿到的是一张 sauvola 处理的页）。
        panel.algorithm.setCurrentIndex(panel.algorithm.findData("otsu"))
        pump(app, times=1, interval=0.0)
        d._live_timer.stop()
        d._maybe_run_live_preview()
        _wait(app, lambda: (d._live_done.get(stem) or {}).get("algorithm")
              == "otsu", timeout=40)
        d._flush_pending_offset()
        ok("算法改回 Otsu：成品再次按 Otsu 重写",
           (d._live_done.get(stem) or {}).get("algorithm") == "otsu",
           str(d._live_done.get(stem)))

        # ---- 4c. 单页台账落盘：重启（内存台账清空）后也不再白算 ----
        # 用户 2026-12-12：「图片参数不变的话，不需要二次去底色」——内存台账
        # （_live_done）只活到进程结束，重启后拿"上次全量执行的参数"来比就会
        # 对不上，于是单张调过的页各白算一遍（结果一模一样）。
        _wait(app, lambda: d._live_busy is False, timeout=40)
        d._live_timer.stop()
        snapshot_now = d._live_snapshot(panel.get_args())
        on_disk = repo.load_rembg_live_params(tid, **scope)
        ok("单页台账已落盘（这页成品是按哪份参数算的）",
           on_disk.get(stem) == snapshot_now, f"{on_disk.get(stem)} / {snapshot_now}")
        token_before = d._live_token
        mtime_before = formal.stat().st_mtime_ns
        d._live_done.clear()      # 等价重启：内存台账没了
        d._live_disk = None       # 连缓存也丢掉，强制按盘上的台账判
        d._maybe_run_live_preview()
        pump(app, times=2)
        ok("⚠️ 重启后（内存台账已清）参数没变 ⇒ 不再二次去底色",
           d._live_token is token_before
           and formal.stat().st_mtime_ns == mtime_before,
           f"派发了吗={d._live_token is not token_before} "
           f"成品被重写了吗={formal.stat().st_mtime_ns != mtime_before}")

        # ---- 4d. 收单只刷**完成的那一页**，不动当前大图 ----
        # 用户切着图看的时候，上一页的任务回来以前会整条 refresh_display
        # → 当前页被重新加载一遍（又闪一次）。
        reloads: list[str] = []
        real_refresh_page = d.rembg_viewer.refresh_page
        real_refresh = d.rembg_viewer.refresh_display
        d.rembg_viewer.refresh_page = lambda path: reloads.append(str(path))
        d.rembg_viewer.refresh_display = lambda: reloads.append("<整条重刷>")
        try:
            d._live_timer.stop()
            d._live_restart = False
            fake_token = object()
            d._live_token = fake_token
            d._live_pending = snapshot_now
            d._live_formal = False
            d._live_image_path = other_path
            d._on_live_done(fake_token, str(other_formal))
            d._live_timer.stop()
            pump(app, times=2)
            ok("⚠️ 别的页收单：只刷那一页，不整条重刷当前大图",
               reloads == [str(other_path)], str(reloads))
            ok("这次收单的台账也落盘了",
               repo.load_rembg_live_params(tid, **scope).get(other_stem)
               == snapshot_now,
               str(repo.load_rembg_live_params(tid, **scope).get(other_stem)))
        finally:
            d.rembg_viewer.refresh_page = real_refresh_page
            d.rembg_viewer.refresh_display = real_refresh
            d._live_token = None
            d._live_pending = None
            d._live_restart = False
            d._live_timer.stop()

    # ---- 5. 改回去 → 成品按原参数再算一遍 ----
    mid_mtime = formal.stat().st_mtime_ns
    snapshot = d._formal_snapshot_for(stem)
    ok("（前置）能取到该图上次全量执行的参数快照", snapshot is not None, str(snapshot))
    if snapshot is not None:
        # ⚠️ 翻页是短防抖（80ms），切回本页会**马上**按该页记录的 offset 算一单。
        #    先等它落定，否则下面 setValue 到的正是"刚算出来的那份参数"，
        #    ``_maybe_run_live_preview`` 会正确地跳过。
        _wait(app, lambda: d._live_busy is False, timeout=40)
        d._live_timer.stop()
        mid_mtime = formal.stat().st_mtime_ns
        target_offset = int(snapshot.get("offset") or 0)
        # 先离开目标值，保证 setValue 一定触发 param_edited（走用户信号）
        panel.offset.setValue(target_offset + 5)
        pump(app, times=1, interval=0.0)
        d._live_timer.stop()
        d._maybe_run_live_preview()
        _wait(app, lambda: (
            formal.stat().st_mtime_ns > mid_mtime
            and (d._live_done.get(stem) or {}) == d._live_snapshot(panel.get_args())
        ), timeout=40)
        mid_mtime = formal.stat().st_mtime_ns   # 这一次的基准：改回原值要再新一次
        # 模拟用户把 offset 拖回原值（走用户信号，才能验证 offset 0 的删除）
        panel.offset.setValue(target_offset)
        pump(app, times=1, interval=0.0)
        d._live_timer.stop()
        d._maybe_run_live_preview()
        # ⚠️ 等**台账**落地而不是只等文件：文件由 worker 线程写，记账要等排队
        #    回主线程；只等 mtime 会读到"文件已新、台账还没更新"的中间态。
        _wait(app, lambda: (
            formal.stat().st_mtime_ns > mid_mtime
            and (d._live_done.get(stem) or {}) == d._live_snapshot(
                _panel_args_with_context(d, panel))
        ), timeout=40)
        d._flush_pending_offset()
        pump(app, times=4)
        ok("改回去：成品按原参数重算（成品可反复覆盖）",
           formal.stat().st_mtime_ns > mid_mtime, str(formal))
        ok("盘上台账已跟到新参数",
           d._live_done.get(stem) == d._live_snapshot(
               _panel_args_with_context(d, panel)),
           f"ledger={d._live_done.get(stem)} "
           f"panel={d._live_snapshot(_panel_args_with_context(d, panel))} "
           f"pending={d._live_pending} "
           f"log={d.log_view.toPlainText()[-400:]}")
        ok("offset 回到 0 后从黑名单里删除",
           repo.rembg_offset(tid, stem, **scope) == 0,
           str(repo.load_rembg_offsets(tid, **scope)))

    # ---- 6. 「更新图片去底色」的覆盖确认（用户 2026-12-12）----
    # 造两张"逐张调过"的记录：确认被拒绝时必须原样保留，确认后必须清空。
    repo.save_rembg_offset(tid, stem, 12, **scope)
    repo.save_rembg_algorithm(tid, stem, "sauvola", **scope)
    created: list[dict] = []

    class _FakeConfirm:
        """替身确认框：记下文案，按 ``accept`` 返回结果（不真弹窗）。"""

        accept = True

        def __init__(self, title, content, parent=None, *, width=440,
                     yes_text="确定", cancel_text="取消", rich=False):
            self.title, self.content = title, content
            self.yes_text, self.rich = yes_text, rich
            created.append({
                "title": title, "content": content,
                "yes_text": yes_text, "rich": rich,
            })

        def exec(self) -> bool:
            return type(self).accept

    import desktop.ui.confirm_dialog as confirm_mod

    launched: list[dict] = []
    real_confirm = confirm_mod.ConfirmDialog
    real_launch = d._launch_stage_process

    def _fake_launch(stage, args, resume=False) -> None:
        launched.append({"stage": stage, "args": dict(args), "resume": resume})

    confirm_mod.ConfirmDialog = _FakeConfirm
    d._launch_stage_process = _fake_launch
    try:
        # --- 拒绝：什么都不动 ---
        _FakeConfirm.accept = False
        launched.clear()
        d.run_stage()
        pump(app, times=2)
        ok("点「更新图片去底色」先弹确认框",
           len(created) == 1 and created[0]["title"] == "更新图片去底色",
           str(created[-1] if created else None))
        ok("确认框正文点明会覆盖原结果（用户原话）",
           "执行更新图片去底色会覆盖之前去底色产物，原本去底色结果会丢失，"
           "确认要执行？" in (created[0]["content"] if created else ""),
           created[0]["content"] if created else "")
        ok("确认框按更新口径给按钮名", created and created[0]["yes_text"] == "更新",
           str(created[0]["yes_text"] if created else None))
        ok("⚠️ 取消后不启动执行", not launched, str(launched))
        ok("⚠️ 取消后逐张参数原样保留",
           repo.rembg_offset(tid, stem, **scope) == 12
           and repo.rembg_algorithm(tid, stem, **scope) == "sauvola",
           f"offsets={repo.load_rembg_offsets(tid, **scope)} "
           f"algs={repo.load_rembg_algorithms(tid, **scope)}")

        # --- 确认：逐张参数清空、执行参数里的两张覆盖表都是空的 ---
        _FakeConfirm.accept = True
        created.clear()
        launched.clear()
        d.run_stage()
        pump(app, times=2)
        ok("确认后受理并进入参数组装（走到启动这一步）",
           len(launched) == 1 and launched[0]["stage"] == "rembg",
           str([item["stage"] for item in launched]))
        args = launched[0]["args"] if launched else {}
        ok("⚠️ 更新把逐张 offset 表清空了（全部按面板默认值重算）",
           repo.load_rembg_offsets(tid, **scope) == {}
           and args.get("offsets") == {},
           f"store={repo.load_rembg_offsets(tid, **scope)} "
           f"args={args.get('offsets')}")
        ok("⚠️ 更新把逐张算法表清空了（全部按面板当前算法）",
           repo.load_rembg_algorithms(tid, **scope) == {}
           and args.get("algorithms") == {},
           f"store={repo.load_rembg_algorithms(tid, **scope)} "
           f"args={args.get('algorithms')}")
    finally:
        confirm_mod.ConfirmDialog = real_confirm
        d._launch_stage_process = real_launch

    # 收尾：台账与草稿都别留给后续模块
    d._reset_rembg_live()
    repo.clear_rembg_preview(tid, node)
    repo.clear_rembg_live_params(tid, **scope)

