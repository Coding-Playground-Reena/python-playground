"""每一題的結構檢查（出題者用）。參考解答在私有的 grader repo，由那邊的 tools/validate.py 驗證。"""
import json
from pathlib import Path

import pytest

from judge.core import evaluate, is_attempted, load_cases, problem_dirs, read_problem

ROOT = Path(__file__).resolve().parents[1]
DIRS = [p for p in problem_dirs(ROOT) if read_problem(p).get("kind") != "oop"]      # 物件導向題（kind=oop）見 test_oop_problems.py


def test_there_are_problems():
    assert DIRS


@pytest.mark.parametrize("pdir", DIRS, ids=lambda p: p.name)
def test_problem_is_well_formed(pdir):
    meta = read_problem(pdir)
    assert meta["id"] == pdir.name
    assert pdir.name.startswith("p-") and pdir.name == pdir.name.lower()
    for f in ("README.md", "solution.py", "tests/cases_public.json", "tests/test_public.py"):
        assert (pdir / f).is_file(), f
    data = load_cases(pdir / "tests" / "cases_public.json")
    assert data["compare"] in ("exact", "tail", "ordered", "subsequence")
    names = [c["name"] for c in data["cases"]]
    assert names and len(names) == len(set(names))


@pytest.mark.parametrize("pdir", DIRS, ids=lambda p: p.name)
def test_starter_is_untouched_and_red(pdir):
    """發下去的 solution.py 必須是『未作答』，且過不了任何公開測資（否則空白就拿分）。"""
    assert not is_attempted(pdir), "solution.py 和 problem.json 的 starter_sha256 不一致（改了 starter 要重新產生 hash）"
    results = evaluate(pdir / "solution.py", load_cases(pdir / "tests" / "cases_public.json"))
    # 「不准用 X」這類只有 forbid 的寫法規則，空白檔案本來就算符合，不列入判斷
    assert not any(r.passed for r in results if not r.name.startswith("寫法"))
    assert any(not r.passed for r in results)


@pytest.mark.parametrize("pdir", DIRS, ids=lambda p: p.name)
def test_public_cases_json_is_utf8_pretty(pdir):
    raw = (pdir / "tests" / "cases_public.json").read_text(encoding="utf-8")
    assert json.loads(raw)
