# -*- coding: utf-8 -*-
"""文档目录结构与 CLI 文档移除后的约束自测。

背景（用户要求移除命令行入口及其文档）：

1. **文档按读者分流**：`docs/guide/` 给使用者、`docs/dev/` 给开发者；
   技术细节不得混入使用者文档。
2. CLI 相关文档/运行期依赖已整体移除：`docs/guide/cli.md`、`docs/functions/`
   （`guji help` 的命令手册）、`utils/help.py` 均不应再存在；打包清单也不得
   再收集这些路径。
"""

NAME = "docs_layout"
DEPENDS: list[str] = []
TITLE = "文档结构（仅桌面端，CLI 文档已移除）"


def run(ctx) -> None:
    from pathlib import Path

    from tests.selftests._context import ok

    root = Path(__file__).resolve().parents[3]
    docs = root / "docs"

    # ---- 1. 目录存在且各司其职 ----
    ok("docs/guide/ 存在（使用者文档）", (docs / "guide").is_dir(),
       str(docs / "guide"))
    ok("docs/dev/ 存在（开发者文档）", (docs / "dev").is_dir(),
       str(docs / "dev"))
    ok("用户操作手册在 docs/guide/ 下",
       (docs / "guide" / "user-guide.md").exists(),
       "user-guide.md 不在 guide/")

    # ---- 2. CLI 文档与帮助依赖已移除 ----
    ok("命令行说明 docs/guide/cli.md 已移除",
       not (docs / "guide" / "cli.md").exists(),
       "cli.md 仍存在")
    ok("命令手册目录 docs/functions/ 已移除",
       not (docs / "functions").exists(),
       "docs/functions 仍存在")
    ok("CLI 帮助模块 utils/help.py 已移除",
       not (root / "utils" / "help.py").exists(),
       "utils/help.py 仍存在")
    ok("CLI 入口 cli.py / cli/ 已移除",
       not (root / "cli.py").exists() and not (root / "cli").exists(),
       "CLI 入口残留")

    # 旧的 docs/gui/ 不应再存在（否则说明迁移没做干净）
    ok("旧的 docs/gui/ 已清理",
       not (docs / "gui").exists(),
       "docs/gui/ 仍存在，迁移不完整")

    # ---- 3. 技术细节必须落在 docs/dev/，不得混进 guide/ ----
    dev_gui = docs / "dev" / "gui"
    tech_docs = [
        "gui-architecture.md", "gui-technical-spec.md", "gui-design.md",
        "gui-layout.md", "gui-requirements.md", "gui-ui-system.md",
    ]
    missing = [d for d in tech_docs if not (dev_gui / d).exists()]
    ok("桌面端 6 份技术文档都在 docs/dev/gui/", not missing, f"缺失={missing}")

    # ⚠️ 关键：技术细节不得出现在 docs/guide/ 下（使用者会误入）
    guide_only = {"user-guide.md", "readme.md", "screenshots"}
    guide_root = docs / "guide"
    leaked = sorted(
        p.name for p in guide_root.iterdir()
        if p.name not in guide_only and not p.name.startswith(".")
    )
    ok("docs/guide/ 下没有混入技术文档", not leaked, f"混入={leaked}")

    # ---- 4. 打包配置不得再收集 CLI 文档 ----
    spec = root / "guji.spec"
    ok("guji.spec 存在", spec.exists(), str(spec))
    if spec.exists():
        spec_text = spec.read_text(encoding="utf-8")
        spec_code = "\n".join(
            ln for ln in spec_text.splitlines() if not ln.lstrip().startswith("#")
        )
        ok("guji.spec 不再打包 docs/functions",
           "docs/functions" not in spec_code,
           "打包清单仍含 docs/functions")
        ok("guji.spec 不打包 docs/guide",
           "docs/guide" not in spec_code,
           "打包清单仍含 docs/guide")

    # ---- 5. 索引文档都要能找到用户手册 ----
    for index in ("README.md", "docs/README.md"):
        text = (root / index).read_text(encoding="utf-8")
        ok(f"{index} 索引了用户操作手册", "user-guide.md" in text,
           f"{index} 未收录，用户会找不到")
        ok(f"{index} 不再索引命令行说明",
           "guide/cli.md" not in text and "api/cli.md" not in text,
           f"{index} 仍有 CLI 文档链接")

    # ---- 6. 用户手册不得再宣传命令行模式 ----
    guide_text = (docs / "guide" / "user-guide.md").read_text(encoding="utf-8")
    ok("用户操作手册不再含命令行章节",
       "第二部分：命令行" not in guide_text and "cli.md" not in guide_text,
       "用户手册仍保留 CLI 内容")
