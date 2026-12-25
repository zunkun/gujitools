# -*- coding: utf-8 -*-
"""应用级偏好设置：qfluentwidgets 的 ``QConfig`` + 本程序自己的配置项。

用户 2026-10-16 指名的做法（qfluentwidgets 的 Config 文档）：配置项声明成
``ConfigItem``，读写交给库自带的全局 ``qconfig``，界面侧用 ``SettingCard``
直接绑配置项（见 :mod:`desktop.settings.page`）。

**与项目约定的接口只有一个**：配置文件的位置。qconfig 默认写
``config/config.json``——那是**相对当前工作目录**的路径，开发期会把文件写进
仓库根、打包后可能落到安装目录（只读）。所以这里用 ``qconfig.load(file, cfg)``
把它指到数据根目录（``<数据根>/config.json``，与 ``tasks/`` 同级；默认根是
``~/Documents/gujitools``，可在设置页改），
与其它状态文件放在一起。

⚠️ **``qconfig.load`` 全程序只调一次**：它把全局 ``qconfig`` 的存取/落盘
整体转交给传进去的实例，重复调用等于把内存里的改动丢掉重读磁盘。
"""

from __future__ import annotations

from pathlib import Path

from qfluentwidgets import ConfigItem, QConfig, qconfig
from qfluentwidgets.common.config import BoolValidator

from desktop.utils.files import default_open_dir, guji_data_dir

#: 配置文件名（落在数据根目录下，见模块 docstring）。
CONFIG_FILENAME = "config.json"


class AppConfig(QConfig):
    """本程序的应用级配置项。

    ⚠️ **必须是 ``QConfig`` 的子类、且配置项写成类属性**：``qconfig.load``
    与 ``save`` 都靠 ``dir(cls)`` 把 ``ConfigItem`` 找回来落盘。写成实例属性
    的话存得进去、读不回来。

    新增一个开关 = 在这里加一个 ``ConfigItem`` + 在设置页摆一张
    ``SwitchSettingCard``（绑上它即可，读写/落盘全免）。
    """

    #: 自动更新软件：启动时检查新版本，发现后**自动下载安装包**（默认关）。
    autoUpdateApp = ConfigItem(
        "Update", "AutoUpdateApp", False, BoolValidator()
    )
    #: 自动更新数据包：启动时检查去底色模型，发现新版**自动下载并替换**（默认关）。
    autoUpdateData = ConfigItem(
        "Update", "AutoUpdateData", False, BoolValidator()
    )
    #: 显示执行记录：各步骤右栏是否显示「执行记录」下拉框（默认关，用户 2026-11-16）。
    showHistory = ConfigItem(
        "Feature", "ShowHistory", False, BoolValidator()
    )
    # ⚠️ 落盘组名保留 "Developer" 是**历史遗留**（2026-11-17 删除开发者模式时
    #    顺手改组名会把用户已打开的 YOLO 标注开关重置回默认关，故不动）。
    #: YOLO 标注：「检测版框」右栏底部露出「导出YOLO标注」按钮。
    yoloAnnotation = ConfigItem(
        "Developer", "YoloAnnotation", False, BoolValidator()
    )
    #: 高级去底色：「图片去底色」面板显示「预处理」「后处理」两个可选分区
    #: （默认关，2026-11-30）。关闭时面板只有常规参数，且这两组参数恒为 0。
    advancedRembg = ConfigItem(
        "Feature", "AdvancedRembg", False, BoolValidator()
    )
    #: 文件选择框上次打开的目录（空 = 尚未记过，回落 ``~/Documents``）。
    #: 用户 2026-12-21：导入 PDF/DjVu 后记住文件所在目录，下次默认从那里起。
    lastOpenDir = ConfigItem("Paths", "LastOpenDir", "")


#: 已载入的配置实例（见 :func:`app_config`）。
_app_config: AppConfig | None = None


def config_path() -> Path:
    """配置文件路径：数据根目录下的 ``config.json``。"""
    return guji_data_dir() / CONFIG_FILENAME


def app_config() -> AppConfig:
    """取应用配置（首次调用时从磁盘载入；重复调用返回同一个实例）。

    ⚠️ 不能写成"模块导入时载入"：本模块会被**未建窗口**的路径碰到（自测、
    将来可能的批处理入口），导入期读写文件是不该有的副作用。
    """
    global _app_config
    if _app_config is None:
        cfg = AppConfig()
        # qconfig.load 自带 @exceptionHandler，配置坏了/读不动会回落默认值
        qconfig.load(config_path(), cfg)
        _app_config = cfg
    return _app_config


def auto_update_app() -> bool:
    """启动时是否自动下载程序新版本（默认关）。"""
    return bool(app_config().autoUpdateApp.value)


def auto_update_data() -> bool:
    """启动时是否自动下载并替换数据包（默认关）。"""
    return bool(app_config().autoUpdateData.value)


def yolo_annotation() -> bool:
    """是否启用 YOLO 标注（「导出YOLO标注」按钮的显示条件之一）。"""
    return bool(app_config().yoloAnnotation.value)


def show_history() -> bool:
    """各步骤右栏是否显示「执行记录」（默认**不显示**，用户 2026-11-16）。"""
    return bool(app_config().showHistory.value)


def advanced_rembg() -> bool:
    """是否启用「高级去底色」（默认关：不显示预处理/后处理）。"""
    return bool(app_config().advancedRembg.value)


def open_dir() -> Path:
    """文件选择框的起始目录：上次选过的目录优先，否则 ``~/Documents``。

    记忆值失效（目录被删/移动硬盘没插）时静默回落到
    :func:`desktop.utils.files.default_open_dir`，不抛异常。
    """
    saved = str(app_config().lastOpenDir.value or "").strip()
    if saved:
        folder = Path(saved).expanduser()
        try:
            if folder.is_dir():
                return folder
        except OSError:
            pass
    return default_open_dir()


def remember_open_dir(path: str | Path) -> None:
    """记住用户刚用过的目录（文件取其所在目录，目录取自身）。

    下次文件对话框从 :func:`open_dir` 起步。目录不存在/路径为空时不动配置。
    """
    raw = str(path or "").strip()
    if not raw:
        return
    candidate = Path(raw).expanduser()
    try:
        folder = candidate if candidate.is_dir() else candidate.parent
        if not folder.is_dir():
            return
    except OSError:
        return
    qconfig.set(app_config().lastOpenDir, str(folder))


__all__ = [
    "AppConfig",
    "CONFIG_FILENAME",
    "advanced_rembg",
    "app_config",
    "auto_update_app",
    "auto_update_data",
    "config_path",
    "open_dir",
    "remember_open_dir",
    "show_history",
    "yolo_annotation",
]
