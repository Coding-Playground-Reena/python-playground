"""python -m judge.grade — 官方評分（在 upstream 的 workflow 裡跑，用 upstream 自己的 judge 與測資）。

    python -m judge.grade --upstream . --student ../pr --hidden ../hidden --changed changed.txt --out result.json

信任模型：
- 只有 `problems/<basic|oop|project>/<id>/solution.py` 會被拿來評分（--changed 列出 PR 改到的檔案，其餘一律只記錄、不採用）。
- 評分用的是 upstream 的題目資料夾與測資；學生的 solution.py 只是被複製進一份暫存副本。
  學生改了 judge/、tests/、輔助檔、workflow 都不影響評分結果。
- solution.py 必須是一般檔案（不是 symlink）、不超過 100 KB。
- 螢幕輸出（會留在公開的 Actions 紀錄裡）**絕不印隱藏測資的內容**，只印題號、通過數與沒過的隱藏測資編號。
  沒過的隱藏測資內容放在 result.json 的 `reveal`，只回報給 Course-Site，由學生自己選擇要不要看。
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from .core import CaseResult, evaluate, find_problem, load_cases, problem_dirs, read_problem
from .oop.core import run_tests as run_oop_tests

MAX_SOLUTION_BYTES = 100 * 1024
MAX_REVEAL_CASES = 3
MAX_REVEAL_TEXT = 1000
ALLOWED = re.compile(r"^problems/(?:basic|oop|project)/(p-[a-z0-9]+(?:-[a-z0-9]+)*)/solution\.py$")


def _clip(s: str) -> str:
    s = s or ""
    return s if len(s) <= MAX_REVEAL_TEXT else s[:MAX_REVEAL_TEXT] + "…（已截斷）"


def classify(changed: list[str], known: dict[str, str]) -> tuple[list[str], list[str]]:
    """把 PR 改到的路徑分成『可評分的題目 id』與『不採用的路徑』。known＝{題目 id: 所在資料夾 basic｜oop}，路徑的資料夾要對得上。"""
    ids, rejected = [], []
    for raw in changed:
        path = raw.strip().replace("\\", "/")
        if not path:
            continue
        m = ALLOWED.match(path)
        if m and known.get(m.group(1)) == path.split("/")[1]:
            if m.group(1) not in ids:
                ids.append(m.group(1))
        else:
            rejected.append(path)
    return ids, rejected


def read_student_solution(student_root: Path, track: str, pid: str) -> tuple[Path | None, str]:
    root = student_root.resolve()
    f = root / "problems" / track / pid / "solution.py"
    if f.is_symlink():
        return None, "solution.py 不能是捷徑（symlink）"
    if not f.is_file():
        return None, "找不到 solution.py（可能被刪除）"
    try:
        f.resolve().relative_to(root)
    except ValueError:
        return None, "solution.py 的位置不合法"
    if f.stat().st_size > MAX_SOLUTION_BYTES:
        return None, "solution.py 太大（上限 100 KB）"
    return f, ""


def _fail_row(scope: str, idx: int | None, r: CaseResult) -> dict:
    return {"scope": scope, "name": r.name if scope != "hidden" else f"hidden-{idx}", "reason": r.reason}


def grade_oop_problem(pdir: Path, pid: str, student_solution: Path, hidden_file: Path | None) -> dict:
    """物件導向題（problem.json 的 kind＝oop）：公開／隱藏測試是 Python 測試檔，由 judge.oop 在同一個行程裡 import 學生的類別來跑。"""
    meta = read_problem(pdir)
    tests = [("public", pdir / "tests" / "public_tests.py")]
    if hidden_file and hidden_file.is_file():
        tests.append(("hidden", hidden_file))
    r = run_oop_tests(student_solution, tests)
    row = {"id": pid, "title": meta["title"], "status": "fail", "public": {"passed": 0, "total": 0},
           "hidden": {"passed": 0, "total": 0}, "rules": {"passed": 0, "total": 0}, "fails": [], "reveal": []}
    if not r.compiled:
        row["note"] = "載入失敗（語法或 import 錯誤）：" + r.compile_error[:200]
        row["fails"] = [{"scope": "public", "name": "載入", "reason": "load"}]
        return row
    pub = [c for c in r.cases if c.scope == "public"]
    hid = [c for c in r.cases if c.scope == "hidden"]
    fails = [{"scope": "public", "name": c.name, "reason": c.reason} for c in pub if not c.passed]
    fails += [{"scope": "hidden", "name": f"hidden-{i + 1}", "reason": c.reason} for i, c in enumerate(hid) if not c.passed]
    reveal = []
    for i, c in enumerate(hid):
        if c.passed or len(reveal) >= MAX_REVEAL_CASES:
            continue
        reveal.append({"index": i + 1, "reason": c.reason, "stdin": "", "expected": _clip(c.expected), "actual": _clip(c.actual), "error": _clip(c.error)})
    row.update({"status": "pass" if not fails else "fail",
                "public": {"passed": sum(c.passed for c in pub), "total": len(pub)},
                "hidden": {"passed": sum(c.passed for c in hid), "total": len(hid)},
                "fails": fails, "reveal": reveal})
    return row


def grade_problem(upstream: Path, pid: str, student_solution: Path, hidden_file: Path | None) -> dict:
    pdir = find_problem(upstream, pid)
    meta = read_problem(pdir)
    if meta.get("kind") == "oop":
        return grade_oop_problem(pdir, pid, student_solution, hidden_file)
    public = load_cases(pdir / "tests" / "cases_public.json")
    hidden = load_cases(hidden_file) if hidden_file and hidden_file.is_file() else None
    with tempfile.TemporaryDirectory() as tmp:
        staged = Path(tmp) / "problem"
        shutil.copytree(pdir, staged, ignore=shutil.ignore_patterns("tests", "__pycache__"))
        sol = staged / "solution.py"
        sol.write_bytes(student_solution.read_bytes())
        pub = evaluate(sol, public, clean_env=True)
        hid = evaluate(sol, hidden, clean_env=True) if hidden else []
    is_rule = lambda r: r.reason == "rule" or r.name.startswith("寫法：")
    pub_cases = [r for r in pub if not is_rule(r)]
    rules = [r for r in pub if is_rule(r)]
    hid_cases = [r for r in hid if not is_rule(r)]
    fails = [_fail_row("public", None, r) for r in pub_cases if not r.passed]
    fails += [_fail_row("rule", None, r) for r in rules if not r.passed]
    fails += [_fail_row("hidden", i + 1, r) for i, r in enumerate(hid_cases) if not r.passed]
    reveal = []
    for i, r in enumerate(hid_cases):
        if r.passed or len(reveal) >= MAX_REVEAL_CASES:
            continue
        reveal.append({"index": i + 1, "reason": r.reason, "stdin": _clip(r.stdin), "expected": _clip(r.expected),
                       "actual": _clip(r.actual), "error": _clip((r.stderr.strip().splitlines() or [""])[-1])})
    return {
        "id": pid, "title": meta["title"],
        "status": "pass" if not fails else "fail",
        "public": {"passed": sum(r.passed for r in pub_cases), "total": len(pub_cases)},
        "hidden": {"passed": sum(r.passed for r in hid_cases), "total": len(hid_cases)},
        "rules": {"passed": sum(r.passed for r in rules), "total": len(rules)},
        "fails": fails,
        "reveal": reveal,
    }


def run(upstream: Path, student: Path, hidden_dir: Path, changed: list[str]) -> dict:
    dirs = problem_dirs(upstream)
    metas = {read_problem(p)["id"]: read_problem(p) for p in dirs}
    known = {read_problem(p)["id"]: p.parent.name for p in dirs}      # 題目 id → 所在資料夾（basic｜oop｜project）
    ids, rejected = classify(changed, known)
    problems = []
    for pid in ids:
        sol, why = read_student_solution(student, known[pid], pid)
        if sol is None:
            problems.append({"id": pid, "title": pid, "status": "invalid", "note": why, "public": {"passed": 0, "total": 0},
                             "hidden": {"passed": 0, "total": 0}, "rules": {"passed": 0, "total": 0}, "fails": [], "reveal": []})
            continue
        hidden_name = "hidden_tests.py" if metas[pid].get("kind") == "oop" else "cases_hidden.json"
        problems.append(grade_problem(upstream, pid, sol, hidden_dir / pid / hidden_name))
    return {"schema": 1, "problems": problems, "rejected_paths": rejected[:20]}


def log_summary(result: dict) -> None:
    """公開的 Actions 紀錄：只有題號與數字，沒有任何隱藏測資的內容。"""
    for p in result["problems"]:
        pub, hid = p["public"], p["hidden"]
        bad = [f["name"] for f in p["fails"] if f["scope"] == "hidden"]
        extra = f"；沒過的隱藏測資：{', '.join(bad)}" if bad else ""
        print(f"{p['id']}: {p['status']}　公開 {pub['passed']}/{pub['total']}　隱藏 {hid['passed']}/{hid['total']}{extra}")
    if result["rejected_paths"]:
        print(f"（另有 {len(result['rejected_paths'])} 個檔案不在評分範圍內，已忽略）")
    if not result["problems"]:
        print("這個 PR 沒有改到任何題目的 solution.py，沒有可評分的內容。")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="judge.grade")
    ap.add_argument("--upstream", required=True, type=Path)
    ap.add_argument("--student", required=True, type=Path)
    ap.add_argument("--hidden", required=True, type=Path)
    ap.add_argument("--changed", required=True, type=Path, help="每行一個 PR 改到的檔案路徑")
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args(argv)
    result = run(a.upstream, a.student, a.hidden, a.changed.read_text(encoding="utf-8").splitlines())
    a.out.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    log_summary(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
