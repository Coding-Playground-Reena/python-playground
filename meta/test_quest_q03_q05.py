"""Quest 03（cherry-pick）與 Quest 05（squash）：用真的 git 跑 setup.py 與檢查。"""
import subprocess
import sys

import pytest

from judge.git_check import check_q03, check_q05
from meta.gitfx import git, make_fork, sh

IDENT = {"GIT_AUTHOR_NAME": "s", "GIT_AUTHOR_EMAIL": "s@x.test", "GIT_COMMITTER_NAME": "s", "GIT_COMMITTER_EMAIL": "s@x.test"}


@pytest.fixture(autouse=True)
def _ident(monkeypatch):
    for k, v in IDENT.items():
        monkeypatch.setenv(k, v)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", "/dev/null")


def setup_quest(r, d):
    p = subprocess.run([sys.executable, f"quests/{d}/setup.py"], cwd=r, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p


def names(r, ref):
    return [l.split("\t")[1] for l in git(r, "log", "--reverse", "--format=%H\t%s", f"main..{ref}").stdout.strip().split("\n")]


def sha_of(r, ref, subject):
    for l in git(r, "log", "--format=%H\t%s", f"main..{ref}").stdout.strip().split("\n"):
        h, s = l.split("\t")
        if s == subject:
            return h


def test_setup_is_idempotent_and_returns_to_branch(tmp_path):
    r = make_fork(tmp_path)
    setup_quest(r, "q03-cherry-pick")
    assert names(r, "q03-source") == ["q03: add apples", "q03: add bread", "q03: add coffee"]
    assert git(r, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip() == "main"
    assert "已經存在" in setup_quest(r, "q03-cherry-pick").stdout


def test_q03_pass_and_fail_cases(tmp_path):
    r = make_fork(tmp_path)
    setup_quest(r, "q03-cherry-pick")
    git(r, "switch", "-q", "-c", "feat/q03-me", "main")
    assert not check_q03(r, "feat/q03-me", "main")["ok"], "還沒挑"
    git(r, "cherry-pick", sha_of(r, "q03-source", "q03: add bread"))
    res = check_q03(r, "feat/q03-me", "main")
    assert res["ok"], res
    # 多挑了 coffee → 不過
    git(r, "cherry-pick", sha_of(r, "q03-source", "q03: add coffee"))
    assert not check_q03(r, "feat/q03-me", "main")["ok"]
    # 整條 merge 進來 → 不過
    git(r, "switch", "-q", "-c", "feat/q03-merge", "main")
    git(r, "merge", "-q", "--no-edit", "q03-source")
    assert not check_q03(r, "feat/q03-merge", "main")["ok"]


def test_q03_requires_source_branch(tmp_path):
    r = make_fork(tmp_path)
    git(r, "switch", "-q", "-c", "feat/q03-me")
    assert not check_q03(r, "feat/q03-me", "main")["ok"]


def test_q05_squash_pass_and_fail_cases(tmp_path):
    r = make_fork(tmp_path)
    setup_quest(r, "q05-squash")
    assert len(names(r, "q05-start")) == 4
    git(r, "switch", "-q", "-c", "feat/q05-me", "main")
    assert not check_q05(r, "feat/q05-me", "main")["ok"], "還沒做"
    git(r, "merge", "-q", "--squash", "q05-start")
    git(r, "commit", "-q", "-m", "feat: todo")
    res = check_q05(r, "feat/q05-me", "main")
    assert res["ok"], res
    # 沒壓：4 個 commit 照搬 → 不過
    git(r, "switch", "-q", "-c", "feat/q05-nosquash", "main")
    git(r, "merge", "-q", "--ff-only", "q05-start")
    assert not check_q05(r, "feat/q05-nosquash", "main")["ok"]
    # 壓成 1 個但內容不對 → 不過
    git(r, "switch", "-q", "-c", "feat/q05-wrong", "main")
    (r / "quests/q05-squash/todo.txt").write_text("1. 買牛奶\n")
    git(r, "commit", "-q", "-am", "partial")
    assert not check_q05(r, "feat/q05-wrong", "main")["ok"]
