"""Issue 提交流程：解析、驗證（含惡意輸入）、以及用本機 bare repo 走完整個檢查。"""
import subprocess

import pytest

from meta.gitfx import git, make_fork, solve_conflict, student_branch, teammate
from scripts import quest_submit as qs

UP = "Coding-Playground-Reena/python-playground"


def body(quest="q01", fork="https://github.com/alice-s/python-playground", branch="feat/q01-me"):
    return f"### 關卡\n\n{quest}\n\n### 你的 fork 網址\n\n{fork}\n\n### 你的 branch 名稱\n\n{branch}\n"


def info(**kw):
    base = {"fork": True, "parent": {"full_name": UP}, "private": False, "size": 100}
    return {**base, **kw}


# ── 解析 ──────────────────────────────────────────────────────────────────
def test_parse_issue_form_body():
    f = qs.parse_body(body())
    assert f == {"關卡": "q01", "你的 fork 網址": "https://github.com/alice-s/python-playground",
                 "你的 branch 名稱": "feat/q01-me"}


def test_parse_no_response_and_garbage():
    assert qs.parse_body("### 關卡\n\n_No response_\n")["關卡"] == ""
    assert qs.parse_body("hello") == {}
    assert qs.parse_body(None) == {}


# ── 驗證 ──────────────────────────────────────────────────────────────────
def check(b, author="alice-s"):
    return qs.validate(qs.parse_body(b), author)


def test_valid():
    assert check(body()) == ("q01", "alice-s", "python-playground", "feat/q01-me")


def test_owner_compare_is_case_insensitive_and_allows_dot_git_and_slash():
    assert check(body(fork="https://github.com/Alice-S/python-playground.git/"), author="alice-s")[1] == "Alice-S"


@pytest.mark.parametrize("fork", [
    "http://github.com/alice-s/python-playground",              # 不是 https
    "https://github.com.evil.test/alice-s/python-playground",   # 偽網域
    "https://evil.test/github.com/alice-s/python-playground",
    "https://github.com/alice-s/python-playground/tree/main",   # 多餘路徑
    "https://github.com/alice-s/python-playground?x=1",
    "https://github.com/alice-s",                               # 缺 repo
    "git@github.com:alice-s/python-playground.git",
    "file:///etc/passwd",
    "https://github.com/alice-s/python-playground\n--upload-pack=x",
    "",
])
def test_bad_fork_urls_rejected(fork):
    with pytest.raises(qs.Rejected):
        check(body(fork=fork))


def test_cannot_submit_someone_elses_fork():
    with pytest.raises(qs.Rejected, match="不是你的帳號"):
        check(body(), author="mallory")


@pytest.mark.parametrize("branch", [
    "--upload-pack=touch /tmp/x", "-x", "../../etc", "a..b", "a b", "a;rm -rf", "feat/x$(id)",
    "/abs", "trail/", "x.lock", "a//b", "", "a" * 101,
])
def test_bad_branches_rejected(branch):
    with pytest.raises(qs.Rejected):
        check(body(branch=branch))


def test_unknown_quest_rejected():
    with pytest.raises(qs.Rejected):
        check(body(quest="q99"))


# ── repo 資訊檢查 ─────────────────────────────────────────────────────────
@pytest.mark.parametrize("bad,why", [
    (info(fork=False), "不是"),
    (info(parent={"full_name": "someone/else"}), "不是"),
    (info(parent=None), "不是"),
    (info(private=True), "公開"),
    (info(size=10**7), "太大"),
])
def test_repo_info_rejections(bad, why):
    r = qs.evaluate(body(), "alice-s", UP, fetch=lambda o, n: bad,
                    clone_fn=lambda *a: pytest.fail("不該 clone"))
    assert r["stage"] == "rejected" and why in r["message"]


# ── 端到端（clone 換成本機 bare repo）──────────────────────────────────────
def local_clone(src):
    def _clone(owner, repo, dest):
        subprocess.run(["git", "clone", "--bare", "-q", str(src), str(dest)], check=True)
    return _clone


def run(src, **kw):
    return qs.evaluate(body(**kw), "alice-s", UP, fetch=lambda o, n: info(), clone_fn=local_clone(src))


def test_end_to_end_pass(tmp_path):
    r = make_fork(tmp_path)
    student_branch(r)
    teammate(r)
    solve_conflict(r)
    res = run(r)
    assert res["ok"] and res["stage"] == "checked", res
    assert res["sha"] and res["quest"] == "q01"
    assert "✅ 過關" in qs.render_comment(res)


def test_end_to_end_unresolved_fails_with_hints(tmp_path):
    r = make_fork(tmp_path)
    student_branch(r)
    teammate(r)                                   # 還沒 merge
    res = run(r)
    assert not res["ok"] and res["stage"] == "checked"
    text = qs.render_comment(res)
    assert "❌ 還沒過關" in text and "git merge" in text


def test_missing_branch_is_rejected(tmp_path):
    r = make_fork(tmp_path)
    res = run(r, branch="feat/does-not-exist")
    assert res["stage"] == "rejected" and "找不到 branch" in res["message"]


def test_clone_failure_is_reported_not_raised(tmp_path):
    def boom(o, n, d):
        raise qs.Rejected("clone 失敗")
    res = qs.evaluate(body(), "alice-s", UP, fetch=lambda o, n: info(), clone_fn=boom)
    assert res["stage"] == "rejected"


def test_checker_ignores_hostile_repo_contents(tmp_path):
    """對方 repo 裡放 hook、.gitattributes、很怪的檔名，都不會被執行（bare clone 只讀物件）。"""
    r = make_fork(tmp_path)
    marker = tmp_path / "PWNED"
    hook = r / ".git/hooks/post-checkout"
    hook.write_text(f"#!/bin/sh\ntouch {marker}\n")
    hook.chmod(0o755)
    (r / ".gitattributes").write_text("* filter=evil\n")
    git(r, "config", "filter.evil.smudge", f"touch {marker}; cat")
    git(r, "add", "-A")
    git(r, "commit", "-q", "-m", "hostile")
    student_branch(r)
    teammate(r)
    solve_conflict(r)
    assert marker.exists()          # 準備階段在『來源 repo』執行 git switch 時，hook／filter 會觸發（確認陷阱有效）
    marker.unlink()
    assert run(r)["ok"]             # 檢查器對它 clone 出來的 bare repo 只讀物件
    assert not marker.exists(), "檢查階段不該執行對方 repo 的 hook 或 filter"


def test_render_comment_for_rejection():
    t = qs.render_comment({"ok": False, "stage": "rejected", "message": "壞了"})
    assert "無法檢查" in t and "壞了" in t and "編輯這個 Issue" in t
