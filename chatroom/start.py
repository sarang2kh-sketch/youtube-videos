#!/usr/bin/env python3
"""AI 단톡방 시작.
  python3 chatroom/start.py                      화면으로 쓰기 (브라우저가 열림)
  python3 chatroom/start.py "이번 주 영상 만들어줘"   글로만 쓰기
  python3 chatroom/start.py --invite             열쇠가 있는 팀원 모두 초대
  python3 chatroom/start.py --render job-...     완성된 대본을 영상으로
"""
import json, os, sys, threading, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
if sys.version_info < (3, 10):
    sys.exit("파이썬 3.10 이상이 필요해요.")
try:
    import anthropic, openai  # noqa: F401
    from google import genai  # noqa: F401
except ImportError:
    # 시스템 파이썬을 건드리지 않도록 chatroom/.venv 안에 설치하고 그 파이썬으로 다시 시작한다.
    import subprocess, venv
    home = HERE / ".venv"
    py = home / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if Path(sys.prefix).resolve() == home.resolve() or not py.exists():
        print("처음 한 번만 필요한 것을 설치해요...")
        if not py.exists():
            venv.create(home, with_pip=True)
        subprocess.check_call([str(py), "-m", "pip", "install", "-q", "-r", str(HERE / "requirements.txt")])
    sys.exit(subprocess.call([str(py), str(Path(__file__).resolve()), *sys.argv[1:]]))

sys.path.insert(0, str(HERE))
import llm
from room import Room

FILES = {"video.mp4": "video/mp4", "stills.png": "image/png", "script.txt": "text/plain; charset=utf-8",
         "upload.txt": "text/plain; charset=utf-8", "final.md": "text/plain; charset=utf-8"}


def make_handler(room, port):
    hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send(self, body, kind="application/json; charset=utf-8", code=200):
            body = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

        def allowed(self):
            # 다른 웹사이트가 이 방을 몰래 조종하지 못하게 막는다.
            origin = self.headers.get("Origin")
            ok = self.headers.get("Host") in hosts and (not origin or origin.removeprefix("http://") in hosts)
            if not ok:
                self.send({"error": "허용되지 않은 접속"}, code=403)
            return ok

        def do_GET(self):
            if not self.allowed():
                return
            path, _, query = self.path.partition("?")
            if path == "/":
                return self.send((HERE / "web.html").read_bytes(), "text/html; charset=utf-8")
            if path == "/api/state":
                after = int(query) if query.isdigit() else 0
                return self.send({
                    "team": [{**{k: m[k] for k in ("id", "name", "emoji", "color", "role", "video", "key_url")},
                              "model": room.models.get(m["id"]), "key": llm.has_key(m["id"])} for m in llm.TEAM],
                    "messages": room.messages[after:], "typing": dict(room.typing), "busy": room.busy or not room.jobs.empty()})
            bits = path.split("/")
            if len(bits) == 4 and bits[1] == "file" and bits[3] in FILES:
                try:
                    f = room.job_dir(bits[2]) / bits[3]
                    return self.send_file(f, FILES[bits[3]])
                except (ValueError, FileNotFoundError):
                    pass
            self.send({"error": "없음"}, code=404)

        def send_file(self, f, kind):
            size = f.stat().st_size
            start, end, rng = 0, size - 1, self.headers.get("Range", "")
            a, _, b = rng.removeprefix("bytes=").partition("-")
            partial = rng.startswith("bytes=") and a.isdigit() and int(a) < size
            if partial:
                start, end = int(a), min(int(b), end) if b.isdigit() else end
            self.send_response(206 if partial else 200)
            self.send_header("Content-Type", kind)
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(end - start + 1))
            if partial:
                self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
            self.end_headers()
            with open(f, "rb") as h:
                h.seek(start)
                left = end - start + 1
                try:
                    while left > 0 and (chunk := h.read(min(1 << 18, left))):
                        self.wfile.write(chunk)
                        left -= len(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    pass

        def do_POST(self):
            if not self.allowed():
                return
            if self.headers.get("Content-Type", "").split(";")[0] != "application/json":
                return self.send({"error": "잘못된 요청"}, code=415)
            try:
                d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or "{}")
                if self.path == "/api/say" and d["text"].strip():
                    room.post("me", d["text"].strip())
                    room.jobs.put((room.handle, d["text"].strip()))
                elif self.path == "/api/invite":
                    keys = {k: v for k, v in d.get("keys", {}).items() if k in llm.BY_ID and v.strip()}
                    llm.save_keys(keys) if keys else None
                    ids = [i for i in llm.BY_ID if llm.has_key(i) and (i in keys or i not in room.models)]
                    if not ids:
                        raise ValueError("새로 초대할 팀원의 열쇠를 넣어 주세요.")
                    room.jobs.put((room.invite, ids))
                elif self.path == "/api/render":
                    room.job_dir(d["job"])
                    room.jobs.put((room.render, d["job"]))
                elif self.path == "/api/stop":
                    room.stop.set()
                else:
                    return self.send({"error": "없음"}, code=404)
                self.send({"ok": True})
            except (ValueError, KeyError, AttributeError, llm.AIError) as e:
                self.send({"error": str(e)}, code=400)

    return Handler


def main():
    llm.load_env()
    args = sys.argv[1:]
    if args:
        names = {"me": "나", "system": "알림", **{m["id"]: m["emoji"] + " " + m["name"] for m in llm.TEAM}}

        def show(m):
            print(f"\n[{names[m['who']]}] {m['text']}" + (f"\n--- {m['title']} ---\n{m['result']}" if m.get("final") else "")
                  + (f"\n(파일: {HERE / 'data' / m['job']})" if m.get("job") else ""), flush=True)
        room = Room(log=show)
        if args[0] in ("-h", "--help"):
            return print(__doc__)
        if args[0] == "--render" and len(args) == 2:
            return room.render(args[1])
        if args[0] == "--invite" or not room.models:
            if not room.invite():
                sys.exit("들어온 팀원이 없어요. README.md의 열쇠 넣는 법을 봐 주세요.")
        if args[0] != "--invite":
            text = " ".join(args)
            room.post("me", text)
            room.handle(text)
        return
    room = Room()
    threading.Thread(target=room.worker, daemon=True).start()
    port = int(os.environ.get("PORT", 8765))
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", port), make_handler(room, port))
    except OSError:
        sys.exit(f"{port}번 문이 이미 쓰이고 있어요. 이미 켜져 있다면 http://127.0.0.1:{port} 를 여세요.")
    print(f"AI 단톡방이 열렸어요: http://127.0.0.1:{port}  (끄려면 Ctrl+C)", flush=True)
    webbrowser.open(f"http://127.0.0.1:{port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n닫았어요.")


if __name__ == "__main__":
    main()
