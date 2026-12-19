"""judge.oop.core — 跑 Python 物件導向題目的測試（公開測試與隱藏測試共用同一份）。

流程：把『學生的 solution.py』＋ judge/check.py ＋ judge/runner.py ＋ 測試檔複製進暫存資料夾，
用乾淨的環境執行 runner，結果由 runner 寫成 JSONL 檔。
注意：學生的程式碼與測試跑在同一個行程裡，所以這個評分是『寬鬆偵測』，不是防作弊——作弊的痕跡會留在學生的 PR 裡。
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN_TIMEOUT = 60
CLEAN_ENV = {"PATH": os.environ.get("PATH", ""), "LANG": "C.UTF-8", "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}


@dataclass
class CaseResult:
    scope: str
    name: str
    passed: bool
    reason: str = ""         # wrong | error | timeout
    expected: str = ""
    actual: str = ""
    error: str = ""


@dataclass
class RunResult:
    compiled: bool           # solution.py 載入得了（沒有語法錯誤、import 錯誤）
    compile_error: str = ""
    cases: list[CaseResult] = field(default_factory=list)


def run_tests(solution: Path, tests: list[tuple[str, Path]]) -> RunResult:
    """tests＝[(scope, 測試檔路徑)]，測試檔名稱（不含 .py）就是模組名（public_tests／hidden_tests）。"""
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        shutil.copy(HERE / "check.py", t / "check.py")
        shutil.copy(HERE / "runner.py", t / "runner.py")
        shutil.copy(solution, t / "solution.py")
        for _, f in tests:
            shutil.copy(f, t / f.name)
        result_file = t / "result.jsonl"
        args = [f"{scope}:{f.stem}" for scope, f in tests]
        try:
            subprocess.run([sys.executable, "-B", "runner.py", str(result_file), *args], capture_output=True, text=True,
                           timeout=RUN_TIMEOUT, env=CLEAN_ENV, cwd=tmp, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            pass
        cases: list[CaseResult] = []
        if result_file.is_file():
            for line in result_file.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                d = json.loads(line)
                if "load_error" in d:
                    return RunResult(False, d["load_error"])
                cases.append(CaseResult(d["scope"], d["name"], bool(d["pass"]), d.get("reason", ""), d.get("expected", ""), d.get("actual", ""), d.get("error", "")))
        return RunResult(True, "", cases)
