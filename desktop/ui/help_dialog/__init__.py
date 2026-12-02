# -*- coding: utf-8 -*-
"""用户手册：Markdown → HTML → 系统默认浏览器渲染。

为什么不再用 ``QTextBrowser`` / ``QTextDocument`` 直接渲染 Markdown：

- Qt 的 ``setMarkdown()`` 只支持 GFM 的**子集**，表格、围栏代码块、深层嵌套
  列表的渲染都很勉强，长文档读起来发闷；
- ``setHtml()`` 走的是**同一条富文本引擎**，CSS 只是 HTML 的一个小子集
  （没有 flex、没有伪元素、 ``nth-child`` 之类选择器也不全），多绕一圈
  换不来真正的样式自由度；
- ``QWebEngineView`` 能彻底解决，但会拖进 ``QtWebEngineProcess.exe`` 与
  百 MB 级资源包，和 ``guji.spec`` 现有的 excludes 裁剪策略直接冲突。

于是走第三条路：**用 Python 的 ``markdown`` 库（纯 Python、无二进制依赖）
把 ``docs/guide/*.md`` 转成完整 HTML，内嵌匹配应用主题的 CSS，交给系统默认
浏览器打开。**

**两条路，按模式分流**（判据见 ``prefer_online_manual``，是"打包与否"）：

| 模式 | 手册来源 | 截图 | 何时用 |
| --- | --- | --- | --- |
| 开发（源码运行） | 每次现渲染到 %TEMP% | 绝对 ``file://`` URL | md 随时在改，改完立刻可见 |
| 打包（生产） | 在线 ``MANUAL_URL``（GitHub Pages） | 页面自带 | 安装包不再携带约 11MB 的 manual.html |

打包版直接打开 GitHub Pages 上的手册页；仓库推送后由
``.github/workflows/manual-pages.yml`` 自动重新发布，用户无需重装。
``manual.html`` 仍可由 ``tools/build_manual_site.py`` 在本地生成，用于检查
Pages 产物（截图全部内联成 data URI）。

这样做的好处：

1. **安装包更小** —— 不再打包 11MB 的自包含手册；
2. **手册随仓库更新** —— 改 ``docs/guide`` 推送到 main 即生效，不用发版；
3. **完整 GFM** —— 表格、围栏代码块、嵌套列表都按规范渲染；
4. **样式自由** —— 真实浏览器渲染，CSS 不受 Qt 富文本子集限制。

三条关键实现约束（改动时别踩）：

- **开发模式的截图必须写成绝对 ``file://`` URL**：HTML 落在临时目录，不能靠
  相对路径（也不能加 ``<base>``，否则 ``#锚点`` 会被解析成目录 URL）；
- **指南之间的互链要改成页内 tab 跳转**：``user-guide.md`` 里有
  ``[cli.md](cli.md)``，浏览器会把 .md 当纯文本显示，必须改写为
  ``#tab-cli`` 交给 JS 切页；
- **打开本地文件时只把「原生路径」交给系统，绝不传 ``file:///`` URI**：见
  ``_open_with_system`` 的注释，这是「点了按钮没反应」的元凶；在线手册传
  http(s) 地址，不要用 raw.githubusercontent.com（raw 对 .html 返回
  ``text/plain``，浏览器只显示源码）。
"""

from __future__ import annotations

from .css import _CSS_TEMPLATE, _css
from .document import _compose_document, generate_manual_html, generate_static_manual
from .opener import (
    _NO_WINDOW_FLAGS,
    _notify_open_failed,
    _open_url,
    _open_with_system,
    open_manual,
)
from .paths import (
    MANUAL_ENTRIES,
    MANUAL_URL,
    STATIC_MANUAL_NAME,
    _HTML_PREFIX,
    _KEEP_RECENT,
    _cleanup_old_manuals,
    manual_dir,
    prefer_online_manual,
    static_manual_path,
)
from .render import (
    _IMG_SRC_RE,
    _absolutize_image_srcs,
    _encode_image_srcs,
    _inline_image_srcs,
    _md_extensions,
    _md_to_fragment,
    _render_entry,
)
from .script import _JS

__all__ = [
    "MANUAL_ENTRIES",
    "MANUAL_URL",
    "STATIC_MANUAL_NAME",
    "generate_manual_html",
    "generate_static_manual",
    "manual_dir",
    "open_manual",
    "prefer_online_manual",
    "static_manual_path",
]
