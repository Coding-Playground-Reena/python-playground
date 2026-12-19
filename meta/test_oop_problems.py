"""物件導向題（problem.json 的 kind＝oop）的結構檢查：檔案齊全、起始檔沒被動過、起始檔載入得了且過不了公開測試（空白拿不到分）。"""
import json
from pathlib import Path

import pytest

from judge.core import file_hash, problem_dirs, read_problem
from judge.oop.core import run_tests

ROOT = Path(__file__).resolve().parents[1]
DIRS = [p for p in problem_dirs(ROOT) if read_problem(p).get("kind") == "oop"]


def test_there_are_oop_problems():
    assert DIRS


@pytest.mark.parametrize("pdir", DIRS, ids=lambda p: p.name)
def test_files_and_metadata(pdir):
    meta = read_problem(pdir)
    assert meta["id"] == pdir.name and meta["title"] and meta["chapter"] and meta["track"] == ("oop-python" if pdir.parent.name == "oop" else "project-python")
    for f in ["README.md", "solution.py", "tests/public_tests.py"]:
        assert (pdir / f).is_file(), f
    chapters = {c["id"]: c for c in json.loads((ROOT / "problems" / "chapters.json").read_text(encoding="utf-8"))}
    assert chapters[meta["chapter"]].get("track") == meta["track"]


@pytest.mark.parametrize("pdir", DIRS, ids=lambda p: p.name)
def test_starter_is_untouched_and_red(pdir):
    meta = read_problem(pdir)
    assert file_hash(pdir / "solution.py") == meta["starter_sha256"], "solution.py 和 starter_sha256 不一致（改了起始檔要重新 build）"
    r = run_tests(pdir / "solution.py", [("public", pdir / "tests" / "public_tests.py")])
    assert r.compiled, r.compile_error
    assert r.cases and not all(c.passed for c in r.cases), "起始檔通過了所有公開測試（空白就拿分）"
