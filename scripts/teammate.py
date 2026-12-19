"""隊友模擬器：python scripts/teammate.py <情境>

在『目前所在的 branch』上以假身分（alice）提交一個 commit。由 teammate.yml 在學生自己的 fork 裡執行，
不需要任何 secret。情境之間彼此獨立，之後的情境（落後 main、cherry-pick、revert…）加在 SCENARIOS 裡。
"""
from __future__ import annotations

import os
import random
import re
import subprocess
import sys
from pathlib import Path

MENU = Path("quests/q01-conflict/menu.txt")
DRINKS = ["Matcha Latte", "Flat White", "Cold Brew", "Affogato", "Cortado", "Dirty Chai", "Hojicha Latte"]


def commit_as(who: str, message: str, *paths: Path) -> None:
    env = {**os.environ,
           "GIT_AUTHOR_NAME": who, "GIT_AUTHOR_EMAIL": f"{who}@playground.invalid",
           "GIT_COMMITTER_NAME": who, "GIT_COMMITTER_EMAIL": f"{who}@playground.invalid"}
    subprocess.run(["git", "add", *map(str, paths)], check=True, env=env)
    subprocess.run(["git", "commit", "-q", "-m", message], check=True, env=env)


def conflict() -> None:
    """改 menu.txt 的第 3 行；學生的 branch 也改了同一行 → 真的衝突。"""
    lines = MENU.read_text(encoding="utf-8").split("\n")
    lines[2] = f"{random.choice(DRINKS)} (alice)"
    MENU.write_text("\n".join(lines), encoding="utf-8")
    commit_as("alice", "feat(menu): alice 更新第 3 行的飲料", MENU)


SOLUTION_RE = re.compile(r"^problems/(?:basic|oop|project)/[^/]+/solution\.py$")


def _git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", check=check)


def _conflicts_with(head: str) -> bool:
    """目前的 HEAD 跟 head 合併會不會衝突（試合併後一定還原）。"""
    p = _git("merge", "--no-commit", "--no-ff", head, check=False)
    _git("merge", "--abort", check=False)
    return p.returncode != 0


def conflict_pr(head: str) -> str | None:
    """在『目前 checkout 的 base 分支』上，對學生這個 PR（head）改的那一題 solution.py 動手，讓 PR 真的出現衝突。

    作法：找出學生在 solution.py 第一個改動的位置；alice 在同一個位置改（學生改了第 n 行 → alice 也改第 n 行；
    學生只是在第 n 行後面新增 → alice 也在同一點新增）。兩邊動同一處＝git 一定衝突。試合併確認真的衝突才留下 commit，
    都不衝突就還原、回傳 None（呼叫端會在 PR 留言說明）。回傳被動手的檔案路徑。
    """
    base = _git("merge-base", "HEAD", head).stdout.strip()
    names = _git("diff", "--name-only", base, head).stdout.split()
    target = next((n for n in names if SOLUTION_RE.match(n)), None)
    if not target:
        return None
    hunk = re.search(r"^@@ -(\d+)(?:,(\d+))? \+", _git("diff", "-U0", base, head, "--", target).stdout, re.M)
    if not hunk:
        return None
    start, count = int(hunk.group(1)), int(hunk.group(2) if hunk.group(2) is not None else 1)
    path = Path(target)
    original = path.read_text(encoding="utf-8")
    for edit in ("same", "before", "after"):                       # 通常第一種就衝突；後兩種是保險
        lines = original.split("\n")
        idx = start - 1 if count > 0 else start                       # count==0：學生在第 start 行『後面』新增，插入點是 start
        idx = {"same": idx, "before": max(idx - 1, 0), "after": min(idx + 1, len(lines))}[edit]
        if count > 0 and idx < len(lines):
            lines[idx] = lines[idx] + "  # alice 也改了這一行"
        else:
            lines.insert(idx, "# alice: 我先在這裡留了一個提醒")
        path.write_text("\n".join(lines), encoding="utf-8")
        commit_as("alice", "feat: alice 也改了這一題（隊友模擬器）", path)
        if _conflicts_with(head):
            return target
        _git("reset", "-q", "--hard", "HEAD~1")
    return None


SCENARIOS = {"conflict": conflict}


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[1] == "pr-conflict":                # python scripts/teammate.py pr-conflict <學生 PR 的 head sha>
        target = conflict_pr(argv[2])
        print(target or "")
        return 0 if target else 3
    if len(argv) != 2 or argv[1] not in SCENARIOS:
        print(f"用法：python scripts/teammate.py {{{'|'.join(SCENARIOS)}}}", file=sys.stderr)
        return 2
    SCENARIOS[argv[1]]()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
