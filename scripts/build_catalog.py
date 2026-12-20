"""產生 problems/catalog.json：這個 repo 的題目清單（分頁／單元／題目），給 Course-Site 的 Portal 直接讀。

    python scripts/build_catalog.py          # 重新產生
    python scripts/build_catalog.py --check  # 只檢查是不是最新（meta 測試用）

加題、改標題、調順序之後要重新產生並一起 commit；Portal 讀的是 main 上的這個檔案，所以合併後學生馬上看得到新題，
不必等 Course-Site 發版。分頁 key＝`<課程類型>-<語言>`，必須與 Course-Site 的 trackOf 一致。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "Coding-Playground-Reena/python-playground"
# key, 顯示名稱, problems/ 底下的資料夾, 章節的 track 欄位（沒有 track 的章節＝None）
TRACKS = [
    ("programming-python", "Python 程式設計", "basic", None),
    ("oop-python", "Python 物件導向", "oop", "oop-python"),
    ("project-python", "Python 專案開發", "project", "project-python"),
]


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def build(root: Path = ROOT, repo: str = REPO, tracks=None) -> dict:
    chapters = _load(root / "problems/chapters.json")
    out = {}
    for key, title, sub, chap_track in (tracks or TRACKS):
        d = root / "problems" / sub
        if not d.is_dir():
            continue
        probs = [_load(p / "problem.json") for p in sorted(d.iterdir()) if (p / "problem.json").is_file()]
        if not probs:
            continue
        chs = [c for c in chapters if c.get("track") == chap_track]
        by = {c["id"]: {"id": c["id"], "title": c["title"], "problems": []} for c in chs}
        for p in sorted(probs, key=lambda p: (p["order"], p["id"])):
            if p["chapter"] not in by:
                raise SystemExit(f"{p['id']}: 找不到單元 {p['chapter']}")
            by[p["chapter"]]["problems"].append({"id": p["id"], "title": p["title"], "topic": p.get("topic"),
                                                 "practice": (p.get("source") or {}).get("practice", "")})
        out[key] = {"title": title, "repo": repo, "dir": f"problems/{sub}",
                    "chapters": [by[c["id"]] for c in chs if by[c["id"]]["problems"]]}
    return {"schema": 1, "tracks": out}


def render(root: Path = ROOT) -> str:
    return json.dumps(build(root), ensure_ascii=False, indent=1) + "\n"


def main(argv: list[str]) -> int:
    target = ROOT / "problems/catalog.json"
    text = render()
    if "--check" in argv:
        ok = target.exists() and target.read_text(encoding="utf-8") == text
        print("OK" if ok else "problems/catalog.json 過期了，執行 python scripts/build_catalog.py")
        return 0 if ok else 1
    target.write_text(text, encoding="utf-8")
    print(f"已寫入 {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
