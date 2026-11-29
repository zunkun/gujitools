# -*- coding: utf-8 -*-
"""后台任务串行队列：同一时刻只跑一件、按优先级来、等条件的活不许饿死别人。

用户 2026-11-29 的口径：启动后的三件后台活（**详情页预热 / YOLO 载模型 /
字体扫描**）原先各用各的 ``QTimer`` 与线程，会在同一时刻一起抢 CPU 与磁盘。
现在统一登记到 ``desktop.services.background_tasks``：按优先级一件一件来，
绝对不并行。

本用例**不拉服务、不扫字体、不建详情页**：全部用假的 ``start``/``is_done``
验调度语义，另加源码护栏钉住"三件活确实都登记进同一个队列"。
"""

NAME = "background_queue"
DEPENDS: list[str] = []
TITLE = "后台任务串行队列（详情页预热 → YOLO → 字体扫描，不并行）"


def _pump(app, seconds: float, until=None) -> bool:
    """跑事件循环 ``seconds`` 秒，或直到 ``until()`` 为真（返回是否满足）。"""
    import time

    end = time.time() + seconds
    while time.time() < end:
        app.processEvents()
        if until is not None and until():
            return True
        time.sleep(0.01)
    return bool(until()) if until is not None else True


def run(ctx) -> None:
    import threading
    from pathlib import Path

    from desktop.services import background_tasks as bt
    from tests.selftests._context import ok

    app = ctx.app
    ROOT = Path(__file__).resolve().parents[3]

    # ---- 1. 优先级：后提交的更高优先级活要插到前面 ----
    q = bt.BackgroundTaskQueue()
    order: list[str] = []
    q.submit("low", "低", bt.PRIORITY_FONT_SCAN,
             lambda: order.append("low"), lambda: True, timeout_s=5)
    q.submit("high", "高", bt.PRIORITY_DETAIL_PREWARM,
             lambda: order.append("high"), lambda: True, timeout_s=5)
    _pump(app, 2.0, until=lambda: len(order) == 2)
    ok("按优先级执行（后登记的详情页预热先跑）", order == ["high", "low"], str(order))

    # ---- 2. 串行：两件真活不许重叠 ----
    q = bt.BackgroundTaskQueue()
    peak = {"n": 0, "max": 0}
    done: dict[str, bool] = {}

    def make(name: str, seconds: float):
        def start() -> None:
            peak["n"] += 1
            peak["max"] = max(peak["max"], peak["n"])

            def body() -> None:
                import time as _t

                _t.sleep(seconds)
                peak["n"] -= 1
                done[name] = True

            threading.Thread(target=body, daemon=True).start()

        return start

    q.submit("a", "A", bt.PRIORITY_DETAIL_PREWARM, make("a", 0.35),
             lambda: done.get("a", False), timeout_s=5)
    q.submit("b", "B", bt.PRIORITY_YOLO_PREWARM, make("b", 0.25),
             lambda: done.get("b", False), timeout_s=5)
    _pump(app, 3.0, until=lambda: len(done) == 2)
    ok("两件活都跑完了", len(done) == 2, str(done))
    ok("同一时刻只有一件在跑（并发峰值 1）", peak["max"] == 1, str(peak["max"]))

    # ---- 3. 严格顺序：排头的活等前置条件时，后面的不许插队 ----
    q = bt.BackgroundTaskQueue()
    fired: list[str] = []
    q.submit("yolo", "YOLO", bt.PRIORITY_YOLO_PREWARM,
             lambda: fired.append("yolo"), lambda: True,
             is_ready=lambda: False, timeout_s=5)
    q.submit("font", "字体", bt.PRIORITY_FONT_SCAN,
             lambda: fired.append("font"), lambda: True, timeout_s=5)
    _pump(app, 1.2)
    ok("排头在等条件时，后面的活排队等着（不插队）", fired == [], str(fired))
    ok("状态能看出谁在等条件", [r["state"] for r in q.snapshot()] == ["blocked", "waiting"],
       str([(r["key"], r["state"]) for r in q.snapshot()]))

    # ---- 4. 饥饿保护：等太久就让它后面的先跑（否则字体扫描永远轮不上）----
    original_limit = bt._STARVE_LIMIT_S
    bt._STARVE_LIMIT_S = 0.3
    q = bt.BackgroundTaskQueue()
    fired2: list[str] = []
    q.submit("yolo", "YOLO", bt.PRIORITY_YOLO_PREWARM,
             lambda: fired2.append("yolo"), lambda: True,
             is_ready=lambda: False, timeout_s=5)
    q.submit("font", "字体", bt.PRIORITY_FONT_SCAN,
             lambda: fired2.append("font"), lambda: True, timeout_s=5)
    _pump(app, 2.0, until=lambda: bool(fired2))
    bt._STARVE_LIMIT_S = original_limit
    ok("排头等条件超过门槛后，后面的活被放行（防饿死）", fired2 == ["font"], str(fired2))
    ok("被跳过的活仍在队里等它自己的条件",
       q.is_pending("yolo"), str([r["key"] for r in q.snapshot()]))

    # ---- 5. 条件一满足，它就回到该有的位置（排在字体扫描之前）----
    q = bt.BackgroundTaskQueue()
    fired3: list[str] = []
    ready = {"v": False}
    q.submit("yolo", "YOLO", bt.PRIORITY_YOLO_PREWARM,
             lambda: fired3.append("yolo"), lambda: True,
             is_ready=lambda: ready["v"], timeout_s=5)
    q.submit("font", "字体", bt.PRIORITY_FONT_SCAN,
             lambda: fired3.append("font"), lambda: True, timeout_s=5)
    _pump(app, 0.5)
    ok("条件未满足时都还没跑", fired3 == [], str(fired3))
    ready["v"] = True
    _pump(app, 2.0, until=lambda: len(fired3) == 2)
    ok("条件满足后按优先级跑完（YOLO 在字体扫描之前）",
       fired3 == ["yolo", "font"], str(fired3))

    # ---- 6. 超时放行：一件卡住不该把队列堵死 ----
    q = bt.BackgroundTaskQueue()
    fired4: list[str] = []
    q.submit("stuck", "卡住的", bt.PRIORITY_DETAIL_PREWARM,
             lambda: fired4.append("stuck"), lambda: False, timeout_s=0.5)
    q.submit("next", "下一件", bt.PRIORITY_FONT_SCAN,
             lambda: fired4.append("next"), lambda: True, timeout_s=5)
    _pump(app, 3.0, until=lambda: len(fired4) == 2)
    ok("卡住的活超时后放行下一件", fired4 == ["stuck", "next"], str(fired4))

    # ---- 7. 幂等去重 / 撤销 ----
    q = bt.BackgroundTaskQueue()
    fired5: list[str] = []
    ok("首次登记返回 True",
       q.submit("x", "X", bt.PRIORITY_DETAIL_PREWARM,
                lambda: fired5.append("x"), lambda: True, timeout_s=5))
    ok("同 key 重复登记被去重",
       q.submit("x", "X2", bt.PRIORITY_DETAIL_PREWARM,
                lambda: fired5.append("x2"), lambda: True, timeout_s=5) is False)
    q.submit("y", "Y", bt.PRIORITY_FONT_SCAN,
             lambda: fired5.append("y"), lambda: True, timeout_s=5)
    ok("撤销未开始的活", q.cancel("y") is True and not q.is_pending("y"))
    _pump(app, 2.0, until=lambda: len(fired5) >= 1)
    ok("被去重/撤销的活不会执行", fired5 == ["x"], str(fired5))

    # ---- 8. 队列空了要停表（静置时零唤醒）----
    q = bt.BackgroundTaskQueue()
    q.submit("one", "1", bt.PRIORITY_DETAIL_PREWARM,
             lambda: None, lambda: True, timeout_s=5)
    _pump(app, 1.5, until=lambda: not q.snapshot())
    _pump(app, 0.3)
    ok("队列空后定时器停掉（静置不占用 CPU）", not q._timer.isActive(),
       f"active={q._timer.isActive()}")

    # ---- 9. 源码护栏：三件活都走同一个队列，顺序钉在优先级常量里 ----
    ok("优先级顺序是「详情页预热 → YOLO → 字体扫描」",
       bt.PRIORITY_DETAIL_PREWARM < bt.PRIORITY_YOLO_PREWARM < bt.PRIORITY_FONT_SCAN,
       f"{bt.PRIORITY_DETAIL_PREWARM}/{bt.PRIORITY_YOLO_PREWARM}/"
       f"{bt.PRIORITY_FONT_SCAN}")
    for path, marker, what in (
        ("desktop/shell/task_pages.py", "PRIORITY_DETAIL_PREWARM", "详情页预热"),
        ("desktop/services/yolo_prewarm.py", "PRIORITY_YOLO_PREWARM", "YOLO 预热"),
        ("desktop/services/font_catalog.py", "PRIORITY_FONT_SCAN", "字体扫描"),
    ):
        src = (ROOT / path).read_text(encoding="utf-8")
        ok(f"{what}登记进后台队列（{path}）",
           "background_tasks import" in src and marker in src
           and "submit(" in src, "找不到队列登记")
    font_src = (ROOT / "desktop/services/font_catalog.py").read_text(encoding="utf-8")
    start_fn = font_src.split("def start_background_scan", 1)[1].split("\ndef ", 1)[0]
    ok("字体扫描不再自己起子进程（何时扫交给队列定）",
       "start_scan" in start_fn and "_ScanProcess" not in start_fn,
       "start_background_scan 里只该登记队列，不该直接起进程")
