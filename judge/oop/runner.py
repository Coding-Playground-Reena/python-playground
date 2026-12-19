"""python runner.py <結果檔> <scope:模組>...   例：python runner.py out.jsonl public:public_tests hidden:hidden_tests

在暫存資料夾裡跑（裡面有 solution.py、check.py 和測試檔）。每個測試的結果寫成一行 JSON（不靠 stdout，學生的程式也會印東西）。
每個測試最多 3 秒；超時標失敗並繼續。學生的程式與測試在同一個行程裡，所以是『寬鬆偵測』，不是防作弊。
"""
import importlib
import json
import os
import sys
import threading

import check


def main():
    out_path, scopes = sys.argv[1], sys.argv[2:]
    f = open(out_path, "w", encoding="utf-8")

    def emit(d):
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
        f.flush()

    real_out = sys.stdout
    try:
        importlib.import_module("solution")
    except BaseException as e:           # noqa: BLE001  語法錯誤、import 失敗、一載入就出錯
        emit({"load_error": f"{type(e).__name__}: {e}"[:300]})
        f.close()
        os._exit(0)
    for sc in scopes:
        scope, mod = sc.split(":", 1)
        start = len(check.REGISTRY)
        try:
            importlib.import_module(mod)
        except BaseException as e:       # noqa: BLE001
            emit({"scope": scope, "name": "(載入失敗)", "pass": False, "reason": "error", "error": type(e).__name__})
            continue
        for name, fn in check.REGISTRY[start:]:
            res = {}

            def target():
                try:
                    fn()
                    res["ok"] = True
                except check.Fail as e:
                    res["fail"] = e
                except BaseException as e:   # noqa: BLE001
                    res["err"] = f"{type(e).__name__}: {e}"[:300]

            t = threading.Thread(target=target, daemon=True)
            t.start()
            t.join(3)
            sys.stdout = real_out
            if t.is_alive():
                emit({"scope": scope, "name": name, "pass": False, "reason": "timeout"})
            elif res.get("ok"):
                emit({"scope": scope, "name": name, "pass": True})
            elif "fail" in res:
                e = res["fail"]
                emit({"scope": scope, "name": name, "pass": False, "reason": "wrong", "expected": e.expected[:1000], "actual": e.actual[:1000], "message": str(e)})
            else:
                emit({"scope": scope, "name": name, "pass": False, "reason": "error", "error": res.get("err", "")})
    f.close()
    os._exit(0)


if __name__ == "__main__":
    main()
