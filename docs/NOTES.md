# 구현 메모

예전 `aetheria-chronicle` 저장소 CLAUDE.md의 '쇠 먹는 밤' 부분을 2026-12-24에 옮겨 왔다. 경로는 새 저장소에 맞게 고쳤다(`soe/index.html` → `index.html`, `app-soe/` → `app/`). 그때 기준이라 지금 코드와 다를 수 있다.

- `index.html` 한 파일에 그림·글꼴·코드가 모두 들어 있다. (예전에는 claude.ai 프로젝트에서 묶은 결과만 올렸지만, 지금은 이 파일이 원본이다.)
- 도입은 수묵 애니메이션 영상이다(`intro()`, 45초, 540×960, 약 3.6MB, 자막·음악 포함). 6구간을 차례로 만들며 앞 구간의 실제 마지막 프레임을 다음 구간 시작 프레임으로 넣었고, 모델이 첫 프레임을 약 3% 확대·어둡게 바꾸는 것은 이어 붙일 때 맞춤 보정(어파인·밝기, 0.75초에 걸쳐 원래대로)과 0.33초 혼합으로 없앴다. 영상은 Higgsfield CDN 주소(`IV_SRC`·`IV_POS`)에서 불러오고, 시작 화면(gate)이 뜰 때 미리 받는다. 재생이 막히면 소리를 끄고 다시 시도하고, 그래도 안 되면 예전 그림 도입(`introOld()`)으로 넘어간다. 10초 동안 멈춰 있으면 첫 화면으로 넘어간다. 플레이테스트 단계값 `intro_video`·`intro_skip`·`intro_fallback`·`intro_stall`.
- 배경음(`BGMU`: forge·night·battle·end)과 무겸·서린 감탄사·목욕 장면 소리(`VOXU`)는 Higgsfield 생성 결과 CDN(`d8j0ntlcm91z4.cloudfront.net`) mp3를 `<audio>`로 재생한다. 설정 창(오른쪽 위 톱니)에서 배경음·효과음·목소리 볼륨(`soe_opt`)과 의견 보내기(`soe_feedback` 테이블, insert만)를 다룬다.
- 마지막 주: 불의 검(불의 비밀을 안 채로 처음 가치 20만 배, `tier` 18)을 숨겨 두면 `endFire`, 없으면 검 싸움 미니게임 `bladeFight`(베기 타이밍·피하기 방향, 불가살 체력=숨긴 검 가치 합의 75%)로 `endBlade`/`endSword`. 결말 그림 `end_*`, 마을 셋을 다 지키면 `end_vil`, 서린의 마음 4 이상이면 혼례 `end_wed`. 장면 보기는 `meta.seen`으로 잠금/해제.
- 추가 그림 `XIMG`(서린 등장 레이어 `sr_bg`·`sr_l`·`sr_r`)도 Higgsfield CDN에서 따로 받는다(`ximg()`, 부팅을 막지 않음). 못 받으면 문은 예전 사각형 그림, 서린 등장은 `cutSeorinOld()`로 돌아간다. CDN 그림은 CORS 헤더가 없어 `crossOrigin`을 붙이면 안 되고, 메인 캔버스에서 `getImageData`를 쓰면 안 된다(오염됨).
- 비밀의 문은 문짝 검을 쓰면 그 판에만 대장간 오른쪽 벽(모루 옆)에 생기고(`run.door`), 열쇠 검으로 빗장을 풀어야(`run.key`) 검의 방이 열린다. 새 판에서는 사라진다. 망치질 탭 뒤 1.2초 안에 문을 눌러도 열리지 않는다.
- 서린 등장(`cutSeorin`)은 같은 구도로 만든 두 장(문 닫힌 그림·문 없이 눈보라 속 서린이 선 그림)에서 문짝만 잘라 `leaf()`로 원근 회전시킨다. 문짝 위치는 `SRL`(180×320 그림 기준 단위).
- 소모품 참숯(`char`, 망치질 전 검의 처음 가치 ×2)과 땜쇠(`ttam`, 검이 부러지면 확인 창을 띄워 부러지기 전으로 되돌림, 손으로 누르는 버튼은 없음)의 아이콘 `IMG.ic_char`·`IMG.ic_ttam`도 Higgsfield CDN 주소다. 서린의 눈·엿보기로 본 패로 친 망치질 뒤에는 0.5초 동안 입력을 막는다(빠른 두 번째 탭이 무작위 패를 뽑아 '본 것과 다르다'고 느끼는 문제).
- 에테리아 연대기의 localStorage 키(`aeth_*`)와 겹치지 않는다. 쇠 먹는 밤은 `soe_pid`와 자체 저장 키를 쓴다.
- 플레이테스트 기록은 같은 Supabase 프로젝트의 `soe_events`(insert만 허용)에 쌓인다. GitHub Pages에서만 보내고 `?track=0`이면 끈다. 요약 뷰 `soe_session_summary`·`soe_player_summary`·`soe_dropoff`, 분석 쿼리 `supabase/soe_playtest_queries.sql`.
- 안드로이드 앱은 `app/`. 웹 파일은 고치지 않고 `app/build-www.mjs`가 빌드할 때 보상형 광고·광고 제거 결제 코드를 끼워 넣는다. `index.html`을 새로 묶은 뒤에는 `cd app && npm ci && MEDIA=skip npm run www`로 끼워 넣을 자리가 그대로인지 확인한다. 자세한 내용은 `app/README.md`.
