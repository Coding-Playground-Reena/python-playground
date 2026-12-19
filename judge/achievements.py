"""成就的自動偵測（寬鬆版：練習不是考試，歷史可以造假，不防作弊）。

只吃 GitHub API 的 metadata（評分 PR 的 branch／commit 清單、fork 裡被 merge 過的 PR），完全不碰學生的程式碼。
回傳通過的成就 id 清單；id 的意義與標題見 quests/achievements.json。

  q00  第一次 push：評分 PR 的 head branch 不是 main，而且有 commit
  q04  revert：評分 PR 的 commit 訊息有 git 產生的「This reverts commit」
  q06  在自己的 fork 走 PR 流程：fork 裡有被 merge 的 PR（base 就是 fork 自己）
"""
from __future__ import annotations


def detect(*, head_ref: str, commit_messages: list[str], fork_full_name: str, fork_merged_prs: list[dict]) -> list[str]:
    got: list[str] = []
    if head_ref and head_ref != "main" and commit_messages:
        got.append("q00")
    if any("This reverts commit" in (m or "") for m in commit_messages):
        got.append("q04")
    fork = (fork_full_name or "").lower()
    if any(p.get("merged_at") and ((p.get("base") or {}).get("repo") or {}).get("full_name", "").lower() == fork for p in fork_merged_prs):
        got.append("q06")
    return got
