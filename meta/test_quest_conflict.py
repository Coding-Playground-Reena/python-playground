"""Quest q01：用真的 git 走一遍『學生分支 + 隊友 commit → 衝突 → 解掉 → 檢查器過關』。"""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from judge.git_check import check_q01

ROOT = Path(__file__).resolve().parents[1]
MENU = "quests/q01-conflict/menu.txt"


def sh(repo, *args, ok=True):
    p = subprocess.run(args, cwd=repo, capture_output=True, text=True, encoding="utf-8")
    if ok:
        assert p.returncode == 0, f"{args}\n{p.stdout}\n{p.stderr}"
    return p


def git(repo, *args, ok=True):
    return sh(repo, "git", "-c", "user.name=student", "-c", "user.email=s@example.test",
              "-c", "commit.gpgsign=false", *args, ok=ok)


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "fork"
    (r / "quests/q01-conflict").mkdir(parents=True)
    (r / "scripts").mkdir()
    shutil.copy(ROOT / MENU, r / MENU)
    shutil.copy(ROOT / "scripts/teammate.py", r / "scripts/teammate.py")
    sh(r, "git", "init", "-q", "-b", "main")
    git(r, "add", "-A")
    git(r, "commit", "-q", "-m", "init")
    return r


def student_branch(r):
    git(r, "switch", "-q", "-c", "feat/q01-me")
    p = r / MENU
    lines = p.read_text().split("\n")
    lines[2] = "Flat White"
    p.write_text("\n".join(lines))
    git(r, "commit", "-q", "-am", "me: line 3")


def teammate(r):
    git(r, "switch", "-q", "main")
    sh(r, sys.executable, "scripts/teammate.py", "conflict")
    git(r, "switch", "-q", "feat/q01-me")


def names(res):
    return {c["name"]: c["ok"] for c in res["checks"]}


def test_full_flow_passes(repo):
    student_branch(repo)
    teammate(repo)
    p = git(repo, "merge", "main", ok=False)
    assert p.returncode != 0 and "CONFLICT" in p.stdout            # 真的有衝突
    assert "<<<<<<<" in (repo / MENU).read_text()
    # 還沒解完就檢查：沒有 merge commit
    assert not check_q01(repo, main_ref="main")["ok"]
    # 解衝突：兩邊都留
    alice = [l for l in git(repo, "show", "main:" + MENU).stdout.split("\n") if "(alice)" in l][0]
    (repo / MENU).write_text(f"Americano\nLatte\nFlat White\n{alice}\nMocha\nEspresso\n")
    git(repo, "add", MENU)
    git(repo, "commit", "-q", "--no-edit")
    res = check_q01(repo, main_ref="main")
    assert res["ok"], res


def test_markers_left_behind_fails(repo):
    student_branch(repo)
    teammate(repo)
    git(repo, "merge", "main", ok=False)
    git(repo, "add", MENU)                                          # 偷懶：標記原封不動 commit
    git(repo, "commit", "-q", "--no-edit")
    res = check_q01(repo, main_ref="main")
    assert not res["ok"] and not names(res)["沒有殘留衝突標記"]


def test_dropping_teammates_change_fails(repo):
    student_branch(repo)
    teammate(repo)
    git(repo, "merge", "main", ok=False)
    git(repo, "checkout", "--ours", MENU)                           # 只留自己的
    git(repo, "add", MENU)
    git(repo, "commit", "-q", "--no-edit")
    res = check_q01(repo, main_ref="main")
    assert not res["ok"] and not names(res)["保留了 alice 的修改"]


def test_dropping_my_change_fails(repo):
    student_branch(repo)
    teammate(repo)
    git(repo, "merge", "main", ok=False)
    git(repo, "checkout", "--theirs", MENU)                         # 只留 alice 的
    git(repo, "add", MENU)
    git(repo, "commit", "-q", "--no-edit")
    res = check_q01(repo, main_ref="main")
    assert not res["ok"] and not names(res)["保留了你的修改"]


def test_rebase_instead_of_merge_is_not_accepted(repo):
    student_branch(repo)
    teammate(repo)
    git(repo, "rebase", "main", ok=False)
    # 解掉並完成 rebase → 線性歷史，沒有 merge commit
    (repo / MENU).write_text("Americano\nLatte\nFlat White (alice)\nMocha\nEspresso\n")
    git(repo, "add", MENU)
    sh(repo, "git", "-c", "user.name=s", "-c", "user.email=s@x.test", "-c", "core.editor=true", "rebase", "--continue")
    res = check_q01(repo, main_ref="main")
    assert not res["ok"] and not names(res)["有 merge commit"]


def test_teammate_scenario_is_a_real_conflict_every_time(repo):
    """alice 每次挑不同飲料，但永遠改第 3 行，所以不管學生改成什麼都會衝突。"""
    student_branch(repo)
    teammate(repo)
    assert git(repo, "merge", "--no-commit", "main", ok=False).returncode != 0
