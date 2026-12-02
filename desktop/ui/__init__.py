# -*- coding: utf-8 -*-
"""界面层公共模块：设计令牌（theme）、应用样式（style）、基础视觉控件（widgets）。

页面与组件统一从这里取色值/间距/控件，不要再在各处写魔法数字与硬编码色值。

⚠️ 这里采用 PEP 562 惰性导出，**不要改回模块顶部的 eager import**：
``desktop.ui`` 包下还有 ``help_dialog`` 这类纯文档工具，CI 里渲染手册时
只需要 ``markdown``，不该被迫安装 PySide6 / qfluentwidgets；而 eager import
会让 ``import desktop.ui.help_dialog`` 顺带把整个 GUI 栈拉起来。
惰性导出对调用方完全透明：``from desktop.ui import Card`` 仍然可用。
"""

from __future__ import annotations

import importlib
from typing import Any

__all__ = [
    "theme",
    "apply_app_style",
    "resolve_font_family",
    "CONTROL_HEIGHT",
    "Card",
    "CheckBoxGroup",
    "Divider",
    "EmptyState",
    "PageHeader",
    "Pill",
    "ProgressLine",
    "SectionTitle",
    "SegmentedToggle",
    "StatusChip",
    "apply_to",
    "combo_box",
    "icon_pixmap",
    "ui_font",
    "show_toast",
]

#: 属性名 -> (模块名, 模块内属性名)。属性名为 None 表示返回模块本身。
_LAZY_ATTRS: dict[str, tuple[str, str | None]] = {
    "theme": ("desktop.ui.theme", None),
    "apply_app_style": ("desktop.ui.style", "apply_app_style"),
    "resolve_font_family": ("desktop.ui.style", "resolve_font_family"),
    "show_toast": ("desktop.ui.toast", "show_toast"),
    "CONTROL_HEIGHT": ("desktop.ui.widgets", "CONTROL_HEIGHT"),
    "Card": ("desktop.ui.widgets", "Card"),
    "CheckBoxGroup": ("desktop.ui.widgets", "CheckBoxGroup"),
    "Divider": ("desktop.ui.widgets", "Divider"),
    "EmptyState": ("desktop.ui.widgets", "EmptyState"),
    "PageHeader": ("desktop.ui.widgets", "PageHeader"),
    "Pill": ("desktop.ui.widgets", "Pill"),
    "ProgressLine": ("desktop.ui.widgets", "ProgressLine"),
    "SectionTitle": ("desktop.ui.widgets", "SectionTitle"),
    "SegmentedToggle": ("desktop.ui.widgets", "SegmentedToggle"),
    "StatusChip": ("desktop.ui.widgets", "StatusChip"),
    "apply_to": ("desktop.ui.widgets", "apply_to"),
    "combo_box": ("desktop.ui.widgets", "combo_box"),
    "icon_pixmap": ("desktop.ui.widgets", "icon_pixmap"),
    "ui_font": ("desktop.ui.widgets", "ui_font"),
}


def __getattr__(name: str) -> Any:
    try:
        module_name, attr = _LAZY_ATTRS[name]
    except KeyError:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from None
    module = importlib.import_module(module_name)
    value = module if attr is None else getattr(module, attr)
    globals()[name] = value  # 缓存，后续访问不再走 __getattr__
    return value


def __dir__() -> list[str]:
    return sorted(__all__)
