# 🥕 서리당근 (seori-karrot)

서리놀이터 **당근 관리** 설치형 웹앱(PWA) — **📸 촬영·분할 → 📥 상품 다운 → 🚚 당근 출고** 3탭.
`드림 당근셀러`(`dream-karrot-only`) **v6 코드베이스**를 그대로 기반으로 다시 만든 앱이라 **번장 기능은 0%**이고,
화면·동작·저장 구조가 드림 당근셀러와 같다. 사이트·데이터·저장 키는 100% 따로 쓴다.

- 라이브: **https://jiwoncap1516-creator.github.io/seori-karrot/**
- 저장소: `jiwoncap1516-creator/seori-karrot` (GitHub Pages, `main` 브랜치 루트)
- 초기 매장 비밀번호: **1515** (더보기 ⋯ → 🔒 매장 비밀번호 바꾸기)
- 서비스워커 캐시: `seori-karrot-v4`

## 3탭

| 탭 | 하는 일 |
|---|---|
| 1 📸 **촬영·분할** | 사진 찍거나 앨범에서 올리면 장수에 맞춰 **조용히 자동 분할**(1~4장 7컷 · 5장 8컷 · 6장 9컷, 마지막 컷에 품번 `SR-001` 스탬프) → **가단 · 총장 · 사이즈 · 품번** 입력 → **`📥 상품 다운으로 올리기`**(AI가 라벨·사이즈를 읽어 상품명·상세설명 작성) |
| 2 📥 **상품 다운** | 콤팩트 카드(작은 썸네일 + `품번 · 가단 · 총장 · 사이즈` 한 줄) → 카드마다 `📋 복사` · `⬇️ 다운` · `📤 카톡 공유` / 상단 `📥 전체 한 번에 다운` · `💬 카톡 공유` · 전체 선택 · 검색 · 크게 보기 |
| 3 🚚 **당근 출고** | **v4 (날짜별 분류 · 자체 매출 집계 · 📊 매출확인 · ✏️ 수정/🗑️ 삭제/↩️ 복구)** — 상단 **큼직한 2칸 전환 바 `[📝 출고지시서 만들기]` \| `[📋 출고지시서 (N건)]`** + **상단 집계 카드**(`오늘 출고 N건 · OOO원` / `전체 지시서 N건 · OOO원` — 서리당근 자기 지시서만, 오늘 = KST 오늘 `MM/DD` 와 `kdate` 정규화 매칭) + 작은 **`📊 매출확인`** 버튼 → **사진 2장(사진 1 · 사진 2 · 순서 상관없음)** 을 올리면 AI가 두 장을 모두 보고 **품번(SR-101) · 출고 날짜 · 수거번호 · 상품명 · 판매금액** 5칸을 채움 → `📋 출고지시서 만들기` → **날짜(MM/DD)별로 묶인**(12/18·12-18·12월 18일·2026-12-18·1218 모두 한 키 — 같은 날짜 그룹 중복 0) 지시서 목록 + 날짜 헤더 건수·소계 → 카드(**사진 2장 나란히** · **수거번호 크게** · **출고 날짜** · **품번 · 상품명 · 판매금액** + **`✏️ 수정` · `🗑️ 삭제`**) + **개별 체크 · 전체 선택 · `✅ 출고완료 (N건)` 일괄 · `↩️ 복구`** → 출고완료하면 **출고완료 매출 이력(`done`)으로 저장**, `↩️ 복구`로 되돌림. **📊 매출확인** 모달에서 **날마다 매출**(날짜별 건수·금액·사진·품명) · **기간조회 매출**(시작일~종료일 즉시 총 건수·금액 총합·사진) |

- 3번 탭은 **사진 순서를 강제하지 않는다** — 칸 이름이 `사진 1`·`사진 2`이고, 두 장을 한 번에 골라도 1·2번 칸에 자동으로 나뉜다. AI 프롬프트도 "1번 칸이 상품 사진, 2번 칸이 수거 정보라는 보장이 없다"고 알려 준다.
- 카드의 **`✏️ 수정`** 으로 기존 5칸·사진 2장을 그대로 불러 고칠 수 있고, **`🗑️ 삭제`** 한 것은 `↩️ 복구`로 돌아온다. 매출은 상단 **`📊 매출확인`** 모달(날마다·기간조회), 지시서 목록 아래 `✅ 매출 보기` 링크의 완료 매출 화면도 그대로다. 2번 탭 카드에는 **`✏️ 수정`**(품번·상품명·가단·총장·사이즈) · **`🗑` 삭제** → **`↩️ 복구`**, 1번 탭에는 **`↩️ 방금 지운 사진 복구`** 가 있다.

## 데이터 분리 (다른 앱과 절대 안 섞임)

| 구분 | 드림 당근 (`dream-karrot`) | 드림 당근셀러 (`dream-karrot-only`) | **서리당근 (`seori-karrot`)** |
|---|---|---|---|
| 사이트 | `/dream-karrot/` | `/dream-karrot-only/` | **`/seori-karrot/`** |
| Firestore | `shops/dream/**` | `shops/dream-karrot-only/**` | **`shops/seori-karrot/**`** |
| localStorage · IndexedDB | `dkpw_*` | `dkonly_*` | **`skpw_*`** |

- Firestore 경로는 코드의 `var SHOP = 'seori-karrot';` 한 곳으로 모여 있다 → `items` · `share`(사진 포함) · `dispatches` · `done` · `sales/main` · `meta/main` · `config/main`.
- `shops/common/config/openai`(공용 OpenAI 키)만 **읽기 전용**으로 같이 쓴다.
- 지시서 문서 필드: `no · img(사진 1) · img2(사진 2) · src(예전 한 장 기록) · name · price · kno · kdate · itemId · doneAt · createdAt · updatedAt`

## 매장 비밀번호

- `shops/seori-karrot/config/main` 의 `pinHash`(SHA-256, 평문 저장 없음)로 잠근다. **처음은 1515**.
- 처음 여는 폰에서 1515를 넣으면 그 값이 매장 비밀번호로 저장되고, 이 폰은 기억한다(`skpw_pin_v1`).
- 매장 비밀번호를 바꾸려면 더보기(⋯) → 🔒 **매장 비밀번호 바꾸기** (지금 비밀번호 → 새 4~6자리).

## 브랜딩

- 이름: **🥕 서리당근** (manifest `name`/`short_name`, `apple-mobile-web-app-title`, `application-name`, 헤더)
- 테마: **서리 에메랄드** 헤더(`#12A183 → #0B5B4A`) + 프로스트 민트 포인트 · 배경 `#F3F8F5` · `theme_color #0E7A63`
- 품번 접두사 **`SR-`** (`SR-001` → `SR-002`), 매장 이름 `서리놀이터`

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 앱 전체(3탭 · Firestore · AI · 사진 분할 · 매장 비밀번호) — `tools/build_seori.py` 로 생성 |
| `tools/build_seori.py` | `work/dream-karrot-only-pwa/index.html`(v6) → 이 앱으로 바꾸는 빌드 스크립트(이름·테마·경로·키·품번·잠금) |
| `manifest.webmanifest` · `sw.js`(`seori-karrot-v4`) · `icon-180/192/512.png` · `NotoSansThai.ttf` | PWA |
| `_test/test_seori_v4.py` | 로컬 Playwright 검증(390×844·320px·ko/th/en · OpenAI만 목 · **Firestore는 읽기만**) |
| `_test/live_check.py` | 라이브 URL **읽기 전용** 검증 (Firestore `/Write/channel` 차단 · 앞뒤 데이터 대조) |

## 빌드 · 검증

```bash
# 1) 드림 당근셀러 v6 가 최신인지 먼저 확인(그 앱이 원본이다)
python3 work/dream-karrot-only-pwa/tools/build_from_v29.py

# 2) 서리당근 다시 만들기
python3 work/seori-karrot-pwa/tools/build_seori.py

# 3) 로컬 검증 (81개)
LD_LIBRARY_PATH=/workspace/.pwlibs/root/usr/lib/x86_64-linux-gnu \
  python3 work/seori-karrot-pwa/_test/test_seori_v4.py

# 4) 라이브 읽기 전용 점검
LD_LIBRARY_PATH=/workspace/.pwlibs/root/usr/lib/x86_64-linux-gnu \
  python3 work/seori-karrot-pwa/_test/live_check.py
```

검증 항목(81개 · 2026-12-18 v4): 매장 비밀번호(틀린 번호 거절 → 1515 통과 → 새로고침 후 기억) · 서리 에메랄드 테마 · 🥕 서리당근 3탭 · 번장 문구 0건 ·
상단 집계(오늘 출고 N건·OOO원 / 전체 지시서 N건·OOO원 — 서리당근 자기 지시서만 · KST 오늘 MM/DD) · 날짜별 묶음(9가지 날짜 표기 한 키, 같은 날짜 중복 0) ·
📊 매출확인(전체·날마다 매출·기간조회 즉시 합계·사진) · ✏️ 수정(지시서 · 2번 탭 상품) · 🗑️ 삭제 → ↩️ 복구(지시서 · 2번 탭 상품) · 1번 탭 ↩️ 사진 복구 ·
일괄 출고완료 → 완료 매출 이력(`done`) 저장 → ↩️ 복구 · 예전 한 장 기록(src) 호환 · 한·태·영 · 320px 넘침 0 · 콘솔·페이지 에러 0 ·
localStorage 전부 `skpw_*` · Firestore 요청이 `shops/seori-karrot` 만(드림 경로 0건) · 쓰기 차단 · 데이터 무변경.

스크린샷: `_test/shots_v4/seori_v4_01_make_ko.png` ~ `seori_v4_06_list_320.png` + `seori_v4_03_sales_modal_ko.png` · `seori_v4_07_share_undo_ko.png`, 라이브는 `_test/shots_v4/live_seori_v4_*.png`.

## 변경 이력

- **v4 (2026-12-18)** — `드림 당근셀러` v6 코드베이스로 재빌드: 상단 집계(오늘 출고·전체 지시서 — 서리당근 자기 지시서만, KST 오늘 MM/DD) · 날짜(MM/DD)별 묶음(중복 0) · 카드 `✏️ 수정`/`🗑️ 삭제`/`↩️ 복구` · 📊 매출확인(날마다·기간조회) · 2번 탭 `✏️ 수정`/`🗑`→`↩️ 복구` · 1번 탭 `↩️ 사진 복구` · 큼직한 UI. 로컬 검증 81개 통과 · `sw` 캐시 **seori-karrot-v4**.
- **v3 (2026-12-17)** — `드림 당근셀러` v5 코드베이스로 **완전 재구축**. 4탭(번장 관리 포함) → **3탭**(촬영·분할 / 상품 다운 / 당근 출고), 번장 기능 0%.
  3번 탭은 드림 당근셀러 v3 그대로 — 2칸 전환 바 · 사진 2장(순서 무관, img·img2) · 심플 카드 · 체크 일괄 출고완료 · ↩️ 복구 · 매출 화면.
  서리 에메랄드 테마 · 품번 `SR-` · 매장 비밀번호 1515 유지 · `sw` 캐시 `seori-karrot-v3`.
- v2 (2026-12-17) — dream-karrot v32 기반 4탭 · 지시서 맨 위 `＋ 판매완료 등록` 버튼.
- v1 (2026-12-17) — dream-karrot v30 기반 최초 구축.
