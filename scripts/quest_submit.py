"""Git 關卡的正式提交：學生開 Issue 貼 fork 網址 → 由 upstream 的 workflow 檢查。

威脅模型：Issue 的內容是『任何人都能寫的不可信輸入』，而且我們會去 clone 對方的 repo。所以：
  - 網址、branch 名稱一律用嚴格格式驗證（防選項注入、防指到別處）
  - fork 的擁有者必須等於開 Issue 的人（不能替別人提交）
  - 必須是公開的、而且確實 fork 自 upstream 的 repo，大小有上限
  - 只用 bare clone + git show 讀歷史，完全不執行對方的任何程式碼、不 checkout、不拉 submodule
  - 從 upstream 預設分支執行，學生改不到這支檢查程式

環境變數：ISSUE_BODY、ISSUE_AUTHOR、UPSTREAM（owner/repo）、OUT_DIR（輸出 result.json 與 comment.md）；
呼叫 GitHub API 用 `gh`（需要 GH_TOKEN）。
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from judge.git_check import QUESTS  # noqa: E402

LABEL_QUEST, LABEL_FORK, LABEL_BRANCH = "關卡", "你的 fork 網址", "你的 branch 名稱"
URL_RE = re.compile(r"^https://github\.com/([A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))/([A-Za-z0-9._-]{1,100}?)(?:\.git)?/?$")
BRANCH_RE = re.compile(r"^(?!-)(?!/)(?!.*\.\.)(?!.*//)(?!.*/$)(?!.*\.lock$)[A-Za-z0-9._/-]{1,100}$")
MAX_SIZE_KB = 20_000
CLONE_TIMEOUT = 120


class Rejected(Exception):
    """可以直接回給學生看的拒絕原因（不含內部細節）。"""


# ── 解析與驗證（純函式，不碰網路）──────────────────────────────────────────
def parse_body(body: str) -> dict[str, str]:
    parts = re.split(r"^### (.+?)[ \t]*$", body or "", flags=re.M)
    out = {}
    for label, text in zip(parts[1::2], parts[2::2]):
        text = text.strip()
        out[label.strip()] = "" if text == "_No response_" else text
    return out


def validate(fields: dict[str, str], author: str) -> tuple[str, str, str, str]:
    quest = fields.get(LABEL_QUEST, "")
    if quest not in QUESTS:
        raise Rejected(f"看不懂關卡「{quest[:30]}」，請從選單選一個（{'、'.join(sorted(QUESTS))}）。")
    m = URL_RE.match(fields.get(LABEL_FORK, ""))
    if not m:
        raise Rejected("fork 網址格式不對，應該像 `https://github.com/<你的帳號>/python-playground`。")
    owner, repo = m.group(1), m.group(2)
    if owner.lower() != (author or "").lower():
        raise Rejected("這個 fork 不是你的帳號開的。只能提交自己的 fork。")
    branch = fields.get(LABEL_BRANCH, "")
    if not BRANCH_RE.match(branch):
        raise Rejected("branch 名稱格式不對（只能有英數字與 `. _ - /`，不能以 `-` 開頭）。")
    return quest, owner, repo, branch


# ── 會碰網路的部分（測試時可替換）─────────────────────────────────────────
def fetch_repo(owner: str, repo: str) -> dict:
    p = subprocess.run(["gh", "api", f"repos/{owner}/{repo}"], capture_output=True, text=True, timeout=30)
    if p.returncode != 0:
        raise Rejected("找不到這個 repo。請確認網址正確，而且 repo 是**公開**的。")
    return json.loads(p.stdout)


def clone(owner: str, repo: str, dest: Path) -> None:
    env = {"PATH": os.environ.get("PATH", ""), "HOME": os.environ.get("HOME", "/tmp"),
           "GIT_TERMINAL_PROMPT": "0", "GIT_CONFIG_NOSYSTEM": "1"}
    p = subprocess.run(
        ["git", "-c", "protocol.allow=never", "-c", "protocol.https.allow=always",
         "clone", "--bare", "--quiet", "--filter=blob:limit=1m", "--",
         f"https://github.com/{owner}/{repo}.git", str(dest)],
        capture_output=True, text=True, timeout=CLONE_TIMEOUT, env=env)
    if p.returncode != 0:
        raise Rejected("clone 失敗，請確認 repo 是公開的，稍後再試。")


def _git(repo: Path, *args: str) -> tuple[int, str]:
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout.strip()


# ── 主流程 ────────────────────────────────────────────────────────────────
def evaluate(body: str, author: str, upstream: str, *, fetch=fetch_repo, clone_fn=clone) -> dict:
    try:
        quest, owner, repo, branch = validate(parse_body(body), author)
        info = fetch(owner, repo)
        if not info.get("fork") or (info.get("parent") or {}).get("full_name", "").lower() != upstream.lower():
            raise Rejected(f"這不是 `{upstream}` 的 fork。請從題目 repo 按 Fork 建立。")
        if info.get("private"):
            raise Rejected("fork 必須是公開的。")
        if int(info.get("size", 0)) > MAX_SIZE_KB:
            raise Rejected("repo 太大了（上限約 20 MB），請確認沒有放大檔案。")
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "fork.git"
            clone_fn(owner, repo, dest)
            code, sha = _git(dest, "rev-parse", "--verify", "-q", f"refs/heads/{branch}")
            if code != 0:
                raise Rejected(f"fork 裡找不到 branch `{branch}`，請確認已經 push。")
            res = QUESTS[quest](dest, head=f"refs/heads/{branch}", main_ref="refs/heads/main")
    except Rejected as e:
        return {"ok": False, "stage": "rejected", "message": str(e)}
    return {"ok": res["ok"], "stage": "checked", "quest": quest, "fork": f"{owner}/{repo}",
            "branch": branch, "sha": sha, "checks": res["checks"]}


def render_comment(r: dict) -> str:
    if r["stage"] == "rejected":
        return f"### ❌ 無法檢查\n\n{r['message']}\n\n修正後**編輯這個 Issue** 就會重新檢查。"
    head = "✅ 過關" if r["ok"] else "❌ 還沒過關"
    lines = [f"### Quest `{r['quest']}`：{head}", "",
             f"檢查對象：`{r['fork']}` 的 `{r['branch']}`（`{r['sha'][:7]}`）", ""]
    for c in r["checks"]:
        lines.append(f"- {'✅' if c['ok'] else '❌'} {c['name']}" + (f"\n  - 💡 {c['hint']}" if c["hint"] else ""))
    lines += ["", "過關了，這個 Issue 會自動關閉。" if r["ok"] else "照提示修正、push 之後，**編輯這個 Issue**（例如重新儲存）就會重新檢查。"]
    return "\n".join(lines)


def main() -> int:
    r = evaluate(os.environ.get("ISSUE_BODY", ""), os.environ.get("ISSUE_AUTHOR", ""),
                 os.environ.get("UPSTREAM", ""))
    out = Path(os.environ.get("OUT_DIR", "."))
    (out / "result.json").write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "comment.md").write_text(render_comment(r), encoding="utf-8")
    print(render_comment(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
