# -*- coding: utf-8 -*-
"""生成 GitHub Pages 手册站点：``_site/manual.html`` + ``index.html``。

只发布**手册**，不会把 ``docs/`` 下的开发文档/API 文档一起公开：

    python tools/build_manual_site.py [输出目录]

CI 里由 ``.github/workflows/manual-pages.yml`` 调用，推送 main 后自动部署到
https://zunkun.github.io/gujitools/manual.html

⚠️ 不要改用「Deploy from a branch /docs」：那会把 docs 下**所有**文档都发布到
Pages（开发文档、API 文档、内部说明都在里面）。这里用 GitHub Actions 上传
独立 artifact，Pages 站点里只有手册。
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

INDEX_HTML = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>古籍重制 · 用户手册</title>
<meta http-equiv="refresh" content="0; url=manual.html">
</head>
<body>
<p>正在打开用户手册……如果没有自动跳转，请点 <a href="manual.html">这里</a>。</p>
</body>
</html>
"""


def main() -> int:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "_site"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    sys.path.insert(0, str(ROOT))
    from desktop.ui.help_dialog import generate_static_manual

    manual = generate_static_manual(out_dir / "manual.html")
    (out_dir / "index.html").write_text(INDEX_HTML, encoding="utf-8")
    # GitHub Pages 默认走 Jekyll；手册是单文件 HTML，不需要 Jekyll 处理
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    size_mb = manual.stat().st_size / 1024 / 1024
    print(f"✅ 手册站点已生成：{out_dir}（manual.html {size_mb:.1f} MB）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
