"""Quest q00（第一次 push）：只看 git 歷史。"""
import subprocess

from judge.git_check import check_q00
from meta.gitfx import git, make_fork, sh
from scripts import quest_submit as qs

Q00 = "quests/q00-first-pr/hello.txt"
UP = "Coding-Playground-Reena/python-playground"


def names(res):
    return {c["name"]: c["ok"] for c in res["checks"]}


def branch(r, name="feat/q00-me"):
    git(r, "switch", "-q", "-c", name)


def test_pass(tmp_path):
    r = make_fork(tmp_path)
    branch(r)
    (r / Q00).write_text("# 在下面一行寫上你的名字和今天的日期\nAlice 2026-12-19\n")
    git(r, "commit", "-q", "-am", "chore: 第一次 push")
    res = check_q00(r, main_ref="main")
    assert res["ok"], res


def test_still_on_main_has_no_new_commit(tmp_path):
    r = make_fork(tmp_path)
    res = check_q00(r, main_ref="main")
    assert not res["ok"] and not names(res)["在自己的 branch 上有新的 commit"]


def test_untouched_hello_fails(tmp_path):
    r = make_fork(tmp_path)
    branch(r)
    (r / "notes.txt").write_text("x")
    git(r, "add", "-A")
    git(r, "commit", "-q", "-m", "oops")
    res = check_q00(r, main_ref="main")
    assert not res["ok"]
    assert not names(res)["只改了這一關的檔案"] and not names(res)["hello.txt 寫上了自己的內容"]


def test_tampering_with_judge_is_rejected(tmp_path):
    r = make_fork(tmp_path)
    branch(r)
    (r / Q00).write_text("# 在下面一行寫上你的名字和今天的日期\nAlice\n")
    (r / "scripts/teammate.py").write_text("# hacked\n")
    git(r, "commit", "-q", "-am", "both")
    res = check_q00(r, main_ref="main")
    assert not res["ok"] and not names(res)["只改了這一關的檔案"]


def test_end_to_end_through_issue_submission(tmp_path):
    r = make_fork(tmp_path)
    branch(r)
    (r / Q00).write_text("# 在下面一行寫上你的名字和今天的日期\nAlice 2026-12-19\n")
    git(r, "commit", "-q", "-am", "chore: 第一次 push")

    def clone(owner, repo, dest):
        subprocess.run(["git", "clone", "--bare", "-q", str(r), str(dest)], check=True)

    body = ("### 關卡\n\nq00\n\n### 你的 fork 網址\n\nhttps://github.com/alice-s/python-playground\n\n"
            "### 你的 branch 名稱\n\nfeat/q00-me\n")
    info = {"fork": True, "parent": {"full_name": UP}, "private": False, "size": 10}
    res = qs.evaluate(body, "alice-s", UP, fetch=lambda o, n: info, clone_fn=clone)
    assert res["ok"] and res["quest"] == "q00", res
