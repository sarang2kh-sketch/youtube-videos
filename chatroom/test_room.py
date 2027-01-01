"""돈이 들지 않는 점검: python3 chatroom/test_room.py
가짜 답을 넣어 진행 순서, 실패 처리, 대본 점검, 보안을 확인한다. 실제 AI 연결은 확인하지 않는다."""
import json, os, sys, tempfile, threading, time, unittest, urllib.error, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import llm, room, start, video

SCRIPT = "@0|시작\n" + "\n".join(["N|room chick=1 m=S:happy,J:sad|안녕하세요.", "S|face mood=happy pop=신남|반가워!|.45",
                                "N|big t=3일째 c=red|3일째입니다.||삼 일째입니다.|.4", "N|vote t=누구일까요|누구일까요?|1.5"] * 3)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old = llm.ask
        self.addCleanup(lambda: setattr(llm, "ask", self.old))
        self.r = room.Room(Path(self.tmp.name))
        self.r.models = {i: "가짜" for i in llm.BY_ID}
        self.calls = []

    def texts(self):
        return [(m["who"], m["text"]) for m in self.r.messages]


def plan(kind="general"):
    t = lambda i, who, needs: dict(id=i, who=who, title=f"{who}일", instruction="해라", needs=needs)
    return dict(message="나눌게요", kind=kind, tasks=[t("a", "gemini", []), t("b", "muse", ["a"]),
                                                  t("c", "codex", ["b"]), t("d", "pickle", ["b"])])


class Flow(Base):
    def fake(self, kind="general", fail=(), fixes=(), scripts=None):
        scripts = list(scripts or [SCRIPT])
        lock = threading.Lock()

        def ask(mid, model, system, prompt, schema=None, search=False):
            with lock:
                self.calls.append((mid, prompt, search))
            if schema:
                keys = set(schema["properties"])
                if "tasks" in keys:
                    return plan(kind)
                if "fixes" in keys:
                    return dict(message="검수했어요", fixes=list(fixes))
                if "script" in keys:
                    return dict(message="완성", concept="재판", title="제목", thumbnail="문구", description="설명", script=scripts.pop(0))
                return dict(message="완성", result="최종 글")
            if mid in fail:
                raise llm.AIError("한도 초과")
            return f"{mid} 했어요\n===결과===\n{mid}의 결과{'(고침)' if '지난 결과' in prompt else ''}"
        llm.ask = ask

    def test_order_and_handoff(self):
        self.fake()
        self.r.handle("글 써줘")
        who = [c[0] for c in self.calls]
        self.assertEqual(who[:3], ["claude", "gemini", "muse"])
        self.assertEqual(sorted(who[3:5]), ["codex", "pickle"])
        self.assertIn("gemini의 결과", self.calls[2][1])
        self.assertTrue(self.calls[1][2])
        last = self.r.messages[-1]
        self.assertEqual(last["result"], "최종 글")
        self.assertEqual((self.r.data / last["job"] / "final.md").read_text("utf-8"), "최종 글\n")
        self.assertFalse(self.r.busy)

    def test_fix_round_flows_downstream(self):
        self.fake(fixes=[dict(id="c", who="codex", feedback="고쳐"), dict(id="b", who="muse", feedback="더 웃기게")])
        self.r.handle("글 써줘")
        redo = [c for c in self.calls if "지난 결과" in c[1]]
        self.assertEqual([c[0] for c in redo], ["muse", "codex"])
        self.assertIn("muse의 결과(고침)", redo[1][1])

    def test_member_failure_does_not_stop_room(self):
        self.fake(fail=["gemini"], fixes=[dict(id="a", who="pickle", feedback="대신 해")])
        self.r.handle("글 써줘")
        self.assertTrue(any("실패" in t for w, t in self.texts() if w == "system"))
        self.assertEqual(self.r.messages[-1]["result"], "최종 글")

    def test_video_script_repaired(self):
        self.fake("video", scripts=["엉터리", "```\n" + SCRIPT + "\n```"])
        self.r.handle("영상 만들어줘")
        last = self.r.messages[-1]
        self.assertTrue(last["video"])
        self.assertEqual(video.check((self.r.data / last["job"] / "script.txt").read_text("utf-8")), [])

    def test_bad_script_cannot_render(self):
        self.fake("video", scripts=["엉터리"] * 3)
        self.r.handle("영상 만들어줘")
        self.assertFalse([m for m in self.r.messages if m.get("final")][0]["video"])

    def test_cycle_ends(self):
        done = []
        self.r.run_waves({"a": dict(id="a", needs=["b"]), "b": dict(id="b", needs=["a"])}, lambda t: done.append(t["id"]))
        self.assertEqual(done, ["a", "b"])

    def test_mention_and_absent(self):
        self.fake()
        self.r.handle("@뮤즈 안녕")
        self.assertEqual([c[0] for c in self.calls], ["muse"])
        del self.r.models["pickle"]
        self.r.handle("@피클 안녕")
        self.assertIn("아직 방에 없어요", self.r.messages[-1]["text"])

    def test_stop(self):
        self.fake()
        real = llm.ask
        llm.ask = lambda *a, **k: (self.r.stop.set() if a[0] == "muse" else None, real(*a, **k))[1]
        self.r.handle("글 써줘")
        self.assertEqual(self.r.messages[-1]["text"], "작업을 멈췄어요.")
        self.assertNotIn("codex", [c[0] for c in self.calls])


class Script(unittest.TestCase):
    def test_channel_format(self):
        self.assertEqual(video.check(SCRIPT), [])
        for bad in ["X|big t=a c=red|가", "N|clue|가", "N|face mood=sad|가", "S|face mood=hungry|가", "N|big t=큰 글자 c=red|가",
                    "N|vote|3번", "N|big t=a|가", "N|room|가", "N|vote|가||나|다|.3", "그냥 글"]:
            self.assertTrue(video.check(SCRIPT + "\n" + bad), bad)


class Model(unittest.TestCase):
    def test_newest_stable(self):
        ids = ["gemini-3.9-flash", "gemini-3.10-flash", "gemini-4-flash-preview", "gemini-3.10-flash-lite"]
        self.assertEqual(llm.pick_model(ids, llm.BY_ID["gemini"]["pick"]), "gemini-3.10-flash")
        self.assertEqual(llm.pick_model(["gpt-9", "gpt-5.2-codex"], llm.BY_ID["codex"]["pick"]), "gpt-5.2-codex")


class Adapters(unittest.TestCase):
    """공식 SDK가 가짜 서버로 보내는 요청 모양 확인."""
    def test_requests(self):
        got = {}

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def reply(self, d, kind="application/json"):
                b = d if isinstance(d, bytes) else json.dumps(d).encode()
                self.send_response(200); self.send_header("Content-Type", kind); self.send_header("Content-Length", str(len(b)))
                self.end_headers(); self.wfile.write(b)
            def do_GET(self):
                self.reply({"object": "list", "data": [{"id": "muse-spark-1.3", "object": "model", "created": 1, "owned_by": "x"}]})
            def do_POST(self):
                d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                got[self.path.split("?")[0]] = (d, self.headers)
                if "responses" in self.path:
                    self.reply({"id": "r", "object": "response", "status": "completed", "output": [{"type": "message", "id": "m", "role": "assistant",
                                "status": "completed", "content": [{"type": "output_text", "text": "코덱스", "annotations": []}]}]})
                elif "chat" in self.path:
                    self.reply({"id": "c", "object": "chat.completion", "created": 1, "model": "m", "choices": [
                        {"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": "뮤즈"}}]})
                elif "generateContent" in self.path:
                    self.reply({"candidates": [{"finishReason": "STOP", "content": {"role": "model", "parts": [{"text": "조사"}]},
                                "groundingMetadata": {"groundingChunks": [{"web": {"uri": "https://e.com", "title": "출처"}}]}}]})
                else:
                    ev = [{"type": "message_start", "message": {"id": "m", "type": "message", "role": "assistant", "model": "x", "content": [],
                           "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}},
                          {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}},
                          {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": '{"a":"대장"}'}},
                          {"type": "content_block_stop", "index": 0},
                          {"type": "message_delta", "delta": {"stop_reason": "end_turn", "stop_sequence": None}, "usage": {"output_tokens": 1}},
                          {"type": "message_stop"}]
                    self.reply("".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in ev).encode(), "text/event-stream")

        srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close); self.addCleanup(srv.shutdown)
        url = f"http://127.0.0.1:{srv.server_port}"
        env = {**{m["env"]: "test" for m in llm.TEAM}, "ANTHROPIC_BASE_URL": url, "OPENAI_BASE_URL": url + "/v1", "GOOGLE_GEMINI_BASE_URL": url}
        old = dict(os.environ); os.environ.update(env)
        self.addCleanup(lambda: (os.environ.clear(), os.environ.update(old)))
        muse = llm.BY_ID["muse"]; base = muse["base_url"]; muse["base_url"] = url + "/v1"
        self.addCleanup(lambda: muse.update(base_url=base))
        self.assertEqual(llm.resolve_model(muse), "muse-spark-1.3")
        self.assertEqual(llm.ask("muse", "m", "s", "p"), "뮤즈")
        self.assertEqual(llm.ask("codex", "m", "s", "p"), "코덱스")
        self.assertIn("https://e.com", llm.ask("gemini", "m", "s", "p", search=True))
        self.assertEqual(llm.ask("claude", "claude-opus-5-6", "s", "p", room.obj(a=room.STR)), {"a": "대장"})
        d, h = got["/v1/messages"]
        self.assertEqual((d["fallbacks"], d["output_config"]["format"]["type"]), ("default", "json_schema"))
        self.assertIn("server-side-fallback", h["anthropic-beta"])


class Web(Base):
    def test_local_only_and_files(self):
        srv = ThreadingHTTPServer(("127.0.0.1", 0), BaseHTTPRequestHandler)
        port = srv.server_port
        srv.RequestHandlerClass = start.make_handler(self.r, port)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close); self.addCleanup(srv.shutdown)

        def hit(path, data=None, **h):
            q = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data, {"Content-Type": "application/json", **h})
            try:
                with urllib.request.urlopen(q) as r:
                    return r.status, r.read()
            except urllib.error.HTTPError as e:
                with e:
                    return e.code, e.read()
        self.assertEqual(hit("/api/state")[0], 200)
        self.assertEqual(hit("/api/state", Host="evil.com")[0], 403)
        self.assertEqual(hit("/api/say", b'{"text":"x"}', Origin="https://evil.com")[0], 403)
        self.assertEqual(hit("/api/say", b'{"text":"x"}', **{"Content-Type": "text/plain"})[0], 415)
        self.assertEqual(hit("/api/say", b'{"text":"hi"}')[0], 200)
        self.assertEqual(hit("/api/render", b'{"job":"../../x"}')[0], 400)
        self.assertEqual(hit("/file/../.env")[0], 404)
        job = self.r.data / "job-20270101-000000"; job.mkdir(); (job / "video.mp4").write_bytes(b"0123456789")
        self.assertEqual(hit(f"/file/{job.name}/video.mp4", Range="bytes=2-4"), (206, b"234"))


if __name__ == "__main__":
    unittest.main()
