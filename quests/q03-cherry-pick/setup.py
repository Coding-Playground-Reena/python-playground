"""建立練習用的 q03-source branch（3 個 commit）。在 repo 根目錄執行：python quests/q03-cherry-pick/setup.py

只用你本機的 git 設定，不連網、不改你目前的 branch（做完會切回原本的 branch）。已經有 q03-source 的話什麼都不做。
"""
import subprocess
import sys

SRC = "q03-source"
DIR = "quests/q03-cherry-pick"
STEPS = [('apples.txt', '蘋果 x 3\\n', 'q03: add apples'), ('bread.txt', '吐司 x 1\\n', 'q03: add bread'), ('coffee.txt', '咖啡豆 x 1\\n', 'q03: add coffee')]


def git(*args, check=True):
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", check=check)


def main() -> int:
    if git("rev-parse", "--verify", "-q", SRC, check=False).returncode == 0:
        print(f"{SRC} 已經存在，不重複建立。")
        return 0
    if git("status", "--porcelain").stdout.strip():
        print("工作目錄有還沒 commit 的變更，請先 commit 或 stash 再執行。", file=sys.stderr)
        return 1
    current = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    git("switch", "-q", "-c", SRC, "main")
    for fname, text, msg in STEPS:
        with open(f"{DIR}/{fname}", "w", encoding="utf-8") as f:
            f.write(text)
        git("add", f"{DIR}/{fname}")
        git("commit", "-q", "-m", msg)
    git("switch", "-q", current)
    print(f"已建立 {SRC}：{len(STEPS)} 個 commit。回到 {current}。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
