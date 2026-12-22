# 오사카 가족여행 앱 이어받기 (2026-12-23)

여행: 2027-01-05(화)~01-09(토), 어른 4명(부모님 + 아들 둘), 첫날 캐리어 4개, 숙소 b& 난바 4 (JR 이마미야역 서쪽 출구에서 4분).

- 2D 앱(주인공): https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html  (`#all #food #buy #day1..5 #now #sim1..5 #help`)
- 3D 앱(시뮬레이션, 더 안 키움): https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/
- 공개 저장소예요. 토큰 · 열쇠 · 개인 정보는 절대 커밋하지 않아요.

## 사용자와 일하는 법
- 한국어로 짧게. 내 생각을 하나로 정해서 말하기("주장하세요"). 하나씩 묻지 말고 알아서 훑어서 고치기. 다 갈아엎지 말고 있는 것을 살려서 고치기.
- 휴대폰에서 눌렀을 때 일정표가 내려가거나 보던 자리를 잃으면 안 됨.
- 배포한 것이 있을 때만 답 맨 아래에 링크.

## 지켜야 할 것
- Cesium 토큰, GitHub 열쇠(`osk-gh`)는 브라우저 저장소에만. 파일에 넣지 않기.
- 공개 claude.ai 아티팩트(aff723ad…, 4da51b3b…)는 건드리지 않기.
- 구글 장소 데이터 · 거리 사진을 앱에 저장하지 않기. 상표 캐릭터 · 로고 그리지 않기. 기능 이름은 "안내".
- 밥집 규칙: 예약 0개, 줄 안 서고 금방 앉는 집, 동선에서 가까운 집, 타베로그 3.4 이상, 전석 금연, 우동 · 오코노미야키 싫어함.
- 커밋 전 비밀 글자 검사를 따로 돌리고 0인지 확인한 다음 푸시.

## 폴더
`restore.sh`가 원래 자리(/home/claude/v42, /tmp, /home/claude/zn)로 풀어 줘요.
- `v42/plan43.py` 일정 → plans43.json, `v42/addNN.py` 새 길(걷기 · 택시), `v42/store44.py` 가게 · 편의점, `v42/shop.py` 살 것 · 장보기 목록, `v42/guide.py` 단계별 안내(guide.json), `v42/live.py` 실시간 안내에 쓰는 단계별 글(guide.json 의 `lv`), `v42/hl43.py` 지도 강조, `v42/edit43.py` 3D.
- `v42/web/` 2D 앱: page.css, icons.html, map.js(지도 엔진), ui.js(일정 · 장소 · 도움), live.js(실시간 안내), sw.js, build.py(하나로 묶어 plan/map2d.html).
- `bash /tmp/pipe.sh` 전체 다시 만들기(일정이 바뀌었을 때), `python3 guide.py && bash /tmp/bld.sh` 글이나 화면만 바뀌었을 때.
- 시험: `python3 allq.py`(전 화면), `python3 /tmp/lvall.py`(닷새 연습을 끝까지), `python3 /tmp/still.py`(눌러도 안 움직이는지), `python3 /tmp/lv1.py 해시 'js'`(그림).

## 배포
1. /home/claude/osaka-trip 에서 `git add -A`, 비밀 글자 검사:
   `git diff --cached | grep -E '^\+' | grep -cE 'ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}'` → 0
2. 커밋(작성자 Claude <noreply@anthropic.com>) → `git push origin HEAD:main` → 올라간 파일과 md5 비교.
3. plans.json 의 ts 가 바뀌었으면 sync 가지도: /tmp/syncwt 를 origin/sync 로 맞추고, `python3 mkstate.py /tmp/syncwt/state.json`, 커밋, `git push origin HEAD:sync`.

## 좌표 · 시간 규칙
x=(경도-135.5)*91553, z=-(위도-34.67)*110950. 걷기 70m/분, 택시 300m/분+5, 전철 500m/분+4(10km 넘으면 1000m/분).
