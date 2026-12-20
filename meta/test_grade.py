"""官方評分流程（judge.grade）與回報（scripts/report.py）的測試。隱藏測資用 grader 資料夾的真實檔案（若存在）。"""
import hashlib
import hmac
import http.server
import json
import shutil
import subprocess
import sys
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
GRADER = ROOT.parent / "playground-grader" / "python"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from judge import grade  # noqa: E402
import report  # noqa: E402

needs_grader = pytest.mark.skipif(not GRADER.is_dir(), reason="沒有 playground-grader（公開 repo 的 CI 跳過）")

REF = {"p-vars-personal-info": None}


def _student(tmp_path, pid, code):
    d = tmp_path / "student" / "problems" / "basic" / pid
    d.mkdir(parents=True)
    (d / "solution.py").write_text(code, encoding="utf-8")
    return tmp_path / "student"


def test_classify_allows_only_solution_files():
    known = {"p-a": "basic", "p-b-c": "basic"}
    ids, rej = grade.classify(
        ["problems/basic/p-a/solution.py", "problems/basic/p-a/solution.py", "judge/core.py", "problems/basic/p-a/tests/cases_public.json",
         "problems/basic/p-zzz/solution.py", "problems/basic/p-b-c/solution.py", ".github/workflows/grade.yml", "problems/basic/p-a/../../x/solution.py",
         "problems/basic/p-b-c/orders.csv"], known)
    assert ids == ["p-a", "p-b-c"]
    assert "judge/core.py" in rej and ".github/workflows/grade.yml" in rej and "problems/basic/p-zzz/solution.py" in rej
    assert len(rej) == 6


def test_rejects_symlink_and_big_file(tmp_path):
    s = _student(tmp_path, "p-a", "print(1)\n")
    f = s / "problems" / "basic" / "p-a" / "solution.py"
    f.write_text("x = '" + "a" * (grade.MAX_SOLUTION_BYTES + 10) + "'\n")
    assert grade.read_student_solution(s, "basic", "p-a")[0] is None
    f.unlink()
    target = tmp_path / "secret.py"
    target.write_text("print(1)")
    f.symlink_to(target)
    sol, why = grade.read_student_solution(s, "basic", "p-a")
    assert sol is None and "symlink" in why
    f.unlink()
    assert grade.read_student_solution(s, "basic", "p-a")[0] is None


@needs_grader
def test_reference_passes_and_student_cannot_change_tests(tmp_path):
    pid = "p-func-add-task"
    ref = (GRADER / pid / "reference.py").read_text(encoding="utf-8")
    s = _student(tmp_path, pid, ref)
    # 學生同時改了測資與 judge：不能影響評分
    tests = s / "problems" / "basic" / pid / "tests"
    tests.mkdir()
    (tests / "cases_public.json").write_text('{"schema":1,"cases":[]}')
    res = grade.run(ROOT, s, GRADER, [f"problems/basic/{pid}/solution.py", f"problems/basic/{pid}/tests/cases_public.json", "judge/core.py"])
    p = res["problems"][0]
    assert p["status"] == "pass" and p["public"]["total"] >= 1 and p["hidden"]["total"] >= 1 and p["reveal"] == []
    assert res["rejected_paths"] == [f"problems/basic/{pid}/tests/cases_public.json", "judge/core.py"]


@needs_grader
def test_failing_hidden_gives_reveal_but_log_hides_content(tmp_path, capsys):
    pid = "p-func-calculate-total"
    # 只對公開範例答對的 hardcode 寫法
    code = ('def calculate_total(cart):\n    return {450: "450.00", 650: "617.50", 1300: "1170.00"}.get(sum(cart), "0.00")\n'
            'print("Final price (cart1):", calculate_total([100, 200, 150]))\n'
            'print("Final price (cart2):", calculate_total([300, 250, 100]))\n'
            'print("Final price (cart3):", calculate_total([500, 600, 200]))\n')
    res = grade.run(ROOT, _student(tmp_path, pid, code), GRADER, [f"problems/basic/{pid}/solution.py"])
    p = res["problems"][0]
    assert p["status"] == "fail" and p["public"]["passed"] == p["public"]["total"]
    assert p["hidden"]["passed"] < p["hidden"]["total"]
    assert 1 <= len(p["reveal"]) <= grade.MAX_REVEAL_CASES and p["reveal"][0]["expected"]
    grade.log_summary(res)
    shown = capsys.readouterr().out
    assert "hidden-" in shown                                           # 只印編號
    for r in p["reveal"]:
        assert r["expected"] not in shown                               # 絕不印內容


@needs_grader
def test_infinite_loop_and_crash_are_failures_not_hangs(tmp_path):
    pid = "p-func-add-task"
    res = grade.run(ROOT, _student(tmp_path, pid, "while True:\n    pass\n"), GRADER, [f"problems/basic/{pid}/solution.py"])
    assert res["problems"][0]["status"] == "fail"
    res = grade.run(ROOT, _student(tmp_path / "b", pid, "raise SystemExit(3)\n"), GRADER, [f"problems/basic/{pid}/solution.py"])
    assert res["problems"][0]["status"] == "fail"


def test_nothing_to_grade(tmp_path):
    res = grade.run(ROOT, tmp_path, tmp_path, ["README.md", "judge/core.py"])
    assert res["problems"] == [] and res["rejected_paths"] == ["README.md", "judge/core.py"]


# ── 回報 ─────────────────────────────────────────────────────────────────
ENV = {"GITHUB_REPOSITORY": "Coding-Playground-Reena/python-playground", "GITHUB_RUN_ID": "123", "PR_NUMBER": "7",
       "PR_HEAD_SHA": "abc", "PR_AUTHOR": "student-gh"}


def test_body_uses_event_data_and_signature_verifies():
    body = report.build_body({"problems": [{"id": "p-a"}]}, ENV)
    data = json.loads(body)
    assert data["run_url"] == "https://github.com/Coding-Playground-Reena/python-playground/actions/runs/123"
    assert data["author"] == "student-gh" and data["pr"] == 7
    sig = report.sign("k" * 32, "1700000000", body)
    assert sig == hmac.new(b"k" * 32, f"1700000000.{body}".encode(), hashlib.sha256).hexdigest()


def test_post_signs_and_retries_on_5xx():
    got = []

    class H(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            n = int(self.headers["content-length"])
            got.append((self.headers["x-playground-timestamp"], self.headers["x-playground-signature"], self.rfile.read(n).decode()))
            self.send_response(503 if len(got) == 1 else 200)
            self.end_headers()

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    import time as _t
    orig = _t.sleep
    _t.sleep = lambda s: None
    try:
        status = report.post(f"http://127.0.0.1:{srv.server_port}/", "s" * 32, '{"x":1}')
    finally:
        _t.sleep = orig
        srv.shutdown()
    assert status == 200 and len(got) == 2
    ts, sig, body = got[1]
    assert len(ts) == 13, "timestamp 要是毫秒（13 位數）"
    assert sig == report.sign("s" * 32, ts, body)


def test_report_skips_without_config(tmp_path, monkeypatch, capsys):
    f = tmp_path / "r.json"
    f.write_text(json.dumps({"problems": [{"id": "p-a"}]}))
    monkeypatch.delenv("REPORT_URL", raising=False)
    monkeypatch.delenv("REPORT_SECRET", raising=False)
    assert report.main([str(f)]) == 0


# ── 取回 PR 的 solution.py（不 checkout fork）─────────────────────────────
def test_fetch_solutions_only_allowed_regular_files(tmp_path):
    import base64, urllib.error
    import fetch_solutions as fs
    calls = []

    def get(repo, path, sha, token):
        calls.append(path)
        if path.endswith("p-gone/solution.py"):
            raise urllib.error.HTTPError("u", 404, "nf", {}, None)
        if path.endswith("p-link/solution.py"):
            return {"type": "symlink"}
        if path.endswith("p-big/solution.py"):
            return {"type": "file", "encoding": "base64", "size": 10**6, "content": ""}
        return {"type": "file", "encoding": "base64", "size": 8, "content": base64.b64encode(b"print(1)\n").decode()}

    changed = ["problems/basic/p-ok/solution.py", "problems/basic/p-gone/solution.py", "problems/basic/p-link/solution.py", "problems/basic/p-big/solution.py",
               "judge/core.py", "problems/basic/p-ok/tests/cases_public.json", "problems/basic/p-ok/solution.py"]
    skipped = fs.fetch("someone/fork", "abc", changed, tmp_path, get=get)
    assert (tmp_path / "problems/basic/p-ok/solution.py").read_text() == "print(1)\n"
    assert not (tmp_path / "judge").exists() and not (tmp_path / "problems/basic/p-link").exists()
    assert calls.count("problems/basic/p-ok/solution.py") == 1 and "judge/core.py" not in calls
    assert len(skipped) == 3


def test_quest_report_body_and_skips(tmp_path, capsys):
    import report_quest
    env = {"GITHUB_REPOSITORY": "o/r", "GITHUB_RUN_ID": "9", "ISSUE_NUMBER": "4", "ISSUE_AUTHOR": "stu", "OUT_DIR": str(tmp_path)}
    body = json.loads(report_quest.build_body({"quest": "q00", "sha": "abcdef1"}, env))
    assert body == {"schema": 1, "kind": "quest", "repo": "o/r", "issue": 4, "author": "stu",
                    "run_url": "https://github.com/o/r/actions/runs/9", "quest": "q00", "head_sha": "abcdef1"}
    (tmp_path / "result.json").write_text(json.dumps({"ok": False, "quest": "q00"}))
    assert report_quest.main(env) == 0 and "沒有通過" in capsys.readouterr().out
    (tmp_path / "result.json").write_text(json.dumps({"ok": True, "quest": "q00"}))
    assert report_quest.main(env) == 0 and "沒設定" in capsys.readouterr().out


def test_detect_achievements_lenient():
    from judge.achievements import detect
    merged = [{"merged_at": "2026-12-01T00:00:00Z", "base": {"repo": {"full_name": "Stu/python-playground"}}},
              {"merged_at": None, "base": {"repo": {"full_name": "stu/python-playground"}}}]
    got = detect(head_ref="feat/p-a", commit_messages=["feat: a", 'Revert "feat: a"\n\nThis reverts commit abc.'], fork_full_name="stu/python-playground", fork_merged_prs=merged)
    assert got == ["q00", "q04", "q06"]
    tm = [{"merged_at": "t", "labels": [{"name": "teammate-done"}], "base": {"repo": {"full_name": "stu/python-playground"}}}]
    assert detect(head_ref="f", commit_messages=["x"], fork_full_name="stu/python-playground", fork_merged_prs=tm) == ["q00", "q06", "q01"]
    assert detect(head_ref="main", commit_messages=["x"], fork_full_name="s/p", fork_merged_prs=[]) == []
    # merge 的是對老師 repo 開的 PR（base 不是 fork 自己）不算
    assert detect(head_ref="f", commit_messages=["x"], fork_full_name="s/p", fork_merged_prs=[{"merged_at": "t", "base": {"repo": {"full_name": "o/p"}}}]) == ["q00"]


def test_detect_script_survives_api_failures():
    import detect_achievements as d
    env = {"GITHUB_REPOSITORY": "o/p", "PR_NUMBER": "3", "PR_HEAD_REPO": "stu/p", "PR_HEAD_REF": "feat/x"}
    def boom(*a, **k): raise RuntimeError("x")
    assert d.run(env, get=boom) == []
    assert d.run({**env, "PR_HEAD_REPO": "bad repo; rm"}, get=boom) == []
    def fake(path, paginate=False):
        return [{"commit": {"message": "feat"}}] if "commits" in path else []
    assert d.run(env, get=fake) == ["q00"]


def test_report_includes_achievements():
    body = json.loads(report.build_body({"problems": [{"id": "p-a"}]}, ENV, ["q00"]))
    assert body["achievements"] == ["q00"]
    assert "achievements" not in json.loads(report.build_body({"problems": [{"id": "p-a"}]}, ENV))


def test_classify_requires_the_problem_to_live_in_that_track_folder():
    known = {"p-a": "basic", "p-oo": "oop"}
    ids, rej = grade.classify(["problems/basic/p-a/solution.py", "problems/oop/p-oo/solution.py",
                               "problems/oop/p-a/solution.py", "problems/basic/p-oo/solution.py", "problems/p-a/solution.py"], known)
    assert ids == ["p-a", "p-oo"] and len(rej) == 3


def _student_with(tmp_path, pid="p-vars-coffee-order", text=None):
    src = ROOT / "problems" / "basic" / pid / "solution.py"
    dst = tmp_path / "student" / "problems" / "basic" / pid / "solution.py"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(text if text is not None else src.read_text(encoding="utf-8"), encoding="utf-8")
    return tmp_path / "student", f"problems/basic/{pid}/solution.py"


def test_unchanged_solution_is_skipped_and_changed_one_is_regraded(tmp_path):
    pid = "p-vars-coffee-order"
    student, changed = _student_with(tmp_path, pid)
    r1 = grade.run(ROOT, student, tmp_path / "hidden", [changed])
    key = r1["problems"][0]["solution_key"]
    assert len(key) == 64 and r1["skipped"] == []
    r2 = grade.run(ROOT, student, tmp_path / "hidden", [changed], {pid: key})          # 沒變 → 略過，不回報
    assert r2["problems"] == [] and r2["skipped"] == [pid]
    (student / changed).write_text("print('changed')\n", encoding="utf-8")               # 答案改了 → 重評
    r3 = grade.run(ROOT, student, tmp_path / "hidden", [changed], {pid: key})
    assert [p["id"] for p in r3["problems"]] == [pid] and r3["problems"][0]["solution_key"] != key
    hid = tmp_path / "hidden" / pid
    hid.mkdir(parents=True)
    (hid / "cases_hidden.json").write_text('{"schema":1,"cases":[]}', encoding="utf-8")   # 老師改了隱藏測資 → 指紋變 → 重評
    r4 = grade.run(ROOT, student, tmp_path / "hidden", [changed], {pid: r3["problems"][0]["solution_key"]})
    assert [p["id"] for p in r4["problems"]] == [pid]


def test_known_file_missing_or_broken_means_grade_everything(tmp_path):
    student, changed = _student_with(tmp_path)
    changed_txt, out = tmp_path / "changed.txt", tmp_path / "out.json"
    changed_txt.write_text(changed + "\n", encoding="utf-8")
    bad = tmp_path / "known.json"
    bad.write_text("{not json", encoding="utf-8")
    for known in (None, bad, tmp_path / "nope.json"):
        args = ["--upstream", str(ROOT), "--student", str(student), "--hidden", str(tmp_path / "h"), "--changed", str(changed_txt), "--out", str(out)]
        if known:
            args += ["--known", str(known)]
        assert grade.main(args) == 0
        assert len(json.loads(out.read_text(encoding="utf-8"))["problems"]) == 1


def test_fetch_known_returns_empty_on_any_failure_and_filters_junk():
    import fetch_known
    env = {"REPORT_URL": "https://x", "REPORT_SECRET": "s" * 40, "GITHUB_REPOSITORY": "o/p", "PR_AUTHOR": "stu"}
    seen = {}

    def ok(url, secret, body, **k):
        seen["body"] = json.loads(body)
        return 200, json.dumps({"ok": True, "keys": {"p-a": "k1", "p-b": 5}})
    assert fetch_known.fetch(env, post=ok) == {"p-a": "k1"}
    assert seen["body"] == {"schema": 1, "kind": "known", "repo": "o/p", "author": "stu"}
    assert fetch_known.fetch(env, post=lambda *a, **k: (500, "")) == {}
    assert fetch_known.fetch(env, post=lambda *a, **k: (200, "not json")) == {}
    assert fetch_known.fetch({**env, "REPORT_URL": ""}, post=ok) == {}


def test_report_is_sent_in_batches_of_100_with_achievements_only_in_the_first(tmp_path, monkeypatch):
    sent = []
    monkeypatch.setattr(report, "post_full", lambda url, secret, body, **k: (sent.append(json.loads(body)) or (200, '{"ok":true,"accepted":%d}' % len(sent[-1]["problems"]))))
    (tmp_path / "result.json").write_text(json.dumps({"problems": [{"id": f"p-a{i}"} for i in range(250)]}), encoding="utf-8")
    (tmp_path / "achievements.json").write_text('["q00"]', encoding="utf-8")
    out = tmp_path / "out.txt"
    for k, v in {**ENV, "REPORT_URL": "https://x", "REPORT_SECRET": "s" * 40, "ACHIEVEMENTS_FILE": str(tmp_path / "achievements.json"), "GITHUB_OUTPUT": str(out)}.items():
        monkeypatch.setenv(k, v)
    assert report.main([str(tmp_path / "result.json")]) == 0
    assert [len(b["problems"]) for b in sent] == [100, 100, 50]
    assert sent[0]["achievements"] == ["q00"] and "achievements" not in sent[1]
    assert "accepted=250" in out.read_text(encoding="utf-8")
