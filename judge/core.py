"""judge.core — 比對程式輸出的共用邏輯（公開測資與隱藏測資共用同一份）。

測資檔格式（schema 1）::

    {
      "schema": 1,
      "compare": "tail",          # exact | tail | ordered | subsequence（見 matches）；case 內可用 "compare" 覆寫
      "timeout": 3,               # 每個 case 的秒數上限
      "contains": ["Welcome ..."],  # 選填：這些文字必須出現在輸出的某一行裡
      "source_rules": [           # 選填：要求特定寫法。用語法樹（ast 節點名稱）檢查，不會被註解或字串騙過
        {"name": "使用 f-string", "require": ["JoinedStr"], "forbid": []}
      ],
      "cases": [
        {"name": "sample", "stdin": "Alice\\n21\\n", "stdout": "..."}
        # stdout 也可以是字串清單：符合其中任何一個都算對
      ]
    }

為什麼要有 "tail"：input() 的提示文字在「輸入由檔案餵入」時不會換行，會黏在下一行輸出的前面，
而且初學者常用 print("請輸入…") 另外印提示。所以有輸入的題目只比「最後 N 行」，
且每一行都允許前面多出提示文字（結尾相同即可）；預期輸出本身不含提示文字。
"""
from __future__ import annotations

import ast
import json
import os
import re
import secrets
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

SCHEMA = 1
_QUOTES = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"'})


# ── 正規化 ────────────────────────────────────────────────────────────────
TRACK_DIRS = ("basic", "oop", "project")      # problems/<資料夾>/<題目id>/：Python 程式設計／物件導向／專案開發

def norm_line(s: str) -> str:
    """彎引號→直引號；冒號前後空白統一（"Type:Latte" 與 "Type: Latte" 視為相同）；連續空白合併。"""
    s = s.translate(_QUOTES)
    s = re.sub(r"\s*:\s*", ": ", s)
    return re.sub(r"\s+", " ", s).strip()


def to_lines(text: str) -> list[str]:
    lines = [norm_line(x) for x in text.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def _ends(line: str, exp: str) -> bool:
    """line 以 exp 結尾（前面可以有提示文字）。數字開頭的預期不能緊貼著別的數字：20 不能被 120 滿足。"""
    if not line.endswith(exp):
        return False
    if exp[:1].isdigit() or exp[:1] == "-":
        pre = line[: len(line) - len(exp)]
        return pre == "" or not (pre[-1].isalnum() or pre[-1] in ".-")
    return True


def matches(actual: str, expected: str, mode: str) -> bool:
    """
    exact       整份輸出逐行相同
    tail        只比最後 N 行；每一行前面都可以多出提示文字（input() 的提示黏在輸出前面）
    ordered     預期的每一行依序出現在輸出裡（中間可以夾提示與其他行），且最後一行要對上
    subsequence 同 ordered，但不要求最後一行（結尾可能多印東西時用）
    """
    act, exp = to_lines(actual), to_lines(expected)
    if mode == "exact":
        return act == exp
    if mode == "tail":
        n = len(exp)
        if n == 0:
            return True
        if len(act) < n:
            return False
        tail = act[-n:]
        return all(_ends(a, e) for a, e in zip(tail, exp))   # 每一行都容許前面黏著 input() 的提示文字（迴圈裡每輪都會重新提示）
    if mode in ("ordered", "subsequence"):
        i = 0
        for line in act:
            if i < len(exp) and _ends(line, exp[i]):
                i += 1
        if i != len(exp):
            return False
        return mode == "subsequence" or not exp or (bool(act) and _ends(act[-1], exp[-1]))
    raise ValueError(f"unknown compare mode: {mode!r}")


# ── 值與檔案的比對 ────────────────────────────────────────────────────────
def values_equal(a, b) -> bool:
    """JSON 值比對：數字允許極小的浮點誤差；bool 不等於 0／1；dict 不管順序、list 要順序一致。"""
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(values_equal(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(values_equal(x, y) for x, y in zip(a, b))
    return a == b


def _norm_text(t: str) -> str:
    lines = [l.rstrip() for l in t.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def file_matches(actual: str, expected: str, kind: str = "text") -> bool:
    """text：忽略行尾空白與結尾空行；csv：解析成列再比（儲存格要完全相同）；json：解析後比（數字允許浮點誤差）。"""
    if kind == "text":
        return _norm_text(actual) == _norm_text(expected)
    if kind == "csv_num":      # 同 csv，但儲存格若都是數字就允許極小的浮點誤差（資料分析題：平均、斜率、相關係數）
        import csv, io as _io, math
        rd = lambda t: [r for r in csv.reader(_io.StringIO(t)) if r]
        a, b = rd(actual), rd(expected)
        if len(a) != len(b) or any(len(x) != len(y) for x, y in zip(a, b)):
            return False
        for x, y in zip(a, b):
            for u, v in zip(x, y):
                if u == v:
                    continue
                try:
                    if not math.isclose(float(u), float(v), rel_tol=1e-6, abs_tol=1e-9):
                        return False
                except ValueError:
                    return False
        return True
    try:
        if kind == "csv":
            import csv, io as _io
            rd = lambda t: [r for r in csv.reader(_io.StringIO(t)) if r]   # 空白列不算
            return rd(actual) == rd(expected)
        if kind == "json":
            return values_equal(json.loads(actual), json.loads(expected))
    except ValueError:
        return False
    raise ValueError(f"unknown file compare kind: {kind!r}")


def contains_all(actual: str, needles: list[str]) -> list[str]:
    """回傳『沒有出現』的那些文字。"""
    lines = to_lines(actual)
    return [n for n in needles if not any(norm_line(n) in line for line in lines)]


# ── 執行 ──────────────────────────────────────────────────────────────────
def _safe_rel(name: str) -> str:
    """測資裡的檔名只能是相對路徑、不能往上跳（避免測資或題目把檔案寫到沙箱外）。"""
    parts = Path(name).parts
    if not name or Path(name).is_absolute() or ".." in parts:
        raise ValueError(f"不合法的檔案路徑：{name!r}")
    return name


def _limits():
    """學生程式的資源上限（只在 Linux／macOS 生效）：記憶體、單檔大小、行程數。"""
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_FSIZE, (20 * 2**20, 20 * 2**20))      # 單一檔案最多 20 MB
        if sys.platform.startswith("linux"):
            resource.setrlimit(resource.RLIMIT_AS, (1024 * 2**20, 1024 * 2**20))  # 記憶體 1 GB
            resource.setrlimit(resource.RLIMIT_NPROC, (256, 256))                 # 避免 fork 炸彈
    except (ImportError, ValueError, OSError):
        pass


def _run_limited(cmd, stdin: str, timeout: float, cwd: str, env: dict):
    """執行並收集輸出。逾時時連同它開出來的子行程一起殺掉（獨立的 process group），避免殘留背景程式。"""
    kw = {"start_new_session": True, "preexec_fn": _limits} if os.name == "posix" else {}
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            cwd=cwd, env=env, **kw)
    try:
        out_b, err_b = proc.communicate(stdin.encode("utf-8", "replace"), timeout=timeout)
        timed_out = False
    except subprocess.TimeoutExpired:
        timed_out = True
        _kill_group(proc)
        out_b, err_b = proc.communicate()
    finally:
        if os.name == "posix":                    # 正常結束時也清掉可能留下的背景子行程
            _kill_group(proc, quiet=True)
    dec = lambda b: b.decode("utf-8", "replace")
    return dec(out_b or b""), dec(err_b or b""), (None if timed_out else proc.returncode), timed_out


def _kill_group(proc, quiet: bool = False):
    try:
        if os.name == "posix":
            import signal
            os.killpg(proc.pid, signal.SIGKILL)
        else:
            proc.kill()
    except (ProcessLookupError, PermissionError, OSError):
        if not quiet:
            proc.kill()


def _sandbox_run(solution: Path, stdin: str, timeout: float, clean_env: bool = False, *,
                 files: dict | None = None, support: list | None = None, support_base: Path | None = None,
                 read_back: list | None = None, runner: Path | None = None):
    """
    在空的暫存目錄裡執行。回傳 (stdout, stderr, returncode, timed_out, written)。

    support    題目目錄裡要一起放進暫存目錄的輔助檔（相對於 support_base，預設是 solution 所在目錄）
    files      額外寫進暫存目錄的檔案 {路徑: 內容}；內容是 None 代表刪掉這個檔（用來測「檔案不存在」）
    read_back  執行完要讀回來的檔案路徑，written 會是 {路徑: 內容或 None}
    runner     不直接跑 solution.py，改跑這個腳本（函式呼叫測試用）
    只要用到上面任何一項，solution.py 會先複製進暫存目錄再執行（同目錄的輔助檔才 import 得到）。
    """
    env = {"PATH": os.environ.get("PATH", "")} if clean_env else dict(os.environ)
    if os.name == "nt" and "SYSTEMROOT" in os.environ:
        env["SYSTEMROOT"] = os.environ["SYSTEMROOT"]
    solution = Path(solution).resolve()
    base = Path(support_base).resolve() if support_base else solution.parent
    staged = bool(files or support or read_back or runner)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        if staged:
            for rel in support or []:
                src, dst = base / _safe_rel(rel), tmp_path / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                if src.is_file():
                    dst.write_bytes(src.read_bytes())
            if solution.is_file():
                (tmp_path / "solution.py").write_bytes(solution.read_bytes())
            for rel, content in (files or {}).items():
                dst = tmp_path / _safe_rel(rel)
                if content is None:
                    dst.unlink(missing_ok=True)
                else:
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    dst.write_text(content, encoding="utf-8", newline="")
            cmd = [sys.executable, "-X", "utf8", "-E", "-s", str(runner) if runner else "solution.py"]
        else:
            cmd = [sys.executable, "-I", "-X", "utf8", str(solution)]
        written: dict = {}
        out, err, code, timed_out = _run_limited(cmd, stdin, timeout, tmp, env)
        for rel in read_back or []:
            f = tmp_path / _safe_rel(rel)
            written[rel] = f.read_text(encoding="utf-8", errors="replace") if f.is_file() else None
        return out, err, code, timed_out, written


def run_solution(solution: Path, stdin: str, timeout: float, clean_env: bool = False):
    """回傳 (stdout, stderr, returncode, timed_out)。在空的暫存目錄裡跑，避免學生程式動到 repo。"""
    return _sandbox_run(solution, stdin, timeout, clean_env)[:4]


_RUNNER = Path(__file__).with_name("_call_runner.py")


def run_call(solution: Path, case: dict, timeout: float = 3, clean_env: bool = False, *,
             support: list | None = None, support_base: Path | None = None) -> dict:
    """執行一個『函式呼叫』測資，回傳 runner 的結果 dict：{ok, value, out} 或 {ok:False, exc, msg, phase}；逾時 {ok:False, phase:'timeout'}。"""
    token = secrets.token_hex(8)
    payload = json.dumps({"code": case.get("code", ""), "expr": case.get("expr", ""), "token": token})
    out, err, code, timed_out, _ = _sandbox_run(
        solution, payload, timeout, clean_env, files=case.get("files"), support=support or [],
        support_base=support_base, runner=_RUNNER)
    if timed_out:
        return {"ok": False, "phase": "timeout"}
    marker = f"__JUDGE_RESULT_{token}__"
    for line in reversed(out.splitlines()):
        if line.startswith(marker):
            try:
                return json.loads(line[len(marker):])
            except ValueError:
                break
    return {"ok": False, "phase": "crash", "exc": "", "msg": (err.strip().splitlines() or [""])[-1][:200]}


@dataclass
class CaseResult:
    name: str
    passed: bool
    reason: str = ""          # "", "wrong", "crash", "timeout", "missing"
    stdin: str = ""
    expected: str = ""
    actual: str = ""
    stderr: str = ""
    note: str = ""            # 寫法檢查的說明

    def explain(self) -> str:
        if self.passed:
            return f"✓ {self.name}"
        if self.reason == "rule":
            return f"✗ {self.name}：{self.note}"
        head = {
            "timeout": "程式執行太久（可能有無窮迴圈，或在等不存在的輸入）",
            "crash": "程式執行時出錯（看最後一行錯誤訊息）",
            "missing": "找不到 solution.py",
        }.get(self.reason, "輸出和預期不同")
        parts = [f"✗ {self.name}：{head}", f"  輸入：{self.stdin!r}"]
        if self.reason in ("wrong", "crash", "timeout"):
            parts.append(f"  預期：{self.expected!r}")
            parts.append(f"  實際：{self.actual!r}")
        if self.stderr.strip():
            parts.append("  錯誤：" + self.stderr.strip().splitlines()[-1])
        return "\n".join(parts)


# ── 測資與題目 ────────────────────────────────────────────────────────────
def load_cases(path: Path) -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("schema") != SCHEMA:
        raise ValueError(f"{path}: unsupported schema {data.get('schema')!r}")
    return data


def variants(stdout) -> list[str]:
    return [stdout] if isinstance(stdout, str) else list(stdout)


def _run_call_case(solution: Path, data: dict, case: dict, clean_env: bool) -> CaseResult:
    desc = (case.get("code", "") + ("; " if case.get("code") and case.get("expr") else "") + case.get("expr", "")).strip()
    res = run_call(solution, case, float(data.get("timeout", 3)), clean_env,
                   support=data.get("support"))
    want_exc = case.get("raises")
    alts = case["expected_any"] if "expected_any" in case else ([case["expected"]] if "expected" in case else [])
    base = dict(name=case["name"], stdin=desc, expected=want_exc and f"拋出 {want_exc}" or repr(alts[0] if alts else None),
                actual="", stderr="")
    if res.get("phase") == "timeout":
        return CaseResult(passed=False, reason="timeout", **base)
    if want_exc:
        if not res["ok"] and res.get("exc") == want_exc:
            return CaseResult(passed=True, **base)
        got = f"拋出 {res.get('exc')}" if not res["ok"] else f"回傳 {res['value']!r}（沒有拋出例外）"
        return CaseResult(passed=False, reason="wrong", **{**base, "actual": got})
    if not res["ok"]:
        return CaseResult(passed=False, reason="crash",
                          **{**base, "actual": f"{res.get('exc')}: {res.get('msg', '')}",
                             "stderr": f"{res.get('exc')}: {res.get('msg', '')}"})
    base["actual"] = repr(res["value"])
    if alts and not any(values_equal(res["value"], a) for a in alts):
        return CaseResult(passed=False, reason="wrong", **base)
    if "stdout" in case:
        exp = variants(case["stdout"])
        if not any(matches(res.get("out", ""), e, case.get("compare", "exact")) for e in exp):
            return CaseResult(passed=False, reason="wrong", **{**base, "expected": exp[0], "actual": res.get("out", "")})
    return CaseResult(passed=True, **base)


def run_case(solution: Path, data: dict, case: dict, clean_env: bool = False) -> CaseResult:
    if "expr" in case or "code" in case:
        return _run_call_case(solution, data, case, clean_env)
    mode = case.get("compare", data.get("compare", "tail"))
    checks = case.get("check_files", {})
    out, err, code, timed_out, written = _sandbox_run(
        solution, case.get("stdin", ""), float(data.get("timeout", 3)), clean_env,
        files=case.get("files"), support=data.get("support"), read_back=list(checks))
    exp = variants(case["stdout"]) if "stdout" in case else [""]
    base = dict(name=case["name"], stdin=case.get("stdin", ""), expected=exp[0], actual=out, stderr=err)
    if timed_out:
        return CaseResult(passed=False, reason="timeout", **base)
    if code != 0:
        return CaseResult(passed=False, reason="crash", **base)
    if "stdout" in case and not any(matches(out, e, mode) for e in exp):
        return CaseResult(passed=False, reason="wrong", **base)
    missing = contains_all(out, data.get("contains", []))
    if missing:
        return CaseResult(passed=False, reason="wrong", **{**base, "expected": f"輸出需包含：{missing[0]}"})
    kinds = case.get("file_compare", "text")
    for name, want in checks.items():
        got = written.get(name)
        kind = kinds.get(name, "text") if isinstance(kinds, dict) else kinds
        if got is None or not file_matches(got, want, kind):
            return CaseResult(passed=False, reason="wrong", **{
                **base, "expected": f"檔案 {name} 的內容應為：\n{want}",
                "actual": f"（程式沒有產生檔案 {name}）" if got is None else f"檔案 {name} 的內容：\n{got}"})
    return CaseResult(passed=True, **base)


def rule_results(solution: Path, rules: list[dict]) -> list[CaseResult]:
    """寫法檢查：require 裡的每種語法節點都要出現，forbid 裡的都不准出現。"""
    solution = Path(solution)
    out = []
    try:
        tree = ast.parse(solution.read_text(encoding="utf-8")) if solution.is_file() else None
        kinds = {type(n).__name__ for n in ast.walk(tree)} if tree else set()
        # 出現過的名稱：變數／函式（Name.id）與方法／屬性（Attribute.attr），例如 enumerate、copy、sort
        names = ({n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
                 | {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}) if tree else set()
        err = "" if tree else "找不到 solution.py"
    except SyntaxError:
        kinds, names, err = set(), set(), "程式有語法錯誤"
    for r in rules:
        name = f"寫法：{r['name']}"
        if err:
            out.append(CaseResult(name=name, passed=False, reason="rule", note=err))
            continue
        missing = [k for k in r.get("require", []) if k not in kinds]
        any_of = r.get("require_any", [])
        if any_of and not any(k in kinds for k in any_of):
            missing.append("|".join(any_of))
        banned = [k for k in r.get("forbid", []) if k in kinds]
        missing += [k for k in r.get("require_names", []) if k not in names]
        any_names = r.get("require_names_any", [])
        if any_names and not any(k in names for k in any_names):
            missing.append("|".join(any_names))
        banned += [k for k in r.get("forbid_names", []) if k in names]
        if missing or banned:
            note = r.get("hint") or ("題目要求用特定的寫法，請重新看一下題目說明。")
            out.append(CaseResult(name=name, passed=False, reason="rule", note=note))
        else:
            out.append(CaseResult(name=name, passed=True))
    return out


def evaluate(solution: Path, data: dict, clean_env: bool = False) -> list[CaseResult]:
    solution = Path(solution)
    rules = data.get("source_rules", [])
    if not solution.is_file():
        return ([CaseResult(name=c["name"], passed=False, reason="missing") for c in data["cases"]]
                + rule_results(solution, rules))
    return [run_case(solution, data, c, clean_env) for c in data["cases"]] + rule_results(solution, rules)


def problem_dirs(root: Path) -> list[Path]:
    """problems/basic/（Python 程式設計）與 problems/oop/（Python 物件導向）底下的所有題目資料夾。"""
    return sorted((p for t in TRACK_DIRS if (Path(root) / "problems" / t).is_dir()
                   for p in (Path(root) / "problems" / t).iterdir() if (p / "problem.json").is_file()), key=lambda p: p.name)


def find_problem(root: Path, pid: str) -> Path | None:
    for t in TRACK_DIRS:
        p = Path(root) / "problems" / t / pid
        if (p / "problem.json").is_file():
            return p
    return None


def read_problem(pdir: Path) -> dict:
    return json.loads((Path(pdir) / "problem.json").read_text(encoding="utf-8"))


def file_hash(path: Path) -> str:
    text = Path(path).read_text(encoding="utf-8").replace("\r\n", "\n").strip()
    return sha256(text.encode("utf-8")).hexdigest()


def is_attempted(pdir: Path) -> bool:
    """solution.py 和發下去的 starter 不同，才算『開始做了』。"""
    sol = Path(pdir) / "solution.py"
    return sol.is_file() and file_hash(sol) != read_problem(pdir)["starter_sha256"]
