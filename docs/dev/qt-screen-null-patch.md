# Windows Qt6Gui 空屏崩溃（screenForPosition 空指针）与二进制补丁

> ⚠️ **本页是崩溃问题台账**：所有崩溃问题与其解决方案都要写入并更新本页
> （用户 2026-12-17 要求；新崩溃新增章节、已有章节补现场）。台账目前的两个
> 章节：空 `QScreen` 访问违例（§1–8）、DPR 翻车与 no-screens qFatal（§9）。

> 一句话：Windows 高 DPI 路径 `WM_NCHITTEST → QWindow::mapFromGlobal →
> QHighDpiScaling::screenForPosition → QScreen::geometry()` 在显示器重配置瞬间
> 对空 `QScreen*` 解引用（`Qt6Gui.dll` 访问违例）。**Qt 6.10 / 6.11 / 6.12 /
> dev 在 2026-12-16 核验时都未修复**，升级 Qt 解决不了；我们靠
> `utils/qt_screen_guard.py`（启动守卫）+ `tools/patch_qt_screen_null.py`
> （命令行工具）+ `build.py` 构建期重打，对实际加载的 `Qt6Gui.dll` 做字节级补丁。
>
> ⚠️ 这条**不是** Linux Wayland 冻屏 `QTBUG-135335`（那条见
> [pyside6-version-lock.md](pyside6-version-lock.md) 第 3 节），两者只是都表现为
> Qt 原生问题 / 闪退类故障。

## 1. 现象与现场

- 表现：程序**原生闪退**（不是 Python 异常），`crash.log` 的 Python 栈停在主循环，
  没有异常回溯；Windows 事件/转储里异常码 `0xc0000005`（访问违例），
  `Qt6Gui.dll` 内对 `rcx=0` 读 `0x8`。
- 2026-12-16 开发环境现场 `crash_20261216_165459_pid1896`（PySide6 6.11.1）：
  - 出错地址：`Qt6Gui.dll+0xe3880` = `QScreen::geometry()` 首指令
    `mov rax, [rcx+8]`，当时 `rcx=0`；
  - 调用链：`WM_NCHITTEST` → `QWindow::mapFromGlobal` →
    `QHighDpiScaling::screenForPosition` → `QScreen::geometry()`。
- 2026-11-21 / 11-22 生产版多次同签名崩溃：`Qt6Gui.dll` 6.11.2 偏移
  `0xe0130`、6.11.3 偏移 `0xe0720`，同样是 `QScreen::geometry()` 对空指针。
- 触发时机：用户以为与“拼版合成中启用/关闭拼版、切步骤/关窗”有关；实际任何
  走到 `WM_NCHITTEST` 的鼠标操作都可能命中——只要当时显示器刚发生重配置
  （息屏/唤醒/热插拔/DPI/分辨率变化），`QPlatformScreen::screen()` 会短暂返回
  `nullptr`。**与拼版业务代码无关**。

## 2. 根因（Qt 源码）

`qtbase/src/gui/kernel/qhighdpiscaling.cpp` 的
`QHighDpiScaling::screenForPosition()`：

```cpp
auto onScreen = [](QHighDpiScaling::Point position,
                   const QPlatformScreen *platformScreen) -> bool {
    return position.kind == Point::Native
      ? platformScreen->geometry().contains(position.point)
      : platformScreen->screen()->geometry().contains(position.point);  // ← screen() 可能为 null
};
```

- 显示器重配置期间 `QPlatformScreen` 可能短暂比它的 `QScreen` 活得久，
  `platformScreen->screen()` 返回 `nullptr`；这一行没有判空，直接对空指针调
  `QScreen::geometry()`。
- 该函数内有两处调用点：
  1. `if (onScreen(position, platformGuess))`（猜测屏校验）
  2. 兄弟屏循环 `for (const QPlatformScreen *screen : screens)`
- 建议修复（很小）：对 `platformScreen->screen()` 判空后返回 `false`，交由
  `screenForPosition()` 既有的 `return nullptr` 路径处理。

## 3. 上游状态（2026-12-16 核验）

### 3.1 有没有公开 bug 报告？

- Qt 官方 Jira 搜 `screenForPosition`：只有 2 条不相关条目；搜
  `QHighDpiScaling + crash/null` 也没有同一调用栈的报告。
- GitHub 搜 `"screenForPosition" crash`：0 条。
- 邻近但**不是同一条**的旧报告（不能当作已覆盖）：
  - `QTBUG-128769`：Qt Creator 崩在 `qhighdpiscaling.cpp` 第 255 行（2024，Reported）
  - `QTBUG-136252`：Windows 切换分辨率崩溃（已按 Incomplete 关闭，栈未确认）
  - `QTBUG-128390`：`QWindowPrivate::updateDevicePixelRatio()` 空指针（6.7.3 / 6.8.0 /
    6.9.0 已修，路径不同）
- 结论：上游大概率还不知道这一条；仓库里曾起草的报告草稿未提交。

### 3.2 新版本修了吗？——没有

2026-12-16 直接读 Qt 官方仓库 `qhighdpiscaling.cpp`：

| 分支 / 版本 | 第 666~667 行附近 | 结果 |
| --- | --- | --- |
| `6.10` 分支 | `platformScreen->screen()->geometry().contains(...)` | 未修复 |
| `6.11` 分支 | 同上 | 未修复 |
| `6.12` 分支 | 同上 | 未修复 |
| `dev` 分支 | 同上 | 未修复 |
| 最新 tag `v6.10.3` / `v6.11.3` / `v6.12.1` | 同上 | 均未修复 |

- `qhighdpiscaling.cpp` 的提交历史里也没有针对这条路径的判空修复
  （历史里唯一的 `fix potential null pointer dereference` 是 2019 年修别处）。
- 结论：**升级 Qt 不能解决**。以后每次准备升级 Qt，先复核一次（见第 6 节）。

## 4. 我们的处理

### 4.1 二进制补丁原理

把 `screenForPosition` 里两处无判空的 `call QPlatformScreen::screen()` 改成
跳到 `int3` 对齐空洞（代码洞）里的 **20 字节** trampoline：

```asm
push rcx                         ; 保存 this（call screen 会打乱 rcx）+ 对齐栈
call QPlatformScreen::screen()   ; 原样执行（cave 内栈已对齐）
test rax, rax                    ; 空判
jne  +7                          ; 非空 → 跳到末尾 pop rcx; ret
pop  rcx                         ; 空 → 恢复 this
pop  rdx                         ; 丢掉外层 call cave 压入的返回地址（栈平衡）
jmp  <"不在此屏"回退路径>
pop  rcx                         ; 非空 → 恢复 this
ret                              ; 回原调用点后
```

这三处一个都不能省（2026-12-16 两次踩坑后定稿）：
- ⚠️ **null 路径的栈平衡**：最初 15 字节版是 `call screen; test; je null; ret`，
  空屏走 `je` 直接跳走时把 `call cave` 压入的返回地址留在栈上（rsp 少退 8，
  后面按 `rsp+偏移` 读写的局部变量全部错位），20:10 实测崩在
  `screenForPosition` 末尾 `virtualSiblings()` 返回的 `QList` 析构
  （`lock xadd [rcx]`，`rcx` 拿到错位读出的 120.0 浮点位模式）；
- ⚠️ **`push rcx`（保存原 this + 栈对齐）**：`call cave` 多压了 8 字节，
  17 字节过渡版直接 `call screen` 会让被调函数入口栈未 16 字节对齐（有
  `movaps` 风险）；且 `call screen` 会改写 rcx，必须恢复原传入的
  `QPlatformScreen*` 供 null 回退路径使用；
- 回退目标按 `call geometry` 后原有的条件跳转语义推导：`je X` 取 X，
  `jne X` 取 fallthrough；
- 原调用点长度不变（`call rel32` 5 字节换成 `call cave`），后续指令原样保留；
- 补丁前备份 `Qt6Gui.dll.orig-<文件版本>`（如 `.orig-6.10.3.0`），同一版本
  旧备份存在就不覆盖；
- 幂等：程序内已有 2 处正确 trampoline ⇒ 判定「已补丁（2 处）」，不再写盘；
- **旧版补丁自动重打**：守卫/工具能把 15 字节旧版与 17 字节过渡版都识别成
  `legacy`，恢复旧调用点与旧代码洞后按 20 字节版重打（2026-12-16 已对开发
  环境、`dist/guji`、安装版三处旧补丁就地迁移）；
- **版本安全**：所有偏移从 PE 导出表 + 字节模式动态推导；符号缺失、补丁点
  不是恰好 2 处、代码洞不足 20 字节或出现半补丁 ⇒ **拒绝修改**（防 Qt 换
  实现/升级后误伤）；写完复核 trampoline 的字节布局、`call` 目标与 `jmp` 落点。

### 4.2 启动期守卫（开发环境 + 打包环境都跑）

`utils/qt_screen_guard.py`（**纯标准库，不导入 PySide6**）：

- 接入点：`desktop/entry.py` 的 GUI 分支，在 **`import desktop.app`（第一条
  PySide6 导入）之前**调用 `_ensure_qt_screen_patched()`。
  ⚠️ 必须在导入之前：DLL 一旦加载进进程，文件被占用、已映射代码段也改不了，
  这时再打补丁对本次进程无效。
- `desktop/__main__.py` 只保留薄路由（`from desktop.entry import main`），
  禁止顶层 `import desktop.app/PySide6`——否则 `python -m desktop` / hupper
  会在守卫之前就加载 Qt。
- DLL 定位：开发环境用 `importlib.util.find_spec("PySide6")` 拿路径（不执行
  `__init__.py`）；打包环境找 `sys._MEIPASS/PySide6/Qt6Gui.dll`，也兼容
  `sys._MEIPASS/Qt6Gui.dll`。
- 启动时三种结果：
  1. 已补丁（两处 trampoline）⇒ `already`，**一个字节都不写**；
  2. 未补丁且恰有两处无判空调用、模式与已知 Qt 版本一致 ⇒ 备份后打补丁，
     复核通过返回 `patched`；
  3. 模式/版本对不上、半补丁、文件损坏/被占用/无写权限 ⇒ 跳过（拒绝修改），
     不拦启动；
- 任何异常都被吞掉——守卫不能成为新的启动失败源。windowed 打包版没有终端时
  不打印不会崩。

### 4.3 构建期重打

`build.py` 在「瘦身检查」之后执行「Qt 空屏补丁」步骤，调用
`python tools/patch_qt_screen_null.py --patch <dist 的 Qt6Gui.dll>`：

- PyInstaller 每次打包都会从构建环境重新复制原始 DLL，所以构建期必须再打；
- 工具幂等：已补过输出 `[SKIP]`，不重复改写；旧版补丁自动重打；
- 兼容两种落点：`dist/guji/_internal/PySide6/Qt6Gui.dll` 与
  `dist/guji/_internal/Qt6Gui.dll`；
- 工具只是 `utils/qt_screen_guard.py` 的命令行外壳，**纯标准库**，不再需要
  `pefile` / `capstone` 打包依赖；构建失败只警告不中止（产物保留原崩溃风险）。

### 4.4 手工排障命令

```bash
# 检查（自动探测 dist/guji、安装版 AppData、当前 Python 环境 PySide6）
python tools/patch_qt_screen_null.py --check
# 只打补丁（幂等；先备份 .orig-<版本>）
python tools/patch_qt_screen_null.py --patch
# 字节级验证：打印语义正确的 trampoline 数（应为 2）
python tools/patch_qt_screen_null.py --verify
# 从备份还原（例如排查误伤）
python tools/patch_qt_screen_null.py --restore
```

- 自测：`tests/selftests/safety/qt_screen_null_patch.py`（23 项）——覆盖工具
  状态机/幂等、启动守卫识别/补丁/幂等/与工具互相认可、非 PE 文件拒绝修改、
  入口导入顺序静态契约；
- 守卫写入的 trampoline 与命令行工具格式完全一致，两边可互相识别。

### 4.5 开发环境注意

- 开发环境同样是真实 `site-packages/PySide6/Qt6Gui.dll`，**不是打包才有这个
  问题**；`py310` 已对齐项目要求降到 PySide6 6.10.3，并由启动守卫/工具打补丁。
- 重装或升级 PySide6 会覆盖该 DLL；下次启动守卫会自动补（若当时没有别的进程
  占用它），也可手工 `--patch`。
- 实测 6.10.3 的 `Qt6Gui.dll` 里这两处调用同样没有判空（只是触发窗口与 6.11
  不同），所以**单靠锁 6.10 版本不能根治**，补丁/守卫必须保留。

## 5. 与其它 Qt 问题的边界

| 问题 | 平台 | 性质 | 应对 |
| --- | --- | --- | --- |
| **本页 §1–8：`screenForPosition` 空 `QScreen`** | Windows（高 DPI / 多屏） | 原生崩溃（访问违例） | 二进制补丁 + 启动守卫 + 构建期重打 |
| **本页 §9：DPR 翻车 + `no screens` qFatal** | Windows（高 DPI + 虚拟屏插拔） | 窗口 ×0.8 变小/文字变小/碎片 → qFatal 闪退 | 固定系统 DPI 感知 + `screen_watch` 兜底 |
| `QTBUG-135335` Wayland 冻屏 | Linux 原生 Wayland | 画面不重绘，不崩溃 | 默认 XWayland + expose 兜底（见 `pyside6-version-lock.md` §3） |
| `QTBUG-128390` `updateDevicePixelRatio` 空指针 | 跨平台 | 原生崩溃，6.7.3/6.8/6.9 已修 | 不在我们路径上 |
| SpinBox 输入框压成 1px（6.11+） | 跨平台 | 显示问题 | `safecomponents.keep_spin_text_visible` |

## 6. 升级 Qt 时怎么复核上游修没修

```bash
for ref in 6.10 6.11 6.12 dev; do
  echo "=== $ref ==="
  curl -sL "https://code.qt.io/cgit/qt/qtbase.git/plain/src/gui/kernel/qhighdpiscaling.cpp?h=$ref" \
    | grep -n -A6 "auto onScreen"
done
# 看是否还出现 platformScreen->screen()->geometry()（没有判空）= 没修
```

判读：

- 仍有 `platformScreen->screen()->geometry().contains(...)` 且无判空 ⇒ 未修，继续补丁；
- 已改成先取 `QScreen *screen = platformScreen->screen()` 再判空 ⇒ 上游已修：
  1. 先跑 `python tools/patch_qt_screen_null.py --check`，预期工具/守卫报
     「只找到 0 处补丁点 / 模式不符」并拒绝修改（不会误伤新版本）；
  2. 去掉 `build.py` 的「Qt 空屏补丁」步骤与 `desktop/entry.py` 的守卫调用，
     删除 `utils/qt_screen_guard.py` / `tools/patch_qt_screen_null.py` 及自测，
     并同步更新本文件与 `pyside6-version-lock.md`；
  3. 按 `pyside6-version-lock.md` §5.1 做 Windows 实机复验。

## 7. 相关文件

| 文件 | 作用 |
| --- | --- |
| `utils/qt_screen_guard.py` | 启动期守卫（纯标准库）：定位 DLL、识别已补/可补/不适用、版本化备份、补丁、幂等 |
| `desktop/entry.py` | GUI 启动入口：在 `import desktop.app` 前调用守卫 |
| `desktop/__main__.py` | `python -m desktop` / hupper 的薄路由（禁止顶层导入 PySide6） |
| `tools/patch_qt_screen_null.py` | 命令行外壳（共享 `utils/qt_screen_guard.py`；`--check/--patch/--verify/--restore`） |
| `build.py` | 构建期「Qt 空屏补丁」步骤（瘦身后、幂等、兼容两种 DLL 落点） |
| `tests/selftests/safety/qt_screen_null_patch.py` | 工具 + 守卫的自测（23 项） |
| `desktop/ui/qt_platform.py` | §9：Windows DPI 感知固定为系统感知（`prefer_windows_dpi`，含 `GUJI_DPI_AWARENESS` 开关） |
| `desktop/ui/screen_watch.py` | §9：屏幕事件取证面包屑 + 空屏藏匿/恢复 + 收敛刷新（重补主窗样式位） |
| `desktop/app.py` | `_install_crash_forensics`（装取证/看门狗/输入监护/屏幕守卫）+ `main` 里的平台/DPI 选路 |
| `tests/selftests/ui/qt_platform.py` | §9：DPI 感知选路自测（15 项） |
| `tests/selftests/safety/screen_watch.py` | §9：屏幕守卫自测（17 项） |
| `utils/crash_dump.py` / `utils/crash_log.py` | 现场取证（dmp + 栈扫描 + 面包屑） |
| `docs/dev/pyside6-version-lock.md` | Qt 版本锁定、Wayland 冻屏与升级清单 |

## 8. 参考链接

- Qt 源码 `qhighdpiscaling.cpp`（改 `?h=` 切换分支/tag）：
  https://code.qt.io/cgit/qt/qtbase.git/plain/src/gui/kernel/qhighdpiscaling.cpp?h=6.10
- 该文件提交历史：https://code.qt.io/cgit/qt/qtbase.git/log/src/gui/kernel/qhighdpiscaling.cpp?h=dev
- Qt Bug Tracker：https://bugreports.qt.io/ （搜索 `screenForPosition` / `QHighDpiScaling`）
- `QTBUG-128769`（邻近、非同一条）：https://bugreports.qt.io/browse/QTBUG-128769
- `QTBUG-136252`（邻近、非同一条）：https://bugreports.qt.io/browse/QTBUG-136252
- `QTBUG-128390`（邻近、已修）：https://bugreports.qt.io/browse/QTBUG-128390

## 9. 2026-12-17：DPR 翻车与「no screens」qFatal（虚拟屏插入/拔出）

### 9.1 现象

用户拼版/生成PDF 来回切换时（清空拼版重选 → 切 PDF排版 → 切回拼版 → 再切
回），依次出现：

1. **多出一个不搭的小窗口**（可最小化）、比主窗口小、文字也小；
2. **整个窗口变小、文字变小**（用户实拍描述）；
3. 页面出现碎片；
4. 最后闪退。当天 06:44 现场（`crash.log` pid=352 会话）：
   06:44:28 主窗 expose 连报三条
   `The cached device pixel ratio value was stale on window expose`，
   06:44:43 `qt:fatal: Cannot create window: no screens available`——
   **不是访问违例**（§1–8 的补丁管不到 qFatal），是 Qt 主动中止。

### 9.2 取证与根因

- 用户最初以为是「改了系统分辨率」；**核实系统缩放/分辨率全程没动**
  （本机 2560×1440 @ 125%，AppliedDPI=120）。但 stale DPR 警告＝Qt 在进程内
  把窗口挂到了 DPR=1.0 的屏上：整窗与文字一起 ×0.8（=1/1.25）变小、backing
  store 缩放错配＝碎片——**Qt 6.10 Per-Monitor V2 感知的进程内翻车**。
- **触发源：本机的虚拟显示适配器自发插拔**（用户 2026-12-17 要求排查"第二块
  屏/远程桌面"后查实）：
  - `MuMu Virtual Display Adapter`：EnumDisplayDevices 留下 DISPLAY5–12
    共 **8 个历史槽位**＝反复激活/停用过；
  - `GameViewer Virtual Display Adapter` + GameViewer 主程序（12-16 11:53
    起常驻，覆盖 12-16 两次崩溃与本次崩溃全程）；
  - 另有成批 "Microsoft Remote Display Adapter"（IDD 间接显示驱动）配置记录。
  虚拟屏启停（模拟器/串流连接与断开）＝显示器增删重配置，**不写 System /
  Kernel-PnP 事件日志**——所以"看起来系统什么都没变"。
- **活证据**：2026-12-17 07:12 复现脚本 Qt 枚举到 800×800 方形主屏（虚拟屏
  分辨率），3 分钟后同环境变 S2416Q 2048×1152——屏幕集合自发变化被抓现行。
- 链条：虚拟屏插入/拔出 → Qt `screenAdded`/`screenRemoved` → PMv2 重新推算
  DPR 时翻车（stale 警告、窗口挂到 DPR=1.0、原生窗口重建后 `WS_MINIMIZEBOX`
  样式位丢失＝"可最小化的小窗口"）→ 屏幕清零的瞬间创建新原生窗口 →
  qFatal。远程桌面已排除（只有 console 会话）。

### 9.3 处理

1. **治本：Windows DPI 感知固定为「系统感知」**——
   `desktop/ui/qt_platform.py::prefer_windows_dpi()` 在 QApplication 之前设
   `QT_QPA_PLATFORM=windows:dpiawareness=1`（`desktop/app.py::main` 接线）。
   系统感知下 Windows 对进程恒报系统 DPI（125% 下 DPR 恒 1.25，单屏渲染
   不变、不模糊），虚拟屏怎么插拔都不会再翻 DPR，整条链失去触发条件。
   - 开关：`GUJI_DPI_AWARENESS=permonitorv2` 改回 PMv2；设空串＝不动；
   - 已指定 `QT_QPA_PLATFORM`（含 offscreen 自测）时不抢；
   - 代价：多屏且缩放不同时非主屏位图拉伸（发虚）——单屏无影响；
   - 实机验证：`windows:dpiawareness=1` 解析正常（dpr=1.25 恒定）、
     `GUJI_GUI_SELFTEST=1` 冒烟 exit=0。**打包版需重新 build 生效**。
2. **兜底：`desktop/ui/screen_watch.py`**（挂在 `app.py::_install_crash_forensics`）：
   - 取证：`screenAdded`/`Removed`/`primaryScreenChanged` + 每屏
     `geometryChanged`/`logicalDotsPerInchChanged` 全部进 crash.log 面包屑；
   - 空屏藏匿：屏幕清零瞬间 hide 全部可见顶层窗口（记清单），屏幕回来 show
     摆回——绕开 qFatal 的主要入口（用户点不到界面就不会开对话框/tooltip）；
   - 收敛刷新：屏幕事件停 400ms 后可见顶层窗口 hide+show 重新上屏 +
     QMainWindow 重补 `enable_native_minimize` 样式位（原生窗口重建后丢失＝
     "小窗口可最小化"的直接对策）。
3. **相关性能 bug（同一复现路径必触发）**：清空拼版的暂态（左列 0 条目）
   缩略图曾被"不筛"放行整批残留待办（~97 页白算＝掉帧源）。修复：
   `visible_index_range` 空清单改给**空窗口 (0,-1)**、`PageThumbManager`
   原样接受 last<first（`flush` 交白卷、待办不丢）。用例
   `imposition_thumb_window`（32 项）。

### 9.4 自测与遗留

- `tests/selftests/ui/qt_platform.py`（15 项，含 `pick_windows_dpi_awareness`
  边界；顺手修了 `xcb_plugin_available` 只找 `libqxcb.so` 在 Windows 恒假
  失败——补 `qxcb.dll` 探测 + 按平台断言）；
- `tests/selftests/safety/screen_watch.py`（17 项：藏匿/恢复/收敛刷新/接线）；
- 遗留缺口：Qt 内部自建的窗口（tooltip/菜单）不受藏匿保护，极端时序仍可能撞
  no-screens qFatal——概率已大幅下降，面包屑可取证；若复现，先看
  crash.log「屏幕事件」时间线再定性。
