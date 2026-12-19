"""產生 problems/README.md（依章節分組的題目索引）。

    python scripts/build_index.py          # 重新產生
    python scripts/build_index.py --check  # 只檢查是不是最新（meta 測試用）

每一題都是獨立的（不依賴別題），所以學生可以從任何一章開始。
哪些章節開放給哪個班，由老師在 Course-Site 後台決定，這裡只負責列出全部。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from judge.core import problem_dirs, read_problem  # noqa: E402


def build(root: Path = ROOT) -> str:
    chapters = sorted(json.loads((root / "problems/chapters.json").read_text(encoding="utf-8")), key=lambda c: c["order"])
    probs = [{**read_problem(p), "_dir": p.parent.name} for p in problem_dirs(root)]
    lines = ["# 題目索引", "",
             "題目依章節分組，**每題都是獨立的**，可以從任何一章開始。老師會依課程進度告訴你要做哪些章節。", ""]
    for ch in chapters:
        items = sorted((p for p in probs if p["chapter"] == ch["id"]), key=lambda p: p["order"])
        if not items:
            continue
        label = {"oop-python": "（Python 物件導向）", "project-python": "（Python 專案開發）"}.get(ch.get("track"), "")
        lines += [f"## {ch['order']}. {ch['title']}{label}", "", "| 題目 | 對應課程 |", "|---|---|"]
        for p in items:
            lines.append(f"| [{p['title']}]({p['_dir']}/{p['id']}/README.md) | {p['source']['practice']} |")
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    target = ROOT / "problems/README.md"
    text = build()
    if "--check" in argv:
        return 0 if target.is_file() and target.read_text(encoding="utf-8") == text else 1
    target.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
