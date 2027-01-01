"""대본 점검과 영상 렌더링. 영상은 저장소의 studio/ 를 그대로 쓴다."""
import json, re, shutil, subprocess
from pathlib import Path

ROOT = Path(__file__).parent.parent
STUDIO = ROOT / "studio"
MOODS = {"calm", "happy", "sad", "angry", "shock", "sweat", "cry", "smirk"}
# 1편 전용 그림이 박혀 있는 장면은 빼고, 어떤 이야기에도 쓸 수 있는 장면만 허용한다.
ATTRS = {"room": {"chick", "m"}, "face": {"who", "mood", "tag", "pop", "red"},
         "big": {"t", "c"}, "vote": {"t"}}

FORMAT = """## 대본 형식 (한 글자도 어기면 안 됨)
첫 줄은 `@0|챕터 이름`. 챕터가 바뀔 때마다 `@1|이름`, `@2|이름`...
대사 줄: `화자|장면 속성=값|자막||발음|쉬는초`. 발음과 쉬는초는 생략 가능.
- 발음이 없고 쉬는초만 있으면 `화자|장면|자막|.45`
- 자막에 숫자나 영어가 있으면 발음 칸에 한글로 풀어 쓴다: `N|big t=3일째 c=red|3일째입니다.||삼 일째입니다.|.4`
- 화자: N 내레이션, S 서연, J 지호, D 도윤, H 하은. 이 다섯만 있다.
- 속성 값 안의 빈칸은 `_`. 자막과 발음에 `|`를 쓰지 않는다.
쓸 수 있는 장면은 네 가지뿐이다:
- `room chick=0 m=S:happy,J:sad,D:calm,H:sweat` 네 명이 함께 (chick은 0 빈 상, 1 치킨, 2 치킨과 치즈볼, mu 치킨 무)
- `face who=S mood=happy pop=짧은_글 tag=1` 한 명 크게. 화자가 N이면 who 필수. tag=1은 이름표, red=1은 빨간 배경
- `big t=큰_글자 c=red` 큰 글자 화면. c는 red blue pink yel
- `vote t=질문` 네 명 중 고르기. 투표 시간은 쉬는초로 (2초 이하)
표정: calm happy sad angry shock sweat cry smirk
예:
@0|첫 장면
N|room chick=1 m=S:shock,J:shock,D:shock,H:shock|치킨을 먹다가 모두 멈췄습니다.
J|face mood=shock pop=동공지진|아니, 왜 다들 저를 봐요?|.45"""


def clean(script):
    return re.sub(r"^```\w*\n|\n```$", "", script.strip()).strip() + "\n"


def check(script):
    """오류 목록. 비어 있으면 스튜디오가 읽을 수 있는 대본이다."""
    bad, chapter, count, chars = [], False, 0, 0
    for n, line in enumerate(script.splitlines(), 1):
        def err(msg):
            bad.append(f"{n}번째 줄: {msg} → {line[:80]}")
        if not line or line[0] == "#":
            continue
        if line[0] == "@":
            if not re.fullmatch(r"@\d+\|[^|]+", line):
                err("챕터는 @번호|이름")
            chapter = True
            continue
        if not chapter:
            err("첫 줄에 @0|챕터가 필요함")
            chapter = True
        parts = line.split("|", 2)
        if len(parts) < 3:
            err("화자|장면|자막 세 칸이 필요함")
            continue
        who, scene, rest = parts
        count += 1
        if who not in {"N", "S", "J", "D", "H"}:
            err("화자는 N S J D H 중 하나")
        # studio/tts.py의 parse()와 같은 순서로 나눈다.
        m = re.search(r"(?<!\|)\|([\d.]+)$", rest)
        if m:
            try:
                if not 0 <= float(m[1]) <= 4:
                    err("쉬는초는 0~4")
            except ValueError:
                err("쉬는초가 숫자가 아님")
            rest = rest[:m.start()]
        cap, _, speech = rest.partition("||")
        speech = speech or cap
        if "|" in cap + speech:
            err("칸 구분 |가 너무 많음")
        if not cap.strip() or not re.search("[가-힣]", speech):
            err("자막과 한글 발음이 필요함")
        if re.search(r"[0-9A-Za-z]", speech):
            err("숫자나 영어는 발음 칸에 한글로 풀어 쓰기")
        chars += len(re.sub(r"\s", "", speech))
        kind, *attrs = scene.split() or [""]
        if kind not in ATTRS:
            err("장면은 room face big vote만 가능")
            continue
        if any("=" not in a for a in attrs):
            err("속성은 이름=값 (값 안의 빈칸은 _)")
            continue
        a = dict(x.split("=", 1) for x in attrs)
        if extra := a.keys() - ATTRS[kind]:
            err(f"{kind}에 없는 속성 {', '.join(sorted(extra))}")
        if "mood" in a and a["mood"] not in MOODS:
            err("없는 표정")
        if kind == "room":
            if a.get("chick") not in {"0", "1", "2", "mu"}:
                err("room에는 chick=0/1/2/mu 필요")
            if "m" in a:
                pairs = [p.split(":") for p in a["m"].split(",")]
                if any(len(p) != 2 or p[0] not in tuple("SJDH") or p[1] not in MOODS for p in pairs):
                    err("m은 S:happy,J:sad 형태")
        if kind == "face" and a.get("who", who) not in tuple("SJDH"):
            err("face에는 who=S/J/D/H 필요")
        if kind == "big" and (not a.get("t") or a.get("c") not in {"red", "blue", "pink", "yel"}):
            err("big에는 t와 c=red/blue/pink/yel 필요")
    if count < 10:
        bad.append("대사가 너무 적음 (10줄 이상)")
    return bad


def run(cmd, cwd, log):
    with open(log, "a", encoding="utf-8") as f:
        p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        f.write(f"$ {' '.join(cmd)}\n{p.stdout}\n")
    if p.returncode:
        raise RuntimeError(f"{cmd[-1]} 단계에서 멈췄어요. 기록: {log}\n{p.stdout[-400:]}")
    return p.stdout


def render(job, say):
    """job/script.txt → job/video.mp4, job/stills.png. 인터넷에 올리지는 않는다."""
    work, log = job / "work", job / "render.log"
    script = (job / "script.txt").read_text("utf-8")
    if bad := check(script):
        raise RuntimeError("대본에 오류가 있어요.\n" + "\n".join(bad[:10]))
    log.write_text("", "utf-8")
    if not ((Path.home() / ".studio/st/.ok").exists() and (Path.home() / ".studio/sv/.ok").exists()):
        say("처음이라 목소리와 글꼴을 내려받는 중이에요.")
        run(["bash", str(STUDIO / "setup.sh")], ROOT, log)
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir()
    for f in [*STUDIO.glob("*.py"), STUDIO / "render.sh"]:
        shutil.copy(f, work)
    (work / "script.txt").write_text(script, "utf-8")
    say("목소리를 녹음하고 있어요. (1/3)")
    run(["python3", "tts.py"], work, log)
    lines = json.loads((work / "L.json").read_text("utf-8"))
    sec = lines[-1]["e"]
    say("발음을 점검하고 음악을 만들고 있어요. (2/3)")
    heard = run(["python3", "asr.py"], work, log)
    run(["python3", "audio.py"], work, log)
    say("그림을 그리고 있어요. 이 단계가 가장 오래 걸려요. (3/3)")
    run(["bash", "render.sh"], work, log)
    if not (work / "film.mp4").exists():
        raise RuntimeError(f"영상 파일이 만들어지지 않았어요. 기록: {log}")
    step = max(1, len(lines) // 9)
    run(["python3", "render.py", "still", "stills.png", *[f"{i}:0.7" for i in range(0, len(lines), step)][:9]], work, log)
    shutil.move(work / "film.mp4", job / "video.mp4")
    shutil.move(work / "stills.png", job / "stills.png")
    shutil.rmtree(work)
    unclear = [x for x in heard.splitlines() if "=>" in x]
    note = [f"영상이 나왔어요. 길이 {int(sec // 60)}분 {int(sec % 60)}초."]
    if not 150 <= sec <= 190:
        note.append("채널 기준(2분 30초~3분 10초)에서 벗어났어요.")
    if unclear:
        note.append(f"발음이 흐린 대사가 {len(unclear)}개 있어요:\n" + "\n".join(unclear[:5]))
    note.append("유튜브에는 올리지 않았어요. 먼저 눈으로 확인해 주세요.")
    return "\n".join(note)
