# -*- coding: utf-8 -*-
"""拼版合成**子进程服务**的 GUI 侧包装（``ImpositionComposeProcess``）。

把 ``desktop/services/imposition/compose_proc.py`` 那个常驻子进程包装成
信号嘴脸，让 ``imposition_layout.compose``（``_compose_imposition_async``）
在"后台线程 worker"与"子进程服务"之间按环境开关切换时，其余代码一行不用改：

- :attr:`page_written` / :attr:`page_progress` / :attr:`finished` /
  :attr:`failed` 与 ``ImpositionComposeWorker`` 的信号**同名同参**
  （``finished(out_dir, count)``）；唯一差别是取消语义——
- ``cancel()``：进程内 worker 是"当前页做完就停"（协作标记），子进程这里是
  **直接 kill**。安全性靠两条既有保证：成品逐页**原子落盘**（写一半被杀不留
  半张 PNG——临时文件不叫 ``NNNN.png``，不会被第四步捡走）；每写完一页
  ``written`` 事件已即时送达 GUI 记进签名侧车，已写页下次不必重算。

服务是**常驻**的：进程活着就跨轮复用（整本合成动辄上百页、轮次频繁，每轮
重付 1~2s 解释器导入不值得）；kill 后下次 ``start()`` 惰性拉起。GUI 退出时
作业对象（``utils/proc_job``）连带收走子进程，``shutdown_all_workers`` 另有
显式 kill 兜底。
"""

from __future__ import annotations

import json
import os
import sys

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, Signal

#: 服务开关的环境变量名。默认 ``1`` = 子进程；设 ``0`` / ``inproc`` / ``off``
#: 回退**进程内线程 worker**（自测默认走这条：打桩 ``compose_doc``、断言计数
#: 都只在同进程成立，见 tests/gui_selftest.py）。
ENV_SERVICE = "GUJI_COMPOSE_SERVICE"


def compose_service_enabled() -> bool:
    """拼版合成是否走子进程服务（默认开；环境变量可整体关掉）。"""
    mode = (os.environ.get(ENV_SERVICE) or "").strip().lower()
    return mode not in ("0", "inproc", "off")


def _spawn_argv() -> list[str]:
    """子进程的启动参数表（源码 / 打包统一走 desktop.py 入口的路由）。"""
    if getattr(sys, "frozen", False):
        return [sys.executable, "--compose-worker"]
    from desktop.utils.files import project_root

    return [sys.executable, str(project_root() / "desktop.py"), "--compose-worker"]


class ImpositionComposeProcess(QObject):
    """一个常驻拼版合成子进程：起进程、写请求、解析事件流、取消。"""

    #: (输出目录, 本轮写出页数)——与 ``ImpositionComposeWorker.finished`` 同参。
    finished = Signal(str, int)
    failed = Signal(str)
    #: (0 基页号, 该页内容签名)——GUI 据此逐页落签名侧车。
    page_written = Signal(int, str)
    #: (已处理页数, 本轮总页数)。
    page_progress = Signal(int, int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._process: QProcess | None = None
        self._buffer = ""          # stdout 半行缓冲（JSON Lines 重组）
        self._request_id = 0        # 递增请求号；事件按 id 过滤旧轮残留
        self._out_dir = ""          # 当前请求的输出目录（finished 信号要带）
        self._written = 0           # 本轮已写页数（异常退出时给 finished 兜底）
        self._cancel_requested = False

    # ------------------------------------------------------------------ 启动
    def start(self, doc: dict, out_dir: str, only=None, background=None) -> None:
        """发一个合成请求；服务没活着就先拉起（惰性）。

        上一轮还在跑时（GUI 侧单飞失守才会走到）：旧请求作废——直接重启
        进程比等它收敛更可控（kill 不留坏数据，见模块 docstring）。
        """
        if self._request_id > 0 and self._busy():
            self.cancel()
            self._discard_process()
        self._request_id += 1
        self._out_dir = str(out_dir)
        self._written = 0
        self._cancel_requested = False
        self._buffer = ""
        process = self._ensure_process()
        request = {
            "id": self._request_id,
            "doc": doc,
            "out_dir": str(out_dir),
            "only": None if only is None else [int(i) for i in only],
            "background": (
                None if background is None else [int(c) for c in background]
            ),
            "suffix_source": True,
        }
        process.write(
            (json.dumps(request, ensure_ascii=False) + "\n").encode("utf-8")
        )

    def cancel(self) -> None:
        """终止合成：kill 子进程（成品原子写 + 签名逐页已记，安全）。"""
        self._cancel_requested = True
        process = self._process
        if process is not None and self._busy():
            process.kill()

    def shutdown(self) -> None:
        """彻底收摊（关窗/退出）：kill 并释放进程对象。"""
        self.cancel()
        self._discard_process()

    # ------------------------------------------------------------------ 内部
    def _busy(self) -> bool:
        process = self._process
        return (
            process is not None
            and process.state() != QProcess.ProcessState.NotRunning
        )

    def _discard_process(self) -> None:
        """丢掉当前进程对象（kill 过/已退出）：信号随对象销毁一起断。"""
        process, self._process = self._process, None
        if process is not None:
            process.deleteLater()

    def _ensure_process(self) -> QProcess:
        """惰性拉起常驻服务进程（崩了/被 kill 过会在这里重建）。"""
        if self._process is not None and self._busy():
            return self._process
        self._discard_process()
        process = QProcess(self)
        # 子进程强制 UTF-8（与阶段 worker 同一约定，见 steps.process.worker_env）
        env = QProcessEnvironment.systemEnvironment()
        env.insert("PYTHONIOENCODING", "utf-8")
        env.insert("PYTHONUTF8", "1")
        process.setProcessEnvironment(env)
        process.setProcessChannelMode(QProcess.ProcessChannelMode.SeparateChannels)
        process.readyReadStandardOutput.connect(self._drain_stdout)
        # ⚠️ finished/errorOccurred 必须带**进程身份**收窄：被 kill 重建后，
        #    旧进程的退出信号还会排进队列，不能算到新进程头上。
        process.finished.connect(
            lambda code, status, p=process: self._on_process_finished(code, p)
        )
        process.errorOccurred.connect(
            lambda error, p=process: self._on_process_error(error, p)
        )
        self._process = process
        argv = _spawn_argv()
        process.start(argv[0], argv[1:])
        return process

    def _drain_stdout(self) -> None:
        """stdout 字节流 → JSON Lines 事件（半行重组；解析坏行只告警不炸）。"""
        process = self._process
        if process is None:
            return
        chunk = bytes(process.readAllStandardOutput()).decode("utf-8", "replace")
        if not chunk:
            return
        self._buffer += chunk
        while "\n" in self._buffer:
            line, self._buffer = self._buffer.split("\n", 1)
            line = line.strip()
            if not line:
                continue
            try:
                event = json.loads(line)
            except ValueError:
                print(f"[imposition] 子进程事件不是合法 JSON：{line[:200]}")
                continue
            self._dispatch(event)

    def _dispatch(self, event: dict) -> None:
        """按事件类型转发信号；**旧轮事件按请求号丢弃**（kill 残留不污染新轮）。"""
        if int(event.get("id") or 0) != self._request_id:
            return
        kind = str(event.get("event") or "")
        if kind == "written":
            self._written += 1
            self.page_written.emit(
                int(event.get("index")), str(event.get("signature"))
            )
        elif kind == "progress":
            self.page_progress.emit(int(event.get("done")), int(event.get("total")))
        elif kind == "finished":
            self.finished.emit(self._out_dir, int(event.get("count")))
        elif kind == "failed":
            self.failed.emit(str(event.get("message")))

    def _on_process_finished(self, exit_code: int, process: QProcess) -> None:
        """进程退出：正常路径事件已转发；**没收到 finished 事件**（被 kill /
        崩溃）时兜底收尾——取消过按"已写页算成果"报 finished，否则报失败。"""
        if process is not self._process:
            return  # 旧进程的退出：事件已按请求号过滤，这里不用管
        if not self._cancel_requested:
            # 非 kill 的意外退出：把 stderr 尾巴带进失败信息，方便排查
            text = bytes(process.readAllStandardError()).decode(
                "utf-8", "replace"
            ).strip()
            tail = text.splitlines()[-1][:300] if text else ""
            self.failed.emit(f"合成子进程异常退出（code={exit_code}）{tail}")
            return
        # 取消（kill）：已写页都是原子落盘 + 签名已记，按"写到哪算哪"收尾
        self.finished.emit(self._out_dir, self._written)

    def _on_process_error(self, error, process: QProcess) -> None:
        """启动失败等 QProcess 错误：报失败，让宿主 toast 出来。"""
        if process is not self._process or self._cancel_requested:
            return
        self.failed.emit(f"合成子进程启动失败：{error}")
