"""評分 PR 對不到任何已開通的學生時，在 PR 留一則固定說明（每個 PR 只留一次）。

    python scripts/pr_notice.py

只在 report 步驟判定「有送出題目、但 Course-Site 沒有任何學生對上」時才會被呼叫。
留言內容對所有人都一樣，不透露哪些帳號有註冊；不評分、不貼任何評分內容。
環境變數：GH_TOKEN、GITHUB_REPOSITORY、PR_NUMBER、PR_AUTHOR。失敗只是跳過，永遠不讓評分流程失敗。
"""
from __future__ import annotations

import os
import subprocess
import sys

MARKER = "<!-- playground-unmatched-notice -->"


def message(author: str) -> str:
    return (
        f"{MARKER}\n"
        "👋 這個 PR 已經評分了，但**沒有對應到已開通的練習帳號**，所以結果不會出現在 Portal「練習」裡。\n\n"
        "如果你是課程學生，請檢查：\n\n"
        f"1. Portal「設定」裡填的 GitHub 帳號，要和開這個 PR 的帳號（`{author}`）是同一個。\n"
        "2. 老師已經核准你的申請（申請更換帳號也要核准之後才生效）。\n"
        "3. 都確認好了，把這個 PR 關掉再按 **Reopen**，就會重新評分並回報。\n\n"
        "這則說明每個 PR 只會出現一次。"
    )


def already_posted(bodies: list[str]) -> bool:
    return any(b.startswith(MARKER) for b in bodies)


def gh(*args: str) -> str:
    p = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        raise RuntimeError("gh failed")
    return p.stdout


def main(env=None, run=gh) -> int:
    env = env or os.environ
    repo, pr, author = env.get("GITHUB_REPOSITORY", ""), env.get("PR_NUMBER", ""), env.get("PR_AUTHOR", "")
    if not (repo and pr.isdigit() and author):
        return 0
    try:
        out = run("api", "--paginate", f"repos/{repo}/issues/{pr}/comments", "--jq", ".[].body | @json")
        bodies = [line for line in out.splitlines() if line]
        if any(MARKER in b for b in bodies):
            print("已經留過說明，略過。")
            return 0
        run("api", f"repos/{repo}/issues/{pr}/comments", "-f", f"body={message(author)}")
        print("已在 PR 留言說明。")
    except Exception:
        print("留言失敗，略過（不影響評分）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
