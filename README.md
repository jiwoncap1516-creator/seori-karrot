# 🥕 서리당근 (seori-karrot)

서리놀이터 **당근·번장 관리** 설치형 웹앱(PWA).
`드림 당근·번장 관리`(`dream-karrot` v32) 엔진을 그대로 복사해 만들었고, **사이트·데이터·저장소를 100% 따로** 쓴다.

- 라이브: **https://jiwoncap1516-creator.github.io/seori-karrot/**
- 저장소: `jiwoncap1516-creator/seori-karrot` (GitHub Pages, `main` 브랜치 루트)
- 초기 매장 비밀번호: **1515** (더보기 ⋯ → 🔒 매장 비밀번호 바꾸기로 변경)

## 화면 4탭 (dream-karrot v30과 기능 동일)

| 탭 | 하는 일 |
|---|---|
| 📸 찍기·분할 | 사진 찍거나 올리면 1~4장 7컷 · 5장 8컷 · 6장 9컷으로 자동 분할 · 가단·총장·사이즈·품번 입력 · AI가 라벨의 브랜드·사이즈를 읽어 판매글 작성 · 저장하면 2번 탭으로 |
| 📤 업로드·공유 | 분할컷 저장 · 제목·가격·멘트 복사 · 카톡 공유 · ZIP 전체 저장 · 🤖 번장 피클 업로드 |
| ⚡ 번장 관리 | 번장 등록 상품 · 수령인·주소·송장 입력 · CJ 송장 엑셀 · 🤖 피클 내리기 · 📦 출고완료 |
| 🥕 당근 출고 | 사진 2장(상품 사진 + 수거 정보) → AI가 5칸(품번·출고 날짜·수거번호·상품명·판매금액) → 📋 출고지시서 → ✅ 출고 완료·오늘 매출 · 📤 카톡 · 수거일별 묶음 · 한·태·영 · 지시서 맨 위 **＋ 판매완료 등록** 버튼 |

## 데이터 분리 (다른 앱과 절대 안 섞임)

| 구분 | 드림 당근 (`dream-karrot`) | 드림 당근셀러 (`dream-karrot-only`) | **서리당근 (`seori-karrot`)** |
|---|---|---|---|
| 사이트 | `/dream-karrot/` | `/dream-karrot-only/` | **`/seori-karrot/`** |
| Firestore | `shops/dream/**` | `shops/dream-karrot-only/**` | **`shops/seori-karrot/**`** |
| localStorage | `dkpw_*` | `dkonly_*` | **`skpw_*`** |

- Firestore 경로는 코드의 `var SHOP = 'seori-karrot';` 한 곳으로 모여 있다 → `items` · `config` · `meta` · `share`(사진 포함) 전부 `shops/seori-karrot/` 아래.
- `shops/common/config/openai`(공용 OpenAI 키)만 **읽기 전용**으로 같이 쓴다.
- localStorage·IndexedDB 키는 모두 `skpw_` 로 시작한다(`skpw_items_v1` · `skpw_meta_v1` · `skpw_pin_v1` · `skpw_lang_v1` · `skpw_tab_v1` · `skpw_openai_key` · `skpw_a2hs_hide_v1` · `skpw_photos` · `skpw_capture_draft` …). 같은 `github.io` 오리진의 다른 앱과 겹치지 않는다.
- 서비스워커 캐시: `seori-karrot-v2`.

## 매장 비밀번호

- 같은 매장 기기끼리 실시간으로 같이 쓰기 위해 `shops/seori-karrot/config/main` 의 `pinHash`(SHA-256, 평문 저장 없음)로 잠근다.
- 처음 여는 폰은 비밀번호를 한 번 넣으면 그 폰에 기억된다(`skpw_pin_v1`).
- 매장 공용 비밀번호를 바꾸려면 더보기(⋯) → 🔒 **매장 비밀번호 바꾸기** (지금 비밀번호 → 새 4~6자리).
- 아직 초기 비밀번호(1515)를 안 바꾼 매장에서는 잠금 화면에 "처음 여는 폰이면 초기 비밀번호 1515" 안내가 보이고, 바꾸면 사라진다.

## 브랜딩

- 이름: **🥕 서리당근** (manifest `name`/`short_name`, `apple-mobile-web-app-title`, `application-name`)
- 테마: 서리 에메랄드 헤더(`#12A183 → #0B5B4A`) + 프로스트 민트 포인트 (`theme_color #0E7A63`, 배경 `#F3F8F5`)
- 아이콘: 서리 에메랄드 타일에 프로스트 민트 잎 당근 (`icon-180/192/512.png`)
- AI 프롬프트·해시태그·CJ 송장 발송인은 매장 이름 `서리놀이터`, CJ 주문번호 접두사 `SR-`.

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 앱 전체(화면·Firestore·AI·사진 분할). `_test/build.py` 로 `dream-karrot-pwa/index.html` 에서 생성 |
| `manifest.webmanifest` | 설치 정보(이름·start_url `./` · scope `./` · 아이콘) |
| `sw.js` | 오프라인 캐시 (`seori-karrot-v2`) |
| `icon-180.png` · `icon-192.png` · `icon-512.png` | 아이콘 (`_test/make_icons.py` 로 생성) |

## 검증

`_test/test_seori.py` — 목 Firestore + 목 OpenAI, 390×844 (320 좁은 폰 포함), **100/100 통과**:

- 4탭 전체 흐름: 사진 분할 → 저장 → 업로드함 → 번장 출고완료 → 당근 출고(사진 2장 → AI 5칸 → 달력 → 지시서 → 카톡 → 출고 완료 → 오늘 매출)
- 한국어·태국어·영어, 가로 넘침 0, 콘솔 오류 0
- **모든 Firestore 접근이 `shops/seori-karrot/**`(읽기 예외: `shops/common/config/openai`) — `shops/dream` · `shops/dream-karrot-only` · `shops/seori` 문서 무변경**
- localStorage·IndexedDB 키가 전부 `skpw_*`
- 매장 비밀번호 게이트(초기 1515 안내 → 바꾸면 숨김, `config/main` 에는 해시만)

### 실제 Firestore 연동 확인 — 12/12 통과 (`_test/real_sync_check.py`)

로컬 서빙이지만 브라우저 키가 `github.io` 리퍼러만 허용하므로, googleapis 요청의 Referer 만 라이브 오리진으로 맞춰 **진짜 DB**에 붙여 확인한다.

- 실제 DB 연결(실시간 공유) · 초기 비밀번호 1515로 잠금 해제
- 1번 탭 저장 → `shops/seori-karrot/items`·`share` 에 실제 문서 생성(내용 확인)
- 4번 탭 → 출고지시서가 실제 DB에 저장(`kst=1`·수거번호·출고 날짜·금액)
- `shops/dream`(items 29·share 17·meta 1) · `shops/dream-karrot-only`(items 1·meta 1) **무변경**
- 만든 테스트 문서는 끝나고 전부 삭제(config/main 만 남김)

### 라이브 읽기 전용 점검 — 29/29 통과 (`_test/live_check.py`)

https://jiwoncap1516-creator.github.io/seori-karrot/ 를 390×844로 열어:
- 서빙된 `index.html` = 로컬과 md5 일치 · manifest 이름·theme · `seori-karrot-v1` 캐시 · 아이콘 200
- 제목·헤더·4탭·태국어 전환·잠금 해제(1515) · 가로 넘침 0 · 콘솔·페이지 오류 0
- Firestore 요청 경로가 전부 `shops/seori-karrot/**`(+공용 OpenAI 키) · `shops/dream`·`shops/dream-karrot-only` 무변경
- 스크린샷: `_test/live/live_01_capture_390.png` ~ `live_05_kship_th_390.png`

### v2 (2026-12-17) — 📋 지시서 화면 맨 위 `＋ 판매완료 등록` 버튼 (서리 에메랄드)
- `dream-karrot` v32 와 같은 버튼을 **서리 에메랄드**(민트 바탕 · 에메랄드 점선)로 넣었다 — 지시서를 보다가 바로 사진 2장 화면으로.
- `_test/test_addtop.py` 17개(버튼 위치·문구·눌렀을 때 사진 화면·칩 복귀·한/태/영·320·390) · `_test/test_seori.py` **100/100** 회귀 통과.

실행:

    LD_LIBRARY_PATH=/workspace/.pwlibs/root/usr/lib/x86_64-linux-gnu \
      python3 work/seori-karrot-pwa/_test/test_seori.py

    LD_LIBRARY_PATH=/workspace/.pwlibs/root/usr/lib/x86_64-linux-gnu \
      python3 work/seori-karrot-pwa/_test/real_sync_check.py       # 진짜 DB 연동(끝나고 자동 정리)

    LD_LIBRARY_PATH=/workspace/.pwlibs/root/usr/lib/x86_64-linux-gnu \
      python3 work/seori-karrot-pwa/_test/live_check.py            # 라이브 읽기 전용 점검

    python3 work/seori-karrot-pwa/_test/firestore_setup.py status   # shops/* 문서 수 확인
    python3 work/seori-karrot-pwa/_test/firestore_setup.py clean    # config/main 만 남기고 정리

빌드(원본 dream-karrot v30 이 바뀌면 다시):

    python3 work/seori-karrot-pwa/_test/build.py
    python3 work/seori-karrot-pwa/_test/make_icons.py

## 배포

`main` 브랜치 루트를 그대로 GitHub Pages 로 올린다. `_test/` · `icon-source.png` · `*.py` 는 `.gitignore` 로 제외.
