"""judge._call_runner — 在沙箱子行程裡 import 學生的 solution.py，然後執行一段呼叫並回報結果。

由 judge.core.run_call 以子行程啟動（cwd＝暫存目錄，裡面有 solution.py 與題目的輔助檔）。
stdin 收一份 JSON：{"code": "...", "expr": "...", "token": "..."}。
結果以 `__JUDGE_RESULT_<token>__{json}` 一行印在最後（token 每次隨機，學生程式印出來的同名字樣不算）。
載入 solution.py 與執行 code／expr 時的 print 都被攔截，不會混進結果。
"""
import contextlib
import io
import json
import os
import runpy
import sys


def norm(v):
    """轉成可以放進 JSON、並且方便比對的值：tuple→list、set→排序後的 list、其他不認得的用 repr。"""
    if v is None or isinstance(v, (bool, int, float, str)):
        return v
    if isinstance(v, (list, tuple)):
        return [norm(x) for x in v]
    if isinstance(v, (set, frozenset)):
        return sorted((norm(x) for x in v), key=repr)
    if isinstance(v, dict):
        return {str(k): norm(x) for k, x in v.items()}
    return repr(v)


def main():
    payload = json.loads(sys.stdin.read())
    token = payload["token"]
    real = sys.stdout
    here = os.getcwd()
    sys.path[:] = [here] + [p for p in sys.path[1:] if p != os.path.dirname(os.path.abspath(__file__))]
    sys.stdin = io.StringIO("")                      # 學生程式裡的 input() 會得到 EOFError
    res = {}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            ns = runpy.run_path("solution.py", run_name="student_solution")
    except BaseException as e:                       # noqa: BLE001
        res = {"ok": False, "phase": "import", "exc": type(e).__name__, "msg": str(e)[:200]}
    else:
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                if payload.get("code"):
                    exec(payload["code"], ns)
                val = eval(payload["expr"], ns) if payload.get("expr") else None
            res = {"ok": True, "value": norm(val), "out": buf.getvalue()}
        except BaseException as e:                   # noqa: BLE001
            res = {"ok": False, "phase": "call", "exc": type(e).__name__, "msg": str(e)[:200], "out": buf.getvalue()}
    real.write(f"\n__JUDGE_RESULT_{token}__" + json.dumps(res, ensure_ascii=False) + "\n")
    real.flush()


if __name__ == "__main__":
    main()
