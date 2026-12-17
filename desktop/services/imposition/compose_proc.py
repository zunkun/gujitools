# -*- coding: utf-8 -*-
"""拼版合成的**子进程服务**（无 Qt；GUI 侧包装见
``desktop/workers/imposition_compose_host.py``）。

为什么有它（用户 2026-12-17）：

> 「拼版功能不要影响前端界面渲染，后端执行。」

合成此前已经放进后台线程（``ImpositionComposeWorker``），但 PIL 缩放/旋转/
编码期间**攥着 GIL**，整本合成的几分钟里 GUI 主线程抢不到 Python 执行权——
切步骤、建列表、重绘全在卡（"切换到 PDF排版页面不丝滑"的真因）。把它挪进
**独立子进程**（与阶段 worker / PDF 渲染服务同一思路），GIL 隔离才真的成立。

协议（stdin 一行一个请求、stdout 一行一个事件，JSON Lines / UTF-8）：

- 请求 ``{"id": n, "doc": {...}, "out_dir": "…", "only": [0,3] | null,
  "background": [r,g,b,a] | null, "suffix_source": true|false}``
- 事件 ``{"id": n, "event": "progress", "done": d, "total": t}``
       ``{"id": n, "event": "written", "index": i, "signature": "…"}`
       ``{"id": n, "event": "finished", "count": c}``
       ``{"id": n, "event": "failed", "message": "…"}``

GUI 侧一次只放一个请求（单飞由 ``imposition_layout.compose`` 维护），服务
**串行**处理。进程被 kill 也安全：成品逐页**原子落盘**（``write_bytes_atomic``），
已写页的 ``written`` 事件早已送达 GUI 并记进签名侧车，下次增量自愈。
启动方式：源码 ``python desktop.py --compose-worker``、打包 ``guji.exe
--compose-worker``（路由见 ``desktop/entry.py``）。GUI 把它当**常驻服务**：
进程活着就一直复用（省掉每轮 1~2s 的解释器/依赖导入），取消 = kill，下次
请求再惰性拉起。
"""

from __future__ import annotations

import json
import sys


def _emit(emit, request_id: int, event: str, **fields) -> None:
    """把一个事件交给 ``emit``；emit 抛异常不许带崩合成（进度是旁路）。"""
    try:
        emit({"id": request_id, "event": event, **fields})
    except Exception:  # noqa: BLE001 - 汇报失败只影响显示，不影响成品
        pass


def handle_request(request: dict, emit) -> None:
    """执行一个合成请求并把事件流交给 ``emit``（纯函数，自测可直接调用）。

    ``emit`` 收一个 dict（事件）。事件顺序：``written`` / ``progress`` 逐页
    交错（与 ``compose_doc`` 的回调口径一致），最后恰一个 ``finished`` 或
    ``failed``。
    """
    request_id = int(request.get("id") or 0)
    doc = request.get("doc") or {}
    out_dir = str(request.get("out_dir") or "")
    only = request.get("only")
    background = request.get("background")
    suffix_source = bool(request.get("suffix_source"))
    try:
        from desktop.services.imposition import WHITE_BACKGROUND, compose_doc
        from desktop.services.imposition.fingerprint import page_signature

        kwargs: dict = {}
        if only is not None:
            kwargs["only"] = [int(index) for index in only]
        # 成品后缀随该页源图走（任务流程口径）；独立导出一律 PNG 时传 False
        if suffix_source:
            from desktop.services.imposition.document import page_product_suffix

            kwargs["suffix_for"] = page_product_suffix
        written = compose_doc(
            doc,
            out_dir,
            background=WHITE_BACKGROUND if background is None
            else tuple(background),
            # 每写完一页就把签名报回 GUI：整轮被杀/崩溃时已写页不必重算
            on_written=lambda index, page: _emit(
                emit, request_id, "written", index=int(index),
                signature=page_signature(page) or "",
            ),
            report=lambda done, total: _emit(
                emit, request_id, "progress", done=int(done), total=int(total)
            ),
            **kwargs,
        )
        _emit(emit, request_id, "finished", count=len(written))
    except Exception as exc:  # noqa: BLE001 - 兜底：别让服务静默死掉
        _emit(emit, request_id, "failed", message=f"{type(exc).__name__}: {exc}")


def serve() -> int:
    """子进程主循环：stdin 逐行收请求 → 合成 → stdout 逐行发事件。"""
    # 事件流走 UTF-8：GUI 按 UTF-8 解析（与阶段 worker 同一约定）
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
        sys.stdin.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:  # noqa: BLE001 - 非 tty/重定向环境尽力而为
        pass

    def emit(event: dict) -> None:
        sys.stdout.write(json.dumps(event, ensure_ascii=False) + "\n")
        sys.stdout.flush()

    # ⚠️ stdin 逐行读：GUI 关掉写端（kill/退出）时循环自然结束、进程收摊。
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
        except ValueError:
            emit({"id": 0, "event": "failed", "message": "请求不是合法 JSON"})
            continue
        handle_request(request, emit)
    return 0


if __name__ == "__main__":  # pragma: no cover - 手动调试入口
    sys.exit(serve())
