# 오사카 가족여행 앱 이어받기 (2026-12-23)

여행: 2027-01-05(화)~01-09(토), 어른 4명(부모님 + 아들 둘), 첫날 캐리어 4개, 숙소 b& 난바 4 (JR 이마미야역 서쪽 출구에서 4분).

- 2D 앱(주인공): https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html  (`#all #food #buy #day1..5 #now #sim1..5 #help`)
- 3D 앱(시뮬레이션, 더 안 키움): https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/
- 공개 저장소예요. 토큰 · 열쇠 · 개인 정보는 절대 커밋하지 않아요.
- 가지: `main` 배포본, `sync` 두 앱이 나눠 쓰는 일정(state.json), `src` 작업 원본(이 가지).

## 사용자와 일하는 법
- 한국어로 짧게. 내 생각을 하나로 정해서 말하기("주장하세요"). 하나씩 묻지 말고 알아서 훑어서 고치기. 다 갈아엎지 말고 있는 것을 살려서 고치기.
- 휴대폰에서 눌렀을 때 일정표가 내려가거나 보던 자리를 잃으면 안 됨.
- 배포한 것이 있을 때만 답 맨 아래에 링크.

## 지켜야 할 것
- Cesium 토큰, GitHub 열쇠(`osk-gh`)는 브라우저 저장소에만. 파일에 넣지 않기.
- 공개 claude.ai 아티팩트(aff723ad…, 4da51b3b…)는 건드리지 않기.
- 구글 장소 데이터 · 거리 사진을 앱에 저장하지 않기. 상표 캐릭터 · 로고 그리지 않기. 기능 이름은 "안내".
- 위치나 개인 정보를 주소(URL)에 넣지 않기. 예외는 사용자가 직접 누르는 "내 위치 보내기" 하나.
- 밥집 규칙: 예약 0개, 줄 안 서고 금방 앉는 집, 동선에서 가까운 집, 타베로그 3.4 이상, 전석 금연, 우동 · 오코노미야키 싫어함.
- 커밋 전 비밀 글자 검사를 따로 돌리고 0인지 확인한 다음 푸시.

## 폴더
`restore.sh`가 원래 자리(/home/claude/v42, /tmp, /home/claude/zn)로 풀어 줘요.
- `v42/plan43.py` 일정 → plans43.json (맨 아래 `TT` 가 열차 시각에 맞춘 출발 시각), `v42/addNN.py` 새 길, `v42/store44.py` 가게 · 편의점, `v42/shop.py` 살 것 · 장보기 목록, `v42/guide.py` 단계별 안내(guide.json), `v42/live.py` 실시간 안내 글(guide.json 의 `lv` `rj` `lvd`)과 달력 파일(osaka.ics), `v42/hl43.py` 지도 강조, `v42/edit43.py` 3D.
- `v42/web/` 2D 앱: page.css, icons.html, map.js(지도 엔진), ui.js(일정 · 장소 · 도움), live.js(실시간 안내), sw.js, build.py(하나로 묶어 plan/map2d.html).
- `bash /tmp/pipe.sh` 전체 다시 만들기(일정이 바뀌었을 때), `python3 guide.py && bash /tmp/bld.sh` 글이나 화면만 바뀌었을 때.

## 실시간 안내 (live.js + live.py)
상태 하나 `LI`: d 날, g 단계, ph `pre`(나가기 전) · `go`(가는 중) · `at`(도착), j 길 조각, b 탔는지, k 할 일 번호, ar 도착한 시각, ex 더 있기로 한 분, wk 껐다 켠 뒤 자리 확인, tg 따로 가는 곳(tx 면 택시). `localStorage osk-live`에 남아서 다시 열어도 이어져요.
- 저절로 넘어가기: `lvPos` → 걷기 끝 · 내릴 곳 · 떠남(`lvLeave`, 셋 앞까지) · 멀리 있으면 맞는 단계로(`lvSync`) · 15분 넘게 꺼 뒀으면 `lvWk`(확실하면 옮기고 아니면 "지금 어디예요?").
- 먼저 말해 주기: `lvAl` 늦음(`lvLate`, 꼭 지킬 시각 `dl` · 닫는 시각 `cl`), 나갈 시간과 "10분 더 있기", 비(open-meteo), 반대로 탔거나 지나침(`lvPos`의 wr/wd), 바로 옆 먹거리(`lvBy`).
- 열차 시각: live.py 의 `DEP`(평일, 2026-10-03 개정 시각표를 12/23에 확인). 이마미야역은 낮에 15분마다. `lvDep`가 다음 열차를 찾아요.
- 물음: `AQ` 낱말표 + 상황 단추 `qsL`. 인터넷 없이 돼요. 답이 없으면 지금 상황을 복사해서 클로드를 열어요.
- 일본어: 단계마다 `JN`(일본어 이름, 읽기), 택시용 `tj`, 직원 말 `HEAR`.
- 안내 화면의 위쪽 날짜: 여행 전이나 연습 중이면 그날 안내로(`simDay`, 보던 자리 기억), 여행 날 다른 날짜는 일정 화면으로.
- 연습: `simStart(날)`, `#sim1..5`. 같은 화면을 가짜 위치와 시계로 돌려요.

## 시험 (모두 /tmp 에 풀려요)
- `lvall.py [WxH] [-t] 날…` 연습으로 끝까지, `lvgps.py [-n 흔들림] 날…` 진짜 위치 기능으로 안 누르고 걷기, `lvgap.py [-g 0]` 오래 껐다 켜기, `lvwr.py` 반대로 타기 · 지나치기, `lvtx.py` 택시로 바꾸기, `lvwx.py` 비, `lvask.py [WxH] 날…` 모든 물음 × 모든 상태, `lvmonkey.py 씨앗 횟수` 마구 누르기.
- `python3 allq.py` 전 화면, `still.py` 눌러도 안 움직이는지, `navall.py` 전체 화면의 길 안내 단추, `lv1.py 해시 'js'…` 그림(/tmp/lv.png), `mont.py` `mont2.py` 여러 장 붙이기, `/home/claude/zn/chk.py` 3D.
- 사파리 엔진으로도 돌려 봐요: `python3 -m playwright install webkit` 뒤 시험 파일의 `p.chromium.launch(…)`를 `p.webkit.launch()`로 바꿔요. `lvoff.py`는 인터넷 없이 열기.
- 한 명령은 118초를 넘기지 않기(넘으면 뒤로 넘어가요).

## 배포
1. /home/claude/osaka-trip 에서 `git add -A`, 비밀 글자 검사:
   `git diff --cached | grep -aE '^\+' | grep -acE 'ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}'` → 0
2. 커밋(작성자 Claude <noreply@anthropic.com>) → `git push origin HEAD:main` → 올라간 파일과 md5 비교.
3. plans.json 의 ts 가 바뀌었으면 sync 가지도: `git fetch origin +refs/heads/sync:refs/remotes/origin/sync`, /tmp/syncwt 를 거기에 맞추고 `python3 mkstate.py /tmp/syncwt/state.json`, 커밋, `git push origin HEAD:refs/heads/sync`.
4. 원본: `bash /tmp/srcsync.sh` → /tmp/srcwt 에서 검사, 커밋, `git push origin HEAD:refs/heads/src`.

## 좌표 · 시간 규칙
x=(경도-135.5)*91553, z=-(위도-34.67)*110950. 걷기 70m/분, 택시 300m/분+5, 전철 500m/분+4(10km 넘으면 1000m/분).

## 남은 일
- USJ 패스에서 확인된 시각은 닌텐도(마리오 카트 13:50, 동키콩 14:20)뿐이에요. 플라잉 다이너소어 12:25와 해리포터 15:20은 계획한 시각이라, 패스에 적힌 시각을 알게 되면 plan43.py · live.py(LVD, CAL)를 맞춰요.
- 12/30쯤: USJ 1/6 쇼 시간표(라이트 업 17:30, 호그와트 18:00이 맞는지), 나카고 별저가 1/5에 여는지. 다르면 plan43.py · live.py(d2_lit, LVD t) 고치기.
- 진짜 휴대폰으로 밖에서 걸어 본 적은 없어요. 한국에서는 일본 밖이라 위치를 안 그려요(연습만 돼요).
- 환율은 사용자의 브라우저가 frankfurter.dev, open.er-api.com 에서 받아요. 여기서는 못 불러 봐서, 못 받는 경우까지만 확인했어요. 못 받으면 100엔 828원(2026-12-22)으로 계산해요.
- 야사카 신사 부적은 앱에 없어요(부적은 청수사, 겐닌지에서).
