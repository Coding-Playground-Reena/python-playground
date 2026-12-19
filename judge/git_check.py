"""python -m judge.git_check q01 [--repo .] [--json]

只讀 git 歷史來檢查 quest 有沒有完成，完全不執行學生的程式。
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

Q01_FILE = "quests/q01-conflict/menu.txt"
MARKER = re.compile(r"^(<<<<<<<|=======|>>>>>>>)", re.M)


def git(repo: Path, *args: str) -> tuple[int, str]:
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout


def show(repo: Path, rev: str, path: str) -> str | None:
    code, out = git(repo, "show", f"{rev}:{path}")
    return out if code == 0 else None


def lines_of(text: str | None) -> list[str]:
    return [] if text is None else text.replace("\r\n", "\n").split("\n")


def _added(side: list[str], base: list[str]) -> list[str]:
    return [x for x in side if x.strip() and x not in base]


def check_q01(repo: Path, head: str = "HEAD", main_ref: str | None = None) -> dict:
    checks: list[dict] = []

    def add(name: str, ok: bool, hint: str = ""):
        checks.append({"name": name, "ok": ok, "hint": "" if ok else hint})
        return ok

    main = next((r for r in (main_ref, "origin/main", "main") if r and git(repo, "rev-parse", "--verify", "-q", r)[0] == 0), None)
    rng = f"{main}..{head}" if main else head
    _, out = git(repo, "rev-list", "--merges", rng)
    merges = out.split()
    if not add("有 merge commit", bool(merges),
               "找不到 merge commit。把 main 併進你的 branch：git fetch origin && git merge origin/main，解完衝突後 git commit。"):
        return {"ok": False, "checks": checks}

    m = merges[0]
    _, out = git(repo, "rev-list", "--parents", "-n", "1", m)
    parents = out.split()[1:]
    if not add("merge commit 剛好有兩個 parent", len(parents) == 2, "請用一般的 merge（不要 octopus）。"):
        return {"ok": False, "checks": checks}
    p1, p2 = parents
    _, base_rev = git(repo, "merge-base", p1, p2)
    base_rev = base_rev.strip()

    base = lines_of(show(repo, base_rev, Q01_FILE))
    side1, side2 = lines_of(show(repo, p1, Q01_FILE)), lines_of(show(repo, p2, Q01_FILE))
    final_text = show(repo, m, Q01_FILE)
    if not add("menu.txt 在 merge 後還在", final_text is not None, f"{Q01_FILE} 不見了。"):
        return {"ok": False, "checks": checks}

    a1, a2 = _added(side1, base), _added(side2, base)
    add("兩邊都有改 menu.txt", bool(a1) and bool(a2),
        "merge 的兩邊都要改過 menu.txt：你的 branch 改第 3 行，再執行隊友模擬器讓 alice 也改。")
    add("沒有殘留衝突標記", not MARKER.search(final_text),
        "menu.txt 還有 <<<<<<< ======= >>>>>>>，把它們刪掉並決定最後內容。")
    final_lines = {l.rstrip() for l in final_text.replace("\r\n", "\n").split("\n")}   # 整行比對，避免 "Latte" 被 "Latte (alice)" 蓋過
    add("保留了你的修改", all(x.rstrip() in final_lines for x in a1), "你自己改的那一行不見了，解衝突時兩邊的內容都該保留。")
    add("保留了 alice 的修改", all(x.rstrip() in final_lines for x in a2), "alice 改的那一行不見了，解衝突時兩邊的內容都該保留。")
    add("其他行沒被弄壞", len([x for x in lines_of(final_text) if x.strip()]) >= len([x for x in base if x.strip()]),
        "menu.txt 的行數比原本少，檢查是否誤刪。")
    return {"ok": all(c["ok"] for c in checks), "checks": checks}


Q00_DIR = "quests/q00-first-pr/"
Q00_FILE = Q00_DIR + "hello.txt"


def _resolve_main(repo: Path, main_ref: str | None) -> str | None:
    return next((r for r in (main_ref, "origin/main", "main") if r and git(repo, "rev-parse", "--verify", "-q", r)[0] == 0), None)


def check_q00(repo: Path, head: str = "HEAD", main_ref: str | None = None) -> dict:
    """入門關：fork → clone → 開 branch → commit → push。只看歷史，與任何題目無關。"""
    checks: list[dict] = []

    def add(name: str, ok: bool, hint: str = ""):
        checks.append({"name": name, "ok": ok, "hint": "" if ok else hint})
        return ok

    main = _resolve_main(repo, main_ref)
    if not add("找得到 fork 的 main", main is not None, "fork 裡沒有 main branch，請確認是從題目 repo 按 Fork 建立的。"):
        return {"ok": False, "checks": checks}
    _, out = git(repo, "rev-list", "--no-merges", f"{main}..{head}")
    if not add("在自己的 branch 上有新的 commit", bool(out.split()),
               "這個 branch 上還沒有自己的 commit。先 `git switch -c feat/q00-<名字>`，改 hello.txt，再 `git commit`、`git push`。"):
        return {"ok": False, "checks": checks}
    _, base = git(repo, "merge-base", main, head)
    base = base.strip()
    _, names = git(repo, "diff", "--name-only", base, head)
    files = [f for f in names.split("\n") if f]
    add("只改了這一關的檔案", bool(files) and all(f.startswith(Q00_DIR) for f in files),
        f"這一關只需要改 {Q00_FILE}，其他檔案請不要動（改到的：{', '.join(f for f in files if not f.startswith(Q00_DIR))[:80]}）。")
    before, after = lines_of(show(repo, base, Q00_FILE)), lines_of(show(repo, head, Q00_FILE))
    add("hello.txt 寫上了自己的內容", bool(_added(after, before)),
        "hello.txt 還是原本的樣子，在下面一行寫上你的名字和今天的日期。")
    return {"ok": all(c["ok"] for c in checks), "checks": checks}


def _patch_id(repo: Path, sha: str) -> str:
    p = subprocess.run(f"git -C '{repo}' show {sha} | git patch-id --stable", shell=True, capture_output=True, text=True, encoding="utf-8")
    return (p.stdout.split() or [""])[0]


def _ahead(repo: Path, ref: str, main: str) -> list[tuple[str, str]]:
    """main..ref 的非 merge commit：[(sha, subject)]，由舊到新。"""
    code, out = git(repo, "log", "--no-merges", "--reverse", "--format=%H%x09%s", f"{main}..{ref}")
    return [tuple(l.split("\t", 1)) for l in out.split("\n") if "\t" in l] if code == 0 else []


def check_q03(repo: Path, head: str = "HEAD", main_ref: str | None = None) -> dict:
    """選修：cherry-pick。只挑 q03-source 裡『add bread』那個 commit。用 patch-id 比對，不依賴 commit 訊息。"""
    checks: list[dict] = []

    def add(name: str, ok: bool, hint: str = ""):
        checks.append({"name": name, "ok": ok, "hint": "" if ok else hint})
        return ok

    main = _resolve_main(repo, main_ref)
    if not add("找得到 fork 的 main", main is not None, "fork 裡沒有 main branch。"):
        return {"ok": False, "checks": checks}
    src_commits = _ahead(repo, "refs/heads/q03-source", main)
    if not add("fork 有 q03-source，而且有 3 個 commit", len(src_commits) == 3,
               "找不到 q03-source（或 commit 數不對）。先執行 `python quests/q03-cherry-pick/setup.py`，並 `git push origin q03-source`。"):
        return {"ok": False, "checks": checks}
    ids = {subj.split("add ", 1)[-1]: _patch_id(repo, sha) for sha, subj in src_commits}
    mine = [_patch_id(repo, sha) for sha, _ in _ahead(repo, head, main)]
    add("挑到了 add bread", ids.get("bread") in mine and bool(ids.get("bread")),
        "你的 branch 上沒有 `add bread` 的內容。用 `git cherry-pick <雜湊>`，雜湊從 `git log q03-source --oneline` 找。")
    add("沒有把 add apples 搬過來", ids.get("apples") not in mine, "apples 也被搬過來了：cherry-pick 只挑一個，不要整條 merge。")
    add("沒有把 add coffee 搬過來", ids.get("coffee") not in mine, "coffee 也被搬過來了：cherry-pick 只挑一個，不要整條 merge。")
    _, merges = git(repo, "rev-list", "--merges", f"{main}..{head}")
    add("不是用 merge 搬的", not merges.split(), "歷史裡有 merge commit。這關請用 cherry-pick。")
    return {"ok": all(c["ok"] for c in checks), "checks": checks}


def check_q05(repo: Path, head: str = "HEAD", main_ref: str | None = None) -> dict:
    """選修：squash。q05-start 的 4 個 commit 壓成作答 branch 上的 1 個，最終內容相同。"""
    checks: list[dict] = []

    def add(name: str, ok: bool, hint: str = ""):
        checks.append({"name": name, "ok": ok, "hint": "" if ok else hint})
        return ok

    main = _resolve_main(repo, main_ref)
    if not add("找得到 fork 的 main", main is not None, "fork 裡沒有 main branch。"):
        return {"ok": False, "checks": checks}
    src = _ahead(repo, "refs/heads/q05-start", main)
    if not add("fork 有 q05-start，而且有 4 個 commit", len(src) == 4,
               "找不到 q05-start（或 commit 數不對）。先執行 `python quests/q05-squash/setup.py`，並 `git push origin q05-start`。"):
        return {"ok": False, "checks": checks}
    mine = _ahead(repo, head, main)
    _, merges = git(repo, "rev-list", "--merges", f"{main}..{head}")
    add("你的 branch 剛好多 1 個 commit", len(mine) == 1 and not merges.split(),
        f"你的 branch 比 main 多了 {len(mine)} 個 commit（要剛好 1 個，而且不是 merge commit）。`git merge --squash q05-start` 再 commit。")
    target = "quests/q05-squash/todo.txt"
    add("todo.txt 的內容跟 q05-start 一樣", show(repo, head, target) is not None and show(repo, head, target) == show(repo, "refs/heads/q05-start", target),
        "todo.txt 的最終內容要跟 q05-start 最後一個 commit 一樣（4 件事都在）。")
    return {"ok": all(c["ok"] for c in checks), "checks": checks}


QUESTS = {"q00": check_q00, "q01": check_q01, "q03": check_q03, "q05": check_q05}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="judge.git_check")
    ap.add_argument("quest", choices=sorted(QUESTS))
    ap.add_argument("--repo", default=".")
    ap.add_argument("--head", default="HEAD")
    ap.add_argument("--main", default=None, help="主線的 ref（預設自動找 origin/main 或 main）")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    res = QUESTS[args.quest](Path(args.repo), args.head, args.main)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        for c in res["checks"]:
            print(("✅ " if c["ok"] else "❌ ") + c["name"] + (f"\n   → {c['hint']}" if c["hint"] else ""))
        print("\n過關！" if res["ok"] else "\n還沒過關，照上面的提示再試一次。")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
