"""用 GitHub API 取回 PR 改到的 solution.py（不 checkout fork 的程式碼，也不取其他檔案）。

    python scripts/fetch_solutions.py --repo <fork 的 owner/name> --sha <head sha> --changed changed.txt --out pr

只取符合 `problems/<id>/solution.py` 的路徑；取回的內容只是資料，之後只會被 judge 放進沙箱執行。
不是一般檔案（symlink、子模組、目錄）或超過 100 KB 的不取，judge 會把缺少的檔案判成 invalid。
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from judge.grade import ALLOWED, MAX_SOLUTION_BYTES  # noqa: E402


def api_get(repo: str, path: str, sha: str, token: str = "") -> dict:
    url = f"https://api.github.com/repos/{repo}/contents/{urllib.parse.quote(path)}?ref={sha}"
    headers = {"accept": "application/vnd.github+json", "user-agent": "playground-grader"}
    if token:
        headers["authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
        return json.loads(r.read())


def fetch(repo: str, sha: str, changed: list[str], out: Path, get=api_get, token: str = "") -> list[str]:
    """回傳沒取到的路徑與原因（只供日誌）。"""
    problems = []
    for path in dict.fromkeys(p.strip() for p in changed):
        if not ALLOWED.match(path):
            continue
        try:
            meta = get(repo, path, sha, token)
        except urllib.error.HTTPError as e:
            problems.append(f"{path}: HTTP {e.code}")          # 404＝這個 PR 把檔案刪了
            continue
        if not isinstance(meta, dict) or meta.get("type") != "file" or meta.get("encoding") != "base64":
            problems.append(f"{path}: 不是一般檔案")
            continue
        if meta.get("size", 0) > MAX_SOLUTION_BYTES:
            problems.append(f"{path}: 太大")
            continue
        dst = out / path
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(base64.b64decode(meta["content"]))
    return problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--sha", required=True)
    ap.add_argument("--changed", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args(argv)
    for line in fetch(a.repo, a.sha, a.changed.read_text(encoding="utf-8").splitlines(), a.out, token=os.environ.get("GH_TOKEN", "")):
        print("略過：", line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
