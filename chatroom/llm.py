"""다섯 AI에 연결하는 부분. 각 회사의 공식 SDK를 쓰고, 모두 ask() 하나로 부른다."""
import json, os, re
from pathlib import Path

HERE = Path(__file__).parent
ENV = HERE / ".env"
TEAM = json.loads((HERE / "team.json").read_text("utf-8"))
BY_ID = {m["id"]: m for m in TEAM}
TIMEOUT = 600


class AIError(Exception):
    pass


def load_env():
    if ENV.exists():
        for line in ENV.read_text("utf-8").splitlines():
            k, sep, v = line.partition("=")
            if sep and v.strip() and not k.startswith("#"):
                os.environ.setdefault(k.strip(), v.strip())


def save_keys(keys):
    """keys: {member_id: key}. 열쇠는 이 컴퓨터의 chatroom/.env에만 저장한다."""
    for mid, key in keys.items():
        key = key.strip()
        if not re.fullmatch(r"[\x21-\x7e]+", key):
            raise AIError(f"{BY_ID[mid]['name']} 열쇠에 빈칸이나 한글이 섞여 있어요.")
        os.environ[BY_ID[mid]["env"]] = key
    old = {}
    if ENV.exists():
        for line in ENV.read_text("utf-8").splitlines():
            k, sep, v = line.partition("=")
            if sep:
                old[k] = v
    old.update({BY_ID[mid]["env"]: k.strip() for mid, k in keys.items()})
    fd = os.open(ENV, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.writelines(f"{k}={v}\n" for k, v in old.items())


def has_key(mid):
    return bool(os.environ.get(BY_ID[mid]["env"]))


def _openai(m):
    from openai import OpenAI
    return OpenAI(api_key=os.environ[m["env"]], base_url=m.get("base_url"), timeout=TIMEOUT)


def _gemini(m):
    from google import genai
    return genai.Client(api_key=os.environ[m["env"]], http_options={"timeout": TIMEOUT * 1000})


def pick_model(ids, patterns):
    """정식 버전(미리보기 등 꼬리표가 없는 것) 중 번호가 가장 높은 모델."""
    for p in patterns:
        hits = [(tuple(int(n) for n in x[1].split(".") if n), i)
                for i in ids if (x := re.fullmatch(p, i))]
        if hits:
            return max(hits)[1]
    raise AIError("쓸 수 있는 모델을 찾지 못했어요. team.json의 model에 이름을 직접 적어 주세요. "
                  "보이는 모델: " + ", ".join(sorted(ids)[:30]))


def resolve_model(m):
    if m["model"] != "auto":
        return m["model"]
    try:
        if m["provider"] == "gemini":
            client = _gemini(m)  # 변수에 잡아 두지 않으면 SDK가 연결을 닫아 버린다
            ids = [x.name.removeprefix("models/") for x in client.models.list()]
        else:
            ids = [x.id for x in _openai(m).models.list()]
    except Exception as e:
        raise explain(e)
    return pick_model(ids, m["pick"])


def explain(e):
    if isinstance(e, AIError):
        return e
    code = getattr(e, "status_code", None) or getattr(e, "code", None)
    why = {400: "요청이나 열쇠를 거절했어요", 401: "열쇠가 틀렸어요", 402: "잔액이 부족해요",
           403: "이 열쇠로는 쓸 수 없거나 네트워크가 막았어요", 404: "모델 이름을 찾지 못했어요",
           429: "사용 한도나 잔액을 넘었어요"}.get(code)
    if not why:
        why = "연결하지 못했어요" if "Connect" in type(e).__name__ else "답을 받지 못했어요"
    return AIError(f"{why}. ({type(e).__name__}: {str(e)[:300]})")


def ask(mid, model, system, prompt, schema=None, search=False):
    """한 번 물어보고 글을 돌려준다. schema를 주면(대장 전용) dict를 돌려준다."""
    m = BY_ID[mid]
    try:
        text = {"anthropic": _ask_claude, "openai": _ask_responses,
                "chat": _ask_chat, "gemini": _ask_gemini}[m["provider"]](m, model, system, prompt, schema, search)
        if not (text or "").strip():
            raise AIError("빈 답이 왔어요.")
        return json.loads(text) if schema else text.strip()
    except Exception as e:
        raise explain(e) from e


def _ask_claude(m, model, system, prompt, schema, search):
    import anthropic
    cfg = {"effort": "medium"}
    if schema:
        cfg["format"] = {"type": "json_schema", "schema": schema}
    with anthropic.Anthropic(timeout=TIMEOUT).beta.messages.stream(
        model=model, max_tokens=64000, system=system, output_config=cfg,
        betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        messages=[{"role": "user", "content": prompt}],
    ) as s:
        r = s.get_final_message()
    if r.stop_reason != "end_turn":
        raise AIError(f"답이 끝까지 오지 않았어요. ({r.stop_reason})")
    texts = [b.text for b in r.content if b.type == "text"]
    return (texts[-1] if texts else "") if schema else "".join(texts)


def _ask_responses(m, model, system, prompt, schema, search):
    r = _openai(m).responses.create(model=model, instructions=system, input=prompt)
    if r.status != "completed":
        raise AIError(f"답이 끝까지 오지 않았어요. ({r.status})")
    return r.output_text


def _ask_chat(m, model, system, prompt, schema, search):
    c = _openai(m).chat.completions.create(model=model, messages=[
        {"role": "system", "content": system}, {"role": "user", "content": prompt}]).choices[0]
    if c.finish_reason == "length":
        raise AIError("답이 너무 길어 중간에 끊겼어요.")
    return c.message.content


def _ask_gemini(m, model, system, prompt, schema, search):
    from google.genai import types
    tools = [types.Tool(google_search=types.GoogleSearch())] if search else None
    client = _gemini(m)  # 변수에 잡아 두지 않으면 SDK가 연결을 닫아 버린다
    r = client.models.generate_content(model=model, contents=prompt, config=types.GenerateContentConfig(
        system_instruction=system, tools=tools))
    c = r.candidates[0] if r.candidates else None
    if not c or (c.finish_reason and c.finish_reason.name != "STOP"):
        raise AIError(f"답이 끝까지 오지 않았어요. ({c.finish_reason.name if c else '차단됨'})")
    chunks = (c.grounding_metadata and c.grounding_metadata.grounding_chunks) or []
    links = [f"- {k.web.title}: {k.web.uri}" for k in chunks if k.web]
    if search:
        note = "\n".join(links) if links else "(검색 출처가 돌아오지 않음. 위 내용은 확인되지 않은 것으로 다룰 것)"
        return f"{r.text}\n\n[구글 검색 출처]\n{note}"
    return r.text
