# -*- coding: utf-8 -*-
"""去底色单页结果的**落点判据**自测（不跑任何 worker）。

用户 2026-12-12 口径：单页调参的结果写哪儿，只看**本步在这个节点上跑成功过
没有**——

- 跑成功过 ⇒ 直接覆盖 ``stages/rembg[~节点]`` 的同名页（下游立即可见）；
- 还没跑过 ⇒ 只写 ``preview/rembg[~节点]`` 草稿（下游此时本来就没有输入）。

同一条判据还管两件"用户看得见"的事：

- 主按钮文案：跑成功过之后叫「更新图片去底色」（再点就是覆盖整批）；
- 查看器是否还把草稿排在成品前面（``page_preview`` 传 ``preview_dir`` 的条件）。

一排测试跑完管道再验太贵（要真跑 extract/detect/rembg），这里用**独立详情页 +
自建任务**直接钉判据本身：没有成功记录 ⇒ 草稿；补一条成功记录并刷新界面 ⇒
正式成品 + 按钮改名。⚠️ 必须用独立页面实例（不要动共享 ``ctx.d``）——本模块
``set_task`` 会把共享详情页停在别的任务上，后面的模块全靠它的前提。

⚠️ 任务用完即删（它没有源 PDF、也没有产物）。
"""

NAME = "rembg_live_target"
DEPENDS: list[str] = []
TITLE = "去底色单页结果落点"

from pathlib import Path


def run(ctx) -> None:
    from desktop.pages.taskdetail.page import TaskDetailPage
    from tests.selftests._context import ok, pump

    app, repo = ctx.app, ctx.repo

    tid = repo.create_task(Path("D:/samples/落点样例.pdf"), "hash-live-target", "落点样例")
    page = TaskDetailPage(repo)
    try:
        page.set_task(tid)
        pump(app, times=6)
        page._select_stage(2)
        pump(app, times=6)
        node = page.node_of_stage("rembg")
        ok("（前置）停在第三步", page.current_stage() == "rembg", page.current_stage())

        preview_dir = Path(repo.rembg_preview_dir(tid, node))
        formal_dir = Path(repo.rembg_output_dir(tid))
        scope = page._node_scope(node)

        # ---- 1. 还没跑成功过 ⇒ 草稿 + 按钮仍是「图片去底色」----
        ok("本步没跑过：判据说是草稿",
           page._rembg_stage_completed() is False,
           str(page._rembg_stage_completed()))
        target, formal = page._live_output_dir()
        ok("本步没跑过：单页结果落 preview 草稿目录",
           target == preview_dir and formal is False, f"{target} / formal={formal}")
        ok("本步没跑过：主按钮仍是「图片去底色」（不是更新）",
           page.run_button.text() == "图片去底色", page.run_button.text())

        # ---- 2. 补一条成功记录（等价于真跑过一次）⇒ 正式成品 + 按钮改名 ----
        run_id = repo.create_stage_run(
            tid, "rembg", {"algorithm": "otsu"}, False, node_id=node
        )
        repo.finish_stage(tid, run_id, "success", str(formal_dir), progress=(1, 1))
        page._refresh_stage_views()
        pump(app, times=4)
        ok("跑成功过：判据转为真",
           page._rembg_stage_completed() is True,
           str(page._rembg_stage_completed()))
        target, formal = page._live_output_dir()
        ok("跑成功过：单页结果直接落正式成品目录",
           target == formal_dir and formal is True, f"{target} / formal={formal}")
        ok("跑成功过：主按钮改叫「更新图片去底色」",
           page.run_button.text() == "更新图片去底色", page.run_button.text())

        # 逐张参数清理是「更新」的另一半（用户 2026-12-12）：清完两张表都空，
        # 下一轮整批执行就全按面板算法算。
        repo.save_rembg_offset(tid, "0001", 9, **scope)
        repo.save_rembg_algorithm(tid, "0001", "sauvola", **scope)
        repo.save_rembg_live_param(
            tid, "0001", {"algorithm": "otsu", "offset": 9}, **scope
        )
        repo.clear_rembg_page_params(tid, **scope)
        ok("更新前清逐张参数：偏移表被清空",
           repo.load_rembg_offsets(tid, **scope) == {},
           str(repo.load_rembg_offsets(tid, **scope)))
        ok("更新前清逐张参数：算法表被清空",
           repo.load_rembg_algorithms(tid, **scope) == {},
           str(repo.load_rembg_algorithms(tid, **scope)))
        ok("更新前清逐张参数：单页台账也一并清空（整批会按面板重写每一页）",
           repo.load_rembg_live_params(tid, **scope) == {},
           str(repo.load_rembg_live_params(tid, **scope)))
    finally:
        page.deleteLater()
        repo.delete_task(tid)
