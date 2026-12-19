"""讓每題的 tests/test_public.py 只要兩行：

    from judge.pytest_support import make_tests
    test_case = make_tests(__file__)
"""
from __future__ import annotations

from pathlib import Path

import pytest

from .core import evaluate, load_cases, rule_results, run_case


def make_tests(test_file: str, cases_file: str = "cases_public.json"):
    pdir = Path(test_file).resolve().parents[1]
    data = load_cases(pdir / "tests" / cases_file)
    items = [("case", c["name"], c) for c in data["cases"]]
    items += [("rule", f"寫法：{r['name']}", r) for r in data.get("source_rules", [])]

    @pytest.mark.parametrize("kind,name,item", items, ids=[i[1] for i in items])
    def test_case(kind, name, item):
        sol = pdir / "solution.py"
        if kind == "case":
            (res,) = evaluate(sol, {**data, "cases": [item], "source_rules": []})
        else:
            (res,) = rule_results(sol, [item])
        assert res.passed, "\n" + res.explain()

    return test_case
