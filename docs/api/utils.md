<!-- 本文件由 tools/gen_api_docs.py 自动生成，请勿手工编辑。修改源码后重跑生成命令即可。 -->

# utils API 参考

通用工具函数：几何、排序、图像 IO、PDF、YOLO

覆盖 46 个模块、37 个公开类、285 个公开函数/方法（生成于 2026-12-16）。

> 生成命令：`python tools/gen_api_docs.py`。签名与说明均直接取自源码，表格中标注 _—_ 表示该符号尚未编写 docstring。

## 模块一览

| 模块 | 类 | 函数 |
| --- | --- | --- |
| [`utils.binary_ink`](#utilsbinary_ink) | 0 | 3 |
| [`utils.book_layout`](#utilsbook_layout) | 1 | 18 |
| [`utils.box_draw`](#utilsbox_draw) | 0 | 8 |
| [`utils.box_geometry`](#utilsbox_geometry) | 2 | 20 |
| [`utils.color_utils`](#utilscolor_utils) | 0 | 2 |
| [`utils.compact_png`](#utilscompact_png) | 0 | 4 |
| [`utils.crash_dump`](#utilscrash_dump) | 0 | 1 |
| [`utils.crash_log`](#utilscrash_log) | 1 | 16 |
| [`utils.data_package`](#utilsdata_package) | 1 | 24 |
| [`utils.download`](#utilsdownload) | 1 | 1 |
| [`utils.exif_clean`](#utilsexif_clean) | 0 | 2 |
| [`utils.file_utils`](#utilsfile_utils) | 0 | 6 |
| [`utils.font_scan`](#utilsfont_scan) | 0 | 9 |
| [`utils.font_setup`](#utilsfont_setup) | 3 | 11 |
| [`utils.fonts`](#utilsfonts) | 1 | 13 |
| [`utils.help`](#utilshelp) | 0 | 7 |
| [`utils.image_io`](#utilsimage_io) | 0 | 2 |
| [`utils.image_utils`](#utilsimage_utils) | 0 | 9 |
| [`utils.margin_utils`](#utilsmargin_utils) | 0 | 2 |
| [`utils.page_layout.constants`](#utilspage_layoutconstants) | 0 | 0 |
| [`utils.page_layout.nodes`](#utilspage_layoutnodes) | 0 | 3 |
| [`utils.page_layout.paper`](#utilspage_layoutpaper) | 0 | 2 |
| [`utils.page_layout.plan`](#utilspage_layoutplan) | 0 | 2 |
| [`utils.page_layout.rotation`](#utilspage_layoutrotation) | 0 | 3 |
| [`utils.page_layout.spec`](#utilspage_layoutspec) | 2 | 0 |
| [`utils.page_layout.vertical`](#utilspage_layoutvertical) | 0 | 7 |
| [`utils.path_utils`](#utilspath_utils) | 0 | 3 |
| [`utils.pdf_draw`](#utilspdf_draw) | 1 | 9 |
| [`utils.pdf_extract.backend`](#utilspdf_extractbackend) | 6 | 25 |
| [`utils.pdf_extract.constants`](#utilspdf_extractconstants) | 0 | 0 |
| [`utils.pdf_extract.djvu`](#utilspdf_extractdjvu) | 0 | 1 |
| [`utils.pdf_extract.extract`](#utilspdf_extractextract) | 0 | 6 |
| [`utils.pdf_extract.pages`](#utilspdf_extractpages) | 0 | 5 |
| [`utils.pdf_extract.render`](#utilspdf_extractrender) | 0 | 1 |
| [`utils.pdf_stream`](#utilspdf_stream) | 1 | 2 |
| [`utils.proc_job`](#utilsproc_job) | 0 | 5 |
| [`utils.proc_utils`](#utilsproc_utils) | 0 | 1 |
| [`utils.qt_screen_guard`](#utilsqt_screen_guard) | 0 | 4 |
| [`utils.release_target`](#utilsrelease_target) | 1 | 15 |
| [`utils.rembg_algorithms`](#utilsrembg_algorithms) | 14 | 12 |
| [`utils.sort_utils`](#utilssort_utils) | 0 | 1 |
| [`utils.string_utils`](#utilsstring_utils) | 0 | 3 |
| [`utils.transparent_png`](#utilstransparent_png) | 0 | 2 |
| [`utils.units`](#utilsunits) | 0 | 2 |
| [`utils.version`](#utilsversion) | 0 | 4 |
| [`utils.yolo_utils`](#utilsyolo_utils) | 2 | 9 |

---

## `utils.binary_ink`

源码：[`utils/binary_ink.py`](../../utils/binary_ink.py)

「二值稿」的判据与那一刀阈值化——**唯一实现**。

什么叫二值稿
------------
去底色产物（``rembg``）的像素只有两态：**有墨**（``alpha = 255``）与**无墨**
（``alpha = 0``）。RGB 也恒为同一个墨色（去底色是纯黑）。

为什么需要"一刀"
----------------
任何几何变换（``resize`` / ``rotate`` / 透视 / 编辑器里的统一变换）都是插值，
会把硬边抹成一圈半透明灰边。实测（任务 0006）：

===============================  =========  ==============
一张 1650×2208 的二值页          体积        像素组合
===============================  =========  ==============
原样（1 位调色板 + tRNS）           83 KB     2
旋转 0.5° 后（8 位 RGBA）          732 KB     260
旋转 0.5° 后**阈值化**              85 KB     2
===============================  =========  ==============

**哪怕只差 1 像素**也会跳变（1623→1624 宽就从 2 色变 256 色），因为插值在每条
笔画边缘都造出了新颜色。这些中间值 **100% 是插值发明的假细节**，不是原稿信息
——源图本来只有"有墨/无墨"。所以把它压回 0/255 不是降质，是**还原**。

代价只有一条：斜边/拉伸边出现 1 像素台阶（打印 300DPI 下 0.085mm）。

谁在用（两处，输入形态不同，但规则必须是同一条）
------------------------------------------------
- ``services.imposition._looks_binary``：PIL 图，拼版合成**前**判源图；
- ``image_zoom_dialog.io.is_binary_image``：QImage，编辑器烘焙**前**判源图。

⚠️ 两边都刻意**不用** ``np.unique`` 判：8MP 页排序一次要几百毫秒，而
"只统计用过的取值"用直方图（``bincount`` / ``Image.getcolors``）是 O(n) 一趟。
本模块只提供**规则**（让两个适配器算完直方图后共用同一句判断），不替它们做转换。

### 模块常量

| 名称 | 值 |
| --- | --- |
| HARDEN_THRESHOLD | `128` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `ink_only_levels(used) -> bool` | 用过的 alpha 取值**恰好**是 ``{0, 255}`` ⇒ 二值稿。 |
| `ink_color(array)` | ``(H, W, 4)`` RGBA 数组是**二值墨**图 ⇒ 返回墨色 ``(r, g, b)``；否则 ``None``。 |
| `harden_alpha(array, ink) -> None` | 把一张**二值墨**图压回"两种像素"，``(H, W, 4)`` RGBA 数组**原地**改。 |

#### `ink_only_levels(used) -> bool`

用过的 alpha 取值**恰好**是 ``{0, 255}`` ⇒ 二值稿。

``used`` 是**升序去重**的取值序列（``Image.getcolors`` 的 color 段、
``np.nonzero(np.bincount(...))[0]`` 都天然满足）。只出现一种（全透明 /
全不透明）**不算**：全不透明的扫描件没有"无墨"这一态，压它没有意义。

#### `ink_color(array)`

``(H, W, 4)`` RGBA 数组是**二值墨**图 ⇒ 返回墨色 ``(r, g, b)``；否则 ``None``。

判据两条，缺一不可：
1. alpha 只有 0 / 255（:func:`ink_only_levels`）；
2. **不透明像素的颜色完全一致**（同一个墨色）。

第 2 条不是多余的：alpha 二值但"墨"有两种颜色的图（比如手绘的红+黑），
压 alpha 会把它们并成一种颜色——那不是"还原"，是改画。

#### `harden_alpha(array, ink) -> None`

把一张**二值墨**图压回"两种像素"，``(H, W, 4)`` RGBA 数组**原地**改。

``ink``：墨色（:func:`ink_color` 的返回值），来自**变换前**的源图。

⚠️⚠️ **必须连墨色一起归一，只压 alpha 是不够的**（2026-11-15 实测）：
Qt 的合成是**非预乘**的——黑墨(0,0,0,255) 和"白色透明"(255,255,255,0)
混出来的中间像素是 **RGB 灰 + 半透明**；只把 alpha 压成 255，它就成了
**灰色的墨**。实测编辑器里旋转 0.5° 的页：只压 alpha 仍有 257 种组合、
写回 594KB；连墨色一起归一后回到 2 种、85KB。（PIL 的 ``alpha_composite``
是预乘的，所以拼版那条路不会出这个问题——但两边都归一是更稳的口径。）

⚠️ 透明区统一写成**白**(255,255,255)——与去底色产物同形。写成黑的话，
任何"不带 alpha 的压白"实现（如 ``convert("RGB")``）都会把空白印成黑底
（``functions.print._load_image`` 踩过同一类坑）。

---

## `utils.book_layout`

源码：[`utils/book_layout.py`](../../utils/book_layout.py)

**全书级**页形态判定：单栏书 / 整幅书，以及整幅书里的可疑半幅页。

⚠️ 本模块与 :mod:`utils.box_geometry` 的分工必须分清，否则必然出现两份真相：

- ``box_geometry`` 管的是**单页**槽位形态（半幅恒 2 槽 / 整幅恒 1 槽），
  以及左右分栏、border、画布几何——它**不看页宽**，也不看别的页；
- 本模块管的是**跨页**的整体判定：一个「单宽框」的框到底该按左半幅还是
  按整幅理解，取决于**整本书**长什么样，而不是这一页本身。

**为什么需要它（用户 2026-10-17）**：模型把「一栏横跨整页」的单栏书也判成
``harfcontent``。这类书从头到尾只有一栏，永远不会出现一页里并排左页+右页，
于是按单页判据产出的 ``7-l.png`` 是**假身份**——第四步拼版会把它当左半幅去找
``8-r`` 配对，找不到就整页落单；PDF 侧还会拿 ``-l/-r`` 后缀推算奇偶页。于是
「一个版框 = 一个页」这件事在文件名上彻底丢了。

**两个极端是对称的**：

1. **单栏书**：几乎所有有框页都是「单个、且框宽 ≥ 60% 页宽」的半幅框 ⇒
   整本书按**单栏**理解，这些页不再拆 ``-l``/``-r``，直接按页码命名（``7.png``）；
2. **整幅书**：几乎所有有框页都是整幅 ⇒ 这时**不该**出现半幅框，真出现就是
   可疑结果（多半是模型把整幅误判成半幅），必须让用户看见——但**不自动改**
   （用户 2026-10-17 明确选择「只警告」：悄悄改会把本来对的框改坏）。

纯规则、无 Qt / 无 cv2 / 无模型，供 GUI 主进程与 worker 共用。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SINGLE_COLUMN_WIDTH_RATIO | `0.6` |
| SINGLE_COLUMN_BOOK_RATIO | `0.9` |
| FULL_BOOK_RATIO | `0.9` |
| DOUBLE_COLUMN_BOOK_RATIO | `0.9` |
| BOOK_FORM_DOUBLE | `"double"` |
| BOOK_FORM_SINGLE | `"single"` |
| BOOK_FORM_FULL | `"full"` |
| BOOK_FORM_MIXED | `"mixed"` |
| NARROW_PAGE_WIDTH_RATIO | `0.7` |
| FULL_HALF_WIDTH_TOLERANCE | `0.1` |
| MIN_HALF_BOXES_FOR_BASELINE | `3` |

### `class BookProfile(NamedTuple)`

整本书的形态判定结果（一次性统计，各判据共用）。

属性:
    total_pages: 参与统计的页数（含无框页）。
    boxed_pages: 检出了框的页数——所有比例的分母都是它，不是总页数。
    single_wide_pages: 「单宽框」页（见 :func:`is_single_wide_half`）。
    double_half_pages: 真双栏页（左右两个框都检出）。
    narrow_single_pages: 单个半幅框但**不够宽**的页——单栏书里的漏网
        之鱼（如某页正文只占 3/4 页宽），仍按半幅处理，不改写身份。
    full_pages: 整幅页。
    empty_pages: 无框页。
    single_column_book: 是否认定为**单栏书**（这些页不该拆 ``-l``/``-r``）。
    full_book: 是否认定为**整幅书**。
    double_column_book: 是否认定为**左右双栏书**（每页左右两框并排）。
    suspicious_half_pages: 整幅书里出现的半幅页（页名）——**可疑结果**，
        交由界面提示，不自动改。
    suspicious_half_ratio: 可疑半幅页占整幅书有框页的比例（0~1）。
    half_width_median: 全书半幅框的典型归一化宽度（中位数，0~1）；
        样本不足时为 ``None``（此时不做任何整幅→半幅改写）。
    demoted_full_pages: 几何上与半幅一致的整幅页（页名）——**提交派生**
        时按半幅处理（用户 2026-10-25）。原始槽位不改，见
        :func:`full_to_half_slots`。

⚠️ ``single_column_book`` / ``full_book`` / ``double_column_book`` 三者
互斥（比例都 ≥90%，不可能同时成立）；三者都为 ``False`` 即**混排书**
（一部分单栏页、一部分整幅页/双栏页）。
⚠️ ``demoted_full_pages`` **不参与**上面的比例统计：它只是"这一页该怎么
落地"的派生结论，原始检测快照仍是整幅（用户可在第二步看到原样）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `has_suspicious_half() -> bool` | 是否有"整幅书里冒出半幅"的可疑结果需要提示。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `is_single_wide_box(box, page_width) -> bool` | **单个框**是否宽到不可能与另一栏并排（单栏书那一栏的宽度特征）。 |
| `is_single_wide_half(slots: Sequence, page_width) -> bool` | 本页是否「单个半幅框、且宽到横跨整页」——单栏书的典型页。 |
| `single_column_slots(slots: Sequence, single_column_book: bool, page_width) -> list` | 单栏书里把「单个宽框」的半幅槽位**退化成单槽**；其余原样返回。 |
| `page_single_wide_slots(slots: Sequence, page_width) -> list` | **页级**判据：单个宽框（≥60% 页宽）的半幅页退化成单槽。 |
| `typical_page_width(widths: Iterable) -> int` | 全书**典型页宽**：全部已知页宽的**中位数**（无有效宽度返回 0）。 |
| `is_narrow_page(page_width, typical_width) -> bool` | 该页是否**明显窄于全书**（= 单页扫描，放不下第二栏）。 |
| `narrow_page_slots(slots: Sequence, narrow: bool) -> list` | 窄页（单页扫描）里把「唯一的框」退化成**单槽**；其余原样返回。 |
| `normalized_box_width(box, page_width) -> float \| None` | 框宽 / 页宽（0~1）；框畸形或页宽未知时返回 ``None``。 |
| `half_width_median(pages: Iterable) -> float \| None` | 全书**半幅框**的典型归一化宽度（中位数）；样本不足时返回 ``None``。 |
| `looks_like_half_box(box, page_width, half_width: float \| None) -> bool` | 单个**整幅框**是否在几何上像一栏（半幅）。 |
| `full_to_half_slots(slots: Sequence, page_width, half_width: float \| None) -> list` | **整幅槽位**（1 槽）在几何像半幅时改写成半幅槽位（2 槽）。 |
| `demoted_full_slots(pages: Iterable, half_width: float \| None=None) -> dict` | 逐页找出「整幅框几何像半幅」的页 → 改写后的半幅槽位。 |
| `profile_book(pages: Iterable) -> BookProfile` | 整本书的形态判定（**唯一入口**）。 |
| `book_form(profile: BookProfile) -> str` | 整本书的形态键（``BOOK_FORM_*``），决定空白页补几张占位。 |
| `single_column_summary(profile: BookProfile) -> str` | :class:`BookProfile` → 单栏书的一行人读结论（无框页不计入比例分母）。 |
| `suspicious_summary(profile: BookProfile) -> str` | :class:`BookProfile` → 整幅书里冒出半幅的一行人读结论（无需提示时返回空串）。 |
| `demoted_full_summary(profile: BookProfile) -> str` | :class:`BookProfile` → 「整幅按半幅处理」的一行人读结论（无则空串）。 |

#### `is_single_wide_box(box, page_width) -> bool`

**单个框**是否宽到不可能与另一栏并排（单栏书那一栏的宽度特征）。

只看几何，不看槽位——供**标注层**用它把「半幅单框」标成「半幅」而不是
「左框/右框」（见 ``desktop.components.viewers.image_view.styles``）。
槽位级判据见 :func:`is_single_wide_half`，两者共用同一个宽度阈值。

页宽未知（``None``/0/非数）或框畸形时返回 ``False``：没证据不下结论。

#### `is_single_wide_half(slots: Sequence, page_width) -> bool`

本页是否「单个半幅框、且宽到横跨整页」——单栏书的典型页。

三个条件都要满足，缺一不可：

1. **槽位是 2 槽**（半幅形态，见 ``box_geometry`` 槽位约定）：整幅页恒
   1 槽，本来就按整幅处理，不该被这里改写；``[框]`` 这种 1 槽的半幅退化
   形态也不认——那已经是整幅语义了，再判一次是重复。
2. **恰好一个框**（另一侧为 ``None``）：双框是真双栏书，一页里确实有左页
   和右页，拆 ``-l``/``-r`` 是对的。
3. **框宽 ≥ 60% 页宽**：这是"其实是一整栏"的唯一硬证据（> 50% 就不可能
   与另一栏并排，见 :data:`SINGLE_COLUMN_WIDTH_RATIO`）。缺页宽（``None``
   / 0）时判 ``False``——宁可漏判成普通半幅，也不要在没证据时改写身份。

⚠️ 宽度按 ``x2 - x1`` 算，不看中心位置：单栏书的框可能略偏左/偏右
（装订线、天头地脚不对称），但它横跨整页。

#### `single_column_slots(slots: Sequence, single_column_book: bool, page_width) -> list`

单栏书里把「单个宽框」的半幅槽位**退化成单槽**；其余原样返回。

⚠️ **这是"单栏书改写身份"的唯一实现**。第三步预览（``rembg_viewer``）与
提交派生（``print_plan``）都必须调它——两处各写一遍的话，预览会显示
``0007-l``、成品却是 ``0007.png``，用户改参数重提交时无从判断哪边是对的。

退化后为什么就够了：``box_geometry.is_full_content`` 靠**槽数**判整幅
（1 槽＝整幅），于是下游三条语义**自动**一起变对——不拆 ``-l``/``-r``、
不做对称镜像、拼版不会按后缀把它当左半幅去配对。绝不要只改文件名。

参数:
    slots: 槽位表示（半幅恒 2 槽、整幅 1 槽）。
    single_column_book: 整本书是否已判定为单栏书（``profile_book``）。
    page_width: 该页像素宽度；未知时传 ``None``/0（判据保守不改写）。

返回:
    新列表；未命中时返回原槽位的浅拷贝。

#### `page_single_wide_slots(slots: Sequence, page_width) -> list`

**页级**判据：单个宽框（≥60% 页宽）的半幅页退化成单槽。

用户 2026-10-23（任务 0004）：一页只检出一个 ``harfcontent``、框宽 >60%
时，中心位置**没有鉴别力**——它必然是「半幅」，不能因为整本书不是单栏书
就按中心硬拆 ``-l``/``-r``。所以这一步**不看** ``single_column_book``。

与 :func:`single_column_slots` 的差别只有"不要求全书结论"；退化后的下游
语义完全一致（不拆后缀、不镜像、可配对）。

#### `typical_page_width(widths: Iterable) -> int`

全书**典型页宽**：全部已知页宽的**中位数**（无有效宽度返回 0）。

用中位数而不是最大值：个别超宽折页不该把"正常页"全判成窄页。

#### `narrow_page_slots(slots: Sequence, narrow: bool) -> list`

窄页（单页扫描）里把「唯一的框」退化成**单槽**；其余原样返回。

与 :func:`single_column_slots` 同一目的（让下游按整幅语义走、不拆
``-l``/``-r``、不补另一栏），区别只在判据来源：这里是**页宽明显小于
全书**，与「框宽 ≥60% 页宽」无关（任务 0001 第 1 页的框只占 49% 页宽，
但那一页本身就是单页扫描）。

⚠️ 只有「2 槽且恰好 1 个框」才退化；真双栏页（两个框）原样不动。

#### `half_width_median(pages: Iterable) -> float | None`

全书**半幅框**的典型归一化宽度（中位数）；样本不足时返回 ``None``。

参数:
    pages: 逐页三元组 ``(页名, 槽位, 页宽)``（与 :func:`profile_book` 同形）。

只统计**2 槽页**（半幅形态）上的框：整幅页的框不能当基线，否则
「整幅页自己证明自己是半幅」会自我循环。缺页宽/畸形框不计入。

#### `looks_like_half_box(box, page_width, half_width: float | None) -> bool`

单个**整幅框**是否在几何上像一栏（半幅）。

两条同时满足才算，缺一不可：

1. **框宽 < 框高**：用户 2026-10-25 的形态特征——整幅通常横向展开，
   竖向的单栏内容框更符合半幅；
2. **框宽/页宽 ≈ 全书半幅中位**（``FULL_HALF_WIDTH_TOLERANCE`` 以内）：
   单看宽高比不够——一本真正的整幅书里，整幅框也可能恰好竖着；把它和
   全书半幅框的实际宽度比，才能区分「一栏」和「一整页」。

页宽未知、基线缺失、框畸形时一律返回 ``False``（没证据不改身份）。

#### `full_to_half_slots(slots: Sequence, page_width, half_width: float | None) -> list`

**整幅槽位**（1 槽）在几何像半幅时改写成半幅槽位（2 槽）。

改写后仍保留「缺失一侧为 None」的槽位约定：框中心在页中线左侧就放左槽，
否则放右槽。下游 ``page_single_wide_slots`` / ``narrow_page_slots`` 会照常
把单宽框退化成单槽，于是**命名、拼版角色与普通半幅完全一致**——这条修正
不需要下游再写一遍。

仅在 ``looks_like_half_box`` 为真时改写；否则原样返回（浅拷贝）。

#### `demoted_full_slots(pages: Iterable, half_width: float | None=None) -> dict`

逐页找出「整幅框几何像半幅」的页 → 改写后的半幅槽位。

参数:
    pages: ``(页名, 槽位, 页宽)`` 逐页表。
    half_width: 全书半幅宽度中位；不传时内部用 :func:`half_width_median`
        现算（传进来可避免重复遍历）。

返回:
    ``{页名: 2 槽槽位}``，只含真的命中改写的页；其余页不在字典里。

#### `profile_book(pages: Iterable) -> BookProfile`

整本书的形态判定（**唯一入口**）。

参数:
    pages: 逐页三元组 ``(页名, 槽位, 页宽)``；页宽未知时可给 ``None``/0
        （该页因此不会计入「单宽框」，见 :func:`is_single_wide_half`）。
        页宽只用于算比例，**不需要精确到像素**。

返回:
    :class:`BookProfile`。

⚠️ 「整幅书 + 有半幅」**不改写任何数据**，只把页名记进
``suspicious_half_pages``——模型判成半幅的那些页仍按半幅走完流程，由用户
看着提示去核对。这与单栏书那条相反：单栏书是**有充分证据**的形态改写
（≥90% 有框页都是横跨整页的一栏），整幅书里的半幅则是**证据不足**的异常。

另一条与上面正交的派生结论是 ``demoted_full_pages``（用户 2026-10-25）：
**半幅书里**个别被判成整幅的页，只要框宽<高、且归一化宽度与全书半幅中位
一致，就按半幅落地。它**不改原始槽位**，只影响提交命名/拼版角色。

#### `book_form(profile: BookProfile) -> str`

整本书的形态键（``BOOK_FORM_*``），决定空白页补几张占位。

三个极端互斥（各自要求 ≥90%），都不成立即**混排**——混排时空白页跟随
前一张有框页的形态（用户 2026-10-23 的规则四）。

优先级：单栏 → 整幅 → 双栏。单栏书里「单个宽框」已被判成单栏形态，
不该再被双栏判据接管（两者比例互斥，这里只是写死一个确定的次序）。

---

## `utils.box_draw`

源码：[`utils/box_draw.py`](../../utils/box_draw.py)

File: utils/box_draw.py
在图片上绘制检测框标注（供 CLI `detect --save` 与 GUI 预览共用）。

**为什么放在 utils**：CLI 的 `guji detect --save` 要把内容框画到图片上落地，
GUI 的预览控件也要画同样的框。配色与命名必须一致，否则「命令行看到的」
和「界面看到的」是两套东西。因此视觉约定集中在这里：

- 左框 `#21c178`（绿）、右框 `#3b82f6`（蓝）、合并框 `#f59e0b`（琥珀）；
- 整幅内容框（fullcontent，单框整页）`#4F46E5`（靛蓝）——深蓝紫，压在米黄
  纸页上醒目；与前三色区分干净（2026-09-29 用户选定，此前朱砂红被否）。
- 标注文字为「左框 (x1,y1,x2,y2)」。

**中文字体**：OpenCV 的 `putText` 不支持中文（会画成 `????`），因此文字用
PIL 绘制。字体候选路径来自 `utils.fonts`（Windows/Linux/macOS 三份候选 +
`GUJI_CJK_FONT` 逃生口，见那里的说明——**别在本文件再写一遍**）；全部缺失
时退化为 ASCII 标签（`L` / `R` / `U`），保证任何环境下都不会崩。

### 模块常量

| 名称 | 值 |
| --- | --- |
| BOX_NAME_FULL | `"整幅"` |
| BOX_NAME_HALF | `"半幅"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `box_kind_name(kind: str) -> str` | 类型键 → 中文名称（``"left"`` → 「左框」）；未知键原样返回。 |
| `reset_font_cache() -> None` | 清空字体探测缓存（`GUJI_CJK_FONT` 改指向后需要重探测）。 |
| `find_cjk_font() -> Optional[str]` | 返回可用的中文字体路径；都没有则返回 None。结果会缓存。 |
| `box_color(index: int) -> Tuple[int, int, int]` | 按框序号取 BGR 颜色。 |
| `box_name(index: int) -> str` | 按框序号取中文名（左框/右框/合并框）。 |
| `draw_boxes(img_bgr, boxes: Sequence[Optional[Sequence[int]]], thickness: int=4, show_label: bool=True, color=None, names: Optional[Sequence[str]]=None, colors: Optional[Sequence[Tuple[int, int, int]]]=None)` | 在图像上绘制一组框（原地绘制并返回新图，不修改入参）。 |
| `slot_names_colors(slots, page_width=None, single_column: bool=False)` | **槽位**表示 → 与 ``slots`` 等长的 ``(names, colors)``（BGR）。 |
| `draw_slots(img_bgr, slots, thickness: int=4, show_label: bool=True, single_column: bool=False)` | 在图像上绘制**槽位**表示的框（标注外观由 :func:`slot_names_colors` 定）。 |

#### `draw_boxes(img_bgr, boxes: Sequence[Optional[Sequence[int]]], thickness: int=4, show_label: bool=True, color=None, names: Optional[Sequence[str]]=None, colors: Optional[Sequence[Tuple[int, int, int]]]=None)`

在图像上绘制一组框（原地绘制并返回新图，不修改入参）。

参数:
    img_bgr: BGR 图像数组。
    boxes: 框列表，每项为 ``(x1, y1, x2, y2)``；``None`` 项被跳过
        （用于「只检出一侧」的常见情形，保持左右序号不串位）。
    thickness: 线宽（像素）。会随图像尺寸自适应放大，避免大扫描图上
        细线看不清。
    show_label: 是否绘制「左框 (x1,y1,x2,y2)」这类标注。
    color: 指定线条颜色 (B,G,R)；None 时按框序号取默认色。
    names: 与 boxes 按序号对齐的名称覆盖；``None`` 项回退到默认名。
        用于把整幅内容框标成「整幅」而不是「左框」。
    colors: 与 boxes 按序号对齐的颜色覆盖；``None`` 项回退到默认色。
        优先于 ``color``（`color` 是"全部同色"的简写）。

返回:
    绘制后的 BGR 图像（新数组）。

#### `slot_names_colors(slots, page_width=None, single_column: bool=False)`

**槽位**表示 → 与 ``slots`` 等长的 ``(names, colors)``（BGR）。

这是"槽位 → 标注外观"的**唯一实现**，三处调用方共用：

- ``functions.detect`` 的 ``--save`` 标注图；
- 独立「检测版框」模块页的「导出标注图」；
- GUI 预览的标签由 ``image_view.styles`` 按同一套常量给出。

⚠️ 规则按**槽位**给，不按"过滤掉空项后的第几个框"：槽数就是形态
（半幅恒 2 槽 ``[左, 右]``、整幅 1 槽 ``[整幅]``，见
:mod:`utils.box_geometry`）。按序号给会让"只检出一侧"的那一页把左框
标成"第 1 号框"，也会把整幅标成左框。

``page_width``：这一页只有**一个横跨整页的框**（宽 ≥60% 页宽）时，标成
「半幅」而不是「左框/右框」——它没有另一半（判据
:func:`utils.book_layout.is_single_wide_box`，阈值只有那一处）。

⚠️ 用户 2026-10-23（任务 0004）：这是**页级**判据，不要求整本书是单栏书。
一页只检出一个 ``harfcontent``、框宽 >60% 时中心位置没有鉴别力，必然
是半幅。``single_column`` 形参仅保留以兼容旧调用方，**不再参与判定**；
缺页宽时退回旧行为（按槽位给左/右），**不猜**。

``None`` 项原样占位（``draw_boxes`` 会跳过它，GUI 侧则按位置对齐），
这样"哪一侧缺失"的信息不丢。

#### `draw_slots(img_bgr, slots, thickness: int=4, show_label: bool=True, single_column: bool=False)`

在图像上绘制**槽位**表示的框（标注外观由 :func:`slot_names_colors` 定）。

与 :func:`draw_boxes` 的区别只有一处，但很关键：调用方手上是**槽位**
（可能含 ``None``、长度 1 或 2，形态信息就在里面），不该自己拆成
``[left, right, full]`` 再逐个传名/配色——那份拆法在
``functions/detect`` 与 desktop 之间各写过一次，已经漂移过一次。

``single_column``：仅为兼容旧调用方保留（**不再参与判定**）。半幅判据
已改为**页级**（用户 2026-10-23，任务 0004）：一页只有一个宽框就不存在
并排的另一栏，无论整本书是不是单栏书都标「半幅」。页宽直接取**这张图
自己的宽度**（标注图画的就是这页，坐标同系）。
这样导出标注图与界面上看到的标注完全一致。

返回绘制后的 BGR 图像（新数组，不修改入参）。

---

## `utils.box_geometry`

源码：[`utils/box_geometry.py`](../../utils/box_geometry.py)

版框几何规则：border 解析、最终裁剪框计算与输出画布布局。

本模块无重依赖（不导入 cv2/numpy/Qt），供 CLI functions、desktop worker 与
GUI 主进程共用，保证 detect 预览画出的"最终大框"与 crop 实际切割区域
完全一致。

坐标系均为原始图片像素坐标 [x1, y1, x2, y2]。

**布局层（build_output_layout）** 是 border 规则的唯一实现：**每个检测框各自
独立裁剪成一张输出图**（框 + border），后缀由侧别（``-l``/``-r``）决定。
2026-10-22 起 area 概念彻底移除——不再有「整页 / 并集 / 对称画布」那些模式，
检测出几个框就裁几张图。渲染后端由调用方决定——CLI 侧用 numpy 画，GUI 侧用
QImage 画。这样同一套规则不会因数像素后端不同而被复制成两份。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MIN_BOX_SIDE_RATIO | `0.2` |
| MIN_BOX_SIDE_PX | `100` |
| PAGE_CLASS_FULLCONTENT | `"fullcontent"` |
| PAGE_CLASS_HARFCONTENT | `"harfcontent"` |
| PAGE_CLASS_HARFCONTENT_LEFT | `"harfcontent-left"` |
| PAGE_CLASS_HARFCONTENT_RIGHT | `"harfcontent-right"` |
| PAGE_CLASS_SINGLE | `"single"` |
| PAGE_CLASS_EMPTY | `"empty"` |

### `class Canvas`

一张输出画布及其内容落点。

属性:
    size: (宽, 高)，画布像素尺寸。
    sources: [(源框, 目标x, 目标y), …]。源框用原始图片坐标
        (x1, y1, x2, y2)；目标坐标是它在画布中的左上角落点。
        源框与目标框尺寸相同（1:1 粘贴，不缩放）。
    suffix: 文件名后缀（半幅页的框为 "-l"/"-r"，整幅/无侧别为空串）。

### `class OutputLayout`

一次处理的完整输出布局。

属性:
    canvases: 按输出顺序排列的画布列表。
    full_page: 是否使用整页尺寸画布（无检测框、原图透传时）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `box_has_area(box) -> bool` | 框是否有**面积**（宽、高都 > 0）；空项 / 畸形项一律 ``False``。 |
| `size_wh(image_size) -> Tuple[int, int]` | 图幅尺寸 → ``(宽, 高)``，兼容 ``(w, h)`` / ``QSize`` / ``None``。 |
| `min_box_sides(image_size) -> Tuple[int, int]` | 本页允许的最小版框 ``(最小宽, 最小高)``（像素）。 |
| `box_too_small(box, image_size) -> bool` | 框是否**小到不能用**（宽或高低于 :func:`min_box_sides` 的合格线）。 |
| `box_iou(a, b) -> float` | 两个框的交并比（0~1）；任一方畸形/零面积时返回 ``0.0``。 |
| `is_full_content(boxes) -> bool` | ``boxes`` 是否为「整幅内容」(fullcontent) 的**槽位表示**。 |
| `page_box_slots(left, right, full) -> List[Optional[list]]` | 三类框 → **槽位表示**（槽位约定的**唯一实现**）。 |
| `page_box_slots_from_event(payload) -> List[Optional[list]]` | ``page_boxes`` 事件负载 → **槽位表示**（坐标一律转 int）。 |
| `classify_page_slots(slots) -> str` | 页的**槽位**表示 → 页形态分类键（四类见 `PAGE_CLASS_*` 常量）。 |
| `describe_page_slots(slots) -> str` | 页的**检测层**形态（比 :func:`classify_page_slots` 多带左右侧别）。 |
| `half_sides(boxes, image_size) -> List[str]` | 半幅(harfcontent)页的框 → 每个框的侧别 ``"left"`` / ``"right"``。 |
| `half_slots(boxes, image_size) -> List[Optional[list]]` | 半幅页的框 → **2 槽** ``[左, 右]``（缺失侧 ``None``）。 |
| `parse_border_mm(border_value, dpi: int=300) -> Optional[List[int]]` | 解析 border 参数（毫米单位），按 DPI 转换为像素。 |
| `compute_final_boxes(boxes, border_mm, dpi: int=300) -> List[List[int]]` | 按 border 规则计算最终切割框（原始图片坐标）。 |
| `build_output_layout(boxes: Sequence[Sequence[int]], border_padding, image_size: Tuple[int, int], sides: Optional[Sequence[Optional[str]]]=None) -> OutputLayout` | 按 border 规则计算输出画布布局：**每个检测框各自一张图**。 |
| `present_boxes(slots) -> List[list]` | 槽位 → **非空**框列表（保留顺序）。 |
| `set_box_full(slots, index: int) -> List[Optional[list]]` | 把第 ``index`` 个框设为「整幅」→ **单槽** ``[整幅]``，其余框丢弃。 |
| `set_box_half(slots, index: int, image_size) -> List[Optional[list]]` | 把第 ``index`` 个框设为「半幅」→ **2 槽** ``[左, 右]``（按中心定左右）。 |
| `set_box_side(slots, index: int, side: str) -> List[Optional[list]]` | 把第 ``index`` 个框**强制**放到指定侧 → 2 槽 ``[左, 右]``。 |
| `drop_box(slots, index: int, image_size) -> List[Optional[list]]` | 删掉第 ``index`` 个框后的**新槽位**。 |

#### `box_has_area(box) -> bool`

框是否有**面积**（宽、高都 > 0）；空项 / 畸形项一律 ``False``。

零宽或零高的框是误操作残渣（手绘点了一下、拖拽还没拖开就松手…），
它不是"一个框"。下游若把它当框看，会凭空多裁一张 1px 宽的空白图、
并把单栏页误判成「双栏页」——任务 0009 的页码整体错位就是这么来的
（``1-l.png`` 只有 1×37 像素）。判据只在本函数实现一处。

#### `size_wh(image_size) -> Tuple[int, int]`

图幅尺寸 → ``(宽, 高)``，兼容 ``(w, h)`` / ``QSize`` / ``None``。

``utils`` 不许 import Qt（分层单向），所以只按"能下标就下标、否则取
``width()/height()``"的鸭子类型处理；拿不到就给 ``(0, 0)``，由调用方
把 0 解释成"没有判据"。

#### `min_box_sides(image_size) -> Tuple[int, int]`

本页允许的最小版框 ``(最小宽, 最小高)``（像素）。

各边合格线 = ``max(页宽(高) × MIN_BOX_SIDE_RATIO, MIN_BOX_SIDE_PX)``。
图幅尺寸缺失（或不合法）时给 ``(0, 0)``＝"没有下限"——拿不到尺寸就没有
判据，宁可放过也不误杀用户画的框。

#### `box_too_small(box, image_size) -> bool`

框是否**小到不能用**（宽或高低于 :func:`min_box_sides` 的合格线）。

存在的理由：用户自己画的框如果只有几十像素，裁出来交给 YOLO / 去底色
毫无意义（缩放到 640 就是一坨糊），还会在产物里多出 ``1-l.png`` 这类
"1×37 像素"的残渣图。所以手绘结束后先过这道闸：**太小就不入库**，
并由宿主即时告诉用户原因（见 ``ImageView.box_too_small``）。

判据是用户 2026-11-16 指定的："宽 < 页宽 20% 或 < 100px，或高 < 页高 20%
或 < 100px，满足一个条件就丢"。

⚠️ 只用于**新建**框。移动/缩放已有框不在这里拦——那会让框"卡住回弹"，
用户没法把大框先画出来再微调。

#### `box_iou(a, b) -> float`

两个框的交并比（0~1）；任一方畸形/零面积时返回 ``0.0``。

用途（用户 2026-10-23，任务 0004）：重跑检测时判断「人工框」和「新检测框」
是不是**同一个框**——位置几乎重合时，过期的只是**类型**（旧模型判整幅、
新模型判半幅），应当刷新槽形而不是整条人工框都作废（见
``desktop.store.annotations.save_detect_boxes_batch``）。

#### `is_full_content(boxes) -> bool`

``boxes`` 是否为「整幅内容」(fullcontent) 的**槽位表示**。

槽位约定见 `functions/detect.PageBoxes`：
- 半幅（harfcontent）固定 2 槽 ``[左, 右]``，缺失一侧为 None；
- 整幅（fullcontent）只占 **1 槽** ``[整幅]``。

据此判断单槽页是「整幅内容」（不带 ``-l``/``-r`` 后缀）还是
「半幅漏检一侧」（仍按原始槽位带 ``-l``/``-r`` 后缀）——两者都只剩一个框，
只能靠槽数区分。

⚠️ 槽数**不是**"有几个框"，而是**形态**：半幅恒 2 槽（`half_slots` 保证），
整幅恒 1 槽。半幅删剩一侧后仍然写回 2 槽（另一侧 None），否则会被误判成整幅。

#### `page_box_slots(left, right, full) -> List[Optional[list]]`

三类框 → **槽位表示**（槽位约定的**唯一实现**）。

半幅优先于整幅：只要有左或右就按半幅出 **2 槽** ``[左, 右]``（缺失侧
``None``）；否则整幅只占 **1 槽** ``[整幅]``；都没有则空表。

半幅优先是既有明文规则（原 ``PageBoxes.slots``）：万一两类同时存在
（互斥消解失灵 / 手工构造的防御场景），按半幅处理——保证 harfcontent 逻辑
与原来完全一致，整幅不会把已检出的半幅挤掉。正常数据下两者不可兼得
（见 ``functions.detect.PageBoxes.conflict``）。

调用方两处，共用本函数以免"同一件事两处定义"而漂移：
``functions.detect.PageBoxes.slots``（对象侧）与
:func:`page_box_slots_from_event`（事件侧）。

#### `page_box_slots_from_event(payload) -> List[Optional[list]]`

``page_boxes`` 事件负载 → **槽位表示**（坐标一律转 int）。

``page_boxes`` 是检测结果跨进程 / 跨线程回传的**唯一通道**，负载形如::

    {"image": stem, "left": [...] | None,
     "right": [...] | None, "full": [...] | None}

（见 ``functions.detect.DetectFunction._report_boxes``）。任务流程第二步与
独立「检测版框」模块页都从这里还原形态，不再各写一遍槽位拼装。

⚠️ 本模块（utils）**不 import functions**——分层是单向的
``utils ← core ← {cli, functions, desktop}``，反过来引用会被
``tests/selftests/architecture/layering.py`` 判违规。所以这里只按负载里的三个键出槽位，
不去构造 ``functions.detect.PageBoxes``：两侧共用的是**规则**
（:func:`page_box_slots`），不是类型。

#### `classify_page_slots(slots) -> str`

页的**槽位**表示 → 页形态分类键（四类见 `PAGE_CLASS_*` 常量）。

分类依据是槽位形态（与 `is_full_content` 同一条约定）：
- 无任何框 → 无版框；
- 单槽且非空 → 整幅(fullcontent)；
- 双槽全有 → 半幅(harfcontent)；双槽缺一侧 → 单独页（半幅单栏）。

⚠️ 参数必须是**槽位**表示（半幅恒 2 槽、整幅 1 槽，见 `half_slots`），
不是"过滤掉 None 后还剩几个框"——过滤后单独页会误判成整幅。

#### `describe_page_slots(slots) -> str`

页的**检测层**形态（比 :func:`classify_page_slots` 多带左右侧别）。

返回值：``fullcontent`` / ``harfcontent`` / ``harfcontent-left`` /
``harfcontent-right`` / ``empty``。

与 :func:`classify_page_slots` 的分工：那个回答"页面统计归哪一类"
（半幅单侧一律 ``single``）；本函数回答"**提交时这页会产出什么形态**"
——半幅单侧必须保留是左还是右，提交命名与拼版配对的快照靠它。

⚠️ 参数必须与 :func:`classify_page_slots` 一样是**槽位表示**
（半幅恒 2 槽、整幅 1 槽）；``_valid_slots`` 之后的零面积框视作 None。

#### `half_sides(boxes, image_size) -> List[str]`

半幅(harfcontent)页的框 → 每个框的侧别 ``"left"`` / ``"right"``。

规则（用户 2026-09-29 定）**只在本函数实现一处**，GUI 预览的命名/配色与
入库的槽位组装都调它：

- 只有 1 个框：中心 ``cx < 图宽/2`` → 左，否则 → 右（按**位置**判，不看大小）；
- 多个框：按中心 ``cx`` 升序，**最靠左的那个归左**，其余归右——这样把框
  拖过中线时两侧身份自然互换，也不会出现"两个框都想要左槽"。

⚠️ **半幅的左右是位置决定的**（移动/缩放后会重新判定）；与位置无关的显式
类型只有整幅(fullcontent)，由用户在第二步「选中框类型」里选择——那条路
**不经过本函数**（见 :func:`is_full_content`）。

参数:
    boxes: 框列表（原始图片坐标）；空项自动跳过。
    image_size: 原图 (宽, 高)，用于取中线。

返回:
    与 ``boxes``（去掉空项后）等长的侧别字符串列表。

#### `half_slots(boxes, image_size) -> List[Optional[list]]`

半幅页的框 → **2 槽** ``[左, 右]``（缺失侧 ``None``）。

⚠️ 恒为 2 槽是**关键**：``is_full_content`` 靠槽数区分两种形态（整幅 = 1 槽）。
半幅只要漏检/删剩一侧就退化成 1 槽，那个框就会被当成「整幅」——这正是
"删掉整幅框后，右边的框自动变成了整幅" 的根因（用户 2026-09-29 报）。

#### `parse_border_mm(border_value, dpi: int=300) -> Optional[List[int]]`

解析 border 参数（毫米单位），按 DPI 转换为像素。

与 `parse_border` 的写法规则相同，但最终值经过 mm→px 换算。
换算公式: px = mm × dpi / 25.4（25.4mm = 1inch）。

返回 [top, right, bottom, left] 像素列表，或 None。

#### `compute_final_boxes(boxes, border_mm, dpi: int=300) -> List[List[int]]`

按 border 规则计算最终切割框（原始图片坐标）。

**每个检测框各自外扩 border → 各自输出一张图**。2026-10-22 起不再有
area 参数：检测出几个版框就裁几张图（无框时不裁剪，由调用方透传原图）。

参数 boxes 为检测框列表（[左框, 右框]，缺失的已剔除）。

#### `build_output_layout(boxes: Sequence[Sequence[int]], border_padding, image_size: Tuple[int, int], sides: Optional[Sequence[Optional[str]]]=None) -> OutputLayout`

按 border 规则计算输出画布布局：**每个检测框各自一张图**。

与 functions/text_region.py 的 `_build_output` 及
desktop/workers/preview_worker.compose_region_output 的几何完全等价。

参数:
    boxes: 检测框列表（原始图片坐标）。空框自动跳过。
    border_padding: [top, right, bottom, left] 像素，或 None（按无处不在处理）。
    image_size: 原图 (宽, 高)，**仅在没有任何框时**作为整页透传画布。
    sides: 与 boxes 对齐的来源侧（"left"/"right"/None），用于生成
        "-l"/"-r" 后缀与保持输出顺序。

返回:
    OutputLayout。调用方按 canvases 顺序渲染并保存。

#### `present_boxes(slots) -> List[list]`

槽位 → **非空**框列表（保留顺序）。

下游所有"第 index 个框"都按这个列表的下标算：界面上的框列表、命中检测、
选中下标全都是过滤后的口径，混用槽位下标会选错框（半幅缺左侧时，
槽位 0 是 ``None``、槽位 1 才是右框）。

#### `set_box_full(slots, index: int) -> List[Optional[list]]`

把第 ``index`` 个框设为「整幅」→ **单槽** ``[整幅]``，其余框丢弃。

⚠️ 整幅与半幅互斥、一页只能一个框，所以这个转换**必然丢掉其它框**。
调用方**必须先与用户确认**（任务流程第二步弹 Dialog，模块页弹确认框），
不要静默调用。

``index`` 越界时原样返回（空表则返回空表）——非法输入不该让界面崩。

#### `set_box_half(slots, index: int, image_size) -> List[Optional[list]]`

把第 ``index`` 个框设为「半幅」→ **2 槽** ``[左, 右]``（按中心定左右）。

整幅页的框也能是半幅（漏检一侧的情形），所以这个方向**无损**：一个框
照样按它自己的中心位置落进左槽或右槽，另一侧留 ``None``。

#### `set_box_side(slots, index: int, side: str) -> List[Optional[list]]`

把第 ``index`` 个框**强制**放到指定侧 → 2 槽 ``[左, 右]``。

与 :func:`set_box_half` 的唯一区别：**不按中心位置判**，直接听调用方的。
用于「半幅」页——那种框横跨整页，中心几乎总在中线上，按位置判出来的
左右是**没有意义的**（用户 2026-10-17：「半幅的情况，用户可以指定是左框
还是右框」）。

``side`` 只认 ``"left"`` / ``"right"``；其它值原样返回（不猜）。

#### `drop_box(slots, index: int, image_size) -> List[Optional[list]]`

删掉第 ``index`` 个框后的**新槽位**。

- 半幅页：仍写回 **2 槽**（缺失侧 ``None``）——删到只剩一个框时形态不会
  从半幅变成整幅，这正是用户报过的"删掉整幅框后右边的框自动变成整幅"；
- 整幅页 / 删光了：空表（整幅只有 1 槽，删掉没有"别的框"可剩）。

---

## `utils.color_utils`

源码：[`utils/color_utils.py`](../../utils/color_utils.py)

File: utils/color_utils.py
颜色解析：'r,g,b' 字符串 / 元组 → 整数三元组。

放在 utils 层（最低层）以便 core 与 functions 双方复用而不产生循环依赖：
    utils  ←  core  ←  functions / cli / desktop

设计取舍：非法输入**一律抛 ValueError**，不静默降级为黑色。
静默降级会让用户把 "0,0" 写错时只看到一张黑字 PDF 却毫无提示；
而超范围分量（如 300）写进 PDF 会产生损坏输出。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `parse_color(value: Any) -> Tuple[int, int, int]` | 解析颜色为 (r, g, b) 整数元组，分量取值域 [0, 255]。 |
| `format_color(rgb: Tuple[int, int, int]) -> str` | 整数三元组 → "r,g,b" 文本（与 parse_color 互逆）。 |

#### `parse_color(value: Any) -> Tuple[int, int, int]`

解析颜色为 (r, g, b) 整数元组，分量取值域 [0, 255]。

接受:
    - 字符串 "r,g,b"：半角或全角逗号、全角空格均可；
    - 列表 / 元组 (r, g, b)。

异常:
    ValueError: 分量数不为 3、含非数字、或超出 0~255 范围。

---

## `utils.compact_png`

源码：[`utils/compact_png.py`](../../utils/compact_png.py)

实体图片 PNG 的**无损紧凑编码**：唯一实现。

为什么需要它（2026-10-14 用户报障）
-----------------------------------
「去底色 / 提交产物」本来就是最省空间的编码形态，而编辑器的「完成」把结果
写回底片时走 ``QImage.save(..., "PNG")``：画布上的图是 **ARGB32**（32 位/
像素），Qt 于是整幅按 8 位 RGBA（PNG color type 6）重编码——**逐像素无损，
但"最省形态"没了**。同一页在用户机器上的实测：

=========================================  =========  =======================
文件（2400×2374 左右的书页）                体积       PNG 头
=========================================  =========  =======================
``rembg/10.png``（白底灰阶，去底色中间态）   201 KB     bits=8 type=0(gray)
``rembg/10-l.png``（透明底二值，**没编辑**）   70 KB      bits=1 type=3(P)+tRNS
``rembg/10-r.png``（**同一页，编辑过**）       7.6 MB     bits=8 type=6(RGBA)
=========================================  =========  =======================

105 倍。与"质量"无关（PNG 无损），纯粹是**编码形态**：二值透明页只要
1 位/像素 + 一个 tRNS 表，而 RGBA 是 32 位/像素。

修法
----
不降质量、不顺色，而是**按像素重新挑最省的形态**（每条都逐像素无损）：

=================================  ====================  ==========
像素实况                            输出                   每像素
=================================  ====================  ==========
灰阶、不透明                          P（灰阶调色板）        1/2/4/8 位
灰阶 + 透明，(灰,α) 组合 ≤ 256        P（+tRNS 表）          1/2/4/8 位
彩色，唯一 (RGB[, A]) ≤ 256           P（+tRNS 表）          1/2/4/8 位
灰阶 + 透明，但 (灰,α) > 256          LA（灰 + α）           16 位
其余                                RGBA / RGB             32 / 24 位
=================================  ====================  ==========

五条硬约定（改动前先读）
------------------------
1. **判据只看像素**，不看 ``QImage.format()`` / ``PIL.mode``：画布上的图
   恒为 ARGB32，格式名说明不了"这一页到底是不是二值稿"。
2. **逐像素无损**是本模块能被任何调用方拿来替换现存写法的唯一前提。索引形态
   把每个不同的像素四元组整组映射到一个调色板项，``tRNS`` 表逐项带 α；**透明
   项自己的灰度也进调色板**，所以透明像素的 RGB（去底色产物按约定是 255、
   编辑器里可能是 0）**原样保留**，不像"白底转透明"那样带约定。
3. **不透明图绝不写 tRNS**：α 恒 255 时丢掉整条 alpha 才最省，也让
   ``imposition.image_content_bounds`` 的"无 alpha ⇒ 内容＝整张图"判据继续
   成立（写一条全 255 的 tRNS 会让它白算一遍包围盒）。
4. **采样只用于早退**：真彩分支先均匀抽样，**采样就超 256 色** ⇒ 整体必然
   超，直接写真彩，省掉一次 22MP 排序；采样没超**不算数**，还要整体精确统计
   （否则会把"底色均匀但有上千暗部色"的图错当成调色板图）。灰阶分支走
   ``np.bincount``（256 / 65536 个桶，O(pixels)），既不用抽样也不用排序。
5. **dpi 由调用方给**，本模块不猜。覆盖原文件时必须沿用原文件的 pHYs：
   去底色产物是 300 DPI，丢了会让下游 PDF 的物理尺寸判据拿到 72 DPI 默认值。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PNG_COMPRESS_LEVEL | `6` |
| MAX_PALETTE_COLORS | `256` |
| _SAMPLE_TARGET | `100000` |
| _MAP_CHUNK | `4000000` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `save_png_compact(rgba, path: str \| Path, *, dpi: Optional[Sequence[float]]=None, compress_level: int=PNG_COMPRESS_LEVEL) -> dict` | 把 ``(H, W, 4)`` RGBA（或 ``(H, W, 3)`` RGB / ``(H, W)`` 灰度）数组写成 |
| `encode_png_compact(rgba, *, dpi: Optional[Sequence[float]]=None, compress_level: int=PNG_COMPRESS_LEVEL) -> tuple[bytes, dict]` | 与 :func:`save_png_compact` **同一套编码**，但把字节返回给调用方。 |
| `encode_binary_ink_png(alpha, *, dpi: Optional[Sequence[float]]=None, compress_level: int=PNG_COMPRESS_LEVEL) -> tuple[bytes, dict]` | **纯黑二值墨**的 alpha 蒙版（PIL ``L``，取值 0/255）→ PNG 字节。 |
| `read_png_dpi(path: str \| Path) -> Optional[tuple[float, float]]` | 读回一个已有图片文件的 pHYs（覆盖原文件时沿用，见硬约定 5）。 |

#### `save_png_compact(rgba, path: str | Path, *, dpi: Optional[Sequence[float]]=None, compress_level: int=PNG_COMPRESS_LEVEL) -> dict`

把 ``(H, W, 4)`` RGBA（或 ``(H, W, 3)`` RGB / ``(H, W)`` 灰度）数组写成
**尽量省空间**的 PNG，逐像素无损。

参数:
    rgba: ``uint8`` 数组。四通道按 **RGBA** 顺序（不是 Qt ARGB32 的内存序）。
    path: 输出路径（调用方负责目录已存在，也负责原子写）。
    dpi: ``(x, y)``；``None`` = 不写 pHYs（与"原文件本来就没有"一致）。
    compress_level: PNG 压缩级别（0~9）。

返回:
    ``{"encoding": "P"|"LA"|"RGBA"|"RGB", "colors": int|None,
    "bits": int, "bytes": int}``，供调用方打日志/统计。

#### `encode_png_compact(rgba, *, dpi: Optional[Sequence[float]]=None, compress_level: int=PNG_COMPRESS_LEVEL) -> tuple[bytes, dict]`

与 :func:`save_png_compact` **同一套编码**，但把字节返回给调用方。

给"不能直接落盘"的调用方用：拼版成品页（``services.imposition._save_page_
atomic``）要求**原子写**（临时文件 + ``os.replace``），自己已经把内容攒在
内存里了，再让它落一次临时文件纯属多余；而"先算体积再决定要不要写"这类
判断也只有拿得到字节才做得了。

返回 ``(png 字节, 与 save_png_compact 同形的 dict)``；dict 里的 ``bytes``
由这里的 ``len(data)`` 填，与"文件大小"逐字节一致。

#### `encode_binary_ink_png(alpha, *, dpi: Optional[Sequence[float]]=None, compress_level: int=PNG_COMPRESS_LEVEL) -> tuple[bytes, dict]`

**纯黑二值墨**的 alpha 蒙版（PIL ``L``，取值 0/255）→ PNG 字节。

给拼版合成快速路径用：源图是「黑墨 / 透明」两态的去底色稿（P + tRNS）时，
合成只操作 alpha 这一条通道，不必先铺出 4 通道 RGBA 再让
:func:`encode_png_compact` 重新逐像素统计。输出与把 ``(0, 0, 0, alpha)``
RGBA 交给 :func:`encode_png_compact` **逐字节相同**：

- 0 与 255 两态都有 → 2 项调色板（都黑）+ tRNS ``[0, 255]``，1 位/像素；
- 只有一态 → 1 项调色板；全透明才写 tRNS ``[0]``，全不透明不写。

⚠️ 入参 ``alpha`` 必须是 ``L`` 模式且**只含 0 / 255**（由调用方保证：源图
形态或阈值化之后才调这里）；出现别的灰度值直接 ``ValueError``，不猜也不压。

#### `read_png_dpi(path: str | Path) -> Optional[tuple[float, float]]`

读回一个已有图片文件的 pHYs（覆盖原文件时沿用，见硬约定 5）。

读不到（没有 pHYs / 不是图片 / 文件被占）返回 ``None``——调用方按"不写
pHYs"处理，与"原本就没有"一致（实测提交产物 ``rembg/*-l.png`` 就没有
pHYs，而 ``rembg/*.png`` 有）。

---

## `utils.crash_dump`

源码：[`utils/crash_dump.py`](../../utils/crash_dump.py)

崩溃转储：进程自己把现场写下来（**仅 Windows**）。

和 :mod:`utils.crash_log` 的分工：那边管「日志 + faulthandler（Python 栈）」，
这边管「原生栈 + 一份 minidump」。为什么自己做：这台机器上 WER ``LocalDumps``
实测不落盘（配好了也不出文件），而崩溃发生在 Qt 的 C++ 里——光有 Python 栈
不够，必须知道**掉在哪个模块的哪个偏移、调用链上有谁**。

做法（全部 ctypes，不引第三方库）：

1. ``SetUnhandledExceptionFilter`` 挂一个顶层异常过滤器；
2. 过滤器里读异常码 / 出错地址 / ``Rip`` ``Rsp`` ``Rcx``，把地址换算成
   ``模块名+偏移``（枚举模块 + 大小）；再从栈顶往下扫若干 KB，把落在模块里的
   返回地址挑出来，依次换算 —— 这就是一份**不带符号的原生调用链**，配合导出表
   就能查（``tools/`` 里那个 PE 解析脚本干的就是这事）；
3. ``MiniDumpWriteDump`` 落一份 ``MiniDumpNormal | WithThreadInfo`` 的小 dump；
4. 最后把过滤器链交给**上一个**过滤器（= faulthandler），所以 Python 各线程的
   栈照旧会写进 ``crash.log``。

⚠️ 安装顺序有讲究：先 :func:`utils.crash_log.install`（faulthandler），再调
本模块。反过来的话 faulthandler 覆盖掉过滤器、且不会回调我们，dump 就没了。
⚠️ 过滤器里**只做读写文件**这类安全动作，任何异常都吞掉并返回
``EXCEPTION_CONTINUE_SEARCH``，绝不能因为它自己再崩一次。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MAX_FRAMES | `48` |
| _EXCEPTION_CONTINUE_SEARCH | `1` |
| _CTX_RAX | `120` |
| _CTX_RCX | `128` |
| _CTX_RDX | `136` |
| _CTX_RSP | `152` |
| _CTX_RBP | `160` |
| _CTX_RSI | `168` |
| _CTX_RDI | `176` |
| _CTX_R8 | `184` |
| _CTX_R9 | `192` |
| _CTX_RIP | `248` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `install(directory: str \| Path) -> bool` | 挂上异常过滤器，返回是否成功（**绝不抛**，失败只记日志）。 |

#### `install(directory: str | Path) -> bool`

挂上异常过滤器，返回是否成功（**绝不抛**，失败只记日志）。

⚠️ 必须在 :func:`utils.crash_log.install` **之后**调用：本模块会把上一个
过滤器串在末尾，顺序反了就拿不到 Python 栈。

---

## `utils.crash_log`

源码：[`utils/crash_log.py`](../../utils/crash_log.py)

崩溃取证：把「最后一刻」留在磁盘上。

为什么需要它（2026-11-21）：生产版偶发 ``Qt6Gui.dll`` 访问违例（异常码
``0xc0000005`` 紧接着 ``0xc000041d``）直接闪退，而 GUI 是 windowed 程序、
没有控制台，stderr 全丢；Windows 的 WER ``LocalDumps`` 在这台机器上实测
**根本不落盘**（配了 DumpFolder/DumpType=2，崩溃后目录一直是空的，用探针
程序验过），所以拿不到任何现场。这里自备三条证据链：

1. ``faulthandler`` —— 原生崩溃（访问违例/段错误）时把**所有 Python 线程**
   的栈写进日志。标准库实现，进 GUI 主进程不引入任何依赖。
2. ``sys.excepthook`` / ``threading.excepthook`` —— Python 层漏出来的异常
   也进同一份日志（崩溃之前常有被吞掉的异常，这条经常是破案关键）。
3. :func:`breadcrumb` —— 关键动作留痕（切步骤、切页、开弹窗、合成/缩略图
   批次…）。崩溃时日志末尾那几行就等于「最后做了什么」，比栈还好用。

本模块**不许 import Qt**（住在 ``utils`` 层，GUI 与 CLI 都能用）；Windows 专属
的 minidump 在 :mod:`utils.crash_dump` 里。

⚠️ 日志只记**动作与位置**，不记用户内容（页号、数量、文件名按需截断）。整份
日志超过 ``MAX_BYTES`` 时按时间戳归档旧日志，不覆盖、不删除。
程序重启追加到 ``crash.log``，不会清掉上一份现场。

### 模块常量

| 名称 | 值 |
| --- | --- |
| LOG_ENV | `"GUJI_CRASH_LOG"` |
| STALL_THRESHOLD_MS | `3000` |
| STALL_POLL_MS | `500` |
| STALL_MAX_REPORTS | `20` |

### `class StallWatchdog`

盯着主线程心跳：卡住就把线程栈钉进日志。

用法（GUI 入口）::

    dog = install_stall_watchdog()        # 起监控线程
    timer = QTimer(app); timer.timeout.connect(dog.beat); timer.start(dog.poll_ms)

``beat()`` 可以被**任何**线程调（只更新时间戳），但语义是"主线程还活着"，
所以只在主线程的事件循环里调。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(threshold_ms: int \| None=None, poll_ms: int=STALL_POLL_MS) -> None` | — |
| `beat() -> None` | 主线程报一次活。 |
| `start() -> 'StallWatchdog'` | — |
| `stop() -> None` | — |
| `running() -> bool` | — |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `app_version() -> str` | 软件版本（``config.VERSION``）；取不到就 ``unknown``。 |
| `install(directory: str \| Path \| None=None, name: str='crash.log') -> Path \| None` | 装好三条证据链，返回日志路径（装不上返回 ``None``，**绝不抛**）。 |
| `log(text: str) -> None` | 写一行带时间戳与线程名的日志（没装就静默丢弃，绝不抛）。 |
| `breadcrumb(text: str) -> None` | 记一条「做了什么」。保持短、可 grep：统一前缀 ``[crumb]``。 |
| `dump_stacks(heading: str, limit: int=30) -> None` | 把**所有** Python 线程的栈写进日志（主线程排最前，看门狗自己截短）。 |
| `install_stall_watchdog(threshold_ms: int \| None=None, poll_ms: int=STALL_POLL_MS) -> StallWatchdog` | 装好（或复用）卡顿看门狗并启动监控线程；心跳要调用方自己打。 |
| `stall_watchdog() -> 'StallWatchdog \| None'` | 当前进程的看门狗（没装为 ``None``）。 |
| `tail(lines: int=40) -> str` | 取日志末尾若干行（崩溃转储里带上，省得回头再对时间）。 |
| `path() -> Path \| None` | 当前日志文件（没装为 ``None``）。 |
| `installed() -> bool` | — |
| `uninstall() -> None` | 关掉取证（只有自测会用；正常进程跑到死为止）。 |

#### `app_version() -> str`

软件版本（``config.VERSION``）；取不到就 ``unknown``。

取证的**每次进程启动**都要能对上版本：用户升级后同一份 ``crash.log``
会接着追加，只有每段开头的版本号才分得清"这次崩溃是哪个版本跑的"。
⚠️ 本函数绝不许抛（``config`` 缺失/被裁剪也要能装日志）。

#### `install(directory: str | Path | None=None, name: str='crash.log') -> Path | None`

装好三条证据链，返回日志路径（装不上返回 ``None``，**绝不抛**）。

``directory=None`` 时看环境变量 :data:`LOG_ENV`，再退到 ``%TEMP%``。
⚠️ 绝不能因为取证装不上而拦住启动——它是排障设施，不是功能。

#### `dump_stacks(heading: str, limit: int=30) -> None`

把**所有** Python 线程的栈写进日志（主线程排最前，看门狗自己截短）。

纯 Python 实现（``sys._current_frames``），所以从别的线程也能读主线程栈；
代价是需要 GIL——主线程不放 GIL 时调不到这里（见模块注释）。

---

## `utils.data_package`

源码：[`utils/data_package.py`](../../utils/data_package.py)

去底色数据包（权重 ``bookcontent*.onnx``）的命名规则、**生效判定**与本地版本记录。

背景（用户 2026-10-16 / 2026-10-22）
-----------------------------------
YOLO 权重由**另一个仓库**（``zunkun/gujitrain``）的 ``database`` release 分发。
那个 release 里除了权重本体，还有一份 ``data.json``，逐文件描述 ``name`` /
``version``（整数）/ ``sha256`` / ``size`` / ``date``。清单里有**两套**文件表：

* ``onnx_files``：当前 ONNX Runtime 推理用的权重（``*.onnx``）；
* ``files``：旧版 torch 权重（``*.pt``，仅留作历史/训练侧）。

::

    {
      "generated_at": "2026-12-15T12:42:01+08:00",
      "release": "database",
      "files": {
        "bookcontent": {"name": "bookcontent-v111.pt", "version": 111, ...},
        "gujiline":    {"name": "gujiline-v100.pt",    "version": 100, ...}
      },
      "onnx_files": {
        "bookcontent": {"name": "bookcontent-v111.onnx", "version": 111, ...},
        "gujiline":    {"name": "gujiline-v100.onnx",    "version": 100, ...}
      }
    }

⚠️ 程序只用 ONNX Runtime 推理 ⇒ 解析清单必须取 ``onnx_files``
（见 :func:`parse_data_json`）：取 ``files`` 会下载 ``.pt``，运行时加载不了；
只有旧清单没有 ``onnx_files`` 字段时才退回 ``files`` 兼容。

桌面端据此判断"本机权重是不是旧版"，有新版就提示并可一键下载替换（**不让用户
自己去 GitHub 下载**）。

权重目录的存放口径（用户 2026-10-22 定稿）
------------------------------------------
``static/weights`` 下**可以同时存在多个**权重文件（``.onnx`` 为当前推理格式，
``.pt`` 为旧版 torch 权重、仅用于版本解析），但**只有一个生效**：

* 下载下来的文件**保留发布名**（``bookcontent-v105.onnx``），**不再改名**成
  ``bookcontent.onnx``——旧版文件留在原地，出问题随时能退回；
* "哪一份生效"由 sidecar ``bookcontent.version.json`` 的 ``name`` 字段说了算
  （下载成功后由 :func:`record_local_version` 改写这一份，等于"切换生效文件"）；
* 安装包预置的 ``bookcontent.onnx``（不带版本号，版本按 0 计）是最后的兜底。

生效文件的解析顺序（:func:`resolve_weights`，逐条对应用户口径）::

    ① sidecar 存在、且它指的 name 在本地         → 用它
       （若记的是旧 ``.pt``，同版本 ``.onnx`` 存在时优先 ``.onnx``）
    ② sidecar 不存在（或没有 name）               → 用 bookcontent.onnx
    ③ sidecar 在、它指的文件却不在本地            → 本地**版本号最大**的
                                                   bookcontent-vNNN.onnx
    ④ 再退回 bookcontent.onnx
    ⑤ 一个都没有                                   → ``None``（调用方联网下载最新）

⚠️ ③ 之后才轮到 ④：用户明确要求"配置文件在、但对不上文件时先挑版本最大的那个"。
⚠️ 只在 ⑤ 才联网：本地只要还有**任何**一份权重就先跑着，不为了"可能更新"白下
   6MB（下载是最后手段，不是第一手段）。
⚠️ 迁移兼容：旧版下载流程是"下完 ``bookcontent-vNNN.pt`` 再改名成
   ``bookcontent.pt``"，所以升级上来的机器会出现"sidecar 写 v105、目录里只有
   ``bookcontent.onnx``"。若两者**字节数一致**，就按 sidecar 的版本算
   （:func:`effective_info` 的 ``source="legacy"``），不重复下载。

为什么单列成模块（而不是塞进 ``yolo_utils``）
--------------------------------------------
1. 解析/判定/记录全是**纯规则**（JSON 解析 + 整数比大小 + 读一份 sidecar），没有
   cv2 / onnxruntime；而桌面**主进程**要用它（``desktop/ui/menu.py`` 的检查/下载），主
   进程**不许** import 重依赖（见 AGENTS 分层守卫）。``yolo_utils`` 模块级 import
   numpy，把纯规则塞进去等于顺带把 numpy 拽进启动。
2. 反过来 ``yolo_utils.model_path()`` 复用本模块的 :func:`resolve_weights` /
   :func:`weights_dir`：权重目录与命名规则**只此一处**，两边各写一份迟早漂移。

本模块里**唯一会打网络**的是 :func:`ensure_weights_online`（本机一份权重都没有
时兜底下载），只被 CLI / 常驻服务的加载路径调用；桌面端有完整的检查/下载流程
（``desktop/services`` + ``desktop/workers/data_package_worker.py``），不走它。

### 模块常量

| 名称 | 值 |
| --- | --- |
| RELEASE_DOWNLOAD_BASE | `"https://github.com/zunkun/gujitrain/releases/download/dat…"` |
| DATA_JSON_NAME | `"data.json"` |
| BOOKCONTENT_KEY | `"bookcontent"` |
| ONNX_FILES_KEY | `"onnx_files"` |
| FILES_KEY | `"files"` |
| LOCAL_WEIGHTS_NAME | `"bookcontent.onnx"` |
| VERSIONED_PREFIX | `"bookcontent-v"` |
| WEIGHTS_SUFFIX | `".onnx"` |
| LEGACY_WEIGHTS_SUFFIX | `".pt"` |
| VERSION_FILE_NAME | `"bookcontent.version.json"` |
| MANIFEST_TIMEOUT | `6.0` |
| WEIGHTS_TIMEOUT | `120.0` |

### `class WeightsDownloadError(RuntimeError)`

联网取权重失败；``kind`` 是分类串（与 worker 的词表同口径）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(kind: str)` | — |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `data_json_url() -> str` | ``data.json`` 的**直连**地址（镜像前缀由调用方 :func:`build_url` 拼）。 |
| `asset_url(name: str) -> str` | release 里某个资产的**直连**下载地址（镜像前缀由调用方拼）。 |
| `mirror_label(prefix: str) -> str` | 线路的中文标签：直连 → 「直连」，镜像 → 域名（``v6.gh-proxy.org``）。 |
| `build_url(prefix: str, url: str) -> str` | 把加速前缀拼到原始地址前面（用户给的用法就是**直接拼接**）。 |
| `cache_bust(url: str) -> str` | 给 URL 挂一个**本次调用唯一**的查询串，绕开 CDN/镜像对固定 URL 的缓存。 |
| `weights_dir() -> Path` | 权重目录：``<仓库根>/static/weights``。 |
| `local_weights_path(directory=None) -> Path` | **兜底**权重路径（``static/weights/bookcontent.onnx``，不等于"生效的文件"）。 |
| `version_file(directory=None) -> Path` | 本地版本 sidecar 路径（``static/weights/bookcontent.version.json``）。 |
| `parse_versioned_name(name) -> int \| None` | 从文件名解析版本号（``bookcontent-v105.onnx`` → ``105``；旧 ``.pt`` 也认）。 |
| `versioned_weights(directory=None) -> list[tuple[int, Path]]` | 目录里全部带版本号的权重，**版本号降序**（同版本 ``.onnx`` 优先）。 |
| `resolve_weights(directory=None) -> Path \| None` | 按"只有一个生效"的口径解析出**当前要加载**的权重文件；一份都没有返回 ``None``。 |
| `effective_info(directory=None) -> dict` | 当前生效权重的摘要：``{path, name, version, source}``。 |
| `parse_data_json(payload) -> dict \| None` | 抽出 bookcontent 权重记录并规范化；不合法返回 ``None``。 |
| `pick_latest(entries) -> tuple[str, dict] \| None` | 从 ``[(线路前缀, data.json 内容), …]`` 里挑出**版本最高**的那份清单。 |
| `read_local_info(directory=None) -> dict` | 本地版本 sidecar 的完整记录；缺失/损坏给一个版本 0 的空壳。 |
| `read_local_version(directory=None) -> int` | 本机**当前生效**权重的版本号；无权重/无法确定一律 ``0``。 |
| `record_local_version(info: dict, directory=None) -> None` | 原子写 sidecar（临时文件 + ``os.replace``），记录**刚安装并生效**的版本。 |
| `has_update(remote_version, local_version=None) -> bool` | 远端版本是否比本机**已生效**版本新（整数比大小）。 |
| `sha256_of(path, chunk_size: int=1 << 20) -> str` | 流式算文件 SHA-256（校验下载到的权重，避免半截/被篡改的包落地）。 |
| `human_size(size) -> str` | 把字节数收成一句人读的大小（``6.0 MB``）；拿不到就空串。 |
| `fetch_latest_info(timeout: float=MANIFEST_TIMEOUT) -> dict` | 顺序试探四条线路取 ``data.json``，返回**版本最高**的那份清单:: |
| `download_weights(info: dict, mirror_prefix: str='', directory=None, on_progress=None, timeout: float=WEIGHTS_TIMEOUT) -> Path` | 把 release 里的权重下到权重目录，**保留发布名**，校验通过才写 sidecar。 |
| `ensure_weights_online(directory=None, on_progress=None) -> Path` | 确保本地有可用权重：有就返回它，**一份都没有**才联网下载最新。 |

#### `cache_bust(url: str) -> str`

给 URL 挂一个**本次调用唯一**的查询串，绕开 CDN/镜像对固定 URL 的缓存。

``data.json`` 与权重资产都是 GitHub Release 的**固定下载地址**，而 release
资产会被"同名覆盖"（``data.json`` 每次发布都重写、文件名却不变）。这类地址
实测确实被缓存：三个 gh-proxy 是 ``Cache-Control: public, max-age=60``，直连
回包的 ``Age`` 有 300s+。

⚠️ 危害不止"看到旧内容"：**缓存命中的那条线路一定更快**，而程序更新是"选最快
那条"，于是系统性地选中**旧清单**——用户 2026-10-16 报的「数据包检查不对，
线上是 101」（本机 v100、远端已发 v101，检查却报"已是最新"）正是这个成因。
每次换一个新缓存键即可让各线路回源。

#### `weights_dir() -> Path`

权重目录：``<仓库根>/static/weights``。

仓库根取 ``utils`` 包的上一级（与 ``yolo_utils.model_path`` 原口径一致）；
打包（onedir）下 ``static`` 数据文件落在 ``_internal/static``，该表达式同样
成立——所以本函数是**权重目录的唯一来源**，别再各写一份。

#### `local_weights_path(directory=None) -> Path`

**兜底**权重路径（``static/weights/bookcontent.onnx``，不等于"生效的文件"）。

⚠️ 要知道"当前真正生效的是哪一份"请用 :func:`resolve_weights`——本目录可能
同时躺着 ``bookcontent-v103.onnx`` / ``bookcontent-v105.onnx``，生效的那份由
sidecar 决定。

#### `versioned_weights(directory=None) -> list[tuple[int, Path]]`

目录里全部带版本号的权重，**版本号降序**（同版本 ``.onnx`` 优先）。

认 ``bookcontent-v<整数>.onnx``（当前发布资产名）与旧 ``.pt``；兜底的
``bookcontent.onnx`` **不在**结果里——它的版本按 0 计、由调用方单独判断。
目录不存在 / 不可读时返回空列表（绝不抛：缺失是常态，不是错误）。

#### `resolve_weights(directory=None) -> Path | None`

按"只有一个生效"的口径解析出**当前要加载**的权重文件；一份都没有返回 ``None``。

顺序见模块头（① sidecar 指的文件 → ② 兜底名 → ③ 本地最大版本 → ④ 兜底名 →
⑤ ``None``）。⚠️ 千万别把它简化成"有 bookcontent.onnx 就用它"：下载下来的文件
叫 ``bookcontent-v105.onnx``，兜底名可能根本不存在；反过来 sidecar 指的版本被
用户手动删了，也得能退到本地次新的那一份，而不是直接报"没有权重"。

#### `effective_info(directory=None) -> dict`

当前生效权重的摘要：``{path, name, version, source}``。

``source`` 说明这份文件是怎么被选中的（排障/界面提示用）：

==========  ==================================================
``config``  sidecar 明确指定（正常情况：下载/切换之后）
``default`` 落到兜底的 ``bookcontent.onnx``（安装包预置）
``latest``  sidecar 对不上文件，退到本地版本最大的那份
``legacy``  落到兜底的 ``bookcontent.onnx``，但**大小与 sidecar 记录一致**
            （旧版安装流程把下载物改名成了它，等同 ``config`` 的版本）
``none``    一份都没有（``path`` 为 ``None``、版本 0）
==========  ==================================================

版本号取法：sidecar 指的就是这份文件 ⇒ 用 sidecar 的 ``version``（下载时
记下的权威值）；否则从文件名解析；兜底的 ``bookcontent.onnx`` 解析不出 ⇒ 0。

#### `parse_data_json(payload) -> dict | None`

抽出 bookcontent 权重记录并规范化；不合法返回 ``None``。

⚠️ 优先读 ``payload['onnx_files']['bookcontent']``（当前 ONNX Runtime 推理用
的 ``*.onnx``）；只有旧清单**没有** ``onnx_files`` 节时才退回
``payload['files']['bookcontent']``（``*.pt``，仅兼容）。有 ``onnx_files`` 节
但它里面没有合法 bookcontent 记录时返回 ``None``——绝不回退去下 ``.pt``
（程序只加载 ONNX，下回来也加载不了）。

只做"取字段 + 类型收敛"，**不做比较**：版本判断留给 :func:`has_update`，
于是纯规则能在自测里逐条钉死，网络返回什么垃圾都只是 ``None``。
缺 ``version`` 或不是整数 ⇒ ``None``（宁可不说"有新版"也不谎报，与
``utils/version.py`` 同一口径）。

#### `pick_latest(entries) -> tuple[str, dict] | None`

从 ``[(线路前缀, data.json 内容), …]`` 里挑出**版本最高**的那份清单。

返回 ``(prefix, info)``；没有一个可用清单时返回 ``None``。并列时保留**先出现**
的那条（调用方按耗时排过序，于是并列取更快的线路）。

⚠️ 判据是"版本最高"而**不是**"哪条最快"：release 资产地址固定、会被缓存，
缓存命中的旧清单一定更快——按速度选就会系统性地选到旧版本（用户 2026-10-16
报的「线上是 101 却报已是最新」）。桌面端（测速排名）与本模块的在线兜底
（顺序试探）都走这一个选择规则，别各写一份。

#### `read_local_version(directory=None) -> int`

本机**当前生效**权重的版本号；无权重/无法确定一律 ``0``。

⚠️ 不是"sidecar 里写的数字"：sidecar 指的 ``bookcontent-v105.onnx`` 被用户删了
之后，真正在跑的是本地次新的 v103（或兜底 ``bookcontent.onnx``），对外仍报 105
就会让"检查更新"误判成"已是最新"。所以取 :func:`effective_info` 的口径。

#### `record_local_version(info: dict, directory=None) -> None`

原子写 sidecar（临时文件 + ``os.replace``），记录**刚安装并生效**的版本。

这是"切换生效文件"的唯一动作：下载完新权重只要改写这一份，程序下次解析
``resolve_weights`` 就会指向新文件（旧文件留在目录里，可回退）。

⚠️ 用 :func:`replace_with_retry`：Windows 上目标文件被别的句柄打开时
``os.replace`` 会直接 ``PermissionError``（YOLO 常驻服务可能正读着权重）。

#### `has_update(remote_version, local_version=None) -> bool`

远端版本是否比本机**已生效**版本新（整数比大小）。

``local_version`` 省略时读 :func:`read_local_version`。任一侧取不到合法
整数都返回 ``False``——不可比时不说"有新版"。

#### `fetch_latest_info(timeout: float=MANIFEST_TIMEOUT) -> dict`

顺序试探四条线路取 ``data.json``，返回**版本最高**的那份清单::

    {"info": {name, version, sha256, size, date},
     "asset_name": name, "download_url": …, "mirror_prefix": …,
     "mirror_label": …}

四条全败 / 清单里没有合法 bookcontent 记录 ⇒ :class:`WeightsDownloadError`
（``kind`` = ``network`` / ``bad_json``）。

⚠️ 与桌面端 ``data_package_worker.fetch_data_json`` 的区别只是**transport**：
那边并发测速挑线路（要给用户看"走的哪条多快"），这边顺序试探、够用就走
（只在本机一份权重都没有时兜底）；"选版本最高的清单"两边共用
:func:`pick_latest`。

#### `download_weights(info: dict, mirror_prefix: str='', directory=None, on_progress=None, timeout: float=WEIGHTS_TIMEOUT) -> Path`

把 release 里的权重下到权重目录，**保留发布名**，校验通过才写 sidecar。

流程：下到 ``<name>.part`` → 改名成发布名（``bookcontent-v105.onnx``）→ 校验
sha256（不符就删掉、报错、**不切换**）→ 写 sidecar（= 启用这一份）。

⚠️ 传输期一律用 ``*.part``：半截权重绝不能以最终名出现（YOLO 服务/检测进程
可能读到），这也是 :mod:`utils.download` 的硬约定。

#### `ensure_weights_online(directory=None, on_progress=None) -> Path`

确保本地有可用权重：有就返回它，**一份都没有**才联网下载最新。

给 CLI / 常驻服务的加载路径当兜底（桌面端有自己的检查/下载流程）。失败抛
:class:`WeightsDownloadError`（断网、清单坏、sha 不符），调用方应包成
"本机缺权重且下载失败"的人话再抛给用户。

---

## `utils.download`

源码：[`utils/download.py`](../../utils/download.py)

流式下载：把 URL 内容写到文件，边下边回报进度、可取消（**纯规则**，无 Qt）。

被两处共用——「去底色数据包」（``desktop/workers/data_package_worker.py``）与
「程序更新」（``desktop/workers/update_worker.py``）——所以收在一处，别各写一份。

两条硬约定：

1. **先写 ``*.part``、成功才改名**：下载途中的半截文件绝不能以最终名出现，否则
   读者（YOLO 服务、检测进程、安装器）可能读到不完整的内容；
2. **进度与取消都由调用方给**（``on_progress`` / ``is_cancelled``），这里不碰
   Qt 信号，保持纯函数、好测。

⚠️ ``urllib`` 的 ``timeout`` 是**每次 socket 操作**的超时，不是"整包总时长"：
大安装包不会被某个总时限掐死，只有单次读写卡住过久才会抛。

### `class DownloadCancelled(Exception)`

下载被调用方取消（``is_cancelled`` 返回真时抛出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `stream_to_file(url, target, *, on_progress=None, is_cancelled=None, timeout: float=120.0, chunk: int=CHUNK, headers: dict \| None=None) -> tuple[str, int]` | 流式下载 ``url`` 到 ``target``，返回 ``(sha256 十六进制, 字节数)``。 |

#### `stream_to_file(url, target, *, on_progress=None, is_cancelled=None, timeout: float=120.0, chunk: int=CHUNK, headers: dict | None=None) -> tuple[str, int]`

流式下载 ``url`` 到 ``target``，返回 ``(sha256 十六进制, 字节数)``。

:param on_progress: ``fn(written, total)``；``total`` 为 0 表示总量未知。
:param is_cancelled: 无参谓词，返回真即抛 :class:`DownloadCancelled`。
:param headers: 额外请求头（GitHub 要求 ``User-Agent``）。

⚠️ 失败/取消**一定删掉 ``target``**（半截文件绝不能留下）。

异常：:class:`DownloadCancelled`、``urllib`` 的错误、``OSError``。

---

## `utils.exif_clean`

源码：[`utils/exif_clean.py`](../../utils/exif_clean.py)

剥掉图片里的 **EXIF 方向语义**（保留像素原样）。

为什么需要（用户 2026-11-20 报「图片去底色后整本书全倒过来了」）：

扫描 PDF 的内嵌 JPEG 常残留 ``EXIF Orientation``（274）标签，而 **PDF 渲染
并不看 EXIF**——PDF 里看到的方向就是**像素原样**。提取走 quick 直拷时若把
标签一起写到产物上，下游各消费端对它的处理并不一致：

- 去底色 / 生成 PDF（PIL）与检测（``cv2.imdecode``）**会按标签再转一次**；
- Qt（``QImage`` / ``QImageReader``，``autoTransform`` 默认 False）**不转**。

于是同一张图在预览里是正的、在去底色成品里是倒的（整本 180° 或整页横躺），
拼版按 ``-l``/``-r`` 的名字配对时左右身份也跟着互换，表现为"整本书倒过来、
只能从最后一页开始拼"。

约定：**凡本程序自己落盘的页面图，一律不带方向标签**——像素以 PDF 所见为准，
下游谁都不必再猜。用户直接放进来的素材不在此列（那是他自己的文件）。

本模块只做字节级搬移，**不解码像素**；没有方向标签时原样返回同一份字节对象
（quick 直拷的"零解码零重编码"契约因此不受影响）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _JPEG_EXIF_MARK | `b'Exif\\x00\\x00'` |
| _PNG_SIGNATURE | `b'\\x89PNG\\r\\n\\x1a\\n'` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `strip_orientation(data: bytes) -> bytes` | 返回**不带 EXIF 方向标签**的图片字节（像素逐位不变）。 |
| `read_orientation(data: Optional[bytes]) -> int` | 图片字节的 EXIF 方向标签（274），无标签返回 1。供自测/诊断使用。 |

#### `strip_orientation(data: bytes) -> bytes`

返回**不带 EXIF 方向标签**的图片字节（像素逐位不变）。

参数:
    data: 完整图片字节（JPEG / PNG）。

返回:
    去掉方向标签后的字节；**没有标签或格式不认识时原样返回入参对象**，
    调用方可据此直接走"零拷贝直写"。

说明:
    只在方向标签存在且不为 1 时动手——``Orientation=1``（正向）的 EXIF
    段保留，避免无意义地改写文件。

---

## `utils.file_utils`

源码：[`utils/file_utils.py`](../../utils/file_utils.py)

文件系统辅助函数：图片文件收集与尺寸校验。

提供以下功能：
- `collect_image_files`: 从文件或目录收集图片，按自然排序返回；
- `is_valid_image_size`: 校验文件大小，过滤异常小文件；
- `IMAGE_EXTS`: 支持的图片扩展名集合。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `is_source_document(path) -> bool` | 这个路径是不是 extract 能吃的源文件（PDF / DjVu）。 |
| `collect_image_files(input_path: Path, is_file: bool) -> List[Path]` | 收集输入路径下的所有图片文件，按自然排序返回。 |
| `is_valid_image_size(path: Path, min_size: int=100) -> bool` | 校验文件大小是否大于最小阈值。 |
| `replace_with_retry(source, target, attempts: int=6, delay: float=0.05) -> None` | `os.replace`，但在 Windows 上**短暂重试**。 |
| `write_bytes_atomic(path, data: bytes) -> None` | 原子写字节：先写同目录临时文件，再替换到目标名。 |
| `write_bytes_if_changed(path, data: bytes) -> bool` | 写字节；**内容与现有文件完全相同就不落盘**（保留旧文件与其 mtime）。 |

#### `collect_image_files(input_path: Path, is_file: bool) -> List[Path]`

收集输入路径下的所有图片文件，按自然排序返回。

参数:
    input_path: 输入路径（文件或目录）。
    is_file: True 表示输入为单文件，False 表示输入为目录。

返回:
    图片 Path 列表，按自然排序（cover → page1 → page2 → page10）。

异常:
    ValueError: 输入为文件但扩展名不在 IMAGE_EXTS 中。

#### `is_valid_image_size(path: Path, min_size: int=100) -> bool`

校验文件大小是否大于最小阈值。

用于快速过滤异常小文件（下载不完整、占位符等），避免进入图像处理流水线。

参数:
    path: 文件路径。
    min_size: 最小文件大小（字节），默认 100。

返回:
    True = 文件大小合格，False = 文件过小。

#### `replace_with_retry(source, target, attempts: int=6, delay: float=0.05) -> None`

`os.replace`，但在 Windows 上**短暂重试**。

为什么必须重试（2026-09-26 审计实测）
    Windows 的 `os.replace` 走 `MoveFileEx(REPLACE_EXISTING)`，**目标文件只要
    还被别的句柄打开就会失败**（哪怕对方只是在读）：
    `PermissionError: [WinError 5] 拒绝访问`。
    实测场景：一边并发写 `tasks.json`、一边读它 —— 8 个写线程里就有 2 个当场
    撞上。这不是代码写错，是 Windows 的共享语义（POSIX 上 rename 不受读者影响），
    所以只能重试。争用窗口只有毫秒级，几次重试足够；真占用（PDF 被阅读器打开）
    重试完仍会抛，由调用方给用户看得懂的话。

参数:
    source: 已写好的临时文件（同目录，保证同一卷）。
    target: 目标路径。
    attempts: 最多尝试次数（含第一次）。
    delay: 每次重试之间的等待秒数。

抛出:
    最后一次的 OSError（重试仍失败时）。

#### `write_bytes_atomic(path, data: bytes) -> None`

原子写字节：先写同目录临时文件，再替换到目标名。

⚠️ 缩略图缓存**必须**这么写（2026-09-26 审计）：缓存是否可用的判据是
``缓存文件.mtime >= 源 PDF.mtime``（`source_thumbnails_worker._render_page`）。
直接 `write_bytes` 的话，写到一半被 kill/断电留下的**截断 JPEG**，
它的 mtime 必然比源文件新 → 会被**永久**当成有效缓存，预览区长期显示半截/
损坏图，而且**没有任何自愈路径**（因为判断"要不要重渲"时看的就是 mtime）。
原子写则保证目标名下要么不存在、要么是完整内容；被 kill 时只留一个
`.part`（不匹配 `*.jpg`，也不会被当成缓存命中）。

#### `write_bytes_if_changed(path, data: bytes) -> bool`

写字节；**内容与现有文件完全相同就不落盘**（保留旧文件与其 mtime）。

为什么要有这个（用户 2026-12-03）
    ``stages/`` 下的产物是「同名覆盖」的，而下游的新鲜度判据都看
    mtime/大小：拼版逐页签名（``page_thumb.page_signature``）、第四步
    缩略图缓存、PDF 的 ``source_mark``（``files.dir_content_signature``）。
    重跑同样的参数时产物逐字节一致，却把 mtime 全刷新 ⇒ 下游整本被判
    过期、白重算一遍（用户看到的「改一页、整本风扇狂转」就是这个链条）。

返回:
    True = 真的写了（内容有变化或原本不存在）；False = 内容相同，跳过。

---

## `utils.font_scan`

源码：[`utils/font_scan.py`](../../utils/font_scan.py)

扫描系统字体目录，找出所有含中文的字体文件。

与 `utils.fonts` 的分工
-----------------------
`utils.fonts` 是**纯查表**：一张跨平台候选清单，查它永远很快（只 stat 几个
已知路径），覆盖日常要用的字体。`utils.fonts` 因此是生成 PDF 的唯一入口——
**出 PDF 的路上绝不做全盘扫描**，那会白白多花好几秒。

本模块要回答的问题只有一个：**这台机器上哪些字体文件含汉字**。用户自己装的
补字字体（花园明朝、BabelStone Han、京華老宋体…）只有真的问过系统才知道，
而它们恰恰是古籍异体字最需要的字体。

三级来源（越靠前越省）
----------------------
1. **fontconfig 的索引**（Linux，:func:`_fontconfig_entries`）：``fc-list
   :charset=4e00,7535`` 直接问系统"哪些字体同时有「一」和「电」"。这份字符集
   是 ``fc-cache`` 装字体时就算好并落盘的，**不用再读一个字体文件**——本机
   2965 个字体、131ms 出结果，与逐个文件读 cmap 的 11~15 秒**结果完全一致**
   （51/51 逐条对上，2026-11-29 实测）；
2. **fontTools 逐文件读 cmap**（Windows/macOS，或 Linux 上没有 ``fc-list``
   的精简镜像）：只读 ``cmap`` 表（``TTFont(lazy=True).getBestCmap()``），
   **不把字形/轮廓读进内存**，但每个文件仍要解压 cmap、建 Python 对象——
   本机 2965 个文件 11~15 秒。这是兜底路径，不是主路径；
3. 真的一无所得时调用方退回 `utils.fonts` 的静态候选表（永远可用、毫秒级）。

不论走哪条路，结果都**缓存到磁盘**（用户级 cache 目录，**不放 /tmp**：tmpfs
每次重启就清空，等于每次开机都重扫一遍，这就是"第一次启动卡、第二次好"的
根因）；缓存未命中时才起**独立子进程**（``python -m utils.font_scan``，见
`desktop.services.font_catalog`）——fontTools 是纯 Python，放在 GUI 进程的
线程里会一路抢 GIL；子进程还会自己把 nice 调低（见 :func:`lower_priority`）。

绝不出现在主线程与生成 PDF 的路径上。扫描失败（没装 fontTools、目录不可读、
文件损坏）一律返回空元组——调用方把它当"没有额外字体"，仍有候选表可用。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _CACHE_NAME | `"cjk-fonts.json"` |
| _CACHE_SUBDIR | `"gujitools"` |
| _MAX_DEPTH | `4` |
| _FONTCONFIG_TIMEOUT_S | `20.0` |
| _BACKGROUND_NICE | `15` |
| _WIN_BELOW_NORMAL | `16384` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `font_directories() -> tuple[str, ...]` | 按平台给出要扫描的字体目录（可能不存在，调用方自己判空）。 |
| `cached_entries() -> tuple[FontEntry, ...] \| None` | 读**已校验**的缓存；没有、过期或损坏都返回 ``None``（**绝不触发扫描**）。 |
| `lower_priority() -> None` | 把**当前进程**调成后台优先级（失败静默：扫不扫都比前台体验次要）。 |
| `scan_command() -> tuple[list[str], str \| None]` | 返回 ``(启动命令, 工作目录)``——GUI 侧照着起子进程。 |
| `cli_main(argv: list[str] \| None=None) -> int` | 子进程入口：降优先级 → 扫描 → 写缓存。返回进程退出码。 |
| `scan_system_fonts(force: bool=False, should_stop=None) -> tuple[FontEntry, ...]` | 扫描系统里的中文字体，返回按显示名排序的条目。 |
| `scan_seconds_hint() -> float` | 上一次扫描的耗时（秒）；没有记录返回 0.0（调试用）。 |
| `last_engine() -> str` | 上一次扫描走的路径：``fontconfig`` / ``fonttools`` / 空串（还没扫过）。 |
| `timed_scan(force: bool=False) -> tuple[tuple[FontEntry, ...], float]` | 带计时的扫描（调试与自测用）：返回 (条目, 耗时秒)。 |

#### `cached_entries() -> tuple[FontEntry, ...] | None`

读**已校验**的缓存；没有、过期或损坏都返回 ``None``（**绝不触发扫描**）。

给 GUI 侧用（``desktop.services.font_catalog``）：命中就直接上屏，一个字体
文件都不用读；只有返回 ``None`` 时才需要另起子进程去扫。

成本：枚举字体目录 + stat 每个文件（本机 2753 个文件约 17ms），可以放在
主线程里跑——它比"扫一遍字体内容"便宜三个数量级。

#### `lower_priority() -> None`

把**当前进程**调成后台优先级（失败静默：扫不扫都比前台体验次要）。

- Linux/macOS：``os.nice(+15)``——调度器让所有正常优先级的活儿先行；
  nice 只能往下调（不加权限就能降权），正好符合"非必须的活"；
- Windows：``BELOW_NORMAL_PRIORITY_CLASS``。

#### `scan_command() -> tuple[list[str], str | None]`

返回 ``(启动命令, 工作目录)``——GUI 侧照着起子进程。

- 开发/源码运行：``<python> -m utils.font_scan``，工作目录=项目根
  （``-m`` 会把 cwd 放进 ``sys.path``，所以能 import 到 utils）；
- PyInstaller 打包：exe 不认 ``-m``，改走 ``<exe> --scan-fonts``
  （路由在 ``desktop.py::main``，那里是唯一入口）。

#### `cli_main(argv: list[str] | None=None) -> int`

子进程入口：降优先级 → 扫描 → 写缓存。返回进程退出码。

参数：``--force`` 忽略缓存强制重扫（排障用）。其余参数忽略。

#### `scan_system_fonts(force: bool=False, should_stop=None) -> tuple[FontEntry, ...]`

扫描系统里的中文字体，返回按显示名排序的条目。

两条实现路径（结果等价，见模块文档）：

1. **fontconfig 索引**（Linux 且装 ``fc-list``）：131ms 出结果，不打开
   任何字体文件——这是常态；
2. **fontTools 逐文件读 cmap**：Windows/macOS 与精简镜像的兜底，
   只读 ``cmap`` 表，**不把轮廓读进内存**；本机 2965 个文件 11~15 秒。

⚠️ 慢的是"逐个文件解 cmap"，不是内存占用——所以两条路都不会把 1.4GB
字体读进内存。即便如此，本函数也只在**子进程**里调（见
`desktop.services.font_catalog` 与 :func:`cli_main`）：fontTools 是纯
Python，放进 GUI 进程的线程里会抢 GIL，把界面绘制拖慢一倍以上。
结果会写磁盘缓存（用户级 cache 目录），之后每次调用毫秒级返回。

:param force: 忽略**本模块的缓存**重扫（``fc-list`` 每次都是现查，不受影响）。
:param should_stop: 可选的「该收手了吗」回调，**每处理一个字体文件查一次**
    （只对逐文件路径有意义；fontconfig 路径 131ms 就结束了，无需协作中止）。
    中止时返回**已扫到的部分**且**不写缓存**——半份结果不能当成完整缓存。

#### `last_engine() -> str`

上一次扫描走的路径：``fontconfig`` / ``fonttools`` / 空串（还没扫过）。

排障用：用户说"字体列表不全"时，先看它走的是哪条路。

---

## `utils.font_setup`

源码：[`utils/font_setup.py`](../../utils/font_setup.py)

中文字体体检与 Linux 自动补装。

为什么需要这一层
----------------
Windows 自带仿宋 / 宋体，`utils.fonts` 的候选表几乎必然命中；而
Ubuntu / Debian 的最小安装**一个中文字体都没有**。问题是：缺字体时代码
不会报错，只会静默降级——

- PDF 标题与页码（`utils.pdf_draw.register_fonts`）退回 ``Helvetica`` →
  中文变方块或整段消失；
- 检测框标注（`utils.box_draw.find_cjk_font`）退回 ASCII 的 ``L`` / ``R`` / ``U``。

**产物是错的，界面却毫无提示**。所以 GUI 启动时先体检一次：

1. 找到中文字体 → 静默通过（Windows / macOS 基本都是这条路）；
2. 没找到 → 弹窗。Linux 上给「自动安装」：从发行版仓库拉一个中文字体包，
   **首选真正的仿宋** ``fonts-cwtex-fs``，其次 AR PL UMing、Noto CJK、文泉驿；
3. 自动装不上（无网络 / 无管理员权限 / 没有已知包管理器）→ 退回提示，
   给出可直接复制的手装命令。

依赖方向：只用标准库 + `utils.fonts`，属 `utils` 最底层，任何层都能引用。
**刻意不依赖 Qt**：安装要跑漫长的子进程并sudo/pkexec 提权，把它做成纯函数，
命令行、自测、GUI 三条路才能共用同一份判断（ GUI 侧只负责套壳与流式日志）。

### `class FontPackage`

一个可安装的中文字体包。

- ``name``：包管理器里的包名；
- ``label``：给用户看的一行说明（为什么要装它）；
- ``families``：装完后得到的字体族名（`fc-list` 里显示的名字）。

### `class FontCheck`

体检结果。

- ``found``：本机是否有可用的中文字体；
- ``path``：命中的字体文件（``found`` 为假时是 ``None``）；
- ``source``：命中来源，``env``（``GUJI_CJK_FONT``）/ ``table``（内置候选表）
  / ``scan``（扫描字体目录）/ ``none``；
- ``platform``：``windows`` / ``macos`` / ``linux`` / 其它（``sys.platform``）。

### `class InstallResult`

安装尝试的结果。

``status`` 取值
- ``ok``：装上了，且重新体检确实能找到中文字体；
- ``network``：软件源不可达 / 下载失败 → 应提示用户手动安装；
- ``permission``：提权失败或用户取消 → 同上；
- ``unsupported``：非 Linux 或没有已知包管理器 → 同上；
- ``failed``：其它失败（``output`` 里留了日志尾部，供排查）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `ok() -> bool` | 是否成功装上并被系统识别。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `platform_name() -> str` | 把 ``sys.platform`` 归一成 ``windows`` / ``macos`` / ``linux`` 三类。 |
| `scan_font_dirs(limit: int=8) -> tuple[str, ...]` | 扫描常见字体目录里**看起来是中文**的字体文件（Linux 为主）。 |
| `check_cjk_font() -> FontCheck` | 体检本机有没有可用的中文字体（不弹任何 UI，纯判断）。 |
| `detect_package_manager() -> str \| None` | 返回可用的包管理器键名（``apt`` / ``dnf`` / ``yum`` / ``pacman`` / ``zypper``）。 |
| `install_plan(manager: str \| None=None) -> tuple[FontPackage, ...]` | 返回该平台的字体安装候选（顺序即优先级）；未知包管理器返回空元组。 |
| `available_packages(plan: tuple[FontPackage, ...], manager: str, timeout: float=10.0) -> tuple[FontPackage, ...]` | 筛掉仓库里**确实没有**的包，避免浪费一次提权。 |
| `repo_reachable(timeout: float=4.0) -> bool \| None` | 探测软件源是否可达。 |
| `classify_failure(returncode: int, output: str) -> str` | 把一次安装命令的失败归类成 ``network`` / ``permission`` / ``refresh`` / ``failed``。 |
| `install_cjk_fonts(packages: tuple[str, ...] \| None=None, manager: str \| None=None, probe_network: bool=True, timeout: float=900.0, on_line=None) -> InstallResult` | 从发行版仓库安装中文字体（Linux 专用，其它平台直接返回 ``unsupported``）。 |
| `manual_install_text(plan: tuple[FontPackage, ...] \| None=None) -> str` | 返回可直接照抄的手动安装说明（自动安装失败时给用户看）。 |

#### `scan_font_dirs(limit: int=8) -> tuple[str, ...]`

扫描常见字体目录里**看起来是中文**的字体文件（Linux 为主）。

为什么要扫：静态候选表只能覆盖"发行版把 Noto/文泉驿装在标准位置"这一种
情况。用户从 Windows 拷来的 ``simfang.ttf``、装到 ``~/.local/share/fonts``
的自定义字体都不在表里——不扫就会明明有字体却提示缺字体。

判定只按**文件名关键词**（见 ``_CJK_NAME_HINTS``）：读字体内部元数据要额外
依赖。这里是"决定要不要弹窗"的启发式，宁可宽松也不漏报。

#### `check_cjk_font() -> FontCheck`

体检本机有没有可用的中文字体（不弹任何 UI，纯判断）。

三级判定：``GUJI_CJK_FONT`` 环境变量 → 内置候选表 → 扫描字体目录。
任何一级命中即认为可用。

#### `available_packages(plan: tuple[FontPackage, ...], manager: str, timeout: float=10.0) -> tuple[FontPackage, ...]`

筛掉仓库里**确实没有**的包，避免浪费一次提权。

只有 apt 能廉价地先问一次（`apt-cache policy` 不需要 root）；dnf/pacman/
zypper 会自己刷新元数据，直接尝试即可。若一个都查不出来（索引为空的容器镜像
很常见），原样返回——交给 `install_cjk_fonts` 先刷新再重试，别在这里把路堵死。

#### `repo_reachable(timeout: float=4.0) -> bool | None`

探测软件源是否可达。

返回 ``True`` / ``False``；**判断不了**（非 Linux、认不出发行版）返回
``None``——此时不该拦人，直接尝试安装即可。

为什么先探一次：apt 的 DNS 失败要等 30 秒以上才超时，用户会以为卡死了；
主动探一下能在 4 秒内给出「连不上软件源」的明确结论。

#### `classify_failure(returncode: int, output: str) -> str`

把一次安装命令的失败归类成 ``network`` / ``permission`` / ``refresh`` / ``failed``。

``refresh`` 是一个特例：它不是真失败，而是「仓库索引过期，刷新一次就好了」，
调用方据此重试而不是直接劝退用户。

先判权限再判网络：polkit 撤销 / sudo 密码错误的输出最具体，
且 apt 在得不到写权限时会先报一堆无关的话，顺序反了会误归因。

#### `install_cjk_fonts(packages: tuple[str, ...] | None=None, manager: str | None=None, probe_network: bool=True, timeout: float=900.0, on_line=None) -> InstallResult`

从发行版仓库安装中文字体（Linux 专用，其它平台直接返回 ``unsupported``）。

流程：候选包 →（apt）筛掉仓库里没有的 → 探网络 → 提权 → 逐个安装；
中途遇到「索引过期」会先刷一次元数据再重试同一个包。任何一个包装上、
且重新体检能在系统里找到中文字体，即返回 ``ok``。

``packages`` 可用来收敛到指定包（自测 / 命令行）；省略则用 `install_plan`。

⚠️ 本函数**会阻塞并可能弹文件外的系统授权框**（pkexec/sudo），GUI 里必须
放进子线程，回调回控件要排队回主线程。

#### `manual_install_text(plan: tuple[FontPackage, ...] | None=None) -> str`

返回可直接照抄的手动安装说明（自动安装失败时给用户看）。

内容包含三条路：包管理器装、手动放字体文件到用户目录、用环境变量指定。
前两条按主次给出命令，最后一条是因为容器 / 精简镜像往往连 root 都没有，
``~/.local/share/fonts`` 是唯一不求人的路。

---

## `utils.fonts`

源码：[`utils/fonts.py`](../../utils/fonts.py)

中文字体探测与降级：候选表、优先级链、字形覆盖查询的唯一定义处。

为什么要抽这一层
----------------
PDF 的标题与页码（`utils.pdf_draw.register_fonts`）和检测框标注
（`utils.box_draw.find_cjk_font`）都要画中文，此前两处各自硬编码了四条
``C:\Windows\Fonts\*``。Windows 上一切正常；换到 Linux / macOS 时探测
全部落空 → PDF 里的中文退回 ``Helvetica``（方块或丢字）、框标注退回
ASCII 的 ``L`` / ``R`` / ``U``——**输出内容是错的却不报任何错**。

为什么不能"指定死一个字体"（本层存在的根本原因）
------------------------------------------------
古籍标题里常有**异体字 / 生僻字**：仿宋只覆盖 GB2312 与扩展 A，遇到
扩展 B（`U+20000` 起）的字就没有字形，fpdf 会静默画出空白（控制台只留一行
"missing the following glyphs"）。系统里并非没有这些字——Windows 自带
``simsunb.ttf``（宋体-ExtB）、``mingliub.ttc``——只是它们**不是仿宋**。

因此这里提供三件事：

1. **候选表**：跨平台的中文字体清单，带中文显示名与优先级分组
   （仿宋 → 宋体 → 微软雅黑 → 黑体 → 其它），供用户挑选；
2. **降级链**：把候选按优先级串成一条链，逐个字挑第一个"有这个字"的字体，
   生僻字因此自动落到 ExtB 补字字体上，仿宋该用的地方仍是仿宋；
3. **补字字体**（``fallback_only``）：只有扩展区生僻字的字体（宋体-ExtB 等）
   只补字、不做主字体——它连常用字都没有，选它当主字体整页都会空。

依赖方向：只 import 标准库，是 ``utils`` 的最底层（与 ``utils/units.py``
同级），任何层都可引用。字形查询按需 import ``fontTools``（缺失时退化为
"假定全部支持"，只是不再逐字降级，不会崩）。

设计取舍
--------
- **不做 fontconfig / ``fc-match`` 动态查询**：静态路径已覆盖主流发行版
  的默认字体，而 spawn 子进程会让打包产物和自测行为都变复杂。
- **留了环境变量逃生口 ``GUJI_CJK_FONT``**：精简镜像 / CI / AppImage 里常常
  没有系统 CJK 字体，指向随包自带的 .ttf / .ttc 即可，它**永远排在最前**。

### 模块常量

| 名称 | 值 |
| --- | --- |
| GUJI_FONT_ENV | `"GUJI_CJK_FONT"` |
| GROUP_FANGSONG | `0` |
| GROUP_SONG | `1` |
| GROUP_YAHEI | `2` |
| GROUP_HEI | `3` |
| GROUP_OTHER | `4` |
| GROUP_SUPPLEMENT | `9` |

### `class FontEntry`

一个可用的中文字体：显示名 + 文件路径 + 优先级组。

``fallback_only`` 为真的条目只用于补字（缺字时才用），不作为主字体、
也不出现在用户的选择列表里。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `exists() -> bool` | 字体文件是否真实存在（构造时不校验，用到才探测）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `known_entries() -> tuple[FontEntry, ...]` | 全部已知候选（按优先级），含不存在的。 |
| `available_entries(with_supplement: bool=True) -> tuple[FontEntry, ...]` | 系统里真实存在的候选，按优先级排序（仿宋 → 宋体 → …）。 |
| `selectable_entries() -> tuple[FontEntry, ...]` | 给用户挑的字体列表：不含"仅补字"字体，按优先级排序。 |
| `find_entry(value) -> FontEntry \| None` | 按显示名 / 文件路径 / 文件名反查条目（用户配置回填用）。 |
| `resolve_chain(preferred=None) -> list[FontEntry]` | 按优先级串出降级链：首选字体在前，补字字体垫底。 |
| `glyphs(entry: FontEntry) -> frozenset \| None` | 该字体覆盖的码位集合；解析失败或没有 fontTools 时返回 None。 |
| `supports(entry: FontEntry, char: str) -> bool` | 该字体是否有这个字符的字形（读不出 cmap 时按"有"处理）。 |
| `pick_font(chain, char: str) -> FontEntry \| None` | 从降级链里挑第一个有这个字的字体；都没有则返回链首。 |
| `cjk_font_paths() -> tuple` | 中文字体文件候选路径（按优先级）。返回的可能全都不存在。 |
| `first_existing_cjk_font() -> str \| None` | 返回第一个真实存在的中文字体文件路径；全部缺失返回 None。 |
| `cjk_font_families() -> tuple` | 按当前平台返回中文字体族名（按优先级），供 Qt 侧挑**界面**文字。 |
| `content_font_families() -> tuple` | 第四步 PDF 内容（标题 / 页码）的字体族名候选：仿宋（衬线）优先。 |

#### `known_entries() -> tuple[FontEntry, ...]`

全部已知候选（按优先级），含不存在的。

``GUJI_CJK_FONT`` 指定的文件排在最前且只出现一次——它是用户/CI 的
显式指定，优先级高于"仿宋优先"。

#### `available_entries(with_supplement: bool=True) -> tuple[FontEntry, ...]`

系统里真实存在的候选，按优先级排序（仿宋 → 宋体 → …）。

``with_supplement=False`` 时不含"仅补字"字体——那种字体不能当主字体。

⚠️ 排序**只按组**、组内保持候选表里的书写顺序（Python 的 sort 是稳定的）：
早先按 display 排序，结果"华文中宋"跑到"宋体"前面、"华文彩云"跑到
"楷体"前面——缺字降级会先落到装饰字体上，视觉上很突兀。

#### `find_entry(value) -> FontEntry | None`

按显示名 / 文件路径 / 文件名反查条目（用户配置回填用）。

找不到返回 None——用户的机器上可能没有配置里记的那个字体（换机器、
卸载字体），此时应当回落到自动选择而不是报错。

#### `resolve_chain(preferred=None) -> list[FontEntry]`

按优先级串出降级链：首选字体在前，补字字体垫底。

``preferred`` 可以是显示名 / 路径 / 文件名（用户选择或配置里的值）；
找不到就忽略，链条从"仿宋优先"的自动顺序开始——**不会因为配置里记了
一个本机没有的字体就整条链失效**。

#### `glyphs(entry: FontEntry) -> frozenset | None`

该字体覆盖的码位集合；解析失败或没有 fontTools 时返回 None。

None 表示"不知道"，调用方应按"支持"处理（乐观）——宁可画出空白，
也不要因为读不出 cmap 就把整段文字降级成另一种字体。

#### `pick_font(chain, char: str) -> FontEntry | None`

从降级链里挑第一个有这个字的字体；都没有则返回链首。

返回链首（而非 None）是刻意的：此时无论选谁都画不出这个字，但至少
字体是确定的（不会因为返回 None 让调用方崩）。

---

## `utils.help`

源码：[`utils/help.py`](../../utils/help.py)

帮助与手册加载模块。

实现 man 风格帮助：从 `docs/functions/<command>.md` 加载 Markdown 文档，
轻量转换为终端可读纯文本后，通过 less/more 分页显示。

文档来源单一：`docs/functions/` 下的 .md 文件即为帮册内容，无需维护额外 .txt 副本。

支持的帮助主题:
    guji help                # 显示命令总览
    guji help extract        # 查看 extract 命令手册
    guji help crop           # 查看 crop 命令手册
    guji help rembg          # 查看 rembg 命令手册
    guji help cropremove     # 查看 cropremove 命令手册
    guji help overview       # 查看功能模块概览

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `markdown_to_text(md: str) -> str` | 将 Markdown 轻量转为终端可读纯文本。 |
| `print_quick_help()` | 打印内置的快速帮助信息（命令总览）。 |
| `print_version()` | 打印版本信息 |
| `get_help_text(command=None) -> str` | 获取帮助文本。 |
| `show_help_page(command=None)` | 分页显示帮助页面（尝试使用 less/more，无分页器则直接打印）。 |
| `show_command_help(command=None)` | 别名：显示指定命令的帮助页面。 |
| `process_help_command(command: str, topic: str \| None=None)` | 处理 CLI 层传来的 help/version 命令并在需要时退出进程。 |

#### `markdown_to_text(md: str) -> str`

将 Markdown 轻量转为终端可读纯文本。

转换规则:
- 代码围栏 (``` ```python) → 移除围栏行，保留代码内容并缩进；
- 标题 (# / ## / ###) → 移除 # 标记，一级标题加 === 下划线，二级加 --- 下划线；
- 粗体 **text** → text；
- 行内代码 `text` → text；
- 链接 [text]\(url) → text（不含 URL）；
- 表格、列表、流程图等保留原样（等宽字体下可读）。

#### `get_help_text(command=None) -> str`

获取帮助文本。

优先级:
1. `docs/functions/<command>.md` — Markdown 文档（转为纯文本）；
2. `docs/man/guji-<command>.txt` — man 风格文本（兼容旧文件）；
3. 内置快速帮助。

参数:
    command: 命令名（extract/crop/rembg/cropremove/overview），None 表示总览。

返回:
    帮助文本字符串。

#### `process_help_command(command: str, topic: str | None=None)`

处理 CLI 层传来的 help/version 命令并在需要时退出进程。

参数:
    command: argparse 解析出的子命令名。特殊值:
        None    — 未指定子命令，显示总览
        'help'  — help 子命令，显示 topic 指定的手册
        'version' — 显示版本
        '-h'/'--help' — 显示总览
    topic: 当 command='help' 时，要查看的命令名（如 'extract'）。

---

## `utils.image_io`

源码：[`utils/image_io.py`](../../utils/image_io.py)

OpenCV 图片读写的路径安全封装。

``cv2.imread`` / ``cv2.imwrite`` 在 Windows 上走的是 ANSI 文件接口，
路径含中文（古籍文件名基本都是中文）时会**静默返回 None / False**，
表现为"无法读取图片"或输出为空。这里统一改为
``np.fromfile`` + ``cv2.imdecode`` 的字节流方式，绕开编码问题。

cv2 / numpy 体积大且加载慢，故在函数内延迟导入——GUI 主进程只是
偶尔需要读一张图，不应该为此付出启动时间的代价。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `imread(path, flags=None)` | 读取图片（支持中文等非 ASCII 路径）。 |
| `imwrite(path, image) -> bool` | 写出图片（支持中文等非 ASCII 路径），成功返回 True。 |

#### `imread(path, flags=None)`

读取图片（支持中文等非 ASCII 路径）。

参数:
    path: 图片路径（str / Path）。
    flags: cv2.IMREAD_* 标志，默认 IMREAD_COLOR。

返回:
    numpy 数组；文件不存在或无法解码时返回 None。

#### `imwrite(path, image) -> bool`

写出图片（支持中文等非 ASCII 路径），成功返回 True。

编码格式由扩展名决定，无法识别时回退 PNG。

---

## `utils.image_utils`

源码：[`utils/image_utils.py`](../../utils/image_utils.py)

图像处理核心工具：Otsu 阈值计算、红色印章提取、区域/整图去底、border 参数解析。

此模块是去底色（rembg / cropremove）功能的核心算法层，提供以下能力：

1. **阈值计算** (`calculate_auto_threshold`)
   手写实现的大津法（Otsu），遍历 0~255 所有可能阈值，找到使前景/背景类间方差最大的阈值。

2. **红色印章提取** (`extract_red_seal`)
   基于 HSV 色域双区间匹配红色像素（H∈[0,10]∪[162,180]），经形态学清理和连通域过滤后，
   返回红色掩码和是否存在"合格印章"的标志。印章合格性由面积、纵横比、填充率三个指标判定。

3. **区域/整图去底** (`apply_otsu_to_region` / `apply_otsu_whole`)
   对给定阈值将灰度图分为文本（< threshold）和背景（≥ threshold）两类，生成白底黑字输出。
   支持 3 种输出类型：二值图(type=1)、1bit 单色位图(type=2)、灰度图(type=3)。
   当启用 seal_color 且存在印章时，输出 RGB 彩色图，保留印章原色。

4. **border 参数解析** (`parse_border` / `parse_border_mm`)
   将 CSS 风格的 1~4 值边距写法展开为 [top, right, bottom, left] 四元组。
   `parse_border_mm` 额外按 DPI 将毫米转换为像素。

### 模块常量

| 名称 | 值 |
| --- | --- |
| REMBG_DEFAULT_OFFSET | `0` |
| REMBG_DEFAULT_TYPE | `1` |
| REMBG_DEFAULT_ENABLE_SEAL | `False` |
| REMBG_DEFAULT_SEAL_COLOR | `False` |
| REMBG_DEFAULT_SEAL_AREA | `80` |
| REMBG_DEFAULT_SEAL_MIN_SAT | `50` |
| REMBG_DEFAULT_BLUR | `0` |
| REMBG_DEFAULT_FEATHER | `0` |
| REMBG_DEFAULT_SAMPLE | `1` |
| REMBG_SAMPLE_MAX | `4` |
| REMBG_BLUR_MAX | `10` |
| REMBG_FEATHER_MAX | `10` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `otsu_threshold_from_hist(hist: np.ndarray, total: int) -> int` | 从**直方图**算 Otsu 阈值（``calculate_auto_threshold`` 的内核）。 |
| `calculate_auto_threshold(pixels: np.ndarray) -> int` | 大津法（Otsu）计算最佳阈值。 |
| `extract_red_seal(rgb_img: np.ndarray, min_seal_area: int, min_saturation: int) -> Tuple[np.ndarray, bool]` | 从 RGB 图像中提取红色印章掩码。 |
| `apply_otsu_to_region(img_rgb: np.ndarray, gray: np.ndarray, roi_box: tuple, threshold: int, enable_seal: bool, seal_color: bool, red_mask: Optional[np.ndarray], img_type: int=1) -> np.ndarray` | 对图像中指定矩形区域执行去底色处理，返回 ROI 大小的结果数组。 |
| `apply_otsu_whole(img_rgb: np.ndarray, gray: np.ndarray, threshold: int, red_mask: Optional[np.ndarray], seal_color: bool, img_type: int=1) -> np.ndarray` | 对整张图执行去底色处理，返回与输入同尺寸的结果数组。 |
| `preprocess_gray(gray: np.ndarray, blur: int=REMBG_DEFAULT_BLUR) -> np.ndarray` | 阈值算法之前的**可选灰度预处理**：只有一项去噪高斯模糊。 |
| `rembg_page(img_rgb: np.ndarray, gray: np.ndarray, *, algorithm: str=REMBG_DEFAULT_ALGORITHM, offset: int=REMBG_DEFAULT_OFFSET, window: int=REMBG_DEFAULT_WINDOW, k: float=REMBG_DEFAULT_K, threshold: Optional[int]=None, img_type: int=REMBG_DEFAULT_TYPE, enable_seal: bool=REMBG_DEFAULT_ENABLE_SEAL, seal_color: bool=REMBG_DEFAULT_SEAL_COLOR, seal_area: int=REMBG_DEFAULT_SEAL_AREA, seal_min_sat: int=REMBG_DEFAULT_SEAL_MIN_SAT, blur: int=REMBG_DEFAULT_BLUR, feather: int=REMBG_DEFAULT_FEATHER, sampling: int=REMBG_DEFAULT_SAMPLE) -> np.ndarray` | 整页去底色的**唯一实现**：算法算掩码 → 统一收尾。 |
| `parse_border(border_value) -> Optional[List[int]]` | 解析 border 参数（像素单位），支持 CSS 风格 1~4 值写法。 |
| `parse_border_mm(border_value, dpi: int=300) -> Optional[List[int]]` | 解析 border 参数（毫米单位），按 DPI 转换为像素。 |

#### `otsu_threshold_from_hist(hist: np.ndarray, total: int) -> int`

从**直方图**算 Otsu 阈值（``calculate_auto_threshold`` 的内核）。

单独抽出来是为了让「同页左右裁图合并计算阈值」可以直接把多张图的
非白像素直方图相加，而不必先把像素拼成一个大数组（省一份整页内存）。

参数:
    hist: 长度 256 的计数直方图（``np.bincount``/``np.histogram`` 均可）。
    total: 直方图覆盖的像素总数。

返回:
    0~255 范围内的整数阈值（与逐像素版本逐位一致）。

#### `calculate_auto_threshold(pixels: np.ndarray) -> int`

大津法（Otsu）计算最佳阈值。

算法原理：遍历所有可能阈值 t (0~255)，将像素分为前景(≤t)和背景(>t)两类，
计算类间方差 σ² = w_b·w_f·(m_b - m_f)²，使 σ² 最大的 t 即为最佳阈值。

参数:
    pixels: 一维 uint8 像素数组（通常为非白像素子集）。

返回:
    0~255 范围内的整数阈值。

实现细节:
- 使用直方图代替逐像素遍历，复杂度 O(256) 而非 O(N)；
- sum_total 预算所有像素值之和，避免重复求和；
- 当前景或背景像素数为 0 时跳过该阈值。

#### `extract_red_seal(rgb_img: np.ndarray, min_seal_area: int, min_saturation: int) -> Tuple[np.ndarray, bool]`

从 RGB 图像中提取红色印章掩码。

算法流程:
1. RGB → HSV 色域转换；
2. 双区间 inRange 匹配红色像素（HSV 中红色分布在色环两端）；
3. 形态学开运算去孤立噪点，膨胀修补断裂；
4. findContours 提取连通域，逐个做面积/纵横比/填充率过滤；
5. 分离出 red_mask（所有红色像素）和 valid_seal_mask（仅合格印章）。

参数:
    rgb_img: RGB 格式图像数组 (H, W, 3)。
    min_seal_area: 印章最小连通域像素面积，低于此值的红色区域不视为印章。
    min_saturation: HSV 中 S 通道下限，过滤浅红色噪声（默认 50）。

返回:
    (red_mask, has_valid_seal):
    - red_mask: bool 数组 (H, W)，True = 红色像素（用于去底时排除）；
    - has_valid_seal: bool，是否存在合格印章（用于决定是否输出彩色图）。

#### `apply_otsu_to_region(img_rgb: np.ndarray, gray: np.ndarray, roi_box: tuple, threshold: int, enable_seal: bool, seal_color: bool, red_mask: Optional[np.ndarray], img_type: int=1) -> np.ndarray`

对图像中指定矩形区域执行去底色处理，返回 ROI 大小的结果数组。

参数:
    img_rgb: 全图 RGB 数组 (H, W, 3)。
    gray: 全图灰度数组 (H, W)。
    roi_box: (x1, y1, x2, y2) 区域坐标。
    threshold: 二值化阈值（由 calculate_auto_threshold 计算）。
    enable_seal: 是否启用了印章检测（影响 red_mask 的使用）。
    seal_color: 是否要求彩色印章输出。
    red_mask: 全图红色印章掩码（None 表示未检测印章）。
    img_type: 输出类型 1=二值 / 2=1bit / 3=灰度。

返回:
    ROI 大小的数组：
    - seal_color 模式且存在印章 → (h, w, 3) RGB，白底 + 红色印章原色 + 黑色文字；
    - 其他 → (h, w) 单通道，type=3 保留原灰度值，type=1/2 文字为 0（黑）背景为 255（白）。

#### `apply_otsu_whole(img_rgb: np.ndarray, gray: np.ndarray, threshold: int, red_mask: Optional[np.ndarray], seal_color: bool, img_type: int=1) -> np.ndarray`

对整张图执行去底色处理，返回与输入同尺寸的结果数组。

与 `apply_otsu_to_region` 逻辑一致，但作用于整图而非局部 ROI，
用于未检测到版框时的 fallback 路径（整图 Otsu）。

参数:
    img_rgb: RGB 图像数组 (H, W, 3)。
    gray: 灰度数组 (H, W)。
    threshold: 二值化阈值。
    red_mask: 红色印章掩码（None = 无印章）。
    seal_color: 是否输出彩色印章。
    img_type: 1=二值 / 2=1bit / 3=灰度。

返回:
    (H, W, 3) 彩色 或 (H, W) 单通道数组。

#### `preprocess_gray(gray: np.ndarray, blur: int=REMBG_DEFAULT_BLUR) -> np.ndarray`

阈值算法之前的**可选灰度预处理**：只有一项去噪高斯模糊。

只处理灰度数组（阈值算法唯一的输入），**不碰原图 RGB**——印章检测与
彩色印章输出读的是 RGB，模糊它会软化印章边缘；而且单通道的成本只有
三通道的三分之一。

⚠️ 这里曾有一个 ``sharpen``（反锐化掩模强度）参数，2026-12-01 删除，
**不要加回来**：去底的产物像素只有 0/255（``type=3`` 取原灰度、印章彩色
取原 RGB），锐化后的细节从不落地，它唯一能留下的是"把掩码边界向外推"——
也就是笔画变粗 + 污渍/纸纹被放大（旧纸带水渍的合成页实测：``sharpen=100``
水渍误判 4751→17502，``200`` → 24728；干净页则几乎无变化），还要额外付
一张全页高斯 + 一次加权（22MP 约 31ms/页）。要"字更实"请调 ``offset``
或换局部算法，这两个只改掩码、不引入 halo。

参数:
    gray: (H, W) uint8 灰度数组。
    blur: 高斯模糊半径（像素，0 = 关闭）。

返回:
    与 ``gray`` 同尺寸的 uint8 数组；关闭时**原样返回**（不复制、不做任何
    计算），历史任务的产物因此逐像素不变。

#### `rembg_page(img_rgb: np.ndarray, gray: np.ndarray, *, algorithm: str=REMBG_DEFAULT_ALGORITHM, offset: int=REMBG_DEFAULT_OFFSET, window: int=REMBG_DEFAULT_WINDOW, k: float=REMBG_DEFAULT_K, threshold: Optional[int]=None, img_type: int=REMBG_DEFAULT_TYPE, enable_seal: bool=REMBG_DEFAULT_ENABLE_SEAL, seal_color: bool=REMBG_DEFAULT_SEAL_COLOR, seal_area: int=REMBG_DEFAULT_SEAL_AREA, seal_min_sat: int=REMBG_DEFAULT_SEAL_MIN_SAT, blur: int=REMBG_DEFAULT_BLUR, feather: int=REMBG_DEFAULT_FEATHER, sampling: int=REMBG_DEFAULT_SAMPLE) -> np.ndarray`

整页去底色的**唯一实现**：算法算掩码 → 统一收尾。

CLI（``functions.rembg``）、桌面端第三步的全量执行与「实时预览」都调这里，
保证界面所见与最终产物逐像素一致——两处各写一份组装逻辑迟早会漂移。

参数:
    img_rgb / gray: RGB 数组与灰度数组（同尺寸，H×W）。
    algorithm: 阈值算法 key（见 ``utils.rembg_algorithms.ALGORITHMS``）；
        默认 ``otsu``，与历史产物逐像素一致。
    offset: 阈值偏移（-100~100）。正数阈值更高 → 文字更粗更深；
        **只对全局算法生效**，局部算法是逐像素阈值，忽略 offset。
    window / k: 局部算法的窗口边长与灵敏度；全局算法忽略。
    threshold: 预计算的全局阈值（同页左右裁图共享时由调用方传入）；
        为 ``None`` 时按本图自行计算。局部算法忽略该参数。
    img_type: 1=二值 / 2=1bit / 3=灰度（1bit 的转换由保存方负责）。
    enable_seal / seal_color / seal_area / seal_min_sat: 印章相关参数。
    blur: 阈值前的可选去噪模糊（半径像素，0 = 关闭）。只作用于**判定
        掩码**用的灰度图；``img_type=3`` 的文字灰度仍取原图，不改明暗。
    feather: 最后一步的可选羽化（半径像素，0 = 关闭），本质是抗锯齿：
        把二值掩码模糊成软 alpha（σ = 半径/3，边界过渡带约 ±半径 px）
        后按 alpha 混合到白底——只有掩码边界一圈出现中间灰阶，笔画内部
        与背景保持原样（1bit 存盘时会被重新二值化，羽化在 1bit 上等于
        白做）。1 ≈ 经典抗锯齿，越大边界越柔。
    sampling: **取样倍数**（1~4，默认 1 = 不取样）。N>=2 时把 img_rgb /
        gray 先插值放大到 N·w×N·h（INTER_CUBIC）再做阈值/掩码计算——
        掩码判定落在原像素的 N² 个子采样点上，细节保留更多、抗锯齿更强；
        最后把输出缩回原尺寸 w×h（INTER_AREA，等效超采样：二值掩码边界
        得到抗锯齿灰阶）。倍数越大抗锯齿能力越强、速度越慢、产物体积越大。
        ⚠️ 像素计参同步缩放以保持**物理语义**不变：window/blur/feather
        ×N（覆盖同样的物理范围）、seal_area ×N²（同样的物理面积）——
        否则"window=25"在 N 倍图上只盖住原图 1/N 的范围。

返回:
    与**输入**同尺寸的去底结果数组：(H, W, 3) 彩色（保留印章原色）
    或 (H, W) 单通道——sampling>1 时内部按 N 倍计算、出口缩回 H×W。

#### `parse_border(border_value) -> Optional[List[int]]`

解析 border 参数（像素单位），支持 CSS 风格 1~4 值写法。

写法规则（与 CSS margin 一致）:
- 单值 30       → [30, 30, 30, 30]  (上右下左)
- 两值 20,30    → [20, 30, 20, 30]  (上下, 左右)
- 三值 20,30,25 → [20, 30, 25, 30]  (上, 左右, 下)
- 四值 10,20,30,40 → [10, 20, 30, 40]  (上, 右, 下, 左)

参数:
    border_value: None / int / 逗号分隔字符串。

返回:
    [top, right, bottom, left] 像素列表，或 None。

#### `parse_border_mm(border_value, dpi: int=300) -> Optional[List[int]]`

解析 border 参数（毫米单位），按 DPI 转换为像素。

实现已迁移到 `utils.box_geometry.parse_border_mm`（无重依赖，GUI 共用），
此处保留 re-export 以兼容 `utils.parse_border_mm` 的延迟加载入口。

---

## `utils.margin_utils`

源码：[`utils/margin_utils.py`](../../utils/margin_utils.py)

File: utils/margin_utils.py
边距（margin）标准化：CSS 简写 → [上, 右, 下, 左]。

放在 utils 层（最低层）以便 core 与 functions 双方复用而不产生循环依赖：
    utils  ←  core  ←  functions / cli / desktop

支持（与 CSS margin 简写一致）:
    - 单值 "20"        → [20, 20, 20, 20]   （四边相等）
    - 两值 "20,30"     → [20, 30, 20, 30]   （上下, 左右）
    - 三值 "20,30,25"  → [20, 30, 25, 30]   （上, 左右, 下）
    - 四值 "20,30,25,35" → 原样              （上, 右, 下, 左）

本模块统一了原先散落在三处的实现（core.command_spec.normalize_margin、
utils.pdf_utils.parse_margins（已废弃）、desktop 面板 parse_margin4），消除了
「三值在 A 处补成四值、在 B 处静默丢弃、在 C 处报错」的行为分叉。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `normalize_margin(value: Any, default: Optional[List[float]]=None) -> Optional[List[float]]` | 把 CSS 风格的 margin 简写标准化为 [上, 右, 下, 左] 四元素列表。 |
| `format_margin(value: Any) -> str` | [上,右,下,左] → 最简 CSS 简写文本（与 normalize_margin 互逆）。 |

#### `normalize_margin(value: Any, default: Optional[List[float]]=None) -> Optional[List[float]]`

把 CSS 风格的 margin 简写标准化为 [上, 右, 下, 左] 四元素列表。

参数:
    value: 待解析值，支持字符串 / 列表 / 元组 / 数字 / None。
    default: 值为空或非法时返回的兜底值（默认 None）。

返回:
    四元素浮点列表，或 default。

#### `format_margin(value: Any) -> str`

[上,右,下,左] → 最简 CSS 简写文本（与 normalize_margin 互逆）。

四边相等 → 单值；上下/左右分别相等 → 两值；否则四值。
空值返回空字符串。

---

## `utils.page_layout.constants`

源码：[`utils/page_layout/constants.py`](../../utils/page_layout/constants.py)

print 页面排版的常量：留白修正量、页码样式、纸张表、竖排比例。

### 模块常量

| 名称 | 值 |
| --- | --- |
| TEXT_MARGIN_MM | `0.0` |
| TEXT_INSET_MM | `0.0` |
| TEXT_SIDE_OFFSET_MM | `0.0` |
| DEFAULT_PAGE_NUMBER_FORMAT | `"chinese"` |
| DEFAULT_PAGE_NUMBER_PREFIX | `"第"` |
| DEFAULT_PAGE_NUMBER_SUFFIX | `"頁"` |
| LATIN_ADVANCE_RATIO | `0.55` |
| DEFAULT_ASCENT_RATIO | `0.86` |
| DEFAULT_DESCENT_RATIO | `0.14` |

---

## `utils.page_layout.nodes`

源码：[`utils/page_layout/nodes.py`](../../utils/page_layout/nodes.py)

页名解析、标题切换节点与逐页左右侧。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `image_name_parts(path) -> Tuple[Optional[int], Optional[str]]` | 解析数字页名，返回 (页名数字, side)；side 可能为空。 |
| `resolve_title_nodes(image_files: Sequence, title_switch_nodes: Sequence) -> List[Tuple[int, Tuple[str, str]]]` | 把配置里的 [页名, 标题, side] 解析为「图片下标 → (标题, 侧别)」。 |
| `sides_for_pages(total: int, sorted_nodes: Sequence, page_number_start_page: int) -> List[str]` | 逐页给出标题/页码所在侧（left / right）。 |

#### `resolve_title_nodes(image_files: Sequence, title_switch_nodes: Sequence) -> List[Tuple[int, Tuple[str, str]]]`

把配置里的 [页名, 标题, side] 解析为「图片下标 → (标题, 侧别)」。

``页名`` 是**原始页码**（如 ``5`` / ``5-r``），不是列表下标——用户填
「15」想的是原书第 15 页，即使该页被拖到别处，标题切换仍要跟着它。

#### `sides_for_pages(total: int, sorted_nodes: Sequence, page_number_start_page: int) -> List[str]`

逐页给出标题/页码所在侧（left / right）。

从起始标注页（或最近的章节节点）开始按图片序号交替左右。

---

## `utils.page_layout.paper`

源码：[`utils/page_layout/paper.py`](../../utils/page_layout/paper.py)

纸张尺寸解析。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `paper_size_mm(paper_size: str) -> Tuple[float, float]` | 纸张名 → (短边, 长边) 毫米；非法纸张抛 ValueError。 |
| `print_page_size_mm(paper_size: str, orientation: str) -> Tuple[float, float]` | 纸张 + 方向 → (页宽, 页高) 毫米。 |

#### `print_page_size_mm(paper_size: str, orientation: str) -> Tuple[float, float]`

纸张 + 方向 → (页宽, 页高) 毫米。

方向同时接受 fpdf 的 "P"/"L" 与 CLI/GUI 的 "portrait"/"landscape"：
`functions/print.py` 在 execute() 里把后者映射成了前者再传给排版，
两条路径都要能对上。

---

## `utils.page_layout.plan`

源码：[`utils/page_layout/plan.py`](../../utils/page_layout/plan.py)

单页排版几何：边距、标题/页码落点与整页计划。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `text_insets(value: Any) -> Optional[List[float]]` | 标题/页码的「距页边」设置 → [上, 右, 下, 左]（mm）。 |
| `plan_print_page(image_size_px: Tuple[float, float], args: dict, page_index: int, total: int, sides: Optional[Sequence[str]]=None, sorted_nodes: Optional[Sequence]=None, image_name: Optional[str]=None, image_rect: Optional[Sequence[float]]=None) -> PrintPagePlan` | 单页排版几何。 |

#### `text_insets(value: Any) -> Optional[List[float]]`

标题/页码的「距页边」设置 → [上, 右, 下, 左]（mm）。

与 `page_margins` 同款 CSS 简写（1/2/3/4 值）。**空值返回 None**，
表示"沿用由 page_margins 推导的旧行为"——老任务（没有这两个键）
的输出必须一个像素都不变，所以这里绝不能回落到某个默认数字。

非法输入也返回 None（宽松）：校验归入口层
（`core.command_spec` / GUI 表单），库层不替调用方做决定。

#### `plan_print_page(image_size_px: Tuple[float, float], args: dict, page_index: int, total: int, sides: Optional[Sequence[str]]=None, sorted_nodes: Optional[Sequence]=None, image_name: Optional[str]=None, image_rect: Optional[Sequence[float]]=None) -> PrintPagePlan`

单页排版几何。

参数:
    image_size_px: 图片原始像素 (w, h)。
    args: print 参数（CLI 的 command_args 或 GUI 面板 get_args()）。
    page_index: **0-based** 图片下标。
    total: 图片总数（页码结束页缺省时用）。
    sides: 逐页左右侧（由 `sides_for_pages` 预计算）；不传则临时算。
    sorted_nodes: 章节节点（`resolve_title_nodes` 结果）；不传则临时算。
    image_name: 当前图片文件名（stem 即可），用于 ``skip_pages``
        按页名回查；不传则只能按序号匹配。

---

## `utils.page_layout.rotation`

源码：[`utils/page_layout/rotation.py`](../../utils/page_layout/rotation.py)

逐页旋转角归一与外接框计算（预览 / 版面编辑 / 单页导出 / PDF 共用）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `normalize_page_rotation(value) -> float` | 逐页图片旋转角归一为 **(-180, 180]** 的浮点角度（顺时针为正）。 |
| `rotated_bbox_size(width: float, height: float, degrees) -> Tuple[float, float]` | ``width × height`` 的矩形绕中心顺时针转 ``degrees`` 后的**外接框**尺寸。 |
| `fit_rotated_rect(rect: Sequence[float], image_size: Sequence[float], degrees) -> List[float]` | 把旋转后的图**等比**放进 ``rect`` 并居中，返回它在页面上的外接框。 |

#### `normalize_page_rotation(value) -> float`

逐页图片旋转角归一为 **(-180, 180]** 的浮点角度（顺时针为正）。

版面编辑器的旋转钮可以拖任意角度（与「图片拼版」同一款组件），不再限定
90° 步进；这里只负责把任意输入收敛到同一区间。「预览 / 版面编辑 / 单页
导出 / 生成 PDF」四条链路共用这一个口径：谁都不许自己取整，否则同一份
``print.json`` 在四处转出四个方向。

#### `rotated_bbox_size(width: float, height: float, degrees) -> Tuple[float, float]`

``width × height`` 的矩形绕中心顺时针转 ``degrees`` 后的**外接框**尺寸。

旋转后的图片按外接框占位（PDF ``pdf.image`` 也只能给轴对齐的 w/h），
预览 / 画布 / 成品都拿这个函数算，三者才会得出同一个框。

#### `fit_rotated_rect(rect: Sequence[float], image_size: Sequence[float], degrees) -> List[float]`

把旋转后的图**等比**放进 ``rect`` 并居中，返回它在页面上的外接框。

``rect`` 是用户在版面编辑器里拖出来的图片槽（页面 mm；画布以像素为
单位调用，单位无关）。旋转不改变这个槽，图片按旋转后的外接框等比缩放
后**完整地**放进去——不裁剪、不拉伸，所以预览与 PDF 的落点一致。

---

## `utils.page_layout.spec`

源码：[`utils/page_layout/spec.py`](../../utils/page_layout/spec.py)

单页排版的几何数据结构：文字规格与整页计划。

### `class PrintTextSpec`

一段要画到页面上的文字（标题或页码）。

属性:
    text: 文本内容。
    x_mm: 落点横坐标（竖排为整列的 x）。
    y_start_mm: 起始纵坐标（竖排为**首字**的基线附近）。
    char_h_mm: 单字高度（竖排据此逐字下移）。
    vertical: 是否竖排。
    font_size_pt: 字号（pt，仅用于渲染端换算）。
    color: (r, g, b)。
    direction: 逐字排布方向，"up" 表示 y **递增**（自页顶向下
        排列），与 ``utils.pdf_draw.draw_vertical_text`` 同名参数一致。
    ⚠️ `vertical=True` 时文本按 `vertical_runs` 分段：宽字符（汉字等）
        各自占一格，ASCII（拉丁字母/数字/半角符号）连成一段**整体旋转
        90°**（`Happiness` 不会拆成九个字母格）。
    baseline_mm: 横排时的基线 y（竖排逐字用 y_start_mm，忽略本值）。
    font: 字体指定值（显示名 / 文件路径 / 文件名）；None = 自动
        （仿宋优先）。只用于**选字体**，不参与几何计算——渲染端据此
        挑字体，PDF 端还要按字形降级（见 `utils.pdf_draw.FontChain`）。

### `class PrintPagePlan`

单页排版的完整几何。

属性:
    page_w_mm / page_h_mm: 纸张尺寸（已按方向交换）。
    image: (x, y, w, h) 毫米，图片在页面上的落点与显示尺寸。
    title / page_number: 文字规格，未开启时为 None。
    side: 本页标题/页码所在侧（"left" / "right"）。
    skipped: 本页命中 skip_pages（生成 PDF 时整页不输出，预览留空）。
    text_reserve_mm: 图片左右两侧的固定留白（mm）——**恒为
        `TEXT_MARGIN_MM`**：「距页边」现在只决定文字画在哪儿，
        不再反过来收窄图片（见模块 docstring 的说明）。

---

## `utils.page_layout.vertical`

源码：[`utils/page_layout/vertical.py`](../../utils/page_layout/vertical.py)

竖排文字的分段与占位规则（fpdf 与 Qt 预览共用的唯一实现）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `is_rotated_char(ch: str) -> bool` | 该字符是否属于"整段旋转 90°"的拉丁/半角段。 |
| `rotated_run_offset_mm(ascent_mm: float, descent_mm: float) -> Tuple[float, float]` | 竖排里"整段旋转 90°"的拉丁段：绘制点相对列基线的偏移 (dx, dy)。 |
| `vertical_runs(text: str) -> List[Tuple[str, bool]]` | 竖排文本 → [(片段, 是否旋转 90°)]，相邻同类字符合并成一段。 |
| `vertical_advance_mm(chunk: str, char_h_mm: float, rotated: bool) -> float` | 一段竖排片段在竖直方向上占的高度（mm）——**估算值**。 |
| `vertical_chunk_advance_mm(chunk: str, char_h_mm: float, rotated: bool, latin_width_mm=None) -> float` | 绘制端一段竖排片段的实际步进（mm）——`draw_vertical_text`（fpdf） |
| `vertical_extent_mm(text: str, char_h_mm: float) -> float` | 整串竖排文本的高度（mm）。 |
| `text_block_width_mm(text: str, char_h_mm: float, vertical: bool) -> float` | 一段文字的**横向宽度**（mm）——即它从落点 x 向右占多宽。 |

#### `rotated_run_offset_mm(ascent_mm: float, descent_mm: float) -> Tuple[float, float]`

竖排里"整段旋转 90°"的拉丁段：绘制点相对列基线的偏移 (dx, dy)。

为什么必须偏移
------------
宽字符（汉字）的落点是**基线**，字形以基线为底向上长（上方 ascent、
下方 descent，两者之和 = 一个字高）；而旋转段的绘制点是**串首**，字形
从那里沿列方向**向下**排，横向只占 ascent + descent。两者共用同一个
落点 y 时：旋转段**之前**会空出约一个 ascent（与前一汉字之间出现近一
个字高的缝），**之后**又会因没留出 descent 而压住下一个汉字。
补偿：横向 +descent（旋转后 descender 本落在列左，右移后列才对得上）、
纵向 -ascent（串首上提一个 ascent）。预览（QPainter）与成品（fpdf）都
按这份偏移落笔，混排标题才是一列连续的竖排。

#### `vertical_runs(text: str) -> List[Tuple[str, bool]]`

竖排文本 → [(片段, 是否旋转 90°)]，相邻同类字符合并成一段。

``"呵呵Happiness"`` → ``[("呵呵", False), ("Happiness", True)]``：
汉字各自占一格，英文整段旋转。绘制端（fpdf / QPainter）按这个分段渲染，
所以两边的断段规则**只在这里定义一次**。

#### `vertical_advance_mm(chunk: str, char_h_mm: float, rotated: bool) -> float`

一段竖排片段在竖直方向上占的高度（mm）——**估算值**。

⚠️ 只用于排版占位（`vertical_extent_mm` → 标题/页码落点）。绘制时的
逐段步进请用 ``vertical_chunk_advance_mm`` 并传渲染端的实测宽度。

#### `vertical_chunk_advance_mm(chunk: str, char_h_mm: float, rotated: bool, latin_width_mm=None) -> float`

绘制端一段竖排片段的实际步进（mm）——`draw_vertical_text`（fpdf）
与 desktop 预览（QPainter）共用的同一份规则。

- 宽字符段：仍是一字一格（``len × char_h_mm``）；
- 旋转拉丁段：优先用渲染端**实测**的字符串宽度（fpdf 的
  ``get_string_width`` / Qt 的 ``QFontMetrics.horizontalAdvance``），
  拿不到实测值（``latin_width_mm=None``）才回落到 `LATIN_ADVANCE_RATIO`
  估算——回落只为兼容，正常路径两条渲染端都会传实测值。

#### `text_block_width_mm(text: str, char_h_mm: float, vertical: bool) -> float`

一段文字的**横向宽度**（mm）——即它从落点 x 向右占多宽。

用于「距右纸边」的口径：用户填的是**文字轮廓右边缘**到纸边的距离，
所以落点得从右边往回退「右距 + 本宽度」，否则文字会比设定值多缩一个字宽
（用户明确要求，见 `_text_anchor`）。

* 竖排：整串是**一列**，宽度就是一个字宽（汉字方块格，等于字号）；
  拉丁段旋转 90° 后也只是一列的宽度，不额外加宽。
* 横排：宽度 ≈ 字符数 × 字宽（比例字体的粗估，`LATIN_ADVANCE_RATIO`
  同一套近似口径；误差只体现在右页横向标题的 1~2mm 留白上）。

---

## `utils.path_utils`

源码：[`utils/path_utils.py`](../../utils/path_utils.py)

路径工具函数，用于解析各种命令的输出目录。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `assert_output_not_input(input_path, out_path) -> None` | 确认输出目录不会撞上输入目录：撞上就抛 `ValueError`。 |
| `resolve_final_output_dir(input_path: Path, output_arg: Optional[str], is_file: bool, default_subdir: str) -> Path` | 计算命令的最终输出目录（适用于 crop/rembg/cropremove 等）。 |
| `get_extract_output_root(input_path: Path, output_arg: Optional[str], is_file: bool) -> Path` | 计算 extract 命令的输出根目录（out_root）。 |

#### `assert_output_not_input(input_path, out_path) -> None`

确认输出目录不会撞上输入目录：撞上就抛 `ValueError`。

为什么必须有这道闸（2026-09-26 实测，硬证据）
    `resolve_final_output_dir` 在「目录输入 + 不给 `--output`」时返回
    ``input.parent / <该命令的子目录名>``。当**输入目录的 basename 恰好等于
    该命令的子目录名**时（`.../rembg` 跑 rembg、`.../crop` 跑 crop、
    `.../detect` 跑 `detect --save`、`.../images` 跑 extract），输出目录
    就是**输入目录本身**。实测把两张可辨认的 PNG 放进一个叫 `rembg` 的目录：

    | `clean` | 结果 |
    |---|---|
    | False | `1.png`/`2.png` **被原地覆盖**（rembg 输出名与输入同名） |
    | True  | `rmtree(outpath)` 把**输入目录连同图片全部删除**，目录被重建为空，**退出码仍是 0** |

    后者是静默丢数据：用户的原图没了，命令还报成功。
    "重跑自己上一步的输出目录"是极常见的操作（`.../rembg`、`.../crop`），
    所以不能靠用户小心。

判据（两条都要挡）
    1. 输出 == 输入（原地覆盖 / 删掉输入）；
    2. 输出是输入的**祖先**（`rmtree(输出)` 同样会连输入一起删）。

输入是**文件**时按它的父目录看待——对 extract 这类「输出根目录 = PDF 所在目录、
产物落在其子目录」的命令，`out_path == input.parent` 是合法的，那种情况由
「输出是否是输入的祖先」这条判据排除（父目录不是祖先关系里的 out 侧）。

参数:
    input_path: 输入路径（文件或目录）。
    out_path: 计算出的输出目录。

抛出:
    ValueError: 输出会撞上输入时，附上可照做的修法（改用 `-o` 指到别处）。

#### `resolve_final_output_dir(input_path: Path, output_arg: Optional[str], is_file: bool, default_subdir: str) -> Path`

计算命令的最终输出目录（适用于 crop/rembg/cropremove 等）。

规则：
- 如果指定了 --output：
    - 若输出值不含路径分隔符，则视为简单名称：
        - 根目录 = 输入路径的父目录 / 名称
        - 无论输入是文件还是目录，都使用 `input_path.parent` 作为基准。
    - 若含分隔符，则解析为绝对/相对路径（基于当前工作目录）。
- 如果未指定 --output：
    - 根目录 = 输入路径的父目录（即与输入文件/目录并列）。
- 最终输出目录 = 根目录 / default_subdir

这样设计确保：
    - 对于目录输入，输出默认与输入目录并列（而非在输入目录内部）。
    - 用户指定的 -o 作为根目录，其下自动追加 default_subdir。
    - 对于文件输入，输出默认在文件所在父目录下创建 default_subdir。

参数:
    input_path: 原始输入路径（Path 对象，已解析为绝对路径）。
    output_arg: 用户传入的 --output 参数（原始字符串或 None）。
    is_file: 输入是否为单个文件（否则为目录）。本函数中主要用来区分是否使用 input_path.parent 作为基准。
    default_subdir: 默认子目录名（如 "crop"）。

返回:
    最终的输出目录（Path 对象）。

#### `get_extract_output_root(input_path: Path, output_arg: Optional[str], is_file: bool) -> Path`

计算 extract 命令的输出根目录（out_root）。

该目录下会为每个 PDF 创建以 PDF 文件名命名的子目录，并在其下存放图片。
图片子目录名（如 "images"）由调用方在后续拼接时决定（通过 subdir_name 参数传递给 run_on_input_directory）。

规则：
- 如果指定了 --output：
    - 若输出值不含路径分隔符，则视为简单名称：
        - 输入为文件时，根目录 = 文件所在父目录 / 名称
        - 输入为目录时，根目录 = 输入目录 / 名称
    - 若含分隔符，则解析为绝对/相对路径（基于当前工作目录）。
- 如果未指定 --output：
    - 输入为文件时，根目录 = 文件所在父目录
    - 输入为目录时，根目录 = 输入目录本身

参数:
    input_path: 原始输入路径（Path 对象，已解析为绝对路径）。
    output_arg: 用户传入的 --output 参数（原始字符串或 None）。
    is_file: 输入是否为单个文件（否则为目录）。

返回:
    输出根目录（Path 对象）。

---

## `utils.pdf_draw`

源码：[`utils/pdf_draw.py`](../../utils/pdf_draw.py)

生成 PDF 的绘制辅助：字体注册、竖排文字、左右页判定。

从 `utils/pdf_utils.py` 拆出（见 docs/dev/refactor-modularity.md §3.B）；
PDF → 图片的部分在 `utils/pdf_extract.py`。

⚠️ 竖排的**分段规则**不在本模块，来自 `utils.page_layout.vertical_runs` ——
`functions/print.py`（fpdf 出 PDF）与 desktop 第四步「打印效果预览」
（QPainter）共用同一份，改分段只改那里。

### `class FontChain`

一组已注册到某个 FPDF 实例的字体，可按字符挑名字。

为什么需要它
------------
古籍标题常有异体字 / 生僻字，而**没有任何单一字体**能覆盖它们：仿宋
缺扩展 B 的字，Windows 自带的宋体-ExtB 有那些字却没有常用字。所以
``name_for(ch)`` 按优先级链挑第一个"有这个字"的字体——常用字仍是仿宋，
只有仿宋真没有的那个字才落到补字字体上。

⚠️ 只注册**实际会用到**的字体（构造时传入全部待排文字来算）：
把整条链二十来个字体全注册进去，每页 PDF 都要多嵌几个字体子集，
体积与生成时间都白涨。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(entries, names: dict, primary: str)` | — |
| `entries() -> list` | 参与本链条的字体条目（按优先级）。 |
| `name_for(char: str) -> str` | 这个字符该用哪个已注册字体名（找不到时回落主字体）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `build_font_chain(pdf, texts=(), preferred=None) -> FontChain` | 按优先级注册字体，返回可按字符取名的 `FontChain`。 |
| `register_fonts(pdf, preferred=None, texts=())` | 注册系统中文字体，返回第一个成功注册的字体名。 |
| `draw_vertical_text(pdf, text, x, y_start, font_name, font_size, color, direction='down', chain=None)` | 在PDF上绘制竖排文字：宽字符一字一格，拉丁段整体旋转 90°。 |
| `draw_horizontal_text(pdf, text, x, y, font_name, font_size, color, chain=None)` | 在 PDF 上绘制横排文字；``chain`` 给出时逐字降级选字体。 |
| `get_page_side_from_name(name_without_ext)` | 根据文件名末尾 '-l' 或 '-r' 判断左右页。 |
| `get_page_side_by_start(image_files, current_index, start_page, default_side='left')` | 根据起始页的左右属性推断当前页是左还是右。 |

#### `build_font_chain(pdf, texts=(), preferred=None) -> FontChain`

按优先级注册字体，返回可按字符取名的 `FontChain`。

- ``preferred``：用户指定的字体（显示名 / 路径 / 文件名）；本机没有时
  忽略，链条仍从"仿宋优先"开始。
- ``texts``：本次要排印的全部文字（标题、各章节标题…）。据此只注册
  真正需要的字体。

一个都注册不上时链条为空、主字体为 `"Helvetica"`（fpdf 内置字体，不含
中文字形），由调用方决定是否告警，这里不抛异常。

#### `register_fonts(pdf, preferred=None, texts=())`

注册系统中文字体，返回第一个成功注册的字体名。

候选来自 `utils.fonts`（跨平台候选表 + `GUJI_CJK_FONT` 环境变量）——
**中文字体路径不许在本文件硬编码**：曾经这么做过，换到非 Windows 平台
后探测全部落空，标题/页码静默退回 Helvetica（方块、丢字）。

需要**逐字降级**（生僻字）时请改用 `build_font_chain`：本函数只返回主
字体名，画不出来就是画不出来。

#### `draw_vertical_text(pdf, text, x, y_start, font_name, font_size, color, direction='down', chain=None)`

在PDF上绘制竖排文字：宽字符一字一格，拉丁段整体旋转 90°。

⚠️ 分段规则来自 `utils.page_layout.vertical_runs`（与第四步预览**同一份**）：
汉字等宽字符逐字下移，ASCII 可打印字符连成一段用 `pdf.rotation(90, …)`
整体旋转——按竖排惯例，「呵呵Happiness」里的英文是一个转 90° 的竖条，
而不是九个字母各占一格（那样既挤又认不出来）。

``chain``（`FontChain`）给出时**逐字挑选字体**：主字体缺这个字的字形
就顺位落到下一个（生僻字因此落到宋体-ExtB 之类的补字字体上），
而不是画出空白。不给则整段用 ``font_name``（历史行为）。

⚠️ 旋转段的落点按 `utils.page_layout.rotated_run_offset_mm` 偏移
（横向 +descent、纵向 -ascent）：汉字以基线为底向上长，而旋转段从串首
沿列方向向下排，不补偿就会与前后汉字之间各空出/压住约一个字的高度
（中英数字混排标题"没对齐、字符间有间隔"的根因）。

#### `draw_horizontal_text(pdf, text, x, y, font_name, font_size, color, chain=None)`

在 PDF 上绘制横排文字；``chain`` 给出时逐字降级选字体。

逐字降级必然要**逐字落笔**（每个字可能来自不同字体），宽度也必须用
**该字所在字体**实测——用主字体量全串的宽度会在换字体处错位。

---

## `utils.pdf_extract.backend`

源码：[`utils/pdf_extract/backend.py`](../../utils/pdf_extract/backend.py)

PDF 渲染后端：用 pypdfium2 提供最小的 fitz 风格接口。

生产代码不再依赖 PyMuPDF。本模块只包裹 ``pypdfium2``，把现有提取/预览逻辑
需要的几个动作（页尺寸、旋转、裁切框、注释、可见文字、矢量绘制、整页渲染、
内嵌图抽取）映射到 PDFium 的公开 API：

- 页尺寸 / 裁切框 / 旋转：``PdfPage.get_size/get_cropbox/get_mediabox/get_rotation``
  （与 MuPDF 的 ``page.rect/cropbox/mediabox/rotation`` 口径一致，旋转页的宽高
  已交换）；
- 整页渲染：``PdfPage.render``（``rev_byteorder`` 得到 RGB，白底、含注释）；
- 内嵌图：``PdfImage.get_data/get_filters/get_bitmap``。JPEG/JPX 直接返回码流
  字节，其余简单压缩流经 PDFium 解码成 PNG；
- 可见文字 / 矢量绘制 / 注释：遍历 pageobject + 少量 raw API。

⚠️ 所有对外对象都只是**轻量包装**：``Document`` 持有 ``PdfDocument``，``Page``
持有 ``PdfPage``。请在使用完 ``Page`` 后调用 ``page.close()``（PDFium 的页
对象不会随文档关闭自动回收全部解码缓冲）。

⚠️ ``pypdfium2`` 在函数内惰性导入：``utils.pdf_extract`` 被 CLI/GUI 启动路径
间接导入，不希望为了「导入一个包」就加载 pdfium.dll。

### `class Rect`

与 ``fitz.Rect`` 对齐的最小矩形（左上/右下或 PDF 的左下/右上皆可）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(x0=0.0, y0=0.0, x1=0.0, y1=0.0)` | — |
| `width() -> float` | — |
| `height() -> float` | — |

### `class Matrix`

与 ``fitz.Matrix`` 对齐的最小缩放矩阵（只用 a/d）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(a=1.0, b=0.0, c=0.0, d=1.0, e=0.0, f=0.0)` | — |

### `class Pixmap`

整页渲染结果：RGB 紧凑字节 + 宽高（可再编码成 jpg/png）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(width: int, height: int, samples: bytes, mode: str='RGB')` | — |
| `to_pil()` | — |
| `tobytes(fmt: str='png', jpg_quality: int=95) -> bytes` | 按格式编码成字节（与 MuPDF ``Pixmap.tobytes`` 用法一致）。 |

### `class ImageRef`

内嵌图引用：包住 PDFium 的 ``PdfImage``，供 ``Document.extract_image`` 使用。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(image)` | — |

### `class Page`

一页 PDF（包装 ``pypdfium2.PdfPage``）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(doc: 'Document', index: int)` | — |
| `rect() -> Rect` | — |
| `rotation() -> int` | — |
| `cropbox() -> Rect` | — |
| `mediabox() -> Rect` | — |
| `get_pixmap(matrix: Matrix \| None=None, alpha: bool=False) -> Pixmap` | 整页渲染成 RGB。``alpha`` 仅为对齐旧调用签名，恒输出白底 RGB。 |
| `get_images(full: bool=False)` | 内嵌图列表，形状对齐 ``fitz.Page.get_images(full=True)``。 |
| `get_texttrace()` | 可见/不可见文字对象；``type==3`` 表示不可见（不产生像素）。 |
| `get_drawings()` | 页面上的矢量绘制（路径/渐变）。非空即视为"有可见内容"。 |
| `annots()` | 页面注释（``/Link`` 无外观，可被 quick 忽略）。 |
| `close() -> None` | — |

##### `get_images(full: bool=False)`

内嵌图列表，形状对齐 ``fitz.Page.get_images(full=True)``。

每项为 ``(ImageRef, smask, width, height, bpc, colorspace, alt, name,
filter, referencer)``；现有调用只用到 ``[0]``（引用）与 ``[1]``（SMask）。
PDFium 不暴露 SMask，且现有 quick 判定**并未使用**该位，这里恒为 0。

##### `get_texttrace()`

可见/不可见文字对象；``type==3`` 表示不可见（不产生像素）。

PDFium 的文字渲染模式：3（不填充不描边）与 7（仅裁剪）都不产生像素，
其余一律按可见文字处理（宁可回退整页渲染，也别漏掉可见内容）。

### `class Document`

一个 PDF 文档（包装 ``pypdfium2.PdfDocument``）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(path)` | — |
| `page_count() -> int` | — |
| `load_page(index: int) -> Page` | — |
| `extract_image(ref: ImageRef) -> dict` | 抽出一张内嵌图，返回 ``{"ext", "width", "height", "image"}``。 |
| `close() -> None` | — |

##### `extract_image(ref: ImageRef) -> dict`

抽出一张内嵌图，返回 ``{"ext", "width", "height", "image"}``。

与 MuPDF ``Document.extract_image`` 的口径对齐：

- JPEG（DCTDecode）/ JPX（JPXDecode）返回**原始码流字节**，不做重编码；
- 只经过简单压缩（Flate/LZW/...）的图由 PDFium 解码成 PNG；
- CCITT / JBIG2 等 PDFium 能画但 PIL 未必能解的格式，报出扩展名但
  ``image`` 为空——调用方（quick）会因「非 jpg/png」回退整页渲染。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `is_available() -> bool` | 本机是否装了 pypdfium2（自测/排障用）。 |

---

## `utils.pdf_extract.constants`

源码：[`utils/pdf_extract/constants.py`](../../utils/pdf_extract/constants.py)

源文件页面提取的常量（quick 判定 / 分辨率 / 后缀）。

从原 ``utils/pdf_extract.py`` 按职责拆出：常量集中在这里，其余子模块只读不写。

### 模块常量

| 名称 | 值 |
| --- | --- |
| QUICK_MIN_COVERAGE | `0.9` |
| MAX_OUTPUT_WIDTH_PX | `6000` |
| WIDE_PAGE_PT | `3000` |

---

## `utils.pdf_extract.djvu`

源码：[`utils/pdf_extract/djvu.py`](../../utils/pdf_extract/djvu.py)

DjVu 后端：djvu-rs 逐页解码（页面自带原生分辨率，不套 PDF 的 DPI 下限）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `djvu_page_count(djvu_path) -> int` | DjVu 总页数（打开一次即关，别把句柄留在调用方）。 |

---

## `utils.pdf_extract.extract`

源码：[`utils/pdf_extract/extract.py`](../../utils/pdf_extract/extract.py)

对外入口：批次调度、单页提取与目录遍历（CLI / GUI 共用）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `document_page_count(path) -> int` | 源文件（PDF / DjVu）总页数。 |
| `extract_single_page(pdf_path: str, page_idx: int, out_dir: str, zoom: float=1, ext: str='jpg', quick: bool=True, dpi: float=DEFAULT_RENDER_DPI) -> dict` | 提取**单页**落盘，返回结构化结果（GUI「翻到哪页就提取哪页」用）。 |
| `process_page_batch(pdf_path: str, page_indices: List[int], out_dir: str, zoom: float, ext: str, quick: bool=True, progress: Optional[dict]=None, reporter=None, dpi: float=DEFAULT_RENDER_DPI) -> List[bool]` | 处理一批源文件页面（PDF / DjVu），返回每页的成功状态。 |
| `render_pages_parallel(pdf_path: str, page_indices: List[int], out_dir: str, zoom: float, ext: str, quick: bool=True, workers: int=4, batch_size: int=4, progress: Optional[dict]=None, reporter=None, dpi: float=DEFAULT_RENDER_DPI) -> List[bool]` | 多**进程**提取指定页（PDF / DjVu），返回每页成功状态。 |
| `extract_pdf_optimized(pdf_path: str, out_dir: str, zoom: float=1, ext: str='jpg', workers: int=4, quick: bool=True, pages: Optional[str]=None, start: Optional[int]=None, end: Optional[int]=None, batch_size: int=4, clean: bool=False, reporter=None, dpi: float=DEFAULT_RENDER_DPI) -> bool` | 提取 PDF / DjVu 页面为图片，支持多进程批次处理。 |
| `run_on_input_directory(input_path: str, out_root: str, zoom: float=1, ext: str='jpg', workers: int=4, quick: bool=True, pages: Optional[str]=None, start: Optional[int]=None, end: Optional[int]=None, batch_size: int=4, clean: bool=False, subdir_name: str='images', reporter=None, dpi: float=DEFAULT_RENDER_DPI)` | 处理输入路径（文件或目录），对每个 PDF/DjVu 在 out_root 下创建以其文件名命名的 |

#### `extract_single_page(pdf_path: str, page_idx: int, out_dir: str, zoom: float=1, ext: str='jpg', quick: bool=True, dpi: float=DEFAULT_RENDER_DPI) -> dict`

提取**单页**落盘，返回结构化结果（GUI「翻到哪页就提取哪页」用）。

复用批量提取的 ``_render_batch_dispatch``（quick 自适应 / DPI 下限 /
原子写全部同一条实现；PDF 与 DjVu 按后缀分派）——单页提取的产物与批量
提取**逐位一致**，浏览过的页再跑批量提取也只是幂等覆盖。本函数**不 print、
不汇报**：调用方（GUI worker 线程）自己负责界面反馈，别把批量那条进度
刷屏带进来。

返回::

    {"ok": bool, "path": str | None, "w": int, "h": int, "err": str | None}

#### `process_page_batch(pdf_path: str, page_indices: List[int], out_dir: str, zoom: float, ext: str, quick: bool=True, progress: Optional[dict]=None, reporter=None, dpi: float=DEFAULT_RENDER_DPI) -> List[bool]`

处理一批源文件页面（PDF / DjVu），返回每页的成功状态。

参数:
    pdf_path: 源文件路径（PDF 或 DjVu）。
    page_indices: 0-based 页码列表。
    out_dir: 输出目录。
    zoom: 缩放因子。
    ext: 输出格式（jpg/png）。
    quick: True=优先取内嵌图（不满足条件会自动降级整页渲染，见
          `_embedded_page_image`），False=始终整页渲染。
    progress: 共享进度字典（含 lock, done, total），用于线程安全打印进度；
          额外用 reasons/fallback 记录 quick 降级原因（不逐页刷屏）。
    reporter: 结构化汇报通道（进度 + 页尺寸）。None → 只 print，CLI 不受影响。
    dpi: 整页渲染的 DPI 下限（见 `render_zoom`）。**只影响渲染路径**，
          取内嵌图时按原图字节落盘，不做任何重采样。

返回:
    每页成功/失败的 bool 列表。

#### `render_pages_parallel(pdf_path: str, page_indices: List[int], out_dir: str, zoom: float, ext: str, quick: bool=True, workers: int=4, batch_size: int=4, progress: Optional[dict]=None, reporter=None, dpi: float=DEFAULT_RENDER_DPI) -> List[bool]`

多**进程**提取指定页（PDF / DjVu），返回每页成功状态。

CLI（`extract_pdf_optimized`）与 GUI（`run_extract_stage`）共用这一份并发
实现——GUI 曾经直接调 `process_page_batch` 串行跑全部页，是提取慢的主因。

⚠️ 并发后端是 `ProcessPoolExecutor`（历史原因：旧渲染引擎 PyMuPDF 在
`get_pixmap` 期间持 GIL，线程池实测只有 1.15×，还把 GUI 拖卡）。换成
PDFium 后渲染在 C 层执行、不再长期占 GIL，但**多进程仍是更稳的选择**：
单页解码的峰值内存与崩溃都被隔离在子进程里，且实测吞吐不低于线程池。

代价与约束：
- 每个子进程要各自 `Document(...)`（Document 不可 pickle），结果再 pickle 回父进程，
  因此**只有批次多于 1 批**才开池：单批（≤ batch_size 页）开池会被 ~0.8s 的
  进程启动开销吃回去；
- 所有 `print` / `reporter` / `progress` 都由**父进程**做（见 `_report_batch`），
  子进程只返回数据；
- ⚠️ 本函数会 spawn 子进程，因此**调用方入口必须有 `if __name__ == "__main__"`
  保护**，打包环境还须先调 `multiprocessing.freeze_support()`（PyInstaller 的
  硬要求，否则子进程会重新拉起整个 exe）。

reporter 为结构化汇报通道（进度 + 页尺寸）；None → 保持纯 print 行为。

#### `extract_pdf_optimized(pdf_path: str, out_dir: str, zoom: float=1, ext: str='jpg', workers: int=4, quick: bool=True, pages: Optional[str]=None, start: Optional[int]=None, end: Optional[int]=None, batch_size: int=4, clean: bool=False, reporter=None, dpi: float=DEFAULT_RENDER_DPI) -> bool`

提取 PDF / DjVu 页面为图片，支持多进程批次处理。

参数:
    pdf_path: 源文件路径（PDF 或 DjVu）。
    out_dir: 输出目录（此目录将存放该源文件的所有页面图片）。
    zoom: 缩放因子（整数，如 2 表示 2 倍分辨率）。
    dpi: 整页渲染的 DPI 下限（见 `render_zoom`），不影响内嵌图路径；
         **对 DjVu 不生效**（DjVu 按原生分辨率渲染）。
    ext: 输出格式 jpg/png/tiff。
    workers: 进程数。
    quick: True=快速模式（优先提取 PDF 内嵌图片）；对 DjVu 无效。
    pages: 页码字符串（如 "1,3-5,7"），优先级高于 start/end。
    start: 起始页（1-based）。
    end: 结束页（1-based）。
    batch_size: 每批次处理的页数。
    clean: True=清空输出目录后重新提取。
    reporter: 结构化汇报通道；None → 只 print（CLI 默认）。

返回:
    True=处理完成（部分页面可能失败，查看日志），False=整体失败。

#### `run_on_input_directory(input_path: str, out_root: str, zoom: float=1, ext: str='jpg', workers: int=4, quick: bool=True, pages: Optional[str]=None, start: Optional[int]=None, end: Optional[int]=None, batch_size: int=4, clean: bool=False, subdir_name: str='images', reporter=None, dpi: float=DEFAULT_RENDER_DPI)`

处理输入路径（文件或目录），对每个 PDF/DjVu 在 out_root 下创建以其文件名命名的
子目录，并在该子目录下创建 subdir_name 目录存放图片。

参数:
    input_path: 输入路径（单个 PDF/DjVu 文件或包含它们的目录）。
    out_root: 输出根目录（所有源文件的子目录将创建在此目录下）。
    zoom, ext, workers, quick, pages, start, end, batch_size, clean, dpi:
        透传给 extract_pdf_optimized 的参数。
    subdir_name: 每个源文件子目录下存放图片的子目录名。
    reporter: 结构化汇报通道；None → 只 print（CLI 默认）。

---

## `utils.pdf_extract.pages`

源码：[`utils/pdf_extract/pages.py`](../../utils/pdf_extract/pages.py)

页码解析与缩放计算（纯函数，无 IO）。

- ``parse_pages`` / ``validate_page_range``：把用户给的页码选择变成 0-based 列表；
- ``calculate_zoom``：quick / 内嵌图路径的缩放（只受 6000px 宽度封顶）；
- ``render_zoom``：整页渲染路径的缩放（额外兜 DPI 下限）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `is_djvu_path(path) -> bool` | 这个源文件是不是 DjVu（否则按 PDF 处理）。 |
| `parse_pages(pages_str: str, total_pages: int) -> List[int]` | 解析页码字符串为 0-based 页码列表。 |
| `validate_page_range(start: Optional[int], end: Optional[int], total_pages: int) -> List[int]` | 根据 start/end 整数对生成 0-based 页码列表。 |
| `calculate_zoom(page_width: float, requested_zoom: float=1) -> float` | 计算实际缩放因子，限制最大输出宽度为 6000px。 |
| `render_zoom(page_width: float, requested_zoom: float=1, dpi: float=DEFAULT_RENDER_DPI) -> float` | 整页渲染实际使用的缩放因子 = max(用户 zoom, DPI 下限)，再受宽度封顶。 |

#### `parse_pages(pages_str: str, total_pages: int) -> List[int]`

解析页码字符串为 0-based 页码列表。

支持格式: "1,3-5,7" → [0, 2, 3, 4, 6]
页码为 1-based，返回值转换为 0-based。

参数:
    pages_str: 页码字符串（逗号分隔，支持范围）。
    total_pages: PDF 总页数（用于越界检查）。

返回:
    排序后的 0-based 页码列表。

异常:
    ValueError: 页码格式错误或超出范围。

#### `validate_page_range(start: Optional[int], end: Optional[int], total_pages: int) -> List[int]`

根据 start/end 整数对生成 0-based 页码列表。

参数:
    start: 起始页（1-based），None 表示从第 1 页开始。
    end: 结束页（1-based），None 表示到最后一页。
    total_pages: PDF 总页数。

返回:
    0-based 页码列表。

#### `calculate_zoom(page_width: float, requested_zoom: float=1) -> float`

计算实际缩放因子，限制最大输出宽度为 6000px。

参数:
    page_width: PDF 页面宽度（pt 单位，1pt ≈ 1/72 inch）。
    requested_zoom: 用户请求的缩放因子。

返回:
    实际使用的缩放因子。

#### `render_zoom(page_width: float, requested_zoom: float=1, dpi: float=DEFAULT_RENDER_DPI) -> float`

整页渲染实际使用的缩放因子 = max(用户 zoom, DPI 下限)，再受宽度封顶。

与 `calculate_zoom` 的区别：**只有这一条路径会补 DPI**。内嵌图（quick）
路径仍旧用 `calculate_zoom` —— 原图字节直拷，既不该被下限放大，也不该
因为下限变严而被判成"低清"降级（那会把 240 DPI 的扫描件重新渲染成
放大插值图，反而更糊）。

参数:
    page_width: PDF 页面宽度（pt）。
    requested_zoom: 用户请求的缩放因子（>=1）。
    dpi: 目标 DPI 下限；传 72 即等价于旧行为（zoom 说了算）。

返回:
    实际渲染缩放因子。

---

## `utils.pdf_extract.render`

源码：[`utils/pdf_extract/render.py`](../../utils/pdf_extract/render.py)

单页渲染落盘与批量结果上报（父进程侧）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `report_image_size(img_path, width: int, height: int, reporter=None) -> None` | 汇报一页输出图片的尺寸。 |

#### `report_image_size(img_path, width: int, height: int, reporter=None) -> None`

汇报一页输出图片的尺寸。

结构化通道 `page_size` 供 GUI 子进程入库（sizes.json 是框坐标的坐标系基准）；
`[imgsize]` 文本行仅为**兼容保留**。

reporter 缺省为 None —— CLI 不注入，行为与原先「只 print 一行」完全一致。

---

## `utils.pdf_stream`

源码：[`utils/pdf_stream.py`](../../utils/pdf_stream.py)

让 fpdf 的输出**边写边落盘**，不再把整本 PDF 建在内存里。

背景（2026-09-26 实测，320 页 4900×4400 的扫描页）
    fpdf2 的 `output()` 走 `OutputProducer.bufferize()`：把**整本 PDF** 写进一个
    bytearray，最后一次 `write_bytes` 落盘（`fpdf.py:6535`）。于是 print 阶段的内存是
        图片缓存里的嵌入数据（≈ PDF 体积）+ 输出缓冲（≈ PDF 体积）= **≈ 2×PDF**
    实测：加载完 2644MB（其中 cache 2548MB），`output()` 期间峰值 **5146MB**。

解法
    `output(output_producer_class=...)` 是 fpdf 的**公开注入口**（`fpdf.py:6463`），
    而 `OutputProducer` 对 `self.buffer` 只有两种用法（全仓 grep 确认过）：
        - `self.buffer += data`（`output.py:1116`，唯一的写入路径）
        - `len(self.buffer)`（算对象偏移、startxref、分段统计）
    **从不切片读它**。所以把 buffer 换成一个"写文件 + 记长度"的假 buffer，
    输出就变成一路落盘：

        峰值 5146MB → **2819MB（−45%）**；`output()` 16.5s → **8.1s**（快一倍）
        **产物 SHA-256 完全相同**（逐字节一致，含 trailer 的 /ID）

⚠️ 两个必须处理的细节
    1. `fpdf._default_file_id()` 会拿**整个 buffer** 做 md5 算 trailer 的 /ID
       （`output.py:650`）——这是唯一真的把 buffer 当 bytes 用的地方。解法不是去改
       fpdf，而是**覆盖 `file_id()`**：fpdf 文档明说这个方法留给子类定义自定义 /ID
       （`fpdf.py:5869`）。假 buffer 维护一份**增量 md5**，增量算与全量算结果必然
       相同 → /ID 一字不差，产物仍然逐字节一致。
    2. 落盘走**临时文件 + `os.replace`**：中途失败/被杀不会留下半本 PDF 被用户
       点开（fpdf 原本的 `write_bytes` 是先截断再写，留得下坏文件）。

只给 `print` 用：它是唯一会把**整本大图**攒进 fpdf 的命令（extract/rembg 等
不经 fpdf 输出）。

### `class PdfDocument(FPDF)`

`print` 用的 FPDF：把 `/ID` 接到流式缓冲上（见模块文档细节 1）。

没走流式输出时 `file_id()` 返回 -1，交回 fpdf 默认算法 —— 行为与直接用
`FPDF` 完全一致，所以两条出口的产物可逐字节比对。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `file_id() -> 'str \| int'` | — |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `write_streaming(pdf: PdfDocument, path: str \| os.PathLike[str]) -> None` | 把 pdf 边写边落盘到 path（先写 `.part` 再原子替换）。 |

#### `write_streaming(pdf: PdfDocument, path: str | os.PathLike[str]) -> None`

把 pdf 边写边落盘到 path（先写 `.part` 再原子替换）。

⚠️ 同一个 pdf 只能输出一次：fpdf 的 `output()` 会把自己标成"已定稿"，再调
会抛 `FPDFException`（这是 fpdf 原本就有的约束，不是本模块引入的）。

---

## `utils.proc_job`

源码：[`utils/proc_job.py`](../../utils/proc_job.py)

进程组收尾：Windows Job Object —— 父进程退出（含崩溃/被强杀）时带走全部子进程。

为什么需要（2026-11-21 现场）：拼版崩溃后任务管理器里留下 9 个孤儿——常驻
YOLO 服务（306MB）+ 8 个 multiprocessing 子进程，父进程早已退出。Windows
不像 Linux 会把孤儿挂到 init 下，父进程一死，子进程就是"没人管的野进程"：
不吃 CPU、也不自己退出，只能手工杀（重启程序还会复用那个旧服务）。

做法：建一个 Job Object，打开 ``KILL_ON_JOB_CLOSE`` 与 ``BREAKAWAY_OK``，
把**当前进程**放进去。之后所有子进程（``subprocess`` / ``multiprocessing`` /
PyInstaller bootloader 链）默认继承这个作业；本进程一退出——正常关闭、崩溃、
任务管理器结束进程都一样——作业句柄随进程关闭，系统把作业里的进程一并终止。

⚠️ **必须带 BREAKAWAY_OK**：有两类子进程是"要活过父进程"的——
   安装器（``desktop/ui/menu.py::_install_and_restart``）与「重启程序」
   （``desktop/settings/page.py::_restart_app``）。它们用
   :func:`breakaway_flags` 显式申请脱离作业；不给这个权限的话，"检查更新装
   新版"和"重启"会变成**静默失败**（新进程刚起来就被作业收走）。

⚠️ 句柄必须活到进程结束（模块级 ``_JOB_HANDLE`` 持有）：主动 CloseHandle 等于
   立刻杀死自己和所有子进程。

⚠️ 作业**匿名创建**（``CreateJobObjectW(None, None)``）：命名作业会被同机另一个
   实例的 ``CreateJobObject`` 复用同一个作业对象，那样关掉开发版会把正式版的
   子进程一起带走（两个构建是允许同时开的，见 ``desktop/single_instance.py``）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE | `8192` |
| _JOB_OBJECT_LIMIT_BREAKAWAY_OK | `2048` |
| _JOB_OBJECT_EXTENDED_LIMIT_INFORMATION | `9` |
| CREATE_BREAKAWAY_FROM_JOB | `16777216` |
| _JOB_HANDLE | `None` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `job_active() -> bool` | 当前进程是否已装进本模块建的作业（``breakaway_flags`` 的判据）。 |
| `kill_children_on_exit() -> bool` | 把**当前进程**装进"关闭即杀子进程"的作业；成功返回 True。 |
| `breakaway_flags() -> int` | 要脱离作业的子进程该叠加的 ``creationflags``（没装作业时返回 0）。 |
| `detached_creationflags() -> int` | 「脱离本进程也要活」的子进程的完整 ``creationflags``（Windows 专用）。 |
| `in_job() -> bool` | 当前进程是否**处在任何**作业里（自测/排障用，不改变状态）。 |

#### `kill_children_on_exit() -> bool`

把**当前进程**装进"关闭即杀子进程"的作业；成功返回 True。

幂等：重复调用只回 True，不会再建一个作业。非 Windows 平台直接返回 False
（POSIX 下没有这个问题，进程组由终端/服务管理器收）。

失败也不影响程序运行——最坏情况回到旧行为（子进程可能残留），因此所有
调用点都只记一行日志，绝不因为装不上作业而中断启动。

#### `breakaway_flags() -> int`

要脱离作业的子进程该叠加的 ``creationflags``（没装作业时返回 0）。

用于"必须活过本进程"的子进程：安装器、重启出来的新实例。没装作业时返回
0，调用点可以无脑 ``|=``，不必判断平台/状态。

#### `detached_creationflags() -> int`

「脱离本进程也要活」的子进程的完整 ``creationflags``（Windows 专用）。

口径与既有两类调用点一致：``DETACHED_PROCESS``（不共用控制台）+
``CREATE_NEW_PROCESS_GROUP``（不接父进程的 Ctrl+C / 信号），再叠加
:func:`breakaway_flags` 让它逃出本进程的作业——否则安装器/新实例会在本
进程退出的那一刻被作业一起收走。

---

## `utils.proc_utils`

源码：[`utils/proc_utils.py`](../../utils/proc_utils.py)

进程相关的通用小工具。

只放"跨模块都要用、但不值得各自写一遍"的东西。目前是 `pid_alive`——本项目有两处
都要判断"某个 pid 的属主进程是不是已经死了"（清理效果图暂存目录、清理常驻服务
的发现文件），逻辑一样，抽出来只留一份。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `pid_alive(pid: int) -> bool` | pid 对应的进程是否还活着。 |

#### `pid_alive(pid: int) -> bool`

pid 对应的进程是否还活着。

⚠️ **保守优先**：任何"说不清"的情况（权限不足、psutil 不可用、平台差异）
都返回 True（当作活着）。调用方是拿它做**删除判据**的（删暂存目录、删发现
文件），把"不确定"当成"已死"就会误删正在用的东西；反过来只是少清一点垃圾。

---

## `utils.qt_screen_guard`

源码：[`utils/qt_screen_guard.py`](../../utils/qt_screen_guard.py)

启动期 Qt6Gui.dll「空屏补丁」守卫（纯标准库，不导入 Qt）。

为什么要有这一层（2026-12-16）：开发环境直接跑 ``python desktop.py`` /
``python -m desktop`` 时用的是 conda / venv 里 ``site-packages/PySide6``
的 ``Qt6Gui.dll``，不是打包产物里的那一份。Qt 的这个空指针 bug 在 6.10 /
6.11 的二进制里都存在（``QHighDpiScaling::screenForPosition`` 对
``platformScreen->screen()->geometry()`` 没有判空，显示器重配置瞬间
``QScreen`` 为 null 即访问违例），所以只给 ``dist/guji`` 打补丁不够：
**每一个实际要加载的 Qt6Gui.dll 都要打**。

做法：在 GUI 入口（``desktop/entry.py``）**首次 import PySide6 之前**调用
:func:`ensure_qt_screen_patched`——
- 已经补过（两处调用点都指向本工具写出的 trampoline）⇒ 一个字节都不动；
- 没补过且字节模式与已知版本一致（恰好两处无判空调用）⇒ 先备份
  ``Qt6Gui.dll.orig-<文件版本>`` 再打补丁；
- 版本/模式对不上（Qt 换了实现、文件损坏、已被别的工具改过）⇒ **拒绝修改**，
  只记一行说明，不拦启动（防误伤比多修一次更重要）。
- 任何异常都吞掉：启动守卫不能成为新的启动失败源。

⚠️ 必须在 ``import desktop.app``（第一条 PySide6 导入）之前执行：DLL 一旦
被加载进进程，文件被占用且已映射的代码段改不了——这时再打补丁对本次进程
无效（对 Windows 甚至可能因共享冲突失败）。
⚠️ 本模块**不 import PySide6**：找 DLL 用 ``importlib.util.find_spec``（只查
路径、不执行 ``__init__.py``）。打包后 ``PySide6`` 是冻结的，改查
``sys._MEIPASS`` 下的 ``PySide6/Qt6Gui.dll``（以及新版根布局）。

字节级细节与 ``tools/patch_qt_screen_null.py`` 保持同一格式（15 字节
trampoline：``call screen; test rax,rax; je null_target; ret``），两者可互相
识别；命令行工具多了 ``--restore/--verify`` 与 capstone 推导，构建期仍用它。

### 模块常量

| 名称 | 值 |
| --- | --- |
| FUNC_SCREEN_FOR_POS | `"screenForPosition@QHighDpiScaling"` |
| MANGLED_SCREEN | `"?screen@QPlatformScreen@@QEBAPEAVQScreen@@XZ"` |
| MANGLED_GEOMETRY | `"?geometry@QScreen@@QEBA?AVQRect@@XZ"` |
| TRAMPOLINE_SIZE | `15` |
| CAVE_MIN_LEN | `16` |
| _GEOMETRY_LOOKAHEAD | `16` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `locate_qt6gui_dll() -> Path \| None` | 找**本进程将会加载**的 Qt6Gui.dll（不导入 PySide6）。 |
| `inspect_dll(path: str \| os.PathLike) -> dict` | 检查一份 Qt6Gui.dll 的补丁状态。 |
| `patch_dll(path: str \| os.PathLike, backup: bool=True) -> dict` | 给一份 Qt6Gui.dll 打空屏补丁（幂等）。 |
| `ensure_qt_screen_patched() -> str` | 启动守卫入口（Windows 生效）：已补丁不动，未补丁且匹配则补。 |

#### `locate_qt6gui_dll() -> Path | None`

找**本进程将会加载**的 Qt6Gui.dll（不导入 PySide6）。

打包环境（PyInstaller ``sys._MEIPASS`` / Nuitka）优先查产物目录；
源码运行按 ``PySide6`` 包位置查 ``site-packages``。

#### `inspect_dll(path: str | os.PathLike) -> dict`

检查一份 Qt6Gui.dll 的补丁状态。

返回 ``{"status": "patched"|"patchable"|"unsupported", "reason": str,
"version": str, "sites": int}``；只读，不写盘。

#### `patch_dll(path: str | os.PathLike, backup: bool=True) -> dict`

给一份 Qt6Gui.dll 打空屏补丁（幂等）。

返回与 :func:`inspect_dll` 同形，``action`` 字段为
``"already"`` / ``"patched"`` / ``"skipped"``。任何不适用情形都不改盘。

#### `ensure_qt_screen_patched() -> str`

启动守卫入口（Windows 生效）：已补丁不动，未补丁且匹配则补。

返回状态串（``"skip:..."``/``"already"``/``"patched"``/``"failed:..."``），
永远不抛异常。调用方必须确保此时 PySide6 尚未被导入。

---

## `utils.release_target`

源码：[`utils/release_target.py`](../../utils/release_target.py)

「我这份程序是什么形态」+「该下哪个发布资产」（**纯规则**，无 Qt / 无重依赖）。

为什么需要它
------------
发布物不止一种（用户 2026-12-01）：

==============================  ==================================================
``gujitools_setup_<版本>_windows-<架构>.exe``     Windows 安装版（Inno Setup）
``gujitools_portable_<版本>_windows-<架构>.zip``  Windows 绿色免安装版
``gujitools_portable_<版本>_linux-<架构>.tar.gz`` Linux 绿色免安装版
``gujitools_<版本>_<架构>.deb``                   Linux 安装版（dpkg/apt）
==============================  ==================================================

而「检查更新」原先**只认 ``.exe``**：Linux 上永远挑不到能用的包，Windows 绿色版
用户也会被塞一个安装包（下下来还得走安装向导，与"解压即用"的预期不符）。所以
先把"我是谁"和"哪个资产是我的"变成两条纯规则：

1. **形态判定**（:func:`detect_form`）——用**运行时可见的事实**判断，不写配置：
   - Windows：安装目录里有 Inno 自己的卸载程序 ``unins000.exe`` ⇒ 安装版；
     没有 ⇒ 绿色版（zip 解出来就是那个目录，Inno 不会往里放卸载器）；
   - Linux：可执行文件在 ``/opt/gujitools``（:data:`DEB_INSTALL_DIR`）下 ⇒
     ``.deb`` 装的；否则 ⇒ 绿色版 tar.gz。
2. **资产匹配**（:func:`select_asset`）——按「形态 + 平台（+ deb 架构）」挑，
   **绝不跨形态兜底**（拿不到就返回 ``{}``，由界面改走「前往下载页」，
   而不是把 .exe 塞给 Linux 用户）。

放在 ``utils`` 而不是桌面侧的理由与 ``utils.version`` 相同：GUI 主进程要用它，
而主进程**不许**进 cv2/torch 这类重依赖——本模块只用标准库。发布脚本
（``publish_release.py``）也复用同一套文件名规则，避免"服务端认的名字"和
"客户端认的名字"各写一份。

⚠️ 文件名的**生产方**仍是 ``build.py``（``PORTABLE_TEMPLATE`` / ``DEB_TEMPLATE``）；
本模块只负责"认"。两侧一致性由 ``tests/selftests/architecture/release_assets.py``
守着——改名字必须两边一起改，否则绿色版被静默漏发/漏认。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PLATFORM_WINDOWS | `"windows"` |
| PLATFORM_LINUX | `"linux"` |
| PLATFORM_MACOS | `"macos"` |
| FORM_SETUP | `"setup"` |
| FORM_PORTABLE | `"portable"` |
| FORM_DEB | `"deb"` |
| WINDOWS_UNINSTALLER | `"unins000.exe"` |
| DEB_INSTALL_DIR | `"/opt/gujitools"` |

### `class UpdateTarget`

「本机这份程序」的平台 + 发行形态（+ deb 架构）。

``form`` 决定**挑哪个资产**、以及下载完怎么收尾（安装向导 / 解压覆盖 /
``apt install``）——两件事都从这一个对象派生，避免各处自己再判平台。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `key() -> str` | ``windows-setup`` / ``windows-portable`` / ``linux-deb`` 这种稳定标识。 |
| `label() -> str` | 给人看的一行说明（弹窗正文 / 「关于」用）。 |
| `suffixes() -> tuple[str, ...]` | 本形态应有的文件后缀（判"上次下好的那包还能不能直接装"）。 |
| `default_filename() -> str` | 拿不到资产名时的兜底下文件名（只影响落盘名字，不影响挑包规则）。 |
| `needs_installer() -> bool` | 下载完能不能"启动安装程序自动装完"——只有 Windows 安装版可以。 |
| `matches(name: str) -> bool` | 这个资产文件名是不是**本形态**该用的那个（跨形态一律不认）。 |
| `deb_arch(name: str) -> str` | ``.deb`` 文件名里的架构段（不是 deb 或认不出时返回空串）。 |
| `install_hint(path=None, program_dir=None) -> str` | 装这一步该怎么说、怎么做（各形态差别很大，集中在这里免得四处散落）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `deb_arch(machine: str \| None=None) -> str` | 本机架构 → Debian 架构名（``x86_64`` → ``amd64``，``aarch64`` → ``arm64``）。 |
| `current_platform(platform_name: str \| None=None) -> str` | ``sys.platform`` → 本模块的平台名（``win32`` → ``windows`` …）。 |
| `detect_form(executable=None, platform_name: str \| None=None) -> str` | 本机这份程序的发行形态（见模块头两条判据，**只看运行时事实**）。 |
| `current_target(executable=None, platform_name: str \| None=None) -> UpdateTarget` | 本机当前形态的 :class:`UpdateTarget`（平台 + 形态 + 架构）。 |
| `target_from_mapping(data) -> UpdateTarget \| None` | 把 ``fetch_latest_release`` 回报的 ``target`` 字典还原成对象（给界面用）。 |
| `select_asset(assets, target: UpdateTarget) -> dict` | 从 release 的 ``assets`` 里挑**本形态**的那一个；挑不到返回 ``{}``。 |
| `asset_version(name: str) -> str` | 发布资产文件名里解析出的版本号（不是发布资产 ⇒ 空串）。 |

#### `detect_form(executable=None, platform_name: str | None=None) -> str`

本机这份程序的发行形态（见模块头两条判据，**只看运行时事实**）。

``executable`` 默认取 ``sys.executable``（打包后就是 ``guji-desktop``）；
自测可传任意路径 + 假平台名，因此判据本身可离线验证。

#### `target_from_mapping(data) -> UpdateTarget | None`

把 ``fetch_latest_release`` 回报的 ``target`` 字典还原成对象（给界面用）。

⚠️ 界面**不能**自己再判一次形态：判定发生在 worker（子线程）里，检查与下载
必须用同一个结论；主线程重算一次就可能与"这次挑的是哪个包"对不上。

#### `select_asset(assets, target: UpdateTarget) -> dict`

从 release 的 ``assets`` 里挑**本形态**的那一个；挑不到返回 ``{}``。

返回 ``{"name", "url", "size", "sha256", "form", "platform"}``。

- **跨形态绝不兜底**：Linux 拿不到 ``.deb``/``.tar.gz`` 时返回 ``{}``
  （界面改走「前往下载页」），而不是把 ``.exe`` 下给用户；
- ``.deb`` 优先架构完全一致的那份（``amd64`` 机器不装 ``arm64`` 包）；
- 同类多份时按文件名排序取第一份，结果**稳定**（自测可断言）。

#### `asset_version(name: str) -> str`

发布资产文件名里解析出的版本号（不是发布资产 ⇒ 空串）。

``publish_release.py`` 与自测共用；四种资产名都能认。

---

## `utils.rembg_algorithms`

源码：[`utils/rembg_algorithms.py`](../../utils/rembg_algorithms.py)

整页去底色的**阈值算法族**：统一入口/出口 + 11 种实现（其中 6 种扩展算法）。

为什么单独一个模块
------------------
去底色原先只有一条「全局 Otsu」路径，阈值计算散在 ``utils/image_utils.py`` 里。
用户 2026-10-24 要求把各种阈值算法都做成可选算法，并把「入口 / 出口」抽象成
一套面向对象接口——这样加一种算法只需加一个子类，而不是在 ``rembg_page`` 里
再长一条 ``if`` 分支。用户 2026-11-23 又要求去掉不实用的「固定阈值(fixed)」与
「全局均值(mean)」，只留 Otsu + 四种局部算法；同一天补了 6 种文献算法
（NICK / Feng / Parker / Gatos / Howe / Su）。

扩展算法的口径
--------------
它们是文献里的多阶段方法，这里统一压成「局部阈值图 / 逐块掩码」，以便和既有
算法共用参数与性能模型。被简化的环节写在每个类的 docstring 里（Gatos 不做
Wiener 滤波与背景插值、Su 不做笔画宽度自适应窗口）。结果不承诺与论文逐位一致，
但与内置算法一样开箱可用——:data:`ALGORITHMS` 里给每种算法标了推荐窗口/灵敏度
（见 :func:`recommended_params`），选中即带上，用户不必自己摸参数。

**「空心字」这条坑单独说**：Parker 与 Howe 的判据都是「本像素比邻域更暗」，
只把**笔画边缘**判成文字，笔画内部因为「邻域一样暗」被判成背景 ⇒ 出来是空心
描边。原法靠区域生长 / 图割把内部连回去；这里用整页级的
:func:`_fill_dark_holes`（不与纸面连通且够暗的空洞回填）替代，配
:func:`_drop_small_components`（纸纹留下的 1~3 像素孤立点）——两者都只在**整页
掩码**上做一次，因此与分块无关（自测钉住「缩小块大小后逐像素一致」）。


三条硬约定
----------
1. **入口 = 灰度图，出口 = 文本掩码**。
   :meth:`RembgAlgorithm.text_mask` 吃 ``(H, W)`` 的 ``uint8`` 灰度数组，返回
   ``(H, W)`` 的 ``bool`` 掩码（``True`` = 文字）。印章排除、形态学去噪与输出
   类型（二值/1bit/灰度/彩色）都不属于算法本身，留在
   :func:`utils.image_utils.rembg_page` 的公共收尾里。
2. **Otsu 必须与旧实现逐像素一致**（默认算法，历史任务都按它出图）：
   非白像素 > 500 时用「非白子集 + offset」，否则固定 128，最后夹到 [30, 240]。
3. **本模块可被 GUI 主进程导入**：顶部不 import numpy/cv2，重依赖全部在函数内
   延迟导入。桌面面板只取 :data:`ALGORITHMS` 里的 key/label，不会因此把 cv2
   拉进主进程（域内规矩见 ``AGENTS.md``）。

局部算法（Niblack / Sauvola / Bernsen / Wolf-Jolion 与 6 种扩展算法）按**行分块**
计算：一整页 5000×4400 的 float32 中间数组约 88MB，整页算会乘上并发数；分块后
峰值只与块宽有关，产物仍与整页计算等价（块上下各留 ``window // 2`` 行 halo，
边界用 ``BORDER_REPLICATE``，与整页滤波一致；背景估计类算法再多留
:meth:`LocalAlgorithm._block_halo` 行的余量）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| REMBG_DEFAULT_ALGORITHM | `"otsu"` |
| REMBG_DEFAULT_WINDOW | `25` |
| REMBG_DEFAULT_K | `0.2` |
| THRESHOLD_MIN | `30` |
| THRESHOLD_MAX | `240` |
| _BLOCK_ROWS | `512` |
| _DYNAMIC_RANGE | `128.0` |
| _BERNSEN_CONTRAST_SCALE | `75.0` |
| _SU_EDGE_DIVISOR | `5` |

### `class AlgorithmInfo`

一种阈值算法的元数据（下拉框分组、帮助文案、推荐参数的唯一来源）。

``window`` / ``k`` 是该算法的**推荐默认参数**：面板切到这个算法、CLI 没显式
给 ``--window/--k`` 时都用它。2026-11-23 在三张真实页（长边 ~2100px）上按
「F1（对 Sauvola 共识）+ 孤立噪点惩罚 + 墨量偏差 + 笔画核心保留」打分定标，
平台区内取最接近原有 25 / 0.2 的值（详见 :func:`recommended_params`）。

### `class RembgAlgorithm(ABC)`

阈值算法基类：**入口 = 灰度图，出口 = 文本掩码**。

子类只需实现 :meth:`thresholds`（全局算法返回一个整数阈值，局部算法返回
与图像同尺寸的阈值图）；文字/背景的判定统一在 :meth:`text_mask` 里做。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `thresholds(gray: 'np.ndarray', *, offset: int=0, window: int=REMBG_DEFAULT_WINDOW, k: float=REMBG_DEFAULT_K) -> 'int \| np.ndarray'` | 计算阈值：整数（全局）或 ``(H, W)`` 数组（局部）。 |
| `text_mask(gray: 'np.ndarray', *, offset: int=0, window: int=REMBG_DEFAULT_WINDOW, k: float=REMBG_DEFAULT_K) -> 'np.ndarray'` | **统一出口**：灰度 < 阈值 ⇒ ``True``（文字）。 |
| `shared_threshold(grays: 'list[np.ndarray]', *, offset: int=0) -> 'int \| None'` | **多张图合并**算一个公共阈值（同页左右裁图共享）。 |

##### `shared_threshold(grays: 'list[np.ndarray]', *, offset: int=0) -> 'int | None'`

**多张图合并**算一个公共阈值（同页左右裁图共享）。

默认返回 ``None``：局部算法逐像素定阈值，不能跨图共享。目前只有全局
算法 Otsu 覆盖本方法，把多张图的直方图合在一起算。

### `class OtsuAlgorithm(RembgAlgorithm)`

Otsu 大津法：与旧 ``rembg_page`` 的阈值计算逐位一致。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `thresholds(gray, *, offset=0, window=REMBG_DEFAULT_WINDOW, k=REMBG_DEFAULT_K)` | — |
| `shared_threshold(grays, *, offset=0)` | 多图合并：把各图非白像素的直方图相加，再算一次 Otsu。 |

##### `shared_threshold(grays, *, offset=0)`

多图合并：把各图非白像素的直方图相加，再算一次 Otsu。

⚠️ 单图时与 :meth:`thresholds` **逐位一致**（同一直方图 + 同一循环）；
多图时不需要把像素拼成一个大数组，峰值内存只多一张 256 长的直方图。

### `class LocalAlgorithm(RembgAlgorithm, ABC)`

局部算法的公共骨架：按行分块 → 每块定墨/纸 → 拼回整页掩码 → 整页收尾。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `thresholds(gray, *, offset=0, window=REMBG_DEFAULT_WINDOW, k=REMBG_DEFAULT_K)` | 局部算法的阈值是逐像素图，统一出口是 :meth:`text_mask` 而不是这里。 |
| `text_mask(gray, *, offset: int=0, window: int=REMBG_DEFAULT_WINDOW, k: float=REMBG_DEFAULT_K) -> 'np.ndarray'` | — |

### `class NiblackAlgorithm(LocalAlgorithm)`

Niblack：``T = mean - k × std``（k 取正值，内部固定为负号）。

### `class SauvolaAlgorithm(LocalAlgorithm)`

Sauvola：``T = mean × (1 + k × (std / R - 1))``，R=128。

### `class WolfJolionAlgorithm(LocalAlgorithm)`

Wolf-Jolion：``T = mean - k × (mean - M) × (1 - std / R)``。

``M`` 是整页最小灰度（全局极值），用于低对比度/光照不均的页。

### `class BernsenAlgorithm(LocalAlgorithm)`

Bernsen：局部对比度（max - min）。

对比度足够时取 ``(min + max) / 2``；对比度不足的平坦区按局部中值偏黑/偏白
直接判为文字/背景。``k`` 映射为对比度下限（``k × 75``，默认 0.2 → 15）。

### `class NickAlgorithm(LocalAlgorithm)`

NICK（Khurshid 等 2009）：``T = mean + k·sqrt(E[I²] − mean²)``，k 取负。

⚠️ ``sqrt(E[I²] − mean²)`` 就是局部标准差，所以窗口与 k 相同时 NICK 与
:class:`NiblackAlgorithm` **逐像素等价**（NICK 本质是「k 固定为 −0.2 的
Niblack」）。保留独立 key 只为与文献/其它工具的输出对照，并不是多一种效果。

### `class FengAlgorithm(LocalAlgorithm)`

Feng（Niblack 改良）：引入局部对比度与局部最小值。

``T = (1−α1)·m + α2·(s/Rs)·(m − M) + α3·M``，``M`` = 局部最小，
``α2 = k1·(s/Rs)²``、``α3 = k2·(s/Rs)²``；文献取 α1≈0.15、k1≈0.2、k2≈0.03。
``k`` 映射为 k1，k2 = 0.15·k1。
**简化**：Rs 用固定动态范围 128（论文在更大的窗口里估 Rs）。

### `class ParkerAlgorithm(LocalAlgorithm)`

Contrast / Parker 对比度阈值（Parker 1991 的局部规则，直接产出掩码）。

原法：``D = I − max(8 邻域)``（负梯度），对 ``D`` 取局部均值 ``M``、标准差
``S``，``D`` 明显低于 ``M`` 的像素判为文字边缘。这里照判据做：
``edge = D < M(D) − k·S(D)``（``k`` 是面板灵敏度）。

⚠️ 两个坑都是实测踩出来的，别再改回去：

1. **不能映射回「灰度 < 阈值」**：把判据改写成 ``T = max8 + M + k·S`` 后，
   纸面上 ``D = 0`` 的像素（占多数）会被算成 ``0 < M + k·S``，阈值正好压在
   纸面灰度上 ⇒ 干净合成纸上纸面误判 51%、真实页沿界栏一圈碎噪点。必须在
   D 空间判，``D = 0`` 天然不满足。
2. **要回填笔画内部**：判据只看边缘，笔画内部「邻域一样暗」⇒ 出来是空心
   描边。原法靠区域生长/像素聚合填补，这里用整页级的
   :meth:`_clean_mask`（去孤立噪点 + 回填暗洞）顶上。

**平坦区**：窗口里几乎没有明暗差时（对比度 < 整页对比度门槛），「比邻域
更暗」不成立，退化成 Bernsen 式中值判定（偏黑整窗判墨、偏白整窗判纸）。

### `class GatosAlgorithm(LocalAlgorithm)`

Gatos（简化）：局部背景估计 + 差值阈值。

原法是多阶段（Wiener 预处理 → Sauvola 粗分割 → 背景插值 → 差值阈值 →
形态学后处理）。这里保留核心一步：背景 ``B`` 用闭运算 + 3×3 模糊估计，
``T = B − τ``，``τ`` 取「粗分割为文字处 ``B − I`` 的均值」——整页只估一次
（下采样副本），因此每块用同一个 τ。
**省略**：Wiener 滤波、双线性背景插值、上采样与后处理。

### `class SuAlgorithm(LocalAlgorithm)`

Su（简化）：笔画边缘 + 边缘邻域均值/标准差定阈值。

原法：背景估计 → 局部最大/最小算对比度 → 对对比度做 Otsu 取「笔画边缘」
像素 → 以边缘邻域的统计量定阈值。这里保留这条主线，两处简化：

* 边缘检测用**小窗口**（``window / 5``，见 :func:`_su_edge_window`）：边缘
  本就是窄带，用整窗去算局部极值会把笔画两侧各半个窗口都算成「边缘」，带
  里纸面占多数 ⇒ 阈值被抬到纸面灰度附近，沿每根笔画留一圈碎噪点（纸面
  误判 29% → 2%）；
* 边缘对比度门槛 ``τc`` 与阈值都用整页标量/``k``：``T = m_edge − k·σ_edge``。

⚠️ 早期写成 ``(m + σ)/2``：边缘像素里混着大量纸面过渡点，均值偏高，双双
取半会把阈值压到纸上一点点 ⇒ 只剩最黑的笔芯、笔画断裂（真实页面实测墨量
8%，正常应在 20% 上下）。
**简化**：窗口不随笔画宽度自适应，省略背景补偿。

### `class HoweAlgorithm(LocalAlgorithm)`

Howe（简化）：拉普拉斯谷底判据 + 对比度/亮度门限。

原法把「标签与拉普拉斯符号一致」和「不连续性只贴在 Canny 边缘」写成一个
能量函数，用图割求全局最优。这里保留单点项并补两条门限：

* ``∇²I > 0``：灰度谷底（墨迹比周围暗）；
* 局部对比度 ≥ ``τc``（对比度图的整页 Otsu）：压掉平坦纸面；
* ``I < 局部均值 − k·σ``：只在「确实更暗」的地方落墨。

**简化**：省略图割连续性项与 Canny 边缘项，改用整页级的
:meth:`_clean_mask`（去孤立噪点 + 回填暗洞）。只留 ``∇²I > 0`` 一条判据时
实测整页 44% 变黑、完全不可读——这就是原法非有图割不可的原因。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `algorithm_groups() -> tuple[tuple[str, tuple[AlgorithmInfo, ...]], ...]` | 按分类分组：``((类名, (算法…)), …)``，顺序 = :data:`ALGORITHM_CATEGORIES`。 |
| `recommended_params(key: Optional[str]) -> dict` | 该算法的推荐默认参数 ``{"window": int, "k": float}``。 |
| `clamp_global_threshold(value: float) -> int` | 全局阈值夹到 [30, 240]（避免极端 offset 把整页推成全黑/全白）。 |
| `get_algorithm(key: Optional[str]) -> RembgAlgorithm` | 按 key 取算法实例；未知 key 抛 ``ValueError``（不静默回落）。 |
| `text_mask(gray: 'np.ndarray', algorithm: Optional[str]=None, *, offset: int=0, window: int=REMBG_DEFAULT_WINDOW, k: float=REMBG_DEFAULT_K) -> 'np.ndarray'` | 便捷入口：灰度图 → 文本掩码（等价于 ``get_algorithm(...).text_mask(...)``）。 |

#### `algorithm_groups() -> tuple[tuple[str, tuple[AlgorithmInfo, ...]], ...]`

按分类分组：``((类名, (算法…)), …)``，顺序 = :data:`ALGORITHM_CATEGORIES`。

面板据此插组标题；空分类不出现（加/删算法不必同步改这里）。

#### `recommended_params(key: Optional[str]) -> dict`

该算法的推荐默认参数 ``{"window": int, "k": float}``。

⚠️ 这是「每种算法一套默认值」的**唯一来源**：面板切算法、CLI 没给
``--window/--k``、历史参数缺键时都调这里，别在别处再抄一份数字。

未知 key（例如已下线算法的历史参数）回落阶段默认，不抛错——回填路径上
抛错会连带整个面板回填失败。

---

## `utils.sort_utils`

源码：[`utils/sort_utils.py`](../../utils/sort_utils.py)

自然排序工具（唯一排序键）：cover/menu 优先 + 数字感知页序。

用于文件/条目列表排序：``page2, page10`` 按数值 2 < 10 而非字典序；
古籍双页扫描件的 ``N-l``/``N-r`` 按"右侧页先读"配对。

2026-10-11 合并：原来这里有 ``natural_sort_key``（通用数字感知）与
``pdf_custom_sort_key``（古籍页序约定）两个键，语义重叠、实现两份。
现只保留一个 ``natural_sort_key``＝后者的分级骨架 + 前者的数字感知兜底，
**垫底的非页号文件也按数字自然序**排（``page10`` 不再排到 ``page2`` 前）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `natural_sort_key(file_path: str) -> tuple` | 生成自然排序键：cover/menu 优先，页号数值序，其余数字感知垫底。 |

#### `natural_sort_key(file_path: str) -> tuple`

生成自然排序键：cover/menu 优先，页号数值序，其余数字感知垫底。

参数:
    file_path: 文件路径或文件名（含扩展名），内部只取 basename。

返回:
    ``(优先级, ...)`` 元组，可直接用于 sort/sorted 的 key 参数：

    1. ``(0, 封面编号, 0, 文件名)`` —— ``cover*``（编号数字序，无编号=0）；
    2. ``(1, 0, 0, 文件名)`` —— ``menu``；
    3. ``(2, 页号, 侧边, 文件名)`` —— 形如 ``<页号>`` / ``<页号>-l`` /
       ``<页号>-r``（``_`` 亦可）：先按页号数值，再按侧边 ``r → l → 无后缀``
       （双页扫描件右侧页先读）；
    4. ``(999, 数字感知分段, 文件名)`` —— 其余文件：按文件名里的数字
       **数值**比较（``page2`` < ``page10``），垫在页号文件之后。

兜底键：
    每级末尾都追加**原文件名**（2026-10-11，沿 2026-09-26 审计结论）：
    ``page1.png`` 与 ``page01.png``、``1.png`` 与 ``01.png`` 的主键完全
    相同，而输入常来自顺序不确定的 ``iterdir()`` → 不加原名则两次运行
    可能给出不同页序（破坏幂等）。加原名后排序是全序，结果稳定。

示例:
    >>> files = sorted(["10.png", "2.png", "2-l.png", "2-r.png",
    ...                 "cover.png", "page10.png", "page2.png"],
    ...                key=natural_sort_key)
    >>> [f for f in files]
    ['cover.png', '2-r.png', '2-l.png', '2.png', '10.png',
     'page2.png', 'page10.png']

---

## `utils.string_utils`

源码：[`utils/string_utils.py`](../../utils/string_utils.py)

数字转中文等字符串辅助工具。

当前提供：

- ``num_to_chinese``：整数转中文数字（支持万以内）；
- ``num_to_ganzhi``：整数转**干支**（六十甲子，古籍册次/卷次常用）；
- ``format_page_number``：按「样式 + 前缀 + 后缀」拼出页码文本——第四步
  页码样式的**唯一组装处**（PDF 与预览共用同一份）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `num_to_chinese(num: int) -> str` | 将整数转换为中文数字（支持万以内）。 |
| `num_to_ganzhi(num: int) -> str` | 将整数转换为干支纪序（六十甲子）：1 → 甲子，2 → 乙丑，61 → 甲子。 |
| `format_page_number(num: int, style: str='chinese', prefix: str='', suffix: str='') -> str` | 按「样式 + 前缀 + 后缀」拼出页码文本（第四步页码的唯一组装处）。 |

#### `num_to_ganzhi(num: int) -> str`

将整数转换为干支纪序（六十甲子）：1 → 甲子，2 → 乙丑，61 → 甲子。

古籍的册次/卷次常用干支编号。天干 10 与地支 12 的最小公倍数是 60，
所以序号按 60 循环（超过 60 从头再来，不会越界）。非正整数退化为
阿拉伯数字，保证任何输入都有可打印的结果。

#### `format_page_number(num: int, style: str='chinese', prefix: str='', suffix: str='') -> str`

按「样式 + 前缀 + 后缀」拼出页码文本（第四步页码的唯一组装处）。

- ``chinese``：中文数字（五），``num_to_chinese``；
- ``arabic``：阿拉伯数字（5）；
- ``ganzhi``：干支（甲子，60 循环）；
- 认不出的样式按中文数字处理——老配置里可能存着别的值，回落成中文
  比抛异常或印出空串都好。

前缀/后缀是**原样拼接**的（不做空格补全）：想排「第 5 页」就把前缀写成
``"第 "``。空前缀/后缀表示只要数字本身。

---

## `utils.transparent_png`

源码：[`utils/transparent_png.py`](../../utils/transparent_png.py)

「白底 → 透明底」的 PNG 编码：**唯一实现**。

只作用于第三步「提交本次任务」写出的最终图片（``stages/rembg/*.png``），
不碰去底产物本身、也不碰 PDF。

为什么值得单独一个模块
----------------------
这个规则同时决定两件容易漂移的事：**哪些像素算白底**、**用哪种编码最省空间**。
散在调用方（``desktop/stages/rembg_stage.py``）里，下一处再要透明 PNG 就会
各抄一份、判据各写一套。

编码形态与实测（5000×4400 仿古籍页，见
``.workbuddy/perf/bench_transparent_submit_2026-09-30.py``）：

===========================  ==============  =========  ==================
页内容                        编码形态         体积        对比旧写法
                          （PNG 头）                   （Qt 直存 RGB24）
===========================  ==============  =========  ==================
纯黑白（type=1/2，主流）      位深 1 调色板    0.011MB     6.7× 小、3.2× 快
灰度（type=3）               位深 2~8 调色板  0.015MB     5× 小、3.3× 快
彩色（sealcolor 印章原色）    RGBA8          0.095MB     体积略增（必须无损）
===========================  ==============  =========  ==================

三条硬约定（改动前先读）
------------------------
1. **判据只看像素，不看 ``type`` 参数**。调用方传进来的是去底结果数组
   （可能是黑白、灰度或印章彩色），而 ``type`` 只是面板上的一个选择——
   按像素判定才不会写错编码形态。
2. **透明像素的 RGB 保持 255，不清零**。第四步缩略图是 JPEG，Qt 丢 α 时直接
   取 RGB；清零就会把缩略图显示成黑底（``tools/make_icon.py`` 里那套
   「清零防预乘淡边」的做法在这里**不适用**）。
3. ⚠️ PIL 的 ``save(mode="P", transparency=N)`` 里 N 是**首个透明项的调色板
   下标**（实现为写 ``b"\xff"*N + b"\x00"`` 再按调色板项数截断），不是灰度
   值：传 255 而调色板只有 2 项 → tRNS 变成 ``[255, 255]``，**一个透明项都
   没写进去**，而且不报错。位深不用手写：不传 ``bits`` 时 PIL 按调色板项数
   自动取 1/2/4/8。

### 模块常量

| 名称 | 值 |
| --- | --- |
| WHITE_LEVEL | `255` |
| PNG_COMPRESS_LEVEL | `6` |
| _GRAY_LEVELS | `256` |
| _COMPACT_PALETTE_MAX | `16` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `save_white_as_transparent(rgb: np.ndarray, path: str \| Path, *, compress_level: int=PNG_COMPRESS_LEVEL) -> dict` | 把「白底图」写成白底透明的 PNG，自动选最省的编码形态。 |
| `describe_encoding(rgb: np.ndarray) -> Optional[dict]` | 只算编码形态、不落盘（日志/护栏用，判据与 ``save_white_as_transparent`` 同源）。 |

#### `save_white_as_transparent(rgb: np.ndarray, path: str | Path, *, compress_level: int=PNG_COMPRESS_LEVEL) -> dict`

把「白底图」写成白底透明的 PNG，自动选最省的编码形态。

参数:
    rgb: (H, W, 3) 的 RGB 数组（``uint8``）；多于 3 通道时只用前 3 个。
    path: 输出 PNG 路径（调用方负责目录已存在）。
    compress_level: PNG 压缩级别（0~9）。

返回:
    ``{"encoding": "P"|"RGBA", "colors": int|None, "bits": int, "bytes": int}``，
    供调用方打日志/统计；失败会直接抛异常（不静默降级成白底）。

---

## `utils.units`

源码：[`utils/units.py`](../../utils/units.py)

长度单位换算常量（mm / inch / pt 互转的唯一定义处）。

这些值此前在 ``utils/page_layout.py``、``utils/pdf_utils.py``、
``functions/print.py`` 各写一份（``MM_PER_INCH = 25.4`` 三处、
``POINTS_PER_MM`` 两处），``utils/box_geometry.py`` 里还散着裸的 ``25.4``。
换算常量是**客观值**，本来就不该有第二份——改一处漏两处时又查不出来
（值都一样，不会报错，只会悄悄各走各的）。

依赖方向：本模块不 import 任何东西，是 ``utils`` 的最底层，任何层都可引用。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MM_PER_INCH | `25.4` |
| DEFAULT_RENDER_DPI | `300` |
| POINTS_PER_INCH | `72.0` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `mm_to_px(mm: float, dpi: float) -> float` | 毫米 → 像素（按给定 DPI）。 |
| `px_to_mm(px: float, dpi: float) -> float` | 像素 → 毫米（按给定 DPI）。 |

---

## `utils.version`

源码：[`utils/version.py`](../../utils/version.py)

版本号解析与比较（**纯规则**，无 Qt / 无重依赖）。

唯一用途是「检查更新」：把 GitHub Release 的 ``tag_name`` 与本机 ``config.VERSION``
比大小。放在 ``utils`` 而不是桌面侧，是因为它是纯字符串/数字规则——GUI 主进程
（``desktop/ui/menu.py``）要用，CLI 将来要报版本也随时能用，且**不能**把任何
重依赖（cv2/torch）带进主进程。

四条约定（改动前先读）
--------------------
1. **不抛异常**：输入来自网络（release tag 可能是 ``v2.0.4`` / ``2.0.4-rc1`` /
   ``release-2026`` 这类千奇百怪的串），解析失败一律退化成"不可比"，
   由 :func:`is_newer` 返回 ``False`` —— 宁可不说"有新版本"，也不谎报。
2. **数值比较，不是字典序**：``2.10.0 > 2.9.0``（字符串比会得出反的结果）。
3. **缺位补 0**：``2.0 == 2.0.0``，而 ``2.0.1 > 2.0``。
4. **预发布更旧**：``+build5`` 是构建元数据，**忽略**（不改变大小）；
   ``-rc1`` / ``-beta2`` 是预发布 ⇒ 同核时正式版更新。

::

    2.0.4      → (2, 0, 4)      非预发布
    v2.0.4     → (2, 0, 4)      非预发布（v/V 前缀剥掉）
    2.1.0-rc1  → (2, 1, 0)      预发布
    2.0.4+b57  → (2, 0, 4)      非预发布（构建元数据忽略）
    release    → ()             不可比

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `parse_version(text) -> tuple[int, ...]` | 版本串 → 数字元组；解析不出数字时返回 ``()``。 |
| `is_prerelease(text) -> bool` | 这个版本串是不是**预发布**（同核时比正式版旧）。 |
| `compare(left, right) -> int` | 两版本串比较：左大 ``1``、右大 ``-1``、相等或不可比 ``0``。 |
| `is_newer(latest, current) -> bool` | ``latest`` 是否比 ``current`` 新（＝本机该不该提示"有新版本"）。 |

#### `parse_version(text) -> tuple[int, ...]`

版本串 → 数字元组；解析不出数字时返回 ``()``。

``v2.0.4`` → ``(2, 0, 4)``；``2.1.0-rc1`` → ``(2, 1, 0)``；
``release`` → ``()``。只认**数字核**，前后缀（``v`` / ``rc1`` / ``+b57``）
一概不参与大小比较。

#### `is_prerelease(text) -> bool`

这个版本串是不是**预发布**（同核时比正式版旧）。

``+`` 之后是构建元数据（忽略，不影响）；数字核之后若出现**不以数字开头**
的段（``rc1`` / ``beta2`` / ``alpha``）即为预发布；``2.0.4-1`` 那种纯数字
附加段不算。``2.0.4`` / ``v2.0.4`` / ``2.0.4+b57`` 都不是预发布。

#### `compare(left, right) -> int`

两版本串比较：左大 ``1``、右大 ``-1``、相等或不可比 ``0``。

⚠️ 不可比（任一侧 :func:`parse_version` 为空）也返回 ``0`` —— 与
:func:`is_newer` 的"不可比就当没新版本"配套；需要区分"解析失败"的调用方
请自己先查 :func:`parse_version` 的长度。

#### `is_newer(latest, current) -> bool`

``latest`` 是否比 ``current`` 新（＝本机该不该提示"有新版本"）。

同核时只有"当前是预发布、最新不是"才算更新（``2.1.0-rc1`` → ``2.1.0``）。
任一侧解析失败都返回 ``False``：不可比时不说"有新版本"。

---

## `utils.yolo_utils`

源码：[`utils/yolo_utils.py`](../../utils/yolo_utils.py)

YOLO ONNX 检测封装：模型加载与页面内容框检测。

此模块封装了 YOLO 目标检测模型的使用，提供两个核心功能：

1. **模型加载** (`load_yolo_model`)
   延迟加载 + 模块级单例 + 双重检查锁，确保多线程下模型只加载一次。
   权重文件：`static/weights/` 下由 `utils.data_package.resolve_weights` 选出的
   **生效那一份**（目录里可同时存在 `bookcontent.onnx` 与多个
   `bookcontent-v<版本>.onnx`，只有一份生效；一份都没有时自动联网下载最新）。

   推理后端是 **ONNX Runtime（CPU）**，不再依赖 torch / ultralytics：
   打包产物只带 onnxruntime，启动与加载都快得多，也不再需要 GPU 相关探测。

2. **页面内容框检测** (`detect_content_boxes`)
   生效权重是**两类**模型，两类对一页而言互斥：

   - ``harfcontent``（半幅，即原 `bookcontent` 改名）——双栏排版中的**一栏**。
     双页扫描时一页出左右两栏，故按检测框水平中心与图像中线的关系分为
     left / right 两组，供 crop / cropremove 使用；
   - ``fullcontent``（整幅）——整页只有一个内容区（单页排版）。它**只有
     一个框**，不参与左右分割，否则会被中线误判成某一半。

   ⚠️ **类别名决定路由，不靠几何猜**：`harfcontent` 的框宽实测约 43%、
   `fullcontent` 约 95%，但单栏书的 ``harfcontent`` 框也可能横跨整幅
   （实测最宽 98.5%）。用宽度阈值区分二者并不可靠，所以一律按模型的
   **类别号**路由（类别号由 `model.names` 按**类名**解析，见
   :func:`_content_class_ids`）。

   模型偶尔会在同一页同时给出两类（实测把推理尺寸调到 1280 时会出现
   「整幅-半幅-整幅-半幅」四个框），因此检测后按**互斥规则**强制消解
   （见 :func:`resolve_content_boxes`）：窄整幅剔除 → 双半幅压制整幅 →
   单半幅与整幅比置信度。返回结果保证两类互斥，`notes` 说明触发了哪条规则。

左右分割算法（仅对半幅）:
    以图像宽度一半为分界线，检测框中心 cx < w/2 归入 left，否则归入 right。
    每组按面积降序排序，调用方取 [0] 即可获得最大候选框。

### 模块常量

| 名称 | 值 |
| --- | --- |
| DEFAULT_IMGSZ | `640` |
| CONF_THRESHOLD | `0.25` |
| IOU_THRESHOLD | `0.7` |
| PAD_VALUE | `114` |
| CONTENT_CLASS_HARF | `"harfcontent"` |
| CONTENT_CLASS_FULL | `"fullcontent"` |
| _YOLO_MODEL | `None` |
| _LOAD_SECONDS | `0.0` |
| FULL_MIN_WIDTH_RATIO | `0.7` |

### `class OnnxYoloModel`

ONNX Runtime（CPU）推理封装，对外保持与旧 YOLO 模型同形的 ``names``。

:meth:`raw_boxes` 返回与 :func:`resolve_content_boxes` 约定一致的原始框
列表 ``[(cls_id, conf, x1, y1, x2, y2), …]``，已经完成 letterbox 还原与 NMS。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(weights: Path)` | — |
| `warm_up() -> None` | 跑一次空推理，把首次推理的惰性初始化坐实（多线程下不会重复初始化）。 |
| `raw_boxes(image_bgr: np.ndarray, conf_threshold: float=CONF_THRESHOLD, iou_threshold: float=IOU_THRESHOLD) -> List[tuple]` | 执行一次推理，返回 ``[(类别号, 置信度, x1, y1, x2, y2), …]``。 |

### `class ContentBoxes(NamedTuple)`

一页的内容框检测结果（**已按互斥规则消解**），按类别分流。

属性:
    left_boxes: 半幅框中中心在中线左侧的（面积降序）。
    right_boxes: 半幅框中中心在中线右侧的（面积降序）。
    full_boxes: 整幅框（面积降序，至多一个）。
    notes: 互斥消解**实际触发**的规则说明（人读，供调用方打日志）；
        没有触发任何规则时为空元组。消解之后两类必然互斥，
        因此 left/right 与 full 不会同时非空。

每个 box = ``(x1, y1, x2, y2, area, conf)``，坐标为整数像素值。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `model_path() -> Path` | **当前生效**的 YOLO 权重路径（解析规则只此一处）。 |
| `is_model_loaded() -> bool` | 本进程是否已加载过 YOLO（常驻服务用它对外汇报，便于确认复用）。 |
| `load_seconds_used() -> float` | 本进程**实际执行**加载模型时花掉的秒数；没加载过则为 0.0。 |
| `load_yolo_model() -> OnnxYoloModel` | 延迟加载 ONNX 模型并返回单例实例。 |
| `resolve_content_boxes(raw_boxes, img_w: float, harf_id: int, full_id: int) -> Tuple[List[tuple], List[tuple], List[tuple], Tuple[str, ...]]` | 按**互斥规则**消解 harfcontent / fullcontent，返回 (left, right, full, notes)。 |
| `detect_content_boxes(image_bgr: np.ndarray, model: object) -> ContentBoxes` | 使用 YOLO（ONNX Runtime）检测页面内容框，按类别分流并按**互斥规则消解**。 |

#### `model_path() -> Path`

**当前生效**的 YOLO 权重路径（解析规则只此一处）。

权重路径同时被三处用到——真正加载模型、给用户打印、以及常驻 YOLO 服务的
身份指纹（见 `functions/yolo_service.py`）。三处各写一遍候选列表迟早会
漂移，所以统一收在这里。

⚠️ 权重目录里可能同时躺着 ``bookcontent.onnx`` 与 ``bookcontent-v105.onnx``：
到底是哪一份由 ``utils/data_package.resolve_weights`` 按 sidecar 判定
（多个权重只有一个生效），这里**不写死文件名**。

返回:
    生效权重文件的绝对路径（绝对路径形态见 ``utils.data_package``）。

异常:
    FileNotFoundError: 权重目录里一份可用权重都没有（安装损坏 / 用户清空了
        目录）。此时调用方（:func:`load_yolo_model`）会尝试联网补齐。

#### `load_seconds_used() -> float`

本进程**实际执行**加载模型时花掉的秒数；没加载过则为 0.0。

调用方（常驻服务）据此把这笔开销**单独报一次**，而不是算进某一张图的
检测耗时——"第一张图要 5 秒"看起来像图的问题，其实是模型在加载。

#### `load_yolo_model() -> OnnxYoloModel`

延迟加载 ONNX 模型并返回单例实例。

使用双重检查锁定（double-checked locking）确保线程安全：
先无锁检查 → 再加锁检查 → 最后加载，避免每次调用都竞争锁。

⚠️ 单例只保证**进程内**复用。跨进程复用模型要靠常驻服务
（`functions/yolo_service.py`）——每次点「检测」都是新的 worker 子进程，
进程一退模型就没了，这里再单例也救不了第二次调用。

返回:
    :class:`OnnxYoloModel` 实例（CPU 推理）。

异常:
    FileNotFoundError: 权重目录里一份 ONNX 权重都没有，**且**联网补齐也失败
        （见 :func:`_resolve_or_fetch_weights`）。

#### `resolve_content_boxes(raw_boxes, img_w: float, harf_id: int, full_id: int) -> Tuple[List[tuple], List[tuple], List[tuple], Tuple[str, ...]]`

按**互斥规则**消解 harfcontent / fullcontent，返回 (left, right, full, notes)。

与参考实现 `gujitrain/test/predict_bookcontent.py::resolve_boxes` **同规则**
（规则顺序即优先级）：

1. **窄整幅剔除**：整幅框宽必须 > ``img_w × FULL_MIN_WIDTH_RATIO``（0.70），
   否则判为失败检测直接剔除；
2. **双半幅压制整幅**：harfcontent ≥ 2 个 → 整幅框一律不存在（全删）——
   两栏都检出来了，整幅一定是错的；
3. **单半幅与整幅比置信度**：harfcontent 恰好 1 个 → 取置信度最高的整幅框
   与它比，整幅**严格更高**才留整幅（平局留半幅）；没有 harfcontent 时
   整幅原样保留。

参数:
    raw_boxes: 模型原始输出 ``[(cls_id, conf, x1, y1, x2, y2), …]``，未过滤。
    img_w: 图像宽度（规则1 的基准）。
    harf_id / full_id: 两类各自的类别号；``-1`` 表示该类不存在。

返回:
    ``(left_boxes, right_boxes, full_boxes, notes)``。前三个均为面积降序的
    ``(x1,y1,x2,y2,area,conf)``；``notes`` 是消解说明（人读，只含**真的触发**
    的规则）。

⚠️ 「两类互斥」是就**已登记的两个类别**而言的：未知类别（将来若再添类别）
一律按半幅处理、且**不参与**上述三条规则的计数与置信度比较——既不丢框，
也不会让它误压制整幅框。真出现第三类时，应把它当作新的语义在
`PageBoxes` / 槽位约定里显式建模，而不是靠这里兜底。

#### `detect_content_boxes(image_bgr: np.ndarray, model: object) -> ContentBoxes`

使用 YOLO（ONNX Runtime）检测页面内容框，按类别分流并按**互斥规则消解**。

算法:
1. 模型推理，取全部框的 ``(类别, 置信度, 坐标)``；
2. 按类别号分流（``fullcontent`` 与其余分开）；
3. 调用 :func:`resolve_content_boxes` 消解两类冲突（窄整幅剔除、双半幅压制
   整幅、单半幅与整幅比置信度），保证返回结果**两类互斥**；
4. 半幅框按中线分左右，各组按面积降序（最大框排在 [0]）。

参数:
    image_bgr: BGR 格式图像（cv2 读取的默认格式）。
    model: :class:`OnnxYoloModel` 实例。

返回:
    :class:`ContentBoxes`（已消解；`notes` 说明触发了哪条规则）。

---
