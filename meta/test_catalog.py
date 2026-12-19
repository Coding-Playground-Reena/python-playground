"""章節與題目索引：每題都歸屬某章、章節內順序不重複、索引是最新的。"""
import json
from pathlib import Path

from judge.core import problem_dirs, read_problem
from scripts.build_index import build

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = json.loads((ROOT / "problems/chapters.json").read_text(encoding="utf-8"))


def test_chapter_ids_and_orders_are_unique():
    assert len({c["id"] for c in CHAPTERS}) == len(CHAPTERS)
    assert len({c["order"] for c in CHAPTERS}) == len(CHAPTERS)


def test_every_problem_belongs_to_a_chapter_with_unique_order():
    ids = {c["id"] for c in CHAPTERS}
    seen = set()
    for pdir in problem_dirs(ROOT):
        m = read_problem(pdir)
        assert m["chapter"] in ids, pdir.name
        key = (m["chapter"], m["order"])
        assert key not in seen, f"{pdir.name}: 章節內順序重複"
        seen.add(key)


def test_every_chapter_has_problems():
    used = {read_problem(p)["chapter"] for p in problem_dirs(ROOT)}
    assert {c["id"] for c in CHAPTERS} <= used


def test_problem_index_is_up_to_date():
    assert (ROOT / "problems/README.md").read_text(encoding="utf-8") == build(ROOT), \
        "problems/README.md 過期了，執行 python scripts/build_index.py"
