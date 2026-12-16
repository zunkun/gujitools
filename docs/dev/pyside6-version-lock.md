# PySide6 / Qt 版本锁定与升级须知（开发者）

> 一句话：**我们锁在 Qt 6.10 线，而且不打算靠升级解决 Wayland 冻屏** ——
> 那个 bug（`QTBUG-135335`）在 6.12 里一样存在，实测对比过源码。
> 另外 **Windows 还有一条独立的 `Qt6Gui.dll` 空屏空指针崩溃**（`screenForPosition`），
> 6.10 / 6.11 / 6.12 / dev 都未修，锁 6.10 也躲不开，靠二进制补丁 + 启动守卫解决，
> 见 [qt-screen-null-patch.md](qt-screen-null-patch.md)。
> 想升级的人先读完第 3、4 节，再按第 5 节的清单动手。
>
> 文中每条对外结论都标了可点开的出处（上游 bug、Qt 源码 tag、官方文档、PyPI），
> **出处总表见 [第 8 节](#8-参考链接出处总表)**。链接若失效，按 8.4 的检索方式找回。

## 1. 锁在哪（改版本必须同时改这四处）

| 位置 | 内容 |
| --- | --- |
| `requirements.txt` | `PySide6>=6.10.0,<6.11` |
| `build.py` | `PySide6_Essentials>=6.10.0,<6.11` |
| `build.py` | `PySide6_Addons>=6.10.0,<6.11` |
| `build.py` | `shiboken6>=6.10.0,<6.11` |

⚠️ 这四处是**一个整体**：`build.py` 把 PySide6 拆分包装进独立 vendor 目录
（元包与拆分包文件重叠，只装拆分包），只改 `requirements.txt` 会让**开发环境与
打包环境版本不一致**，而 PyInstaller 不会为这种事报错，只会在运行期炸。

⚠️ 运行时版本校验：`build.py` 里的依赖探针会 `import PySide6` 并核对
`shiboken6` 版本；两边不同版本会在启动时就崩（`shiboken` ABI 不匹配）。

## 2. 为什么锁在 6.10（四条，全是踩出来的）

### 2.1 Windows 10 支持上限

Qt 官方口径：**Qt 6.12 是最后一个支持 Windows 10 的版本**。上限必须存在，
否则哪天构建环境静默装到 6.13+，Win10 用户的支持就没了，而且**不会有任何人
报错**——程序照常构建、照常启动，只是 Win10 用户打不开。

出处：[Qt 6.12 Supported Platforms](https://doc.qt.io/qt-6/supported-platforms.html)
（原文 `Note: Qt 6.12 will be the last version to support Windows 10.`，
该页同时列出 6.12 支持的 Win10 版本为 `1809 or later`）。

### 2.2 6.11.2 / 6.11.3 的 Windows 原生崩溃（已定位：Qt6Gui 空屏空指针）

2026-11 打包版实测：这两个补丁版本出现过原生崩溃（不是 Python 异常，日志里
只有访问违例）。**2026-12-16 已定位**：崩在 `Qt6Gui.dll` 的
`QHighDpiScaling::screenForPosition` → `QScreen::geometry()`，根因是
`platformScreen->screen()` 返回 null 时没有判空（Windows 高 DPI /
`WM_NCHITTEST` 路径，显示器重配置瞬间触发）。

⚠️ **锁 6.10 躲不开**：实测 Qt 6.10.3 的 `Qt6Gui.dll` 里同样两处没有判空
（6.12.1 / dev 分支源码也一样，2026-12-16 核验）。真正的解决办法是二进制补丁
（`tools/patch_qt_screen_null.py` + 构建期重打）和启动期守卫
（`utils/qt_screen_guard.py`，开发环境与打包产物都跑），详见
[qt-screen-null-patch.md](qt-screen-null-patch.md)。

### 2.3 6.11 起 qfluentwidgets 的 SpinBox 内部输入框被压成 1px

`QAbstractSpinBox` 从 6.11 起按“控件已有布局”的方式排内部 `QLineEdit`，把
qfluentwidgets 的 SpinBox 输入区压到 **1px**（数值看不见，但能输入）。
兜底在 `desktop/components/common/safecomponents.py::keep_spin_text_visible`
（给内部输入框一个下限宽度，6.10 上视觉零变化）。

实测（2026-12-01）：

| Qt | 内部 `QLineEdit` 宽度 | 经 `keep_spin_text_visible` 后 |
| --- | --- | --- |
| 6.10.3 | 108px | 108px（无变化） |
| **6.12.0** | **1px** | 74px（兜底有效） |

⇒ **6.12 里这个问题还在**，升级必须保留该兜底。

（成因没有逐行追溯到某个 Qt 提交：这块几何计算在 `qabstractspinbox.cpp` 里，
想看两版差异可直接对比
[v6.10.3](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/widgets/qabstractspinbox.cpp?h=v6.10.3)
与 [v6.12.0](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/widgets/qabstractspinbox.cpp?h=v6.12.0)。
上表是行为实测，够用来判断“要不要留兜底”。）

### 2.4 Linux wheel 的 glibc 下限

6.11 起的 Linux wheel 是 `manylinux_2_34`（glibc 2.34 ⇒ Ubuntu 22.04+）。
若要支持 Ubuntu 20.04（glibc 2.31），得降到 6.8.x（`manylinux_2_28`）。

出处：[PyPI - PySide6 6.12.0 文件列表](https://pypi.org/project/PySide6/6.12.0/#files)
（`pyside6-6.12.0-cp310-abi3-manylinux_2_34_x86_64.whl`；同版本另有
`manylinux_2_39_aarch64`、`macosx_14_0_universal2`、`win_amd64`、`win_arm64`）。
`manylinux_x_y` 这个标签的含义见 [PEP 600](https://peps.python.org/pep-0600/)：
`x_y` 就是**要求的最低 glibc 版本**。

## 3. Wayland 冻屏：一个不属于我们的 bug

### 3.1 现象（用户 2026-12-01 报障，追了一整天）

> 打开图片预览弹窗 → 关掉 → 页面不再变化；点按钮也不变，但**点图片还能再弹一次**
> （弹窗里是新图）。

即：**输入与逻辑全正常，只有画面停在最后一帧**。Python 栈上看不到任何异常——
没有卡顿看门狗、没有鼠标抓取、没有模态窗，日志一片空白。

### 3.2 根因：`QTBUG-135335`（上游，未修）

[**QTBUG-135335** — *Qt widgets don't always repaint in response to expose events*](https://qt-project.atlassian.net/browse/QTBUG-135335)
（报告人 Vlad Zahorodnii / KWin，指派 Tor Arne Vestbø，**影响版本仅 6.10**，
状态 `Reported`，无修复版本，最后更新 2025-11-21）：

> QtWayland QPA 依赖“发了 expose 客户端就会重绘”这个假设；但 widget 程序里
> 常常相反——QPA 发了 expose，`QWidgetRepaintManager` **直接把请求丢掉**。

> 注：`bugreports.qt.io/browse/QTBUG-135335` 现在会 302 跳到上面这个
> `qt-project.atlassian.net` 地址，两个都能开，**收藏请用后者**。

“被遮住就停帧”是合成器侧的正式机制，不是 Qt 私货：xdg-shell 协议第 6 版起有
`xdg_toplevel.suspended` 状态 ——
[wayland-protocols / xdg-shell.xml `entry name="suspended" value="9" since="6"`](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/stable/xdg-shell/xdg-shell.xml)。

完整链条是：

```
图片预览弹窗盖住主窗  → 主窗被合成器置为 suspended（isExposed = False）
关掉弹窗            → 合成器恢复 + QtWayland 发 expose 要求出新帧
                    → QWidgetRepaintManager 认为“尺寸没变、没脏区”，丢掉
                    ⇒ 整页停在最后一帧（点击/状态/日志全部正常）
```

Mutter 侧这套 suspend 计算本身就很脆，另有一个**方向相反**的已确认问题可作旁证：
[Launchpad #2174026 *Covered windows with a hidden subsurface are never suspended*](https://bugs.launchpad.net/ubuntu/+source/mutter/+bug/2174026)
—— 窗口被完全遮住、却因为某个隐藏 subsurface 一直拿到 suspend inhibitor，
**始终进不了 suspended**。同一份 `update_suspend_state()` / `meta-window-actor.c`
代码，一个方向是“该停没停”，我们遇到的是“该恢复没恢复”。

### 3.3 为什么决定“不靠升级解决”

2026-12-01 直接对比 `v6.10.3` 与 `v6.12.0` 两个 tag 的源码：

| 源码（点开即是该 tag 的原文） | 结论 |
| --- | --- |
| [`QWidgetWindow::handleExposeEvent()`](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetwindow.cpp?h=v6.12.0)（53 行） | **逐字相同**（[6.10.3](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetwindow.cpp?h=v6.10.3) vs [6.12.0](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetwindow.cpp?h=v6.12.0)） |
| [`QWidgetRepaintManager::sync(QWidget*, QRegion)`](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetrepaintmanager.cpp?h=v6.12.0) | **逐字相同**；整个 `.cpp` 两版只差两段注释和一个 include（[6.10.3](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetrepaintmanager.cpp?h=v6.10.3) vs [6.12.0](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetrepaintmanager.cpp?h=v6.12.0)） |
| [Qt 6.12 release-note（2942 行）](https://code.qt.io/cgit/qt/qtreleasenotes.git/plain/qt/6.12.0/release-note.md) | 搜不到 `QTBUG-135335` |

⇒ 6.12 里“收到 expose、但不脏就不重画”的逻辑一点没动，**升上去照样冻**。

自己复核（不用装 6.12，直接抓两个 tag 的原文来 diff）：

```bash
for t in v6.10.3 v6.12.0; do
  for f in qwidgetrepaintmanager qwidgetwindow; do
    curl -sL "https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/$f.cpp?h=$t" \
      -o "/tmp/$f-$t.cpp"
  done
done
diff -u /tmp/qwidgetrepaintmanager-v6.10.3.cpp /tmp/qwidgetrepaintmanager-v6.12.0.cpp | head
diff -u /tmp/qwidgetwindow-v6.10.3.cpp        /tmp/qwidgetwindow-v6.12.0.cpp        | head
# 顺手查发布说明里有没有提这个编号（有输出 = 修了）
curl -sL "https://code.qt.io/cgit/qt/qtreleasenotes.git/plain/qt/6.12.0/release-note.md" \
  | grep -i "135335\|repaint\|expose"
```

⚠️ 上面这组命令是**唯一可信的“修没修”判据**。上游 bug 页状态会滞后（
`Reported` 里也可能已经合了补丁），所以每轮升级前都跑一次，别只看 bug 状态。
（顺带：`v6.12.1` 这个 tag 已经存在了——**tag 存在不等于修了**，把上面 `?h=` 换成它再 diff 一遍。
2026-12-16 已复核：**`v6.12.1` 仍未修复**——`QWidgetWindow::handleExposeEvent()` 无相关改动，
`QWidgetRepaintManager::sync()` 的 `!isDirty()` 早退分支仍在（`store->size() == tlw->size()` 时
仍直接 `flush(exposedRegion)` 返回、不重绘）；6.12.1 里该文件唯一相关改动是
「Widgets: resize outdated backing stores on expose」（修的是 unexposed resize 后
backing store 仍为旧尺寸，另一个问题）。`QTBUG-135335` 状态仍是 `Reported`、
无 Fix Version；6.12.1 release-note 也搜不到该编号。）

### 3.4 我们的两条应对（都已落地）

| 措施 | 位置 | 说明 |
| --- | --- | --- |
| **Linux 默认走 XWayland（xcb）** | `desktop/ui/qt_platform.py` + `desktop/app.py::main` | 同一份代码 xcb 下完全正常（用户实测）。判定：只 Linux、只 Wayland 会话、有 `DISPLAY`、xcb 插件在位、不覆盖用户已设的 `QT_QPA_PLATFORM` |
| **expose 兜底** | `desktop/ui/expose_repaint.py` | 仅在原生 Wayland 生效；只在“未暴露 → 暴露”那一跳替窗口补一次 `update()`，把重绘引回 repaint manager 不丢的脏区路径 |
| **手动画回来** | `Ctrl+Shift+R` | `desktop/ui/surface_resume.py::revive_window`：逐层复位 `updatesEnabled` → `update/repaint` → 原生 unmap/map，并把前后状态写进日志 |

开关与环境变量：

```bash
# 想用原生 Wayland（自动带上 expose 兜底）
GUJI_QPA_PLATFORM=wayland hupper --shutdown-interval 2 -m desktop

# 其余取值同理（xcb / offscreen 任意值），优先级高于 QT_QPA_PLATFORM
GUJI_QPA_PLATFORM=xcb hupper --shutdown-interval 2 -m desktop
```

验证兜底有没有生效：`~/Documents/guji/logs/crash.log` 里搜 `[expose]`
（触发一次记一行，2 秒节流）。**正常使用不该频繁出现**。

### 3.5 上游修好之后要做什么

1. 把 `desktop/ui/qt_platform.py::pick_linux_platform` 的默认值从 `"xcb"` 改回不切
   （或直接让 `prefer_xwayland()` 恒返回 `None`），删掉 `desktop/app.py` 里的调用；
2. 删掉 `desktop/app.py` 里 `platformName() == "wayland"` 条件下的 `SurfaceWatch` 安装；
3. `expose_repaint.py` 与 `surface_resume.py` 连同两个自测模块一起删；
4. 再按第 5 节升级 Qt。

## 4. 6.12.0 能不能升（2026-12-01 实测结论）

| 检查项 | 结果 |
| --- | --- |
| 有没有 py3.10 轮子 | 有：`pyside6-6.12.0-cp310-abi3-manylinux_2_34_x86_64.whl`（[PyPI 文件列表](https://pypi.org/project/PySide6/6.12.0/#files)，轮子上传 2026-10-08） |
| 版本性质 | **LTS**：官方公告 [*Qt 6.12 LTS Released!*](https://www.qt.io/blog/qt-6.12-released)（2026-09-30），原文 “gets maintenance over a 5-year period” |
| 依赖兼容 | 独立 venv 装 6.12.0 + `qfluentwidgets 1.11.3`：相关 10 个自测模块 **225 项断言全绿**（与 6.10.3 同子集结果一致） |
| 冻屏是否修复 | **否**（见 3.3） |
| SpinBox 1px | **仍在**（1px → 兜底后 74px，见 2.3） |
| 6.11 那次原生崩溃 | 已定位为 Windows `QScreen` 空屏空指针；6.10.3 / 6.12.1 / dev 同样未修 ⇒ **与升级无关，靠补丁/启动守卫**（见 [qt-screen-null-patch.md](qt-screen-null-patch.md)） |

**结论**：能升，但**升了也不会让冻屏消失**；升级的唯一理由是 LTS / 安全更新。

## 5. 后续开发注意事项

### 5.1 升级 / 降级 Qt 的检查清单

1. **四处 pin 一起改**（第 1 节），版本区间写成 `>=X.Y.Z,<X.(Y+1)`，上限别放开
   （Win10 支持由 Qt 版本决定）。
2. `pip install -r requirements.txt` 后在干净环境跑相关自测：
   ```bash
   python tests/gui_selftest.py --only preview_zoom,image_context_menu,expose_repaint,qt_platform,surface_resume,layering,no_debug_prints,defaults_drift,resource_lifecycle
   ```
   （`--only` 跑全量会因缺 TEARDOWN 模块在退出时报
   `QThread: Destroyed while thread is still running`，属既有现象。）
3. 手动检查 **SpinBox / DoubleSpinBox 的数值是否可见**（6.11+ 的回归）；
   所有 Spin 必须走 `safecomponents` 里的封装，别直接 `qfluentwidgets.SpinBox`。
4. Windows 上**实测打包版**（6.11.2/3 那次崩溃只有真机能复现）；并确认 Qt
   空屏补丁在位：`python tools/patch_qt_screen_null.py --check` 应见
   `已补丁（2 处）`（启动守卫 `utils/qt_screen_guard.py` 也会在每次启动时
   自动检查/补打；开发环境重装 PySide6 后同样生效）。
   ⚠️ 若升级后的 Qt 已经在上游修掉 `screenForPosition`（守卫/工具报
   「只找到 0 处补丁点 / 模式不符」而拒绝修改），按
   [qt-screen-null-patch.md](qt-screen-null-patch.md) 第 6 节撤掉补丁步骤与守卫。
5. 打包冒烟：`build.py` 之后跑一次 `GUJI_GUI_SELFTEST=1`（退出码 0 才算过）。

### 5.2 不要为了某个 bug 顺手升级 Qt

Qt 小版本之间有原生崩溃级别的回归（6.11.2/3 就是例子）。升级是**独立的一次
改动**：单独提交、单独验证、单独回滚。

### 5.3 新增“盖住宿主窗口的临时窗”时要知道的事

原生 Wayland 下，任何**盖满主窗的子窗口**（图片预览、编辑器、文件框…）关掉后
都可能触发 3.2 那条链。目前有两道兜底，**不需要每个弹窗各挂一次钩子**：

- 默认平台是 `xcb`（这条路上没有该 bug）；
- 万一强制 Wayland，`SurfaceWatch` + `expose_repaint` 会兜住（关窗 120ms 后检查、
  expose 由未暴露转暴露时补一次整窗重绘）。

⚠️ **不要用 `QWidget.hide()/show()` 去逼重绘**：那会触发 `hideEvent`，而详情页的
`hideEvent` 会**释放预览位图**、停掉实时预览，等于把页面状态一起搞坏。要重绘就
`update()`；真要重映射原生窗口，用 `QWindow.setVisible(False/True)`。

### 5.4 不要依赖 PySide6 的私有枚举

`Qt::WA_WState_Exposed`（判断控件是否曾收到 expose）在 PySide6 里**不存在**，
`testAttribute` 会直接抛 `AttributeError`。类似的 Qt 私有项一律不要用；
能用的只有 `QWindow.isExposed()`（窗口层）。

### 5.5 判定“卡顿 / 点不动”时先分层

本项目已经踩过太多次“看起来卡死、其实只是画面不动”，排查请按层来：

| 层 | 看什么 | 结论走向 |
| --- | --- | --- |
| 事件到没到 | `crash.log` 里 `[click] 按下 …` 有没有 | 没有⇒输入没到进程（抓取/窗口系统） |
| 处理没处理 | `[click] … 命中=… 送达=… 重绘=N` | 送达=否⇒被 Qt 吞了；送达=是 重绘=0⇒刷新层 |
| 画面更没更新 | `QWindow.isExposed()`、`[expose]` 兜底日志 | 未暴露⇒本节这个 bug |

`Ctrl+Shift+R` 会打印复位前后的完整状态（`visible / enabled / updatesEnabled /
minimized / winExposed / active / app`），是判定“卡在哪一层”的最快入口。

### 5.6 自测在本机本来就有失败项

全量 `tests/gui_selftest.py` 在 Linux 开发机上**不是全绿**：`app_menu` 的用例
断言的是 Windows 路径规则（`C:\books\…`），以及沙箱的批量删除守卫会打断聚合
用例（`[safe-delete]`）。评估某次改动/某个 Qt 版本时，用**相关模块子集**做 A/B，
不要拿“全量是否全绿”当判据。

## 6. 附：复现与验证

```bash
# 1) 默认（xcb）：正常
hupper --shutdown-interval 2 -m desktop

# 2) 强制原生 Wayland：验证 expose 兜底
GUJI_QPA_PLATFORM=wayland hupper --shutdown-interval 2 -m desktop
#   操作：双击图片 → 关掉弹窗 → 切到另一张图 → 点按钮
#   看：页面是否跟着变；日志里 grep '[expose]'

# 3) 画面冻住时的手动出口（不必重启）
#   主窗口内按 Ctrl+Shift+R，然后 grep '[surface] 复位' 看前后状态
```

## 7. 相关文件

| 文件 | 作用 |
| --- | --- |
| `desktop/ui/qt_platform.py` | Linux 平台插件选路（默认 xcb）+ `GUJI_QPA_PLATFORM` 开关 |
| `desktop/ui/expose_repaint.py` | `QTBUG-135335` 兜底：expose 后按需整窗重绘 |
| `desktop/ui/surface_resume.py` | Wayland surface 复位 + `Ctrl+Shift+R` + 常驻巡检（仅 Wayland） |
| `desktop/components/common/safecomponents.py` | Spin 输入框可见性兜底（6.11+） |
| `tests/selftests/ui/qt_platform.py` | 平台选路的边界用例（9 项） |
| `tests/selftests/ui/expose_repaint.py` | 兜底判据用例（6 项） |
| `tests/selftests/ui/surface_resume.py` | surface 复位用例（21 项） |
| `utils/qt_screen_guard.py` | **Windows 空屏崩溃**启动期守卫（不改已补丁，未补且版本模式匹配才补） |
| `tools/patch_qt_screen_null.py` | 二进制补丁命令行工具（`--check/--patch/--verify/--restore`） |
| `tests/selftests/safety/qt_screen_null_patch.py` | 空屏补丁/启动守卫自测（23 项） |
| [qt-screen-null-patch.md](qt-screen-null-patch.md) | 空屏崩溃根因、上游状态与补丁/守卫说明 |

## 8. 参考链接（出处总表）

> 本节链接于 **2026-12-01 逐个核验可访问（HTTP 200）**。以后每次改这段结论
> （升级、撤兜底）请顺手再核一遍，并把核验日期改掉。

### 8.1 上游 bug 与协议规范

| 链接 | 是什么 | 为什么留它 |
| --- | --- | --- |
| [QTBUG-135335](https://qt-project.atlassian.net/browse/QTBUG-135335) | *Qt widgets don't always repaint in response to expose events*（Qt 6.10，`Reported`，指派 Tor Arne Vestbø） | **我们的冻屏就是它**；升级前先看它有没有 `Fix Version` |
| [bugreports.qt.io/browse/QTBUG-135335](https://bugreports.qt.io/browse/QTBUG-135335) | 旧域名，302 跳到上一条 | 老文档/聊天记录里给的多是这个，能用但别收藏 |
| [xdg-shell.xml（`suspended`，`value=9`，`since=6`）](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/stable/xdg-shell/xdg-shell.xml) | 协议层“被遮住就停帧”的定义 | 解释为什么 `isExposed()` 会变 False —— 这是**正常协议行为**，不是 Qt 抽风 |
| [Launchpad #2174026](https://bugs.launchpad.net/ubuntu/+source/mutter/+bug/2174026) | *Covered windows with a hidden subsurface are never suspended*（Mutter 46.2 / Ubuntu 24.04） | 同一套 `update_suspend_state()` 的**反向**故障，说明这块状态机本身很脆 |

### 8.2 Qt 源码（按 tag 对照，判断“修没修”的唯一硬证据）

| 链接 | 用途 |
| --- | --- |
| [`qwidgetrepaintmanager.cpp` @ v6.10.3](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetrepaintmanager.cpp?h=v6.10.3) / [@ v6.12.0](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetrepaintmanager.cpp?h=v6.12.0) | `sync(QWidget*, QRegion)`：**丢掉 expose** 的那段逻辑 |
| [`qwidgetwindow.cpp` @ v6.10.3](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetwindow.cpp?h=v6.10.3) / [@ v6.12.0](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetwindow.cpp?h=v6.12.0) | `handleExposeEvent()`：expose 的入口 |
| [`qabstractspinbox.cpp` @ v6.10.3](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/widgets/qabstractspinbox.cpp?h=v6.10.3) / [@ v6.12.0](https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/widgets/qabstractspinbox.cpp?h=v6.12.0) | 2.3 那个 SpinBox 1px 的几何计算所在 |
| [`qtbase` 源码树 @ v6.12.0](https://code.qt.io/cgit/qt/qtbase.git/tree/src/widgets/kernel?h=v6.12.0) | 想换别的文件时，从这儿改路径 |
| [Qt 6.12.0 release-note](https://code.qt.io/cgit/qt/qtreleasenotes.git/plain/qt/6.12.0/release-note.md) | 官方修复清单；搜不到编号 = 没修。换版本时把 URL 里的 `6.12.0` 改掉即可 |

判读规则（照 3.3 的命令跑完）：

- `sync()` / `handleExposeEvent()` **有 diff**，且改动涉及“expose 时强制 markDirty / 不再提前 return”
  ⇒ 上游修了，可以按 3.5 撤兜底；
- 只有注释/格式变化、release-note 无该编号 ⇒ **没修**，兜底继续留着。

### 8.3 版本与平台事实

| 链接 | 记的是什么事实 |
| --- | --- |
| [PyPI · PySide6 6.12.0](https://pypi.org/project/PySide6/6.12.0/) | 6.12.0 存在、轮子清单、上传时间 2026-10-08 |
| [PyPI · PySide6 6.12.0 #files](https://pypi.org/project/PySide6/6.12.0/#files) | `cp310-abi3-manylinux_2_34_x86_64` 等 5 个轮子（判断能否装、要什么 glibc） |
| [Qt 6.12 LTS Released!](https://www.qt.io/blog/qt-6.12-released) | 2026-09-30 发布、**LTS / 5 年维护**、“6.12 是 LTS” |
| [Qt 6.12 Supported Platforms](https://doc.qt.io/qt-6/supported-platforms.html) | **“Qt 6.12 will be the last version to support Windows 10.”**、Win10 要求 1809+ |
| [PEP 600](https://peps.python.org/pep-0600/) | `manylinux_x_y` 里 `x_y` = 最低 glibc 版本（推出 2.4 节那个结论的依据） |

### 8.4 链接失效了怎么找回

这些地址都是由**稳定标识**拼出来的，不依赖搜索排名，按下面几条基本一定能重建：

```bash
# Qt 源码：cgit 的 URL 结构固定 = 仓库 + 分支/tag + 路径
#   https://code.qt.io/cgit/qt/qtbase.git/plain/<路径>?h=vX.Y.Z
# 换版本只改 ?h= 后面的 tag；换文件只改路径。
curl -sI "https://code.qt.io/cgit/qt/qtbase.git/plain/src/widgets/kernel/qwidgetrepaintmanager.cpp?h=v6.10.3" | head -1

# 想确认某个 tag 到底存不存在（防止写成不存在的版本号）
curl -sL "https://code.qt.io/cgit/qt/qtbase.git/refs/tags" | grep -o "v6\.1[0-9]\.[0-9]*" | sort -u
```

- **上游 bug**：搜 `QTBUG-135335`（编号是永久标识）；Jira 迁移过域名，
  当前在 `qt-project.atlassian.net`，旧 `bugreports.qt.io` 会自动跳。
- **协议规范**：搜 `xdg-shell suspended since 6`，或直接开
  `wayland-protocols` 仓库的 `stable/xdg-shell/xdg-shell.xml`。
- **PyPI 版本**：`https://pypi.org/project/PySide6/<版本>/`（版本号能拼就直接拼）；
  机器可读的在 `https://pypi.org/pypi/PySide6/<版本>/json`。
- **官方平台支持**：`doc.qt.io/qt-6/supported-platforms.html` 只反映**当前最新版**；
  查历史版本要进 Documentation Archive（`doc.qt.io/archives/`）。
