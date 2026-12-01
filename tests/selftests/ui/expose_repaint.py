# -*- coding: utf-8 -*-
"""expose 兜底：QTBUG-135335（Qt 6.10 / Wayland，widget 不响应 expose）。

上游现状（查证于 2026-12-01）：``QTBUG-135335 Qt widgets don't always repaint in
response to expose events``——影响版本仅 6.10，状态 Reported，无修复版本。
根因是 ``QWidgetRepaintManager`` 把 QPA 发来的 expose 请求丢掉（尺寸没变时），
于是窗口重新可见后**整页停在最后一帧**（输入与逻辑正常）。

本用例钉住兜底的两个不变量：
1. 只在"未暴露 → 暴露"这一跳补重绘（其它情况一概不动，所以不会闪）；
2. 非原生 Wayland 不装（xcb 下没这个 bug，装了纯属多余）。
"""

NAME = "expose_repaint"
DEPENDS: list[str] = []
TITLE = "expose 后补重绘（QTBUG-135335 兜底）"


def run(ctx) -> None:
    from tests.selftests._context import ok

    from desktop.ui import expose_repaint as ER

    should = ER.should_repaint
    ok("未暴露 → 暴露：补一次", should(False, True) is True)
    ok("一直暴露：不补（否则每次移动/缩放都整窗重画）",
       should(True, True) is False)
    ok("转为未暴露：不补（画了也看不见）", should(True, False) is False)
    ok("一直未暴露：不补", should(False, False) is False)

    # 离屏（非 wayland）不装：装了也只是白跑
    ok("非原生 Wayland 不安装",
       ER.install(ctx.w) is None, str(ER.install(ctx.w)))

    # 直接构造过滤器也不许抛（宿主可能还没上屏）
    watch = ER.ExposeRepaintFilter(ctx.w)
    ok("过滤器能构造、初值不上屏也没关系", watch.repaints == 0)
