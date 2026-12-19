"""隊友模擬器：python scripts/teammate.py <情境>

在『目前所在的 branch』上以假身分（alice）提交一個 commit。由 teammate.yml 在學生自己的 fork 裡執行，
不需要任何 secret。情境之間彼此獨立，之後的情境（落後 main、cherry-pick、revert…）加在 SCENARIOS 裡。
"""
from __future__ import annotations

import os
import random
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


SCENARIOS = {"conflict": conflict}


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] not in SCENARIOS:
        print(f"用法：python scripts/teammate.py {{{'|'.join(SCENARIOS)}}}", file=sys.stderr)
        return 2
    SCENARIOS[argv[1]]()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
