"""把評分結果簽章後送給 Course-Site（只在 report job 裡跑，這是唯一拿得到 REPORT_SECRET 的地方）。

    python scripts/report.py result.json

簽章：HMAC-SHA256(REPORT_SECRET, f"{timestamp}.{body}")，timestamp 是毫秒，header x-playground-timestamp／x-playground-signature。
body 裡的 repo／pr／head_sha／run_url／author 都由 workflow 的事件資料填入（不是 PR 作者能控制的內容）。
Course-Site 端只收 run_url 在 Coding-Playground-Reena 底下的紀錄。
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


MAX_PER_REPORT = 100


def build_body(result: dict, env: dict, achievements: list | None = None) -> str:
    server = env.get("GITHUB_SERVER_URL", "https://github.com")
    run_url = f"{server}/{env['GITHUB_REPOSITORY']}/actions/runs/{env['GITHUB_RUN_ID']}"
    body = {
        "schema": 1,
        "repo": env["GITHUB_REPOSITORY"],
        "pr": int(env["PR_NUMBER"]),
        "head_sha": env["PR_HEAD_SHA"],
        "author": env["PR_AUTHOR"],          # PR 作者的 GitHub 帳號（事件資料，不是學生填的）
        "run_url": run_url,
        "problems": result["problems"],
    }
    if achievements:
        body["achievements"] = achievements
    return json.dumps(body, ensure_ascii=False, separators=(",", ":"))


def sign(secret: str, timestamp: str, body: str) -> str:
    return hmac.new(secret.encode(), f"{timestamp}.{body}".encode(), hashlib.sha256).hexdigest()


def post_full(url: str, secret: str, body: str, *, retries: int = 3, now=time.time) -> tuple[int, str]:
    for attempt in range(retries):
        ts = str(int(now() * 1000))                   # 毫秒（Course-Site 的簽章驗證用毫秒，與 /api/mirror 同一份）
        req = urllib.request.Request(url, data=body.encode(), method="POST", headers={
            "content-type": "application/json", "x-playground-timestamp": ts,
            "x-playground-signature": sign(secret, ts, body)})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code < 500:                         # 4xx 重送也沒用（簽章錯、帳號未啟用…）
                return e.code, ""
        except (urllib.error.URLError, TimeoutError):
            pass
        time.sleep(2 * (attempt + 1))
    return 0, ""


def post(url: str, secret: str, body: str, *, retries: int = 3, now=time.time) -> int:
    return post_full(url, secret, body, retries=retries, now=now)[0]


def main(argv=None) -> int:
    path = Path((argv or sys.argv[1:])[0])
    result = json.loads(path.read_text(encoding="utf-8"))
    ach_file = Path(os.environ.get("ACHIEVEMENTS_FILE", "achievements.json"))
    achievements = json.loads(ach_file.read_text(encoding="utf-8")) if ach_file.exists() else []
    if not result.get("problems") and not achievements:
        print("沒有可回報的題目，略過。")
        return 0
    url, secret = os.environ.get("REPORT_URL", ""), os.environ.get("REPORT_SECRET", "")
    if not url or not secret:
        print("REPORT_URL／REPORT_SECRET 沒設定，略過回報（Course-Site 尚未接上）。")
        return 0
    problems = result.get("problems", [])
    chunks = [problems[i:i + MAX_PER_REPORT] for i in range(0, len(problems), MAX_PER_REPORT)] or [[]]   # Course-Site 一次最多收 100 題；成就只跟第一批
    status, text, accepted_total = 0, "", 0
    for n, chunk in enumerate(chunks):
        status, text = post_full(url, secret, build_body({**result, "problems": chunk}, os.environ, achievements if n == 0 else None))
        if not 200 <= status < 300:
            break
        try:
            accepted_total += int(json.loads(text).get("accepted", 0))
        except Exception:
            pass
    print(f"回報結果 HTTP {status}（{len(chunks)} 批）")
    out = os.environ.get("GITHUB_OUTPUT")
    if out and 200 <= status < 300:                   # 讓後面的 job 知道「這個作者是已啟用的學生」（accepted>0），沒有對應學生就不呼叫 AI
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"accepted={accepted_total}\n")
            if problems and accepted_total == 0:      # 有送出題目、但 Course-Site 沒有任何學生對上（帳號沒開通／填錯）→ workflow 會在 PR 留一則說明
                f.write("unmatched=1\n")
    return 0 if 200 <= status < 300 else 1


if __name__ == "__main__":
    sys.exit(main())
