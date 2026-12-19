"""評分 PR 觸發時順便偵測成就，寫成 achievements.json（report job 之後把它一起簽章回報）。

    python scripts/detect_achievements.py achievements.json

環境變數：GH_TOKEN、GITHUB_REPOSITORY（老師的 repo）、PR_NUMBER、PR_HEAD_REPO（學生 fork 的 owner/repo）、PR_HEAD_REF（學生的 branch）。
這些都是 workflow 的事件資料；只用 gh api 讀 metadata，不 checkout、不執行學生的任何程式。任何一步失敗都只是少偵測，不影響評分回報。
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from judge.achievements import detect  # noqa: E402

REPO_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}$")


def gh_json(path: str, *, paginate: bool = False):
    def one(url: str):
        p = subprocess.run(["gh", "api", url], capture_output=True, text=True, timeout=60)
        if p.returncode != 0:
            raise RuntimeError(f"gh api failed: {url.split('?')[0]}")
        return json.loads(p.stdout)
    if not paginate:
        return one(path)
    out: list = []
    for page in range(1, 6):                      # 最多 500 筆；commit 訊息裡可能有 "][" 所以不去切 --paginate 的串接輸出
        chunk = one(f"{path}&page={page}")
        out += chunk
        if len(chunk) < 100:
            break
    return out


def run(env=os.environ, *, get=gh_json) -> list[str]:
    upstream, pr, fork, ref = env["GITHUB_REPOSITORY"], int(env["PR_NUMBER"]), env.get("PR_HEAD_REPO", ""), env.get("PR_HEAD_REF", "")
    if not REPO_RE.match(fork):
        return []
    try:
        commits = get(f"repos/{upstream}/pulls/{pr}/commits?per_page=100", paginate=True)
    except Exception:
        commits = []
    try:
        merged = [p for p in get(f"repos/{fork}/pulls?state=closed&per_page=100") if p.get("merged_at")]
    except Exception:
        merged = []
    return detect(head_ref=ref, commit_messages=[(c.get("commit") or {}).get("message", "") for c in commits], fork_full_name=fork, fork_merged_prs=merged)


def main(argv=None) -> int:
    out = Path((argv or sys.argv[1:])[0])
    got = run()
    out.write_text(json.dumps(got), encoding="utf-8")
    print("偵測到的成就：", ", ".join(got) or "（無）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
