# 치킨 수사대 제작 안내서

채널: 믿기 힘든 생존 실화와 사고의 진짜 원인을 탐정 닭다리가 수사하는 애니메이션. 컨셉 기준은 `brand/CHANNEL.md`, 예시는 ep003(`studio/case.py`, `case.sh`). 목표는 구독자 10만 명. 쉬운 말, 많은 대사, 웃음 우선.
유지하는 것은 그림체, 말투, 마스코트(탐정 닭다리)뿐이다. 콘셉트는 매번 새로 만든다.

## 채널 주인의 절대 규칙
1. 저작권: 그림, 음악, 효과음, 대본은 전부 직접 만든다. 남의 영상, 사진, 음악, 캐릭터, 밈 이미지, 방송 형식 이름, 대본, 썸네일을 가져오거나 베끼지 않는다. 글꼴과 목소리는 상업적 사용 조건을 확인한 것만 쓴다. 애매하면 쓰지 않는다.
   (2027-01-02 컨셉 변경: 처음 10편은 실화 수사 한 주제로 간다. 아래 2번의 콘셉트 겹침 규칙과 추리극 제한 대신, 사건과 배경, 반전 방식이 겹치지 않게 한다.)
2. 새로움: 직전 5편과 콘셉트(형식), 소재, 등장인물 조합, 배경, 결말 방식이 겹치면 안 된다. `episodes.json`의 concept로 확인한다. 추리극은 5편에 한 번까지만.
3. 분석: 매 편 기획 전에 100만 뷰 이상 영상을 찾아 제목, 길이, 소재, 첫 장면을 분석하고 배운 점 3가지를 epNNN/analysis.md에 출처 링크와 함께 쓴다. 구조와 원리만 배우고 내용은 베끼지 않는다. 사이트가 자동 접속을 막으면 우회하지 않고, 확인 못 한 것은 못 했다고 쓴다.
4. 성장: 이전 영상의 조회수, 시청 지속, 구독 증가를 메트리쿨 분석으로 확인하고 잘된 요소는 늘리고 안된 요소는 뺀다. 구독자나 조회수를 사거나 서로 눌러 주는 방식은 쓰지 않는다.

## 콘셉트 후보 (한 번 쓰면 표시)
- [사용: ep001] 추리극
- 만약에 세계: 거짓말하면 코가 아니라 머리가 자라는 회사
- 속마음 자막: 소개팅 두 사람의 속마음이 전부 들린다
- 시간 반복: 사과할 때까지 끝나지 않는 월요일
- 재판: 읽씹은 유죄인가 무죄인가
- 생존 게임: 단톡방에서 마지막까지 살아남기
- 물건의 시점: 내 휴대폰이 본 나
- 머릿속 회사: 미루는 사람 뇌 안의 긴급회의
- 뉴스 속보: 친구가 먼저 연락했습니다
- 사물 다큐: 냉장고 앞 인간의 생태

5. 길이: 3분 내외. 2:30~3:10으로 만들고, 넘으면 줄인다.
6. 속도: 느리지 않게. 한 장면은 보통 1.5~4초, 6초를 넘기지 않는다. 같은 설명을 두 번 하지 않는다. 투표 시간은 2초 이하. 말이 빨라 발음이 흐려지면 문장을 쉽게 바꾼다.

주 2편. 유튜브에는 점검을 통과한 영상만 `public`으로 바로 올린다(채널 주인이 2027-01-01에 허락). 점검을 통과하지 못하면 올리지 않고 알린다.

## 한 편 만드는 순서
1. 지난 편 성적과 100만 뷰 영상을 분석하고, `episodes.json`과 겹치지 않는 새 콘셉트를 정한다. 새 그림과 장면은 render.py에 추가한다.
2. `studio/setup.sh` 실행. `studio/*.py`와 `render.sh`를 저장소 밖 작업 폴더에 복사하고 거기서 `script.txt`를 쓴다.
3. `python3 tts.py` → `python3 asr.py`(일치율이 낮은 대사는 쉬운 말로 바꿔 다시) → `python3 audio.py` → `bash render.sh`.
4. `python3 render.py still a.png 줄번호:0.8 ...`로 모든 장면 종류를 눈으로 확인. 글자 겹침, 잘림, 단서 오류를 고친다.
5. 썸네일(`thumb.py` 참고, 1280x720, 결말을 드러내지 않기)을 만든다.
6. `epNNN/video.mp4`(100MB 미만), `thumb.png`, `subs.srt`, `script.txt`를 넣고 `episodes.json`에 추가한 뒤 main에 푸시.
7. 메트리쿨에 예약(아래). 결과를 확인하고 `episodes.json`의 status를 고친다.

## 이야기 규칙
- (추리극일 때) 0~15초: 사건 + "범인을 찍어 보세요". 45초쯤: 진술. 1분 30초쯤: 결정적 단서와 검거. 이후: 두 번째 반전, 범인의 사연, 작은 마지막 반전, 댓글 질문.
- 단서는 범인 공개 전에 화면이나 대사로 반드시 공정하게 보여 준다.
- MBTI는 재미로만. 유형이 나쁘다거나 범인을 맞힌다고 말하지 않는다.
- 실제 연구는 출처를 확인한 것만 쓰고, 아니면 넣지 않는다. 실존 인물, 상표, 남의 음악과 영상은 쓰지 않는다.
- 같은 틀 반복을 피한다. 배경, 사건, 전개를 편마다 바꾼다. 필요하면 render.py에 새 장면을 추가한다.

## 대본 형식
`화자|장면 속성=값|자막||발음(선택)|쉬는초(선택)`. 화자 N S J D H. `@번호|챕터 이름`. 속성 안의 빈칸은 `_`. 숫자와 영어는 발음 칸에 한글로 쓴다.
장면: room(chick=0/1/2/mu, m=S:happy,...), face(who, mood, tag=1, pop=, red=1), big(t, c=red/blue/pink/yel), vote(t=질문), intr(who, mood, card, pop), box(n, open, rule, rew), clue, weeks, phone, study, domino, chat, tf, mb, tips.
표정: calm happy sad angry shock sweat cry smirk. 효과: fx=trom(허탈) fx=rim(개그 마무리), bgm=sad.
clue, weeks, phone, domino, chat, study, tips, box, intr의 card 그림은 1편 전용 글자가 들어 있으니 render.py에서 새 사건에 맞게 고쳐 쓴다.
예시: `studio/example/script.txt`

## 메트리쿨
- createScheduledPost, 시간대 Asia/Seoul. 유튜브가 연결된 브랜드를 getBrandSettings로 찾는다.
- media: `https://raw.githubusercontent.com/<소유자>/youtube-videos/main/epNNN/video.mp4`, videoThumbnailUrl: 같은 폴더의 thumb.png
- youtubeData: type video, privacy public, madeForKids false, category ENTERTAINMENT, isAiGeneratedContent false(사실적이지 않은 애니메이션), notifySubscribers는 넣지 않는다.
- 설명: 소개, 챕터, "인물과 이야기는 가상", "내레이션과 목소리는 AI 음성"(목소리 모델의 사용 조건이라 절대 빼지 않는다. 실제 사람 목소리를 흉내 내지 않는다), 해시태그 3개. 댓글 질문 포함.
- 같은 편을 두 번 예약하지 않는다. 먼저 getScheduledPosts와 episodes.json을 확인한다.
