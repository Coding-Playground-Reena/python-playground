"""建立練習用的 q05-start branch（4 個 commit）。在 repo 根目錄執行：python quests/q05-squash/setup.py

只用你本機的 git 設定，不連網、不改你目前的 branch（做完會切回原本的 branch）。已經有 q05-start 的話什麼都不做。
"""
import subprocess
import sys

SRC = "q05-start"
DIR = "quests/q05-squash"
STEPS = [('todo.txt', '1. 買牛奶\\n', 'q05: todo 1'), ('todo.txt', '1. 買牛奶\\n2. 寄信\\n', 'q05: todo 2'), ('todo.txt', '1. 買牛奶\\n2. 寄信\\n3. 整理桌面\\n', 'q05: todo 3'), ('todo.txt', '1. 買牛奶\\n2. 寄信\\n3. 整理桌面\\n4. 運動\\n', 'q05: todo 4')]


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
