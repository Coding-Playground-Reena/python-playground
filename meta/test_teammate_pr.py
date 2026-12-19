"""隊友模擬器的 pr-conflict 情境：對學生在 solution.py 的改動，製造真的會衝突的 commit。用真的 git 跑。"""
import shutil
import subprocess
import sys

import pytest

from meta.gitfx import ROOT, git, sh

SOL = "problems/basic/p-x/solution.py"


def repo(tmp_path, starter):
    r = tmp_path / "fork"
    (r / "problems/basic/p-x").mkdir(parents=True)
    (r / "scripts").mkdir()
    shutil.copy(ROOT / "scripts/teammate.py", r / "scripts/teammate.py")
    (r / SOL).write_text(starter)
    sh(r, "git", "init", "-q", "-b", "main")
    git(r, "add", "-A")
    git(r, "commit", "-q", "-m", "init")
    git(r, "switch", "-q", "-c", "dev")
    return r


def run_alice(r, head):
    # 在 base（dev）上執行，跟 workflow 一樣
    git(r, "switch", "-q", "dev")
    return subprocess.run([sys.executable, "scripts/teammate.py", "pr-conflict", head], cwd=r, capture_output=True, text=True)


@pytest.mark.parametrize("starter, student", [
    ("# TODO: 在這裡開始寫你的程式\n", "name = input()\nprint(name)\n"),                       # 取代 TODO 那行
    ("def f(x):\n    pass\n", "def f(x):\n    return x * 2\n"),                              # 改函式本體
    ("# TODO\nprint('a')\n", "# TODO\nprint('a')\nprint('b')\n"),                             # 只在後面新增
])
def test_alice_makes_a_real_conflict(tmp_path, starter, student):
    r = repo(tmp_path, starter)
    git(r, "switch", "-q", "-c", "feat/x")
    (r / SOL).write_text(student)
    git(r, "commit", "-qam", "student work")
    head = git(r, "rev-parse", "HEAD").stdout.strip()
    p = run_alice(r, head)
    assert p.returncode == 0, p.stderr
    assert p.stdout.strip() == SOL
    assert "alice" in git(r, "log", "-1", "--format=%an").stdout
    assert git(r, "merge", "--no-commit", "--no-ff", head, ok=False).returncode != 0, "學生的 PR 現在要真的有衝突"


def test_no_solution_change_means_no_alice(tmp_path):
    r = repo(tmp_path, "x\n")
    git(r, "switch", "-q", "-c", "feat/y")
    (r / "README.md").write_text("hi")
    git(r, "add", "-A")
    git(r, "commit", "-qm", "docs")
    head = git(r, "rev-parse", "HEAD").stdout.strip()
    before = git(r, "rev-parse", "dev").stdout.strip()
    p = run_alice(r, head)
    assert p.returncode == 3 and git(r, "rev-parse", "HEAD").stdout.strip() == before, "沒有 solution.py 的改動就不動手"
