"""對不到學生的評分 PR：只在「有送出題目、但沒有任何學生對上」時留一則固定說明，而且每個 PR 只留一次。"""
import json

from scripts import pr_notice, report

ENV = {"GITHUB_REPOSITORY": "Org/repo", "PR_NUMBER": "7", "PR_AUTHOR": "someone"}


def test_message_is_generic_and_marked():
    m = pr_notice.message("someone")
    assert m.startswith(pr_notice.MARKER) and "`someone`" in m and "Reopen" in m
    assert "註冊" not in m and "已開通的練習帳號" in m          # 不透露哪些帳號有註冊


def test_posts_once():
    calls = []

    def run(*a):
        calls.append(a)
        return ""
    assert pr_notice.main(ENV, run) == 0
    assert any("body=" in " ".join(c) for c in calls)
    calls.clear()

    def run2(*a):
        calls.append(a)
        return json.dumps(pr_notice.message("x")) + "\n"
    assert pr_notice.main(ENV, run2) == 0
    assert not any("body=" in " ".join(c) for c in calls)        # 已經有了就不再留


def test_failure_never_fails_the_job():
    def boom(*a):
        raise RuntimeError("gh failed")
    assert pr_notice.main(ENV, boom) == 0
    assert pr_notice.main({}, boom) == 0


def _run_report(tmp_path, monkeypatch, problems, accepted, status=200):
    res = tmp_path / "result.json"
    res.write_text(json.dumps({"problems": problems}), encoding="utf-8")
    out = tmp_path / f"out{len(list(tmp_path.glob('out*.txt')))}.txt"
    env = {"REPORT_URL": "http://x", "REPORT_SECRET": "s" * 40, "GITHUB_REPOSITORY": "Org/repo", "GITHUB_RUN_ID": "1", "PR_NUMBER": "7",
           "PR_HEAD_SHA": "a" * 40, "PR_AUTHOR": "someone", "GITHUB_OUTPUT": str(out), "ACHIEVEMENTS_FILE": str(tmp_path / "none.json")}
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    monkeypatch.setattr(report, "post_full", lambda *a, **k: (status, json.dumps({"ok": True, "accepted": accepted})))
    report.main([str(res)])
    return out.read_text(encoding="utf-8") if out.exists() else ""


def test_unmatched_only_when_problems_were_sent_and_nobody_matched(tmp_path, monkeypatch):
    p = [{"id": "p-a", "status": "pass"}]
    assert "unmatched=1" in _run_report(tmp_path, monkeypatch, p, 0)
    assert "unmatched" not in _run_report(tmp_path, monkeypatch, p, 1)          # 對上了
    assert "unmatched" not in _run_report(tmp_path, monkeypatch, [], 0)         # 全部沒變動、沒有東西可回報
    assert "unmatched" not in _run_report(tmp_path, monkeypatch, p, 0, status=503)   # 系統問題不是學生的錯
