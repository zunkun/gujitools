# -*- coding: utf-8 -*-
"""打包产物冒烟测试：确认瘦身后的 dist/guji 仍能完成真实工作。

瘦身（去掉 ffmpeg dll、opengl32sw 等）最大的风险是
「删了某个运行期真会读到的东西」，而这类问题只在 frozen 环境暴露。
本脚本在打包后跑真实链路，不把「import 成功」当作通过：

    python tools/smoke_frozen.py

GUI 主进程启动验证 Qt/win32api 依赖完整性；`--worker` 子进程跑 extract 与
crop（YOLO 推理，覆盖 onnxruntime 的 dll / 权重文件是否真的进了产物）。

退出码非 0 表示有失败项。
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
# 本脚本要复用 build.py 的口径，得先让仓库根可导入
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

PASSED = 0
FAILED: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    global PASSED
    if ok:
        PASSED += 1
        print(f"  [PASS] {name}")
    else:
        FAILED.append(name)
        print(f"  [FAIL] {name}  {detail}")


def run_exe(exe: Path, args: list[str], timeout: int = 900):
    """运行打包后的可执行文件，返回 CompletedProcess。"""
    return subprocess.run(
        [str(exe), *args],
        cwd=str(PROJECT_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def run_worker(gui: Path, payload: dict, tmp_path: Path, timeout: int = 900):
    """通过 `gujitools.exe --worker --config <json>` 执行一个阶段。"""
    cfg = tmp_path / f"worker_{payload.get('run_id', 'x')}.json"
    cfg.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    return run_exe(gui, ["--worker", "--config", str(cfg)], timeout=timeout)


def make_pdf(path: Path, pages: int = 2) -> None:
    """用 pypdfium2 造一个极简多页 PDF（只验证渲染/落盘链路，不依赖 PyMuPDF）。"""
    import pypdfium2 as pdfium

    doc = pdfium.PdfDocument.new()
    try:
        for _ in range(pages):
            doc.new_page(595, 842)
        doc.save(str(path))
    finally:
        doc.close()


def main() -> int:
    from build import GUI_EXE

    dist = PROJECT_ROOT / "dist" / "guji"
    gui = dist / GUI_EXE

    print("== 产物存在性 ==")
    check(f"{GUI_EXE} 存在", gui.is_file())
    if not gui.is_file():
        print(f"\n❌ 缺少 {GUI_EXE}，请先执行 python build.py")
        return 1
    check("旧 guji.exe 不再产出",
          not (dist / ("guji.exe" if os.name == "nt" else "guji")).is_file())

    print("\n== GUI 启动（win32api / Qt 依赖完整性）==")
    # GUJI_GUI_SELFTEST=1：主窗口构造后自动退出（见 desktop/app.py）。
    # 不能用"进程还活着"判定成功——windowed 程序没有控制台，导入期崩溃
    # 会弹错误框并永久挂住，看起来和正常启动一模一样。必须看退出码。
    env = dict(os.environ, QT_QPA_PLATFORM="offscreen", GUJI_GUI_SELFTEST="1")
    proc = subprocess.Popen(
        [str(gui)],
        cwd=str(PROJECT_ROOT),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        code = proc.wait(timeout=90)
    except subprocess.TimeoutExpired:
        code = None
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=10)
    if code is None:
        check(
            "GUI 自检退出（未挂起）",
            False,
            "90s 内未退出：导入期崩溃会弹错误框挂住，通常是被 excludes 删了必需模块（如 win32api）",
        )
    else:
        check("GUI 自检退出码为 0", code == 0, f"退出码 {code}")

    # 崩溃取证必须在打包产物里也生效：安装版崩了只留这一个现场。
    # 判据是「刚跑过一轮 GUI，日志里已有本次启动的横幅 + 转储就位」。
    # 升级迁移后默认数据根是 ~/Documents/gujitools；旧目录改名失败时可能仍是 guji。
    data_root = Path.home() / "Documents" / "gujitools"
    if not data_root.is_dir():
        legacy_root = Path.home() / "Documents" / "guji"
        if legacy_root.is_dir():
            data_root = legacy_root
    log = data_root / "logs" / "crash.log"
    body = log.read_text(encoding="utf-8", errors="replace") if log.is_file() else ""
    check("打包产物里崩溃日志已就位", "崩溃日志开始" in body, str(log))
    check(
        "打包产物里原生转储钩子装上了（安装顺序对）",
        "崩溃转储已就位" in body and "[qt:" in body,
        "缺「崩溃转储已就位」或没有 Qt 消息",
    )

    print("\n== 用户手册：GitHub Pages 在线访问 ==")
    # 手册不再进安装包（省约 11MB），打包版直接打开 GitHub Pages。
    manual = dist / "_internal" / "desktop" / "static" / "manual.html"
    check("安装包不再包含 manual.html", not manual.is_file(), str(manual))
    check("docs/guide 没有被打进包（省掉 md 与截图）", not (dist / "_internal" / "docs" / "guide").exists())
    check("markdown 库没有被打进包（运行时不渲染手册）", not (dist / "_internal" / "markdown").exists())

    paths_src = (PROJECT_ROOT / "desktop" / "ui" / "help_dialog" / "paths.py").read_text(encoding="utf-8")
    check(
        "在线手册地址指向 GitHub Pages",
        "https://zunkun.github.io/gujitools/manual.html" in paths_src,
    )
    check("Pages 生成脚本存在", (PROJECT_ROOT / "tools" / "build_manual_site.py").is_file())
    check(
        "Pages 自动发布 workflow 存在",
        (PROJECT_ROOT / ".github" / "workflows" / "manual-pages.yml").is_file(),
    )

    with tempfile.TemporaryDirectory(prefix="guji_smoke_") as tmp:
        tmp_path = Path(tmp)
        pdf = tmp_path / "src.pdf"
        make_pdf(pdf, pages=2)

        print("\n== extract worker：PDF → 图片 ==")
        images = tmp_path / "images"
        r = run_worker(gui, {
            "task_id": "smoke", "stage": "extract", "run_id": "extract",
            "args": {"input": str(pdf), "output": str(images), "quick": False},
        }, tmp_path)
        check("extract worker 正常退出", r.returncode == 0, (r.stderr or "")[-300:])
        imgs = sorted(images.rglob("*.jpg")) + sorted(images.rglob("*.png"))
        check("extract 产出 2 张图片", len(imgs) == 2, f"实际 {len(imgs)} 张")

        print("\n== crop worker：YOLO 推理（onnxruntime + 权重文件的关键验证）==")
        cropped = tmp_path / "cropped"
        r = run_worker(gui, {
            "task_id": "smoke", "stage": "crop", "run_id": "crop",
            "args": {
                "input": str(images), "output": str(cropped),
                "clean": False, "_outpath": str(cropped),
            },
        }, tmp_path)
        check(
            "crop worker 正常退出（onnxruntime + ONNX 权重可用）",
            r.returncode == 0,
            (r.stderr or "")[-400:],
        )
        # 检测不到文本框时不产出文件也属正常，因此只报告数量、不做断言——
        # 「crop 正常退出」已经覆盖了 onnxruntime + 权重可用性
        outs = list(cropped.rglob("*.jpg")) + list(cropped.rglob("*.png")) if cropped.exists() else []
        print(f"       （crop 输出 {len(outs)} 个文件；无检测框时为 0 属正常）")

    print()
    if FAILED:
        print(f"❌ {len(FAILED)} 项失败，{PASSED} 项通过：{', '.join(FAILED)}")
        return 1
    print(f"✅ 全部 {PASSED} 项冒烟通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
