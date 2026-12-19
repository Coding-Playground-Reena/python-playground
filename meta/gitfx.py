"""測試用的 git 小工具（quest 測試共用）。"""
import shutil
import subprocess
import sys
from pathlib import Path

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


def make_fork(tmp_path, name="fork"):
    r = tmp_path / name
    r.mkdir()
    shutil.copytree(ROOT / "quests", r / "quests")
    (r / "scripts").mkdir()
    shutil.copy(ROOT / "scripts/teammate.py", r / "scripts/teammate.py")
    sh(r, "git", "init", "-q", "-b", "main")
    git(r, "add", "-A")
    git(r, "commit", "-q", "-m", "init")
    return r


def student_branch(r, branch="feat/q01-me", text="Flat White"):
    git(r, "switch", "-q", "-c", branch)
    p = r / MENU
    lines = p.read_text().split("\n")
    lines[2] = text
    p.write_text("\n".join(lines))
    git(r, "commit", "-q", "-am", "me: line 3")


def teammate(r, back_to="feat/q01-me"):
    git(r, "switch", "-q", "main")
    sh(r, sys.executable, "scripts/teammate.py", "conflict")
    git(r, "switch", "-q", back_to)


def solve_conflict(r, mine="Flat White"):
    git(r, "merge", "main", ok=False)
    alice = [l for l in git(r, "show", "main:" + MENU).stdout.split("\n") if "(alice)" in l][0]
    (r / MENU).write_text(f"Americano\nLatte\n{mine}\n{alice}\nMocha\nEspresso\n")
    git(r, "add", MENU)
    git(r, "commit", "-q", "--no-edit")
