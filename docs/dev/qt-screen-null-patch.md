# Windows Qt6Gui 空屏崩溃（screenForPosition 空指针）与二进制补丁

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
| **本页：`screenForPosition` 空 `QScreen`** | Windows（高 DPI / 多屏） | 原生崩溃（访问违例） | 二进制补丁 + 启动守卫 + 构建期重打 |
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
