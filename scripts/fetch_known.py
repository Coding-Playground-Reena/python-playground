"""評分前：向 Course-Site 取回「這位學生每一題上次評分時的答案指紋」，寫成 known.json（題號 → SHA-256）。
評分時，答案與測資都沒變的題目就不重跑（見 judge/grade.py 的 solution_key）。

    python scripts/fetch_known.py known.json

只在有 REPORT_SECRET 的 job 裡跑（回報用的同一組密鑰簽章）。任何一步失敗都寫空的 {}＝全部重評，不影響評分。
回應只有題號與指紋，沒有任何評分內容。環境變數：REPORT_URL、REPORT_SECRET、GITHUB_REPOSITORY、PR_AUTHOR。
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from report import post_full  # noqa: E402


def fetch(env=os.environ, *, post=post_full) -> dict:
    url, secret = env.get("REPORT_URL", ""), env.get("REPORT_SECRET", "")
    if not url or not secret:
        return {}
    body = json.dumps({"schema": 1, "kind": "known", "repo": env["GITHUB_REPOSITORY"], "author": env["PR_AUTHOR"]}, separators=(",", ":"))
    try:
        status, text = post(url, secret, body)
        keys = json.loads(text).get("keys", {}) if 200 <= status < 300 else {}
    except Exception:
        return {}
    return {k: v for k, v in keys.items() if isinstance(k, str) and isinstance(v, str)} if isinstance(keys, dict) else {}


def main(argv=None) -> int:
    out = Path((argv or sys.argv[1:])[0])
    keys = fetch()
    out.write_text(json.dumps(keys), encoding="utf-8")
    print(f"取回 {len(keys)} 題上次評分的指紋")
    return 0


if __name__ == "__main__":
    sys.exit(main())
