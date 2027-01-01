# AI 단톡방

사장님이 지시하면 클로드 대장이 일을 나누고, 다섯 AI가 서로 결과를 이어받아 일합니다.

| 이름 | 실제 AI | 평소 | 영상 만들 때 |
|---|---|---|---|
| 👑 클로드 대장 | Anthropic Claude | 분배, 검수, 최종본 | 총감독 |
| 🛠️ 코덱스 | OpenAI Codex | 개발, 자동화, 오류 점검 | 기술 감독 (대본 형식, 길이) |
| 🎭 뮤즈 | Meta Muse Spark | 이야기, 카피, 아이디어 | 작가 |
| 🥒 피클 | OpenCode Big Pickle | 마케팅, 독자 반응 | 제목, 썸네일 문구, 설명 |
| 🔎 제미나이 | Google Gemini | 구글 검색 조사, 사실 확인 | 조사원 |

## 시작 (내 컴퓨터)
파이썬 3.10 이상이 필요합니다. 저장소 폴더에서:

    python3 chatroom/start.py

브라우저가 열리면 **초대하기**에서 가진 API 키를 한 번에 넣습니다. 각 칸 옆에 키 받는 곳 링크가 있습니다.
키는 `chatroom/.env`에만 저장되고 깃에는 올라가지 않습니다. 월 구독(ChatGPT Plus 등)과 API 사용료는 따로입니다.

화면 없이 쓰기:

    python3 chatroom/start.py "이번 주 영상 만들어줘"

이때 키는 환경 변수(`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `META_API_KEY`, `OPENCODE_API_KEY`, `GEMINI_API_KEY`)나 `chatroom/.env`에서 읽습니다.

## 쓰는 법
- 그냥 지시하면: 대장이 분배 → 동시에 작업 → 검수 → 고침 한 번 → 최종본
- `@뮤즈 제목 더 웃기게` 처럼 부르면: 그 사람이 바로 답함
- 대장만 있으면 몇 명이 빠져도 돌아갑니다. 빠진 사람 몫은 대장이 나눕니다.
- 지시 한 번에 AI를 보통 7~10번 부릅니다.
- 결과 파일은 `chatroom/data/job-날짜-시간/`에 쌓입니다.

## 영상
"영상 만들어줘"라고 하면 `studio/RUNBOOK.md`의 채널 규칙과 `episodes.json`을 읽고 대본을 씁니다.
형식 점검을 통과하면 **영상으로 만들기** 단추가 생깁니다(글로만 쓸 때는 `--render job-...`). 맥이나 리눅스(윈도우는 WSL)와 ffmpeg가 필요합니다.
- 1편 전용 그림 장면은 빼고 room, face, big, vote 네 장면만 씁니다. 새 그림은 `studio/render.py`에 따로 추가해야 합니다.
- 썸네일은 문구까지만 나옵니다.
- 유튜브에 자동으로 올리지 않습니다.

## 주의
- 피클(Big Pickle)은 무료 기간에 입력한 내용이 모델 개선에 쓰일 수 있습니다. 비밀은 적지 마세요.
- 역할과 모델은 `team.json`에서 바꿉니다. `"model": "auto"`는 그 회사 목록에서 번호가 가장 높은 정식 모델을 고릅니다.
- 점검: `python3 chatroom/test_room.py` (돈이 들지 않음)
