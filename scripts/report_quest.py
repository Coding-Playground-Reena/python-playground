"""Git 關卡過關後，把結果簽章回報給 Course-Site（quest-submit workflow 在檢查通過時才呼叫）。

    python scripts/report_quest.py

環境變數：OUT_DIR（有 quest_submit.py 寫的 result.json）、GITHUB_REPOSITORY、GITHUB_RUN_ID、ISSUE_NUMBER、ISSUE_AUTHOR、REPORT_URL、REPORT_SECRET。
author 是開 Issue 的人（事件資料，quest_submit 已驗證 fork 擁有者就是他）；Course-Site 靠老師設定的 GitHub 帳號對應到學生。
簽章與送出沿用 scripts/report.py。沒設定 REPORT_URL／REPORT_SECRET 就略過；失敗只印狀態碼（學生編輯 Issue 會重新檢查並再送一次，Course-Site 端重複回報不會改紀錄）。
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import report  # noqa: E402


def build_body(result: dict, env: dict) -> str:
    server = env.get("GITHUB_SERVER_URL", "https://github.com")
    body = {
        "schema": 1,
        "kind": "quest",
        "repo": env["GITHUB_REPOSITORY"],
        "issue": int(env["ISSUE_NUMBER"]),
        "author": env["ISSUE_AUTHOR"],
        "run_url": f"{server}/{env['GITHUB_REPOSITORY']}/actions/runs/{env['GITHUB_RUN_ID']}",
        "quest": result["quest"],
    }
    if result.get("sha"):
        body["head_sha"] = result["sha"]
    return json.dumps(body, ensure_ascii=False, separators=(",", ":"))


def main(env=os.environ) -> int:
    result = json.loads((Path(env["OUT_DIR"]) / "result.json").read_text(encoding="utf-8"))
    if not result.get("ok") or not result.get("quest"):
        print("沒有通過的關卡，略過回報。")
        return 0
    url, secret = env.get("REPORT_URL", ""), env.get("REPORT_SECRET", "")
    if not url or not secret:
        print("REPORT_URL／REPORT_SECRET 沒設定，略過回報。")
        return 0
    status = report.post(url, secret, build_body(result, env))
    print(f"回報結果 HTTP {status}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
