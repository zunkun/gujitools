# -*- coding: utf-8 -*-
"""「存储位置」设置：位置指针与数据迁移的纯逻辑自测。

只测可脱离 Qt 的部分（``desktop.settings.location`` + ``desktop.utils.files``），
不构造设置页、不弹真实对话框。指针文件通过 ``GUJI_LOCATION_FILE`` 指到
``tests/tmp/``，**绝不碰**开发机真实的用户配置。
"""

from __future__ import annotations

import json
import os

from tests.selftests._context import ok

NAME = "settings_storage"
DEPENDS: list[str] = []
TITLE = "设置页存储位置（指针与迁移）"


def run(ctx) -> None:
    from desktop.settings.location import (
        MigrationCanceled,
        copy_file_if_missing,
        destination_has_content,
        guard_destination,
        migrate_data,
        plan_migration,
        resolve_data_root,
    )
    from desktop.utils import files as files_mod
    from desktop.utils.files import (
        DATA_LOCATION_FILE_ENV,
        default_guji_data_dir,
        guji_data_dir,
        migrate_legacy_default_data_dir,
        reload_guji_data_dir,
        set_guji_data_dir,
    )

    work = ctx.tmp / "settings_storage"
    work.mkdir(parents=True, exist_ok=True)
    old_root = work / "old_guji"
    new_root = work / "new_guji"
    pointer = work / "location.json"

    # ⚠️ guji_data_dir() 无指针时走 _resolved_default_data_dir() → 真实的
    # ``~/Documents/guji`` 改名迁移——自测绝不能碰开发机真实数据目录，
    # 所以把迁移入口替身成隔离目录（守卫口径见模块头）。
    real_migrate = files_mod.migrate_legacy_default_data_dir

    def _isolated_migrate(new_dir=None, old_dir=None):
        # 新目录沿用真实默认口径（gujitools），旧目录指到 tests/tmp——
        # 真实的 ~/Documents/guji 永远不会作为迁移源出现。
        return real_migrate(
            new_dir if new_dir is not None else default_guji_data_dir(),
            old_dir if old_dir is not None else work / "legacy_old",
        )

    files_mod.migrate_legacy_default_data_dir = _isolated_migrate

    old_root.mkdir(parents=True, exist_ok=True)
    (old_root / "tasks").mkdir()
    (old_root / "tasks" / "tasks.json").write_text("[]", encoding="utf-8")
    (old_root / "config.json").write_text('{"x": 1}', encoding="utf-8")
    (old_root / "singletask" / "extract").mkdir(parents=True)
    (old_root / "singletask" / "extract" / "thumb.jpg").write_bytes(b"jpg")

    previous = os.environ.get(DATA_LOCATION_FILE_ENV)
    os.environ[DATA_LOCATION_FILE_ENV] = str(pointer)
    try:
        # ---- 0. 升级迁移：旧默认目录 guji → gujitools（用户 2026-12-16）----
        # 四种情形都要钉住，尤其"改名失败 ⇒ 继续用旧目录"这条兜底。
        mig_new = work / "mig_new"
        ok(
            "迁移：旧目录不存在 ⇒ 返回新目录（首次使用时再创建）",
            migrate_legacy_default_data_dir(mig_new, work / "no_such_old")
            == mig_new,
        )
        mig_old = work / "mig_old"
        mig_old.mkdir()
        (mig_old / "tasks").mkdir()
        ok(
            "迁移：旧目录存在且改名成功 ⇒ 数据搬到新目录",
            migrate_legacy_default_data_dir(mig_new, mig_old) == mig_new
            and (mig_new / "tasks").is_dir() and not mig_old.exists(),
        )
        mig_old2 = work / "mig_old2"
        mig_old2.mkdir()
        ok(
            "迁移：新目录已存在 ⇒ 用新目录，旧目录原样保留",
            migrate_legacy_default_data_dir(mig_new, mig_old2) == mig_new
            and mig_old2.is_dir(),
        )
        # 改名失败的可复现模拟：新目录落在旧目录**里面**（且尚不存在），
        # rename 把源搬进自己的子树必然 OSError。
        fail_old = work / "mig_fail_old"
        (fail_old / "x").mkdir(parents=True)
        ok(
            "迁移：改名失败（权限/占用）⇒ 继续使用旧目录，数据不丢",
            migrate_legacy_default_data_dir(fail_old / "x" / "new", fail_old)
            == fail_old,
        )

        # ---- 1. 没有指针文件时用历史默认位置 ----
        reload_guji_data_dir()
        ok(
            "无指针文件时回落到默认数据根 ~/Documents/gujitools",
            guji_data_dir() == default_guji_data_dir(),
            str(guji_data_dir()),
        )

        # ---- 2. 写入指针后全局数据目录跟着变 ----
        applied = set_guji_data_dir(new_root)
        ok("set 返回规范化后的绝对路径", applied == new_root.resolve(), str(applied))
        ok("指针文件落在指定位置", pointer.is_file(), str(pointer))
        ok(
            "读回缓存后指向新目录",
            reload_guji_data_dir() == new_root.resolve(),
            str(guji_data_dir()),
        )
        ok("指针内容可被重新解析", pointer.read_text("utf-8").find("new_guji") >= 0)

        # ---- 2b. 记录的位置已不存在（如移动盘拔掉）⇒ 回落默认目录、不抛异常 ----
        pointer.write_text(
            json.dumps(
                {"data_dir": str(work / "missing_guji")}, ensure_ascii=False
            ),
            encoding="utf-8",
        )
        ok(
            "存储位置不存在时回落默认目录",
            reload_guji_data_dir() == default_guji_data_dir(),
            str(guji_data_dir()),
        )
        ok(
            "指针同时改回默认目录（下次启动不再探测旧位置）",
            json.loads(pointer.read_text("utf-8")).get("data_dir")
            == str(default_guji_data_dir()),
            pointer.read_text("utf-8"),
        )
        set_guji_data_dir(new_root)  # 恢复指针，后续节次沿用

        # ---- 3. 所选目录 → 数据根：始终带 gujitools 包裹 ----
        ok(
            "选普通目录时自动补 gujitools 文件夹",
            resolve_data_root(work / "backup")
            == (work / "backup" / "gujitools").resolve(),
            str(resolve_data_root(work / "backup")),
        )
        ok(
            "选中的目录本身叫 gujitools 时不再嵌套",
            resolve_data_root(work / "gujitools")
            == (work / "gujitools").resolve(),
            str(resolve_data_root(work / "gujitools")),
        )
        ok(
            "选中的目录叫旧名 guji 时也不再嵌套（兼容老数据）",
            resolve_data_root(work / "guji") == (work / "guji").resolve(),
            str(resolve_data_root(work / "guji")),
        )

        # ---- 4. 目标目录合法性 ----
        ok("相同目录被拒绝", guard_destination(old_root, old_root) is not None)
        ok(
            "子目录被拒绝",
            guard_destination(old_root, old_root / "tasks") is not None,
        )
        ok(
            "上级目录被拒绝",
            guard_destination(old_root, work) is not None,
        )
        ok("独立的兄弟目录允许", guard_destination(old_root, new_root) is None)

        # ---- 5. 迁移是复制：内容一致、旧目录原样保留 ----
        empty = work / "empty"
        empty.mkdir()
        ok("空目录判定为无内容", not destination_has_content(empty))
        ok("有文件判定为已有内容", destination_has_content(old_root))

        plan = plan_migration(old_root, new_root)
        ok("计划里数出 3 个文件", plan.total_files == 3, str(plan.total_files))
        copied, copied_bytes = migrate_data(plan)
        ok("迁移复制了全部文件", copied == 3, str(copied))
        ok("迁移按字节累计", copied_bytes > 0, str(copied_bytes))
        ok(
            "目标文件内容一致",
            (new_root / "tasks" / "tasks.json").read_text("utf-8") == "[]",
        )
        ok("旧目录仍在（复制不是剪切）", (old_root / "tasks").is_dir())

        # ---- 6. 取消迁移抛 MigrationCanceled ----
        plan2 = plan_migration(old_root, work / "partial")
        try:
            migrate_data(plan2, should_cancel=lambda: True)
        except MigrationCanceled:
            ok("取消迁移抛 MigrationCanceled", True)
        else:
            ok("取消迁移抛 MigrationCanceled", False, "没有抛异常")

        # ---- 7. 文件级补拷不覆盖已有文件 ----
        target = work / "single" / "config.json"
        ok(
            "缺失时复制",
            copy_file_if_missing(old_root / "config.json", target),
        )
        ok("已存在时不覆盖", not copy_file_if_missing(old_root / "config.json", target))

        # ---- 8. 文件选择框记住上次导入目录（用户 2026-12-25）----
        # 隔离在 new_root/config.json（上面的指针已指向 new_root）；用完把
        # 全局配置实例与配置项原值还回去，别污染后续用例。
        import desktop.settings.config as cfg_mod
        from qfluentwidgets import qconfig

        saved_cfg = cfg_mod._app_config
        saved_qcfg = getattr(qconfig, "_cfg", None)
        saved_last_dir = cfg_mod.AppConfig.lastOpenDir.value
        try:
            cfg_mod._app_config = None
            cfg_mod.AppConfig.lastOpenDir.value = ""
            books = work / "books"
            books.mkdir(parents=True, exist_ok=True)
            pdf = books / "a.pdf"
            pdf.write_bytes(b"%PDF-1.4\n")

            ok(
                "没记过目录时从文档目录起步",
                cfg_mod.open_dir() == files_mod.default_open_dir(),
                str(cfg_mod.open_dir()),
            )
            cfg_mod.remember_open_dir(str(pdf))
            ok(
                "选中文件后记住它所在目录",
                cfg_mod.open_dir() == books,
                str(cfg_mod.open_dir()),
            )
            ok(
                "记忆值落盘到 config.json 的 Paths.LastOpenDir",
                json.loads(
                    (new_root / "config.json").read_text("utf-8")
                )
                .get("Paths", {})
                .get("LastOpenDir")
                == str(books),
                (new_root / "config.json").read_text("utf-8"),
            )
            # 模拟重启：清掉内存实例与配置项值，重新从磁盘载入。
            cfg_mod._app_config = None
            cfg_mod.AppConfig.lastOpenDir.value = ""
            ok(
                "重启后仍从上次导入目录起步",
                cfg_mod.open_dir() == books,
                str(cfg_mod.open_dir()),
            )
            cfg_mod.remember_open_dir(str(books))
            ok("传入目录时记住目录自身", cfg_mod.open_dir() == books)
            cfg_mod.remember_open_dir("")
            ok("空路径不改配置", cfg_mod.open_dir() == books)
            cfg_mod.remember_open_dir(str(books / "gone" / "x.pdf"))
            ok("不存在的目录不改配置", cfg_mod.open_dir() == books)
            cfg_mod.AppConfig.lastOpenDir.value = str(books / "gone")
            ok(
                "记忆目录已失效时静默回落文档目录",
                cfg_mod.open_dir() == files_mod.default_open_dir(),
                str(cfg_mod.open_dir()),
            )
        finally:
            cfg_mod.AppConfig.lastOpenDir.value = saved_last_dir
            cfg_mod._app_config = saved_cfg
            if saved_qcfg is not None:
                qconfig._cfg = saved_qcfg
    finally:
        files_mod.migrate_legacy_default_data_dir = real_migrate
        if previous is None:
            os.environ.pop(DATA_LOCATION_FILE_ENV, None)
        else:
            os.environ[DATA_LOCATION_FILE_ENV] = previous
        reload_guji_data_dir()
