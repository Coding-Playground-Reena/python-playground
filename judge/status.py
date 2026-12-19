"""python -m judge.status [題目id ...] [--all]

跑公開測資並印出每題狀態。CI 與學生本機都用這支。
- 只有「solution.py 已經改過」的題目才算作答；沒碰過的題目顯示 ⬜、不會讓 CI 變紅。
- 有作答但沒全過 → 結束碼 1。
- 在 GitHub Actions 裡會把表格寫進 Job Summary。
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .core import evaluate, is_attempted, load_cases, problem_dirs, read_problem
from .oop.core import run_tests as run_oop_tests

ROOT = Path(__file__).resolve().parents[1]


def run(root: Path, only: list[str], include_all: bool) -> tuple[list[dict], bool]:
    rows, failed = [], False
    for pdir in problem_dirs(root):
        meta = read_problem(pdir)
        if only and meta["id"] not in only:
            continue
        attempted = include_all or bool(only) or is_attempted(pdir)
        if not attempted:
            rows.append({"id": meta["id"], "title": meta["title"], "state": "todo", "passed": 0, "total": 0, "details": []})
            continue
        if meta.get("kind") == "oop":
            r = run_oop_tests(pdir / "solution.py", [("public", pdir / "tests" / "public_tests.py")])
            if not r.compiled:
                details, passed, total = [f"載入失敗（語法或 import 錯誤）：{r.compile_error[:300]}"], 0, 1
            else:
                total = len(r.cases)
                passed = sum(c.passed for c in r.cases)
                details = [f"✗ {c.name}：" + (f"預期 {c.expected!r}，實際 {c.actual!r}" if c.reason == "wrong" else f"{c.reason} {c.error}".strip()) for c in r.cases if not c.passed]
            ok = passed == total
        else:
            results = evaluate(pdir / "solution.py", load_cases(pdir / "tests" / "cases_public.json"))
            passed, total = sum(r.passed for r in results), len(results)
            ok = passed == total
            details = [r.explain() for r in results if not r.passed]
        failed |= not ok
        rows.append({"id": meta["id"], "title": meta["title"], "state": "pass" if ok else "fail",
                     "passed": passed, "total": total, "details": details})
    return rows, failed


ICON = {"todo": "⬜ 未開始", "pass": "✅ 通過", "fail": "❌ 未通過"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="judge.status")
    ap.add_argument("problems", nargs="*")
    ap.add_argument("--all", action="store_true", help="沒改過的題目也跑（會是紅燈）")
    ap.add_argument("--root", default=str(ROOT))
    args = ap.parse_args(argv)

    rows, failed = run(Path(args.root), args.problems, args.all)
    print(f"{'題目':<28}{'狀態':<10}公開測資")
    for r in rows:
        score = f"{r['passed']}/{r['total']}" if r["state"] != "todo" else "-"
        print(f"{r['id']:<28}{ICON[r['state']]:<12}{score}")
    for r in rows:
        for d in r["details"][:3]:
            print(f"\n[{r['id']}]\n{d}")

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("## 公開測資結果\n\n| 題目 | 狀態 | 通過 |\n|---|---|---|\n")
            for r in rows:
                score = f"{r['passed']}/{r['total']}" if r["state"] != "todo" else "-"
                f.write(f"| `{r['id']}` {r['title']} | {ICON[r['state']]} | {score} |\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
