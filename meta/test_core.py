"""judge.core 的比對規則（出題者用；學生不用跑）。"""
import pytest

from judge.core import contains_all, matches, norm_line, to_lines


def test_curly_quote_and_colon_spacing():
    assert norm_line("Student Alice’s Report") == "Student Alice's Report"
    assert norm_line("Coffee Type:Latte") == norm_line("Coffee Type:   Latte") == "Coffee Type: Latte"


def test_trailing_blank_lines_and_crlf_ignored():
    assert to_lines("a\r\nb\r\n\r\n\n") == ["a", "b"]


def test_exact():
    assert matches("a\nb\n", "a\nb", "exact")
    assert not matches("x\na\nb\n", "a\nb", "exact")      # 多印一行
    assert not matches("a\n", "a\nb", "exact")


def test_tail_tolerates_prompt_residue_on_any_line():
    exp = "== Order ==\nName: Alice"
    assert matches("Name? Type? == Order ==\nName: Alice\n", exp, "tail")   # 提示黏在第一行
    assert matches("請輸入姓名\n== Order ==\nName: Alice\n", exp, "tail")   # 另外印的提示行
    assert not matches("== Order ==\nName: Bob\n", exp, "tail")
    assert not matches("== Order ==\nName: Alice\nbye\n", exp, "tail")      # 結尾多印東西
    assert not matches("Name: Alice\n", exp, "tail")                        # 行數不足


def test_tail_single_line():
    assert matches("Enter n: 5\nEach NPC has 1.00 coins.\n", "Each NPC has 1.00 coins.", "tail")


def test_contains():
    assert contains_all("Welcome to X.\nfoo", ["Welcome to X."]) == []
    assert contains_all("foo", ["Welcome to X."]) == ["Welcome to X."]


def test_unknown_mode():
    with pytest.raises(ValueError):
        matches("a", "a", "fuzzy")


def test_tail_number_must_not_be_glued_to_other_digits():
    assert matches("n = 20\n", "20", "tail")
    assert matches("Enter n: 20\n", "20", "tail")
    assert not matches("120\n", "20", "tail")            # 輸出 120 不能因為「結尾是 20」就過
    assert not matches("Total: 2.5\n", "5", "tail")
    assert matches("Result: -5\n", "-5", "tail")
    assert not matches("Result: 5\n", "-5", "tail")


def test_ordered_checks_messages_in_order_ignoring_prompts():
    exp = "Invalid coin.\nTotal amount: 20\nCoins inserted: 3"
    out = "Insert coin: Invalid coin.\nInsert coin: Insert coin: Insert coin: \nTotal amount: 20\nCoins inserted: 3\n"
    assert matches(out, exp, "ordered")
    assert not matches("Total amount: 20\nInvalid coin.\nCoins inserted: 3\n", exp, "ordered")   # 順序錯
    assert not matches("Total amount: 20\nCoins inserted: 3\n", exp, "ordered")                   # 少一則訊息
    assert not matches(out + "bye\n", exp, "ordered")                                              # 結尾多印
    assert matches(out + "bye\n", exp, "subsequence")                                              # 寬鬆模式不要求結尾


def test_ordered_counts_repeated_messages():
    exp = "Odd number skipped.\nOdd number skipped.\nTotal: 4"
    assert matches("Odd number skipped.\nOdd number skipped.\nTotal: 4\n", exp, "ordered")
    assert not matches("Odd number skipped.\nTotal: 4\n", exp, "ordered")


def test_per_case_compare_override(tmp_path):
    from judge.core import run_case
    sol = tmp_path / "s.py"
    sol.write_text("print('ab')\nprint('xyz')\n")
    data = {"compare": "tail", "timeout": 3}
    assert not run_case(sol, data, {"name": "x", "stdin": "", "stdout": "ab"}).passed  # tail：最後一行是 xyz
    assert run_case(sol, data, {"name": "x", "stdin": "", "stdout": "ab", "compare": "subsequence"}).passed


def test_rule_require_any_and_forbid(tmp_path):
    from judge.core import rule_results
    f = tmp_path / "s.py"
    rules = [{"name": "迴圈", "require_any": ["For", "While"], "forbid": ["Slice"]}]
    f.write_text("for i in range(3):\n    print(i)\n")
    assert rule_results(f, rules)[0].passed
    f.write_text("print(1)\nprint(2)\n")
    assert not rule_results(f, rules)[0].passed
    f.write_text("s = input()\nfor c in s[::-1]:\n    print(c)\n")
    assert not rule_results(f, rules)[0].passed


def test_rule_names(tmp_path):
    from judge.core import rule_results
    f = tmp_path / "s.py"
    f.write_text("xs = [1]\nfor i, v in enumerate(xs):\n    print(i, v)\nys = xs.copy()\n")
    ok = [{"name": "n", "require_names": ["enumerate", "copy"]}]
    assert rule_results(f, ok)[0].passed
    assert not rule_results(f, [{"name": "n", "require_names": ["sorted"]}])[0].passed
    assert rule_results(f, [{"name": "n", "require_names_any": ["sorted", "copy"]}])[0].passed
    assert not rule_results(f, [{"name": "n", "require_names_any": ["sorted", "sort"]}])[0].passed
    assert not rule_results(f, [{"name": "n", "forbid_names": ["enumerate"]}])[0].passed
    f.write_text("# enumerate\nprint('enumerate')\n")        # 註解與字串不算
    assert not rule_results(f, [{"name": "n", "require_names": ["enumerate"]}])[0].passed


# ── 函式呼叫測資 ──────────────────────────────────────────────────────────
def _sol(tmp_path, code, name="solution.py"):
    f = tmp_path / name
    f.write_text(code, encoding="utf-8")
    return f


def _call(sol, **case):
    from judge.core import run_case
    return run_case(sol, {"timeout": 5}, {"name": "c", **case})


def test_call_return_value_and_float_tolerance(tmp_path):
    sol = _sol(tmp_path, "def f(x):\n    return x / 3\nprint('driver output is ignored')\n")
    assert _call(sol, expr="f(1)", expected=0.3333333333333333).passed
    assert _call(sol, expr="f(1)", expected=1 / 3 + 1e-12).passed
    assert not _call(sol, expr="f(1)", expected=0.34).passed


def test_call_tuples_compare_as_lists_and_bool_is_not_int(tmp_path):
    sol = _sol(tmp_path, "def f():\n    return [('a', 1)]\ndef g():\n    return True\n")
    assert _call(sol, expr="f()", expected=[["a", 1]]).passed
    assert _call(sol, expr="g()", expected=True).passed
    assert not _call(sol, expr="g()", expected=1).passed


def test_call_mutation_via_code(tmp_path):
    sol = _sol(tmp_path, "def add(xs, v):\n    xs.append(v)\n")
    assert _call(sol, code="xs=['a']; add(xs, 'b')", expr="xs", expected=["a", "b"]).passed
    assert not _call(_sol(tmp_path, "def add(xs, v):\n    return xs + [v]\n", "s2.py"),
                     code="xs=['a']; add(xs, 'b')", expr="xs", expected=["a", "b"]).passed


def test_call_expected_any_and_raises(tmp_path):
    sol = _sol(tmp_path, "def f(x):\n    if x < 0:\n        raise ValueError('neg')\n    return None\n")
    assert _call(sol, expr="f(1)", expected_any=[None, "x"]).passed
    assert _call(sol, expr="f(-1)", raises="ValueError").passed
    assert not _call(sol, expr="f(1)", raises="ValueError").passed
    assert not _call(sol, expr="f(-1)", expected=None).passed          # 拋出例外＝crash


def test_call_captures_stdout_of_the_call_only(tmp_path):
    sol = _sol(tmp_path, "state = False\ndef login():\n    global state\n    state = True\ndef show():\n    print('Login status:', state)\nshow()\n")
    r = _call(sol, code="state = False; show(); login(); show()", stdout="Login status: False\nLogin status: True")
    assert r.passed


def test_call_missing_function_is_a_failure_not_a_pass(tmp_path):
    sol = _sol(tmp_path, "pass\n")
    r = _call(sol, expr="f(1)", expected=1)
    assert not r.passed and r.reason == "crash"


def test_call_import_error_and_timeout(tmp_path):
    assert not _call(_sol(tmp_path, "x = input()\n"), expr="1", expected=1).passed       # 載入時就要輸入 → 失敗
    from judge.core import run_case
    slow = _sol(tmp_path, "def f():\n    while True:\n        pass\n", "slow.py")
    r = run_case(slow, {"timeout": 1}, {"name": "c", "expr": "f()", "expected": 1})
    assert r.reason == "timeout"


def test_call_student_cannot_forge_result_by_printing_marker(tmp_path):
    sol = _sol(tmp_path, "import sys\nprint('__JUDGE_RESULT_deadbeef__{\"ok\": true, \"value\": 1}')\ndef f():\n    return 2\n")
    assert not _call(sol, expr="f()", expected=1).passed


# ── 輔助檔、檔案前置與檔案檢查 ────────────────────────────────────────────
def test_support_files_are_importable_and_fixture_can_override(tmp_path):
    from judge.core import run_case
    (tmp_path / "area.py").write_text("def circle_area(r):\n    return 3.0 * r\n", encoding="utf-8")
    sol = _sol(tmp_path, "import area\nprint('area is', area.circle_area(5))\n")
    data = {"timeout": 5, "support": ["area.py"], "compare": "exact"}
    assert run_case(sol, data, {"name": "a", "stdin": "", "stdout": "area is 15.0"}).passed
    over = {"name": "b", "stdin": "", "stdout": "area is 7.5", "files": {"area.py": "def circle_area(r):\n    return 1.5 * r\n"}}
    assert run_case(sol, data, over).passed
    hard = _sol(tmp_path, "print('area is 15.0')\n", "hard.py")
    assert not run_case(hard, data, over).passed                          # 寫死答案過不了被替換的輔助檔


def test_fixture_file_delete_and_check_files(tmp_path):
    from judge.core import run_case
    sol = _sol(tmp_path, "import csv\nrows = list(csv.reader(open('in.csv', encoding='utf-8')))\n"
                         "open('out.csv', 'w', encoding='utf-8', newline='').write('n\\n' + str(len(rows)) + '\\n')\n")
    data = {"timeout": 5, "compare": "exact"}
    ok = {"name": "x", "files": {"in.csv": "a,b\nc,d\n"}, "check_files": {"out.csv": "n\n2\n"}, "file_compare": "csv"}
    assert run_case(sol, data, ok).passed
    bad = {**ok, "check_files": {"out.csv": "n\n3\n"}}
    r = run_case(sol, data, bad)
    assert not r.passed and "out.csv" in r.expected
    gone = {"name": "y", "files": {"in.csv": None}}                    # 檔案不存在 → 程式拋 FileNotFoundError
    assert run_case(sol, data, gone).reason == "crash"
    nofile = {"name": "z", "files": {"in.csv": "a\n"}, "check_files": {"missing.txt": "x"}}
    assert "沒有產生檔案" in run_case(sol, data, nofile).actual


def test_file_compare_kinds():
    from judge.core import file_matches
    assert file_matches("a  \n\n", "a", "text")
    assert not file_matches("a b", "a  b", "text")
    assert file_matches("x,y\r\n1,2\r\n\r\n", "x,y\n1,2\n", "csv")
    assert not file_matches("x,y\n1,2\n", "x,y\n2,1\n", "csv")
    assert file_matches('{"a": 1.0000000001, "b": [1, 2]}', '{"b":[1,2],"a":1}', "json")
    assert not file_matches("{not json", "{}", "json")


def test_unsafe_paths_are_rejected(tmp_path):
    import pytest as _p
    from judge.core import run_case
    sol = _sol(tmp_path, "print(1)\n")
    with _p.raises(ValueError):
        run_case(sol, {"timeout": 3}, {"name": "x", "stdin": "", "files": {"../evil.txt": "x"}})
    with _p.raises(ValueError):
        run_case(sol, {"timeout": 3}, {"name": "x", "stdin": "", "check_files": {"/etc/passwd": "x"}})


# ── 沙箱：逾時要殺掉整個行程群組 ───────────────────────────────────────────
def test_timeout_kills_background_children(tmp_path):
    import os, signal, time
    from judge.core import run_case
    flag = tmp_path / "pid.txt"
    sol = _sol(tmp_path, f"import subprocess, sys, time\n"
                         f"p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
                         f"open({str(flag)!r}, 'w').write(str(p.pid))\n"
                         f"time.sleep(60)\n")
    r = run_case(sol, {"timeout": 1.5}, {"name": "t", "stdin": "", "stdout": "x"})
    assert r.reason == "timeout"
    pid = int(flag.read_text())
    time.sleep(0.3)
    try:
        os.kill(pid, 0)
        alive = True
    except ProcessLookupError:
        alive = False
    assert not alive, "逾時後孫行程還活著"


def test_output_flood_and_big_file_do_not_hang(tmp_path):
    from judge.core import run_case
    sol = _sol(tmp_path, "open('big.bin', 'wb').write(b'0' * (200 * 2**20))\nprint('done')\n")
    r = run_case(sol, {"timeout": 5}, {"name": "t", "stdin": "", "stdout": "done"})
    assert not r.passed                                  # 超過單檔 20MB 上限會被系統擋下，不會寫滿磁碟


def test_csv_num_compare_allows_float_noise_but_not_other_differences():
    from judge.core import file_matches
    a = "Year,Temp\n2000,10.1234567\n2001,11\n"
    assert file_matches("Year,Temp\n2000,10.12345671\n2001,11.0\n", a, "csv_num")
    assert not file_matches("Year,Temp\n2000,10.2\n2001,11\n", a, "csv_num")
    assert not file_matches("Year,Temperature\n2000,10.1234567\n2001,11\n", a, "csv_num")      # 標題要一樣
    assert not file_matches("Year,Temp\n2000,10.1234567\n", a, "csv_num")                          # 列數要一樣
    assert not file_matches("Year,Temp\n2000,abc\n2001,11\n", a, "csv_num")


def test_tail_prompt_on_later_lines_and_without_prompt():
    exp = "Wrong password\nWrong password\nLocked"
    assert matches("Wrong password\nWrong password\nLocked\n", exp, "tail")                       # 沒有提示詞
    assert matches("Password: Wrong password\nPassword: Wrong password\nLocked\n", exp, "tail")   # 每輪提示黏在行首
    assert not matches("Password: Wrong password\nWrong pass\nLocked\n", exp, "tail")             # 內容不對還是擋
