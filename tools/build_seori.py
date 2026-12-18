#!/usr/bin/env python3
"""🥕 서리당근(seori-karrot) — `드림 당근셀러`(dream-karrot-only) v6 코드베이스로 재구축.

`work/dream-karrot-only-pwa/index.html`(3탭 · 번장 0% · 당근 출고 v4)을 그대로 읽어
  · 이름·테마를 서리 에메랄드로
  · Firestore 경로 `shops/dream-karrot-only` → `shops/seori-karrot`
  · localStorage·IndexedDB 접두사 `dkonly_` → `skpw_`
  · 품번 `A001` → `SR-001`
  · 매장 비밀번호 잠금(초기 1515) 다시 붙이기
만 해서 `work/seori-karrot-pwa/index.html` 로 쓴다. 원본은 읽기만 한다.

실행:
  python3 work/seori-karrot-pwa/tools/build_seori.py
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "index.html"          # work/seori-karrot-pwa/index.html
SRC = HERE.parent.parent / "dream-karrot-only-pwa" / "index.html"

s = SRC.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, "replace count %d != %d for %r" % (n, count, old[:80])
    s = s.replace(old, new)


# ───────────────────────── 1. 이름 · 설명 ─────────────────────────
rep("# 🥕 드림 당근셀러 (dream-karrot-only)", "# 🥕 서리당근 (seori-karrot)", 0) if False else None
rep("🥕 드림 당근셀러", "🥕 서리당근", s.count("🥕 드림 당근셀러"))
rep("드림 당근셀러", "서리당근", s.count("드림 당근셀러"))
rep('content="위탁 판매자 전용 당근 앱 — 사진 분할 · 상품 다운 · 당근 출고지시서와 매출"',
    'content="서리놀이터 당근 앱 — 사진 분할 · 상품 다운 · 당근 출고지시서와 매출"')
rep("     ═══════════════════════════════════════════════════════════════════════════ -->",
    "     ═══════════════════════════════════════════════════════════════════════════ -->")

# ───────────────────────── 2. Firestore 경로 · 저장 키 ─────────────────────────
s = s.replace("dream-karrot-only", "seori-karrot")
rep("var SHOP = 'seori-karrot';   /* Firestore: shops/seori-karrot/** — 기존 매장 경로 shops/dream/** 와 100% 분리 */",
    "var SHOP = 'seori-karrot';   /* Firestore: shops/seori-karrot/** — 드림 앱 경로와 100% 분리 */")
s = s.replace("dkonly_", "skpw_")

# ───────────────────────── 3. 품번 SR- ─────────────────────────
s = s.replace("A001", "SR-001")
s = s.replace("A013", "SR-101")      # 만들기 화면 placeholder · AI 프롬프트 예시

# ───────────────────────── 3b. 3번 탭 기본 화면 = 지시서 목록 (서리당근 v5) ─────────────────────────
# 드림 당근셀러 v7과 같은 동작 — 주석의 버전 이름만 서리당근 기준으로
rep("       v7 — 3번 탭에 들어가면", "       v5 — 3번 탭에 들어가면")
rep("        /* v7 — 예전 버전이 sub:'make'로 저장해 둔 폰도", "        /* v5 — 예전 버전이 sub:'make'로 저장해 둔 폰도")

# ───────────────────────── 4. 서리 에메랄드 테마 ─────────────────────────
rep("""  :root{
    --bg:#FBF7F0; --card:#ffffff; --soft:#F1ECE2; --input:#FAF7F1;
    --line:#E5DFD2; --line2:#CEC5B3;
    --text:#1A1D1B; --sub:#5F6B63; --dim:#8E988F;
    --accent:#FF6F0F; --accent-ink:#ffffff; --accent-soft:rgba(255,111,15,.12);
    --green:#146C43; --green-soft:rgba(20,108,67,.12);
    --red:#C92A2A; --red-soft:rgba(201,42,42,.10);
    --amber:#B45309; --amber-soft:rgba(180,83,9,.11);
    --amber2:#a16207;
    --g:#0F5132; --g2:#146C43; --g3:#1B7A40; --g-soft:#E8F3EC; --g-line:#BFDCCB; --g-tint:#F2F8F4;
    --o:#FF6F0F; --o-d:#E85D04; --o-soft:#FFF1E6; --o-line:#FFD3B3; --o-tint:#FFF8F2;
    --ink:#1A1D1B; --ink2:#3D4440; --mut:#98A19B;
  }""",
"""  :root{
    --bg:#F3F8F5; --card:#ffffff; --soft:#E6EFEA; --input:#F9FCFA;
    --line:#D9E6E0; --line2:#BFD3CA;
    --text:#12211C; --sub:#5B6B64; --dim:#8A9A93;
    --accent:#0E7A63; --accent-ink:#ffffff; --accent-soft:rgba(14,122,99,.12);
    --green:#0E7A63; --green-soft:rgba(14,122,99,.12);
    --red:#C92A2A; --red-soft:rgba(201,42,42,.10);
    --amber:#B45309; --amber-soft:rgba(180,83,9,.11);
    --amber2:#a16207;
    --g:#0B5B4A; --g2:#0E7A63; --g3:#12A183; --g-soft:#E7F6F1; --g-line:#A6DECB; --g-tint:#EFF9F5;
    --o:#0E7A63; --o-d:#0B5B4A; --o-soft:#E7F6F1; --o-line:#A6DECB; --o-tint:#EFF9F5;
    --sk:#0E7A63; --sk2:#12A183; --sk-frost:#A8EFD9; --sk-ink:#ffffff;
    --ink:#12211C; --ink2:#3A4A44; --mut:#8A9A93;
  }""")

rep("""      --bg:#101613; --card:#18201C; --soft:#222C27; --input:#131A17;
      --line:#2C3833; --line2:#40514A;
      --text:#F2F6F3; --sub:#A9B7AF; --dim:#7C8B82;
      --accent:#FF8A3D; --accent-ink:#1A0D02; --accent-soft:rgba(255,138,61,.16);
      --green:#4ADE80; --green-soft:rgba(74,222,128,.14);
      --red:#F87171; --red-soft:rgba(248,113,113,.14);
      --amber:#F0B25A; --amber-soft:rgba(240,178,90,.15);
      --amber2:#eab308;
      --g:#4ADE80; --g2:#146C43; --g3:#1B7A40; --g-soft:rgba(74,222,128,.14); --g-line:#2F6B4B; --g-tint:rgba(74,222,128,.08);
      --o:#FF8A3D; --o-d:#FFA65C; --o-soft:rgba(255,138,61,.14); --o-line:#6B4326; --o-tint:rgba(255,138,61,.08);
      --ink:#F2F6F3; --ink2:#D2DDD6; --mut:#7C8B82;""",
"""      --bg:#0E1513; --card:#16201D; --soft:#1E2A26; --input:#121A17;
      --line:#2A3733; --line2:#3E504A;
      --text:#F1F7F4; --sub:#A7B8B0; --dim:#7C8B84;
      --accent:#14B08F; --accent-ink:#04211A; --accent-soft:rgba(20,176,143,.16);
      --green:#4ADE80; --green-soft:rgba(74,222,128,.14);
      --red:#F87171; --red-soft:rgba(248,113,113,.14);
      --amber:#F0B25A; --amber-soft:rgba(240,178,90,.15);
      --amber2:#eab308;
      --g:#7FE3C6; --g2:#12A183; --g3:#14B08F; --g-soft:rgba(20,176,143,.16); --g-line:#2C6B5E; --g-tint:rgba(20,176,143,.10);
      --o:#7FE3C6; --o-d:#A8EFD9; --o-soft:rgba(20,176,143,.16); --o-line:#2C6B5E; --o-tint:rgba(20,176,143,.10);
      --sk:#7FE3C6; --sk2:#12A183; --sk-frost:#A8EFD9; --ink:#F1F7F4; --ink2:#D0DED8; --mut:#7C8B84;""")

# 헤더 · 로고 · 탭 · 큰 버튼 색
rep(".top{background:linear-gradient(135deg,#146C43 0%,#0F5132 100%);border-bottom:1px solid rgba(255,255,255,.10);color:#fff;box-shadow:0 8px 20px -16px rgba(15,81,50,.9)}",
    ".top{background:linear-gradient(135deg,#12A183 0%,#0B5B4A 100%);border-bottom:1px solid rgba(255,255,255,.14);color:#fff;box-shadow:0 10px 24px -18px rgba(11,91,74,.95)}")
rep(".top .logo{width:34px;height:34px;flex:none;border-radius:11px;background:linear-gradient(150deg,#FF8A33,#FF6F0F);display:grid;place-items:center;font-size:19px;line-height:1;box-shadow:0 6px 14px -8px rgba(0,0,0,.55),inset 0 0 0 1.5px rgba(255,255,255,.28)}",
    ".top .logo{width:34px;height:34px;flex:none;border-radius:11px;background:linear-gradient(150deg,#FFFFFF,#CFF6E8);display:grid;place-items:center;font-size:19px;line-height:1;box-shadow:0 6px 14px -8px rgba(0,0,0,.45),inset 0 0 0 1.5px rgba(255,255,255,.65)}")
rep(".top .brand h1 em{color:#FFD0A8;font-style:normal}", ".top .brand h1 em{color:#A8EFD9;font-style:normal}")
rep(".top .langbar button.on{background:#fff;color:#0F5132;box-shadow:0 2px 6px rgba(0,0,0,.18)}",
    ".top .langbar button.on{background:#fff;color:#0B5B4A;box-shadow:0 2px 6px rgba(0,0,0,.18)}")
rep("  .tabs button.on{color:#0F5132;background:var(--g-soft)}", "  .tabs button.on{color:#0B5B4A;background:var(--g-soft)}")
rep("    .top .langbar button.on{color:#0F5132}", "    .top .langbar button.on{color:#0B5B4A}")
rep(".capgo{background:linear-gradient(155deg,#1B7A40,#0F5132) !important;color:#fff !important;border-color:transparent !important;box-shadow:0 10px 20px -14px rgba(15,81,50,.9)}",
    ".capgo{background:linear-gradient(155deg,#12A183,#0B5B4A) !important;color:#fff !important;border-color:transparent !important;box-shadow:0 10px 20px -14px rgba(11,91,74,.95)}")
rep(".shact2 .sact.save{border-color:transparent;background:linear-gradient(155deg,#1B7A40,#0F5132);color:#fff}",
    ".shact2 .sact.save{border-color:transparent;background:linear-gradient(155deg,#12A183,#0B5B4A);color:#fff}")
rep(".dks-t2.on{border-color:transparent;background:linear-gradient(155deg,#FF8235,#FF6F0F);color:#fff;box-shadow:0 12px 22px -18px rgba(255,111,15,.95)}",
    ".dks-t2.on{border-color:transparent;background:linear-gradient(155deg,#12A183,#0B5B4A);color:#fff;box-shadow:0 12px 22px -18px rgba(11,91,74,.95)}")
rep(".dks-t2.on .n{color:#FFE6D2}", ".dks-t2.on .n{color:#CFF6E8}")
rep(".dks-cta{width:100%;height:60px;border:0;border-radius:16px;background:linear-gradient(155deg,#FF8235,#FF6F0F);color:#fff;font-size:18px;font-weight:900;letter-spacing:-.3px;box-shadow:0 14px 24px -16px rgba(255,111,15,.95);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 10px}",
    ".dks-cta{width:100%;height:60px;border:0;border-radius:16px;background:linear-gradient(155deg,#12A183,#0B5B4A);color:#fff;font-size:18px;font-weight:900;letter-spacing:-.3px;box-shadow:0 14px 24px -16px rgba(11,91,74,.95);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 10px}")
rep(".dks-bk-done{height:54px;border:0;border-radius:14px;background:linear-gradient(155deg,#1FA152,#16803C);color:#fff;font-size:16px;font-weight:900;letter-spacing:-.3px;box-shadow:0 12px 22px -18px rgba(22,128,60,.95);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 6px}",
    ".dks-bk-done{height:54px;border:0;border-radius:14px;background:linear-gradient(155deg,#12A183,#0B5B4A);color:#fff;font-size:16px;font-weight:900;letter-spacing:-.3px;box-shadow:0 12px 22px -18px rgba(11,91,74,.95);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 6px}")
s = s.replace("#16803C", "#0E7A63").replace("#1B7A40", "#0B5B4A").replace("#1FA152", "#12A183")
rep('<meta name="theme-color" content="#0F5132" />', '<meta name="theme-color" content="#0E7A63" />')

# ───────────────────────── 5. 매장 비밀번호 잠금 (초기 1515) ─────────────────────────
GATE_HTML = """<body>

<!-- ══════════════ 🔒 매장 비밀번호 (처음 1515 · 서리놀이터 직원과 함께 쓰는 잠금) ══════════════ -->
<div class="gate" id="gate" hidden>
  <div class="gate-in">
    <div class="gate-logo">🥕</div>
    <h2>🥕 서리당근</h2>
    <p id="gateMsg">매장 비밀번호를 눌러 주세요</p>
    <input id="gatePin" class="gate-pin" type="tel" inputmode="numeric" autocomplete="off" maxlength="6"
           aria-label="매장 비밀번호" placeholder="••••" />
    <button type="button" class="gate-go" id="gateGo">열기</button>
    <p class="gate-hint gate-def" id="gateDef" hidden>처음 여는 폰이면 초기 비밀번호 <b>1515</b> · 매장에서 바꾸면 새 번호로 열어요</p>
    <p class="gate-hint">한 번 넣으면 이 폰은 기억해요 · 매장 직원과 실시간으로 같이 써요</p>
  </div>
</div>
"""
rep("<body>\n", GATE_HTML)

GATE_CSS = """
  /* ── 🔒 매장 비밀번호 잠금 (서리당근) ── */
  .gate{position:fixed;inset:0;z-index:92;background:var(--bg);display:flex;align-items:center;justify-content:center;padding:26px}
  .gate[hidden]{display:none}
  .gate-in{width:100%;max-width:330px;text-align:center}
  .gate-logo{font-size:46px;line-height:1}
  .gate h2{margin:8px 0 4px;font-size:19px;letter-spacing:-.3px;color:var(--text)}
  .gate p{margin:0 0 14px;color:var(--sub);font-size:13px;line-height:1.5}
  .gate-pin{width:100%;text-align:center;letter-spacing:.42em;text-indent:.42em;font-size:27px;font-weight:800;padding:12px;border-radius:14px;border:1.5px solid var(--line2);background:var(--card);color:var(--text)}
  .gate-go{margin-top:12px;width:100%;padding:14px;border:0;border-radius:14px;background:linear-gradient(155deg,#12A183,#0B5B4A);color:#fff;font-weight:800;font-size:16px}
  .gate-go[disabled]{opacity:.55}
  .gate-hint{margin-top:14px !important;font-size:11.5px !important;color:var(--dim) !important}
  .gate-def{color:var(--g) !important;font-weight:800}
  @media (prefers-color-scheme: dark){ .gate-def{color:var(--g) !important} }
</style>"""
rep("</style>\n<div id=\"a2hs\"", GATE_CSS + "\n<div id=\"a2hs\"")

# 더보기 시트에 '매장 비밀번호 바꾸기'
rep("""    <button type="button" class="mbtn danger" id="btnWipe">""",
"""    <button type="button" class="mbtn" id="btnPin">
      <span class="mi">🔒</span>
      <span class="mt">매장 비밀번호 바꾸기<small>지금 비밀번호 → 새 4~6자리 (서리놀이터)</small></span>
    </button>

    <button type="button" class="mbtn danger" id="btnWipe">""")

GATE_JS = """  /* ══════════════════ 🔒 매장 비밀번호 (서리당근 · 처음 1515) ══════════════════ */
  var LS_PIN = 'skpw_pin_v1';
  var DEF_PIN = '1515';
  function readPin() { try { return localStorage.getItem(LS_PIN) || ''; } catch (e) { return ''; } }
  function writePin(h) { try { if (h) localStorage.setItem(LS_PIN, h); else localStorage.removeItem(LS_PIN); } catch (e) {} }
  function pinHash(pin) {
    var t = 'skpw:' + String(pin || '');
    if (window.crypto && crypto.subtle && window.TextEncoder) {
      try {
        return crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)).then(function (buf) {
          return Array.prototype.map.call(new Uint8Array(buf), function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
        });
      } catch (e) {}
    }
    var h1 = 0x811c9dc5, h2 = 0;
    for (var i = 0; i < t.length; i++) { h1 = (h1 ^ t.charCodeAt(i)) * 16777619 >>> 0; h2 = (h2 * 31 + t.charCodeAt(i)) >>> 0; }
    return Promise.resolve('f' + h1.toString(16) + h2.toString(16));
  }
  function confDoc() { return sync.fs.doc(sync.db, 'shops', SHOP, 'config', 'main'); }
  function pinFromConf() {
    if (!sync.fs) return Promise.resolve('');
    try {
      return sync.fs.getDoc(confDoc()).then(function (snap) {
        return (snap && snap.exists && snap.exists()) ? ((snap.data() || {}).pinHash || '') : '';
      }, function () { return ''; });
    } catch (e) { return Promise.resolve(''); }
  }
  function gateShow(msg) {
    var g = $('gate');
    if (!g) return;
    g.hidden = false;
    if ($('gateMsg')) $('gateMsg').textContent = T(msg || '매장 비밀번호를 눌러 주세요');
    if ($('gatePin')) $('gatePin').value = '';
    if ($('gateGo')) $('gateGo').disabled = false;
    if ($('gateDef')) $('gateDef').hidden = false;
    document.body.classList.add('lock');
    setTimeout(function () { try { $('gatePin').focus(); } catch (e) {} }, 260);
  }
  function gateHide() {
    var g = $('gate');
    if (g) g.hidden = true;
    syncLock();
  }
  function unlockWithPin(pin) {
    pin = String(pin || '').replace(/[^0-9]/g, '');
    if (pin.length < 4) { if ($('gateMsg')) $('gateMsg').textContent = T('숫자 4자리를 눌러 주세요'); return Promise.resolve(false); }
    if ($('gateGo')) $('gateGo').disabled = true;
    if ($('gateMsg')) $('gateMsg').textContent = T('확인 중…');
    return pinHash(pin).then(function (h) {
      return startSync().then(function (st) {
        if (st !== 'live') {                       /* 인터넷이 없으면 이 폰에 기억된 비밀번호로만 */
          if (readPin() && readPin() === h) { writePin(h); gateHide(); return true; }
          if (!readPin() && $('gateGo')) { $('gateGo').disabled = false; }
          if ($('gateMsg')) $('gateMsg').textContent = T('인터넷이 없어 이 폰에만 저장해요');
          return false;
        }
        return pinFromConf().then(function (cur) {
          if ($('gateGo')) $('gateGo').disabled = false;
          if (cur) {
            if (cur === h) { writePin(h); gateHide(); toast('매장 공용 저장소에 연결됐어요'); return true; }
            gateShow('비밀번호가 맞지 않아요');
            return false;
          }
          /* 아직 매장 비밀번호를 안 정한 매장 — 처음 1515 만 받고 그 값을 매장 비밀번호로 저장 */
          return pinHash(DEF_PIN).then(function (dh) {
            if (h !== dh) { gateShow('비밀번호가 맞지 않아요'); return false; }
            writePin(dh);
            try {
              sync.fs.setDoc(confDoc(), { pinHash: dh, updatedAt: Date.now(), by: sync.uid }, { merge: true }).catch(function () {});
            } catch (e) {}
            gateHide();
            toast('매장 공용 저장소에 연결됐어요');
            return true;
          });
        });
      });
    }, function () { if ($('gateGo')) $('gateGo').disabled = false; });
  }
  function changePin() {
    if (sync.mode !== 'live' || !sync.fs) { toast('공용 저장소에 연결된 뒤에 바꿀 수 있어요'); return; }
    var cur = window.prompt(T('지금 매장 비밀번호'), '');
    if (cur === null) return;
    pinHash(cur).then(function (h) {
      if (h !== readPin()) { toast('지금 비밀번호가 맞지 않아요'); return; }
      var nx = window.prompt(T('새 매장 비밀번호 (숫자 4~6자리)'), '');
      if (nx === null) return;
      nx = String(nx).replace(/[^0-9]/g, '');
      if (nx.length < 4 || nx.length > 6) { toast('숫자 4~6자리로 정해 주세요'); return; }
      return pinHash(nx).then(function (nh) {
        return sync.fs.setDoc(confDoc(), { pinHash: nh, updatedAt: Date.now(), by: sync.uid }, { merge: true }).then(function () {
          writePin(nh);
          toast('매장 비밀번호를 바꿨어요 · 직원 폰에는 새 비밀번호를 알려 주세요');
        });
      });
    }).catch(function () { toast('바꾸지 못했어요'); });
  }
  function bootSync() {
    if (!readPin()) { gateShow('매장 비밀번호를 눌러 주세요'); return; }
    startSync().then(function (st) {
      if (st !== 'live') return;
      pinFromConf().then(function (h) {
        if (!h || h === readPin()) { gateHide(); return; }
        writePin('');
        gateShow('비밀번호가 바뀌었어요 · 새 비밀번호를 눌러 주세요');
      });
    });
  }
"""
rep("  function bootSync() { startSync(); }\n", GATE_JS)

rep("""  function syncLock() {
    var on = !!document.querySelector('.sheet.on') || !!document.querySelector('.zoom.on');""",
"""  function syncLock() {
    var on = !!document.querySelector('.sheet.on') || !!document.querySelector('.zoom.on') || !!($('gate') && !$('gate').hidden);""")

# 게이트 버튼 연결
rep("""    Array.prototype.forEach.call(document.querySelectorAll('[data-close]'), function (b) {""",
"""    if ($('gateGo')) $('gateGo').addEventListener('click', function () { unlockWithPin($('gatePin') ? $('gatePin').value : ''); });
    if ($('gatePin')) $('gatePin').addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); unlockWithPin(this.value); }
    });
    if ($('btnPin')) $('btnPin').addEventListener('click', changePin);

    Array.prototype.forEach.call(document.querySelectorAll('[data-close]'), function (b) {""")

# ───────────────────────── 6. 검사 ─────────────────────────
for w in ("번장", "번개장터", "번개", "bun" + "jang", "피클"):
    assert w not in s, "금지 문구 남음: " + w
assert "dream-karrot-only" not in s, "드림 경로 남음"
assert "dkonly_" not in s, "드림 저장 키 남음"
assert "shops/seori-karrot" in s and "var SHOP = 'seori-karrot'" in s
assert "SR-001" in s and s.count("A001") == 0 and s.count("A013") == 0
assert "id=\"gate\"" in s and "DEF_PIN = '1515'" in s

OUT.write_text(s, encoding="utf-8")
print("wrote", OUT, len(s), "chars")
