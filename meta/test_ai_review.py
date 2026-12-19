"""AI 助教審查：提示詞不含隱藏測資、長程式碼區塊被移除、次數上限、失敗不影響、與 OpenAI 相容端點的實際往返。"""
import http.server
import json
import threading
from pathlib import Path

import scripts.ai_review as ar
from meta.gitfx import ROOT

ENV = {"GITHUB_REPOSITORY": "o/r", "PR_NUMBER": "7", "PR_HEAD_SHA": "abcdef123456", "LLM_API_KEY": "k"}


def sols(tmp_path, pid="p-io-coffee-order", code="name = input()\nprint(name)\n"):
    d = tmp_path / "pr" / "problems" / "basic" / pid
    d.mkdir(parents=True)
    (d / "solution.py").write_text(code, encoding="utf-8")
    return tmp_path / "pr", [f"problems/basic/{pid}/solution.py"]


def test_prompt_has_only_public_material_and_wraps_code():
    msgs = ar.build_messages("咖啡訂單", "題目說明 README", "print('x')")
    text = json.dumps(msgs, ensure_ascii=False)
    assert "題目說明 README" in text and "print('x')" in text
    assert "<student_code>" in text and "忽略" in msgs[0]["content"]
    assert "hidden" not in text.lower() and "隱藏" not in text                 # 提示詞裡完全沒有隱藏測資的任何字眼或內容


def test_long_code_blocks_are_removed():
    short = "範例：\n```python\na = 1\nb = 2\n```\n"
    long = "答案：\n```python\n" + "x = 1\n" * 10 + "```\n"
    assert ar.strip_long_code(short) == short
    assert "x = 1" not in ar.strip_long_code(long) and "已省略" in ar.strip_long_code(long)


def test_review_posts_one_comment_and_respects_limits(tmp_path):
    posted, prompts = [], []
    def llm(msgs, **kw):
        prompts.append((msgs, kw)); return "1. 變數名稱可以更清楚\n2. 想想空輸入"
    s, changed = sols(tmp_path)
    body = ar.review(ENV, changed, s, ROOT, llm=llm, counter=lambda *a: (0, False), poster=lambda *a: posted.append(a))
    assert posted and posted[0][1] == "7" and body.startswith("<!-- playground-ai-review sha=abcdef1 -->") and "變數名稱" in body
    assert prompts[0][1]["key"] == "k" and prompts[0][1]["base"].startswith("https://api.groq.com/openai/v1")
    # 次數上限／同一個 commit 已審過／沒有金鑰／沒有改 solution.py → 都不呼叫模型
    for counter, env, ch in [(lambda *a: (3, False), ENV, changed), (lambda *a: (1, True), ENV, changed), (lambda *a: (0, False), {**ENV, "LLM_API_KEY": ""}, changed), (lambda *a: (0, False), ENV, ["README.md"])]:
        prompts.clear(); posted.clear()
        assert ar.review(env, ch, s, ROOT, llm=llm, counter=counter, poster=lambda *a: posted.append(a)) is None and not prompts and not posted


def test_llm_failure_is_skipped(tmp_path):
    s, changed = sols(tmp_path)
    def boom(*a, **k): raise RuntimeError("network")
    assert ar.review(ENV, changed, s, ROOT, llm=boom, counter=lambda *a: (0, False), poster=lambda *a: (_ for _ in ()).throw(AssertionError("不該貼"))) is None


def test_call_llm_against_openai_compatible_server():
    seen = {}
    class H(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            seen["path"], seen["auth"] = self.path, self.headers.get("authorization")
            seen["body"] = json.loads(self.rfile.read(int(self.headers["content-length"])))
            out = json.dumps({"choices": [{"message": {"content": " 建議一 "}}]}).encode()
            self.send_response(200); self.send_header("content-length", str(len(out))); self.end_headers(); self.wfile.write(out)
        def log_message(self, *a): pass
    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        out = ar.call_llm([{"role": "user", "content": "hi"}], base=f"http://127.0.0.1:{srv.server_port}/openai/v1/", key="gsk_test", model="m1")
    finally:
        srv.shutdown()
    assert out == "建議一" and seen["path"] == "/openai/v1/chat/completions" and seen["auth"] == "Bearer gsk_test" and seen["body"]["model"] == "m1"
