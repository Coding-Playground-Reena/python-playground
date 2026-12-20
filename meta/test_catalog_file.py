"""problems/catalog.json（Portal 讀的題目清單）必須是最新的：加題、改標題、調順序後要重新產生。"""
from pathlib import Path

from scripts.build_catalog import render

ROOT = Path(__file__).resolve().parents[1]


def test_catalog_json_is_up_to_date():
    assert (ROOT / "problems/catalog.json").read_text(encoding="utf-8") == render(ROOT), \
        "problems/catalog.json 過期了，執行 python scripts/build_catalog.py"
