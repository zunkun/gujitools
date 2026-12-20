# -*- coding: utf-8 -*-
"""任务目录与缩略图目录**布局整洁**（2026-12-20）

用户要求：

1. 「缩略图目录统一在一个大的目录下面，然后大的目录下面有子目录」；
2. 「希望程序任务目录整洁，文件和目录都整洁」。

这一章钉住两件事：

- **任务根**只留看得懂的东西（``flow.bpmn``、源文件副本、产物目录），状态侧车
  JSON 全部收进 ``state/``；老任务由 ``migrate_state_layout()`` 一次性搬过去
  （幂等、只搬不删、``.owner`` 跟着搬）；
- **独立功能的缩略图**统一收进 ``singletask/<功能>/thumbnails/{pages,images,
  imposition_pages}``；旧的 ``thumbs/`` / ``page_thumbs/`` / 裸书目录由
  ``migrate_legacy_singletask_thumbs()`` 搬进统一结构。
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

NAME = "task_layout"
DEPENDS: list[str] = []
TITLE = "任务目录与缩略图目录布局"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _check_task_store(ctx) -> None:
    from desktop.store import TaskStore
    from desktop.steps import ports
    from tests.selftests._context import ok

    tmp = Path(ctx.tmp) / "layout_store"
    store = TaskStore(tmp)
    tid = store.create_task(None, "", "布局样本")
    task_dir = store.task_dir(tid)
    state = store.state_dir(tid)

    ok("新任务预建 state/（状态侧车有固定归宿）", state.is_dir(), str(state))
    ok("boxes / sizes 落在 state/",
       store.boxes_path(tid).parent == state
       and store.sizes_path(tid).parent == state,
       f"{store.boxes_path(tid)} / {store.sizes_path(tid)}")
    ok("pages / print / runs / ui 也落在 state/",
       store.pages_path(tid).parent == state
       and store.print_pages_path(tid).parent == state
       and store.runs_path(tid).parent == state
       and store.ui_state_path(tid).parent == state)
    ok("rembg 侧车（偏移/算法/实时参数/方法记录）落在 state/",
       store.rembg_offsets_path(tid).parent == state
       and store.rembg_algorithms_path(tid).parent == state
       and store.rembg_live_params_path(tid).parent == state
       and ports.rembg_methods_path(
           task_dir / "stages" / "rembg") == state / "rembg_methods.json",
       str(ports.rembg_methods_path(task_dir / "stages" / "rembg")))

    # 写一圈状态，任务根不该冒出任何内部 JSON
    store.save_detect_boxes(tid, "0001", [[1, 2, 3, 4], None], origin="manual")
    store.save_pages(tid, [{"file": "0001.jpg"}])
    store.save_image_size(tid, "0001", 100, 200)
    store.create_stage_run(tid, "extract", {})
    store.save_last_stage(tid, "detect")
    store.save_rembg_offset(tid, "0001", 7)
    root_jsons = sorted(p.name for p in task_dir.glob("*.json"))
    ok("写状态后任务根仍没有内部 JSON（都进 state/）",
       root_jsons == [], str(root_jsons))
    ok("state/ 里确实落下了侧车文件",
       (state / "boxes.json").is_file()
       and (state / "pages.json").is_file()
       and (state / "sizes.json").is_file()
       and (state / "runs.json").is_file()
       and (state / "ui.json").is_file(),
       str(sorted(p.name for p in state.iterdir())))

    # ---- 老任务迁移：根上的 JSON + .owner 一起搬，幂等 ----
    legacy_root = Path(ctx.tmp) / "layout_legacy"
    legacy_task = legacy_root / "tasks" / "0001"
    _write(legacy_task / "boxes.json", "{}")
    _write(legacy_task / "boxes~Node_3.json", "{}")
    _write(legacy_task / "boxes.json.owner", '{"node_id": "N1"}')
    _write(legacy_task / "boxes~Node_3.json.owner", '{"node_id": "Node_3"}')
    _write(legacy_task / "pages.json", "[]")
    _write(legacy_task / "rembg_methods.json", "{}")
    _write(legacy_task / "flow.bpmn", "<xml/>")
    _write(legacy_task / "book.pdf", "pdf")
    _write(legacy_task / "notes.txt", "用户自己放的文件")

    legacy = TaskStore(legacy_root)
    legacy_state = legacy.state_dir("0001")
    ok("老任务迁移：根上的 boxes/pages/rembg 都搬进 state/",
       (legacy_state / "boxes.json").is_file()
       and (legacy_state / "boxes~Node_3.json").is_file()
       and (legacy_state / "pages.json").is_file()
       and (legacy_state / "rembg_methods.json").is_file()
       and not (legacy_task / "boxes.json").exists()
       and not (legacy_task / "pages.json").exists())
    ok("老任务迁移：.owner 标记跟着数据文件一起搬（不在根上留孤儿）",
       (legacy_state / "boxes.json.owner").is_file()
       and (legacy_state / "boxes~Node_3.json.owner").is_file()
       and not (legacy_task / "boxes.json.owner").exists())
    ok("老任务迁移：flow.bpmn / 源文件 / 用户自己的文件**原样留在根**",
       (legacy_task / "flow.bpmn").is_file()
       and (legacy_task / "book.pdf").is_file()
       and (legacy_task / "notes.txt").is_file())
    ok("老任务迁移后根目录不再有内部 JSON",
       sorted(p.name for p in legacy_task.glob("*.json")) == [],
       str(sorted(p.name for p in legacy_task.glob("*.json"))))
    ok("迁移是幂等的（再跑一次没有可搬的）",
       legacy.migrate_state_layout() == [])

    # 迁移后老任务的读写照常（不会因为搬家丢数据）
    ok("迁移后的 boxes/pages 仍能读回",
       legacy.load_pages("0001") == []
       and legacy.detect_boxes_entry("0001", "0001") is None)


def _check_thumb_layout(ctx) -> None:
    from desktop.utils import files as F
    from tests.selftests._context import ok

    root = Path(ctx.tmp) / "layout_thumbs"
    base = root / "singletask"
    orig = F.guji_data_dir
    F.guji_data_dir = lambda: root  # type: ignore[assignment]
    try:
        root.mkdir(parents=True, exist_ok=True)
        book = root / "书.pdf"
        book.write_bytes(b"%PDF-1.4\n")
        ok("图片缩略图统一在 thumbnails/images/<边长>",
           F.image_thumbs_dir("detect", 256)
           == base / "detect" / "thumbnails" / "images" / "256",
           str(F.image_thumbs_dir("detect", 256)))
        ok("PDF 页缩略图统一在 thumbnails/pages/<书>",
           F.singletask_thumbnails_dir("extract", book)
           == base / "extract" / "thumbnails" / "pages" / F.safe_dirname(
               F.book_key(book)),
           str(F.singletask_thumbnails_dir("extract", book)))
        ok("序号口径缩略图与映射表同在 thumbnails/pages/<书>",
           F.extract_thumbs_dir("extract", book, 256).parent
           == F.singletask_thumbnails_dir("extract", book)
           and F.thumb_map_path("extract", book).parent
           == F.singletask_thumbnails_dir("extract", book))
        ok("拼版整页缩略图统一在 thumbnails/imposition_pages",
           F.page_thumbs_dir("imposition")
           == base / "imposition" / "thumbnails" / "imposition_pages",
           str(F.page_thumbs_dir("imposition")))

        # 旧布局 → 新布局
        _write(base / "rembg" / "thumbs" / "256" / "a.jpg", "old-image")
        _write(base / "imposition" / "page_thumbs" / "page1.jpg", "old-page")
        _write(base / "extract" / "thumbnails" / "book-x" / "256" / "0001.jpg",
               "old-book")
        _write(base / "print" / "thumbnails" / "pages" / "book-y" / "0001.jpg",
               "already-new")
        # 目标目录**已经存在**时也要并进去、搬空后删掉旧目录（真实机器上
        # 新版可能已经写过 thumbnails/images，旧的 thumbs/ 不能永久留着）
        _write(base / "detect" / "thumbnails" / "images" / "256" / "new.jpg",
               "new-image")
        _write(base / "detect" / "thumbnails" / "images" / "256" / "dup.jpg",
               "newer-copy")
        _write(base / "detect" / "thumbs" / "256" / "old.jpg", "legacy-image")
        _write(base / "detect" / "thumbs" / "256" / "dup.jpg", "older-copy")
        moved = F.migrate_legacy_singletask_thumbs()
        ok("旧 thumbs/ 搬进 thumbnails/images/",
           (base / "rembg" / "thumbnails" / "images" / "256" / "a.jpg")
           .read_text(encoding="utf-8") == "old-image"
           and not (base / "rembg" / "thumbs").exists(),
           str(moved))
        ok("旧 page_thumbs/ 搬进 thumbnails/imposition_pages/",
           (base / "imposition" / "thumbnails" / "imposition_pages" / "page1.jpg")
           .read_text(encoding="utf-8") == "old-page"
           and not (base / "imposition" / "page_thumbs").exists())
        ok("旧 thumbnails/<书>/ 搬进 thumbnails/pages/<书>/",
           (base / "extract" / "thumbnails" / "pages" / "book-x" / "256"
            / "0001.jpg").read_text(encoding="utf-8") == "old-book")
        ok("已经是新布局的目录原样保留（不重复搬）",
           (base / "print" / "thumbnails" / "pages" / "book-y" / "0001.jpg")
           .read_text(encoding="utf-8") == "already-new")
        ok("目标已存在时**合并**旧缓存、不覆盖新文件",
           (base / "detect" / "thumbnails" / "images" / "256" / "new.jpg")
           .read_text(encoding="utf-8") == "new-image"
           and (base / "detect" / "thumbnails" / "images" / "256" / "old.jpg")
           .read_text(encoding="utf-8") == "legacy-image"
           and not (base / "detect" / "thumbs").exists())
        ok("同名缓存冲突以新目录为准（旧副本删掉，不留两份）",
           (base / "detect" / "thumbnails" / "images" / "256" / "dup.jpg")
           .read_text(encoding="utf-8") == "newer-copy")
        ok("缩略图迁移是幂等的（再跑一次没有可搬的）",
           F.migrate_legacy_singletask_thumbs() == [])
        ok("迁移后整个独立功能下只剩一个缩略图根 thumbnails/",
           sorted(p.name for p in (base / "rembg" / "thumbnails").iterdir())
           == ["images"],
           str(sorted(p.name for p in (base / "rembg" / "thumbnails").iterdir())))
    finally:
        F.guji_data_dir = orig  # type: ignore[assignment]


def run(ctx: Any) -> None:
    _check_task_store(ctx)
    _check_thumb_layout(ctx)
