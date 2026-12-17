# -*- coding: utf-8 -*-
"""拼版合成**子进程服务**协议（2026-12-17 用户：拼版不要影响前端渲染）。

背景：合成此前跑在 GUI 进程的后台线程里，PIL 编码攥 GIL，整本合成期间切
步骤/建列表全在卡。现在合成整体挪进独立常驻子进程（入口
``desktop/services/imposition/compose_proc.py``，GUI 包装
``desktop/workers/imposition_compose_host.py``）。

断言线：

1. ``handle_request``：产物逐页落盘、``progress`` / ``written`` 事件逐页交错、
   最后恰一个 ``finished``；``written`` 的签名与
   ``page_thumb.page_signature`` 一致（GUI 靠它记侧车）；
2. ``only`` 增量：只重写点名的页，其余成品一个字节不动；``finished.count``
   = 写出页数；
3. 空文档：清扫多余成品（删页自愈），``finished.count = 0``；
4. 失败路径：坏输出目录 → 恰一个 ``failed``，不抛异常；
5. **真起子进程**：``desktop.py --compose-worker`` 管道喂请求，stdout 收到
   完整事件流（端到端验证入口路由与 JSON Lines 协议）。

⚠️ 协议事件按 ``id`` 对齐请求（GUI 按 id 丢弃旧轮残留）。
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

NAME = "imposition_compose_proc"
DEPENDS: list[str] = []
TITLE = "拼版合成子进程协议"


def _mk_src(path: Path, color, size=(40, 60)) -> Path:
    from PIL import Image

    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", size, color).save(path)
    return path


def _page(src: Path) -> dict:
    return {"items": [{
        "file": str(src), "rect": [0.0, 0.0, 40.0, 60.0], "rotation": 0,
    }]}


def run(ctx) -> None:
    from tests.selftests._context import ok

    from desktop.services.imposition.compose_proc import handle_request
    from desktop.services.imposition.fingerprint import page_signature

    # ---- 1. 全量合成：产物 + 事件流 ----
    base = ctx.tmp / "compose_proc"
    src_a = _mk_src(base / "src" / "a.png", (200, 30, 30))
    src_b = _mk_src(base / "src" / "b.png", (30, 200, 30))
    doc = {"pages": [_page(src_a), _page(src_b)]}
    out = base / "out"
    events: list[dict] = []
    handle_request(
        {"id": 7, "doc": doc, "out_dir": str(out),
         "only": None, "background": None, "suffix_source": True},
        events.append,
    )
    kinds = [str(e.get("event")) for e in events]
    ok("全部事件带同一请求 id", all(e.get("id") == 7 for e in events))
    ok("结尾恰一个 finished", kinds[-1] == "finished", str(kinds))
    ok("没有 failed", "failed" not in kinds, str(kinds))
    finished = events[-1]
    ok("finished.count = 2", finished.get("count") == 2, str(finished))
    products = sorted(p.name for p in out.iterdir() if p.is_file())
    ok("两页成品落盘", products == ["0001.png", "0002.png"], str(products))
    written = [e for e in events if e.get("event") == "written"]
    ok("逐页 written 事件（带签名）", len(written) == 2 and all(
        w.get("signature") == page_signature(doc["pages"][w["index"]]) or ""
        for w in written
    ), str(written))
    progress = [e for e in events if e.get("event") == "progress"]
    ok("逐页 progress 事件 1..2",
       [p.get("done") for p in progress] == [1, 2], str(progress))

    # ---- 2. only 增量：只重写点名页 ----
    import time as _time

    first = out / "0001.png"
    second = out / "0002.png"
    before = (first.stat().st_mtime_ns, second.stat().st_mtime_ns)
    _time.sleep(0.02)  # mtime 分辨率兜底：确保重写那页 mtime 真的变
    events.clear()
    handle_request(
        {"id": 8, "doc": doc, "out_dir": str(out),
         "only": [1], "background": None, "suffix_source": True},
        events.append,
    )
    after = (first.stat().st_mtime_ns, second.stat().st_mtime_ns)
    ok("增量轮 finished.count = 1", events[-1].get("count") == 1,
       str(events[-1]))
    ok("只重写点名的 0002，0001 一个字节没动",
       before[0] == after[0] and before[1] != after[1],
       f"{before} -> {after}")

    # ---- 3. 空文档：清扫多余成品 ----
    (out / "0009.png").write_bytes(b"junk")
    events.clear()
    handle_request(
        {"id": 9, "doc": {"pages": []}, "out_dir": str(out),
         "only": None, "background": None, "suffix_source": True},
        events.append,
    )
    ok("空文档 finished.count = 0", events[-1].get("count") == 0,
       str(events[-1]))
    ok("多余成品被清扫", not (out / "0009.png").exists())

    # ---- 4. 失败路径：坏输出目录（被源图文件占着）→ 恰一个 failed ----
    events.clear()
    handle_request(
        {"id": 10, "doc": doc, "out_dir": str(src_a),
         "only": None, "background": None, "suffix_source": True},
        events.append,
    )
    ok("坏输出目录报恰一个 failed",
       len(events) == 1 and events[0].get("event") == "failed"
       and bool(events[0].get("message")),
       str(events))

    # ---- 5. 真起子进程：desktop.py --compose-worker 端到端 ----
    project_root = Path(__file__).resolve().parents[3]
    request = {"id": 1, "doc": doc, "out_dir": str(base / "proc_out"),
               "only": None, "background": None, "suffix_source": True}
    proc = subprocess.run(
        [sys.executable, str(project_root / "desktop.py"), "--compose-worker"],
        input=(json.dumps(request) + "\n").encode("utf-8"),
        capture_output=True,
        cwd=str(project_root),
        timeout=180,
    )
    lines = [
        json.loads(line)
        for line in proc.stdout.decode("utf-8", "replace").splitlines()
        if line.strip()
    ]
    kinds = [str(e.get("event")) for e in lines]
    ok("子进程返回完整事件流（written×2 + finished）",
       kinds.count("written") == 2 and kinds[-1] == "finished"
       and lines[-1].get("id") == 1,
       f"kinds={kinds} rc={proc.returncode} stderr={proc.stderr[-300:]!r}")
    ok("子进程产物落盘",
       sorted(p.name for p in (base / "proc_out").iterdir() if p.is_file())
       == ["0001.png", "0002.png"])
