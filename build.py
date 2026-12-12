#!/usr/bin/env python3
"""모션딕(MotionDict) 빌드 스크립트.

effects.json을 읽어 index.html(데모 페이지)을 생성합니다.
효과를 추가하려면 effects.json에 항목을 넣고 이 스크립트를 실행하세요.
데모는 전부 자체 CSS/JS 구현입니다 (외부 코드 복사 없음).
"""
import json, pathlib

BASE = pathlib.Path(__file__).parent
OUT = BASE / "index.html"

# 효과 데이터는 effects.json에서 불러옵니다. 기여 방법은 CONTRIBUTING.md 참고.
_DATA = json.loads((BASE / "effects.json").read_text(encoding="utf-8"))
CATS = _DATA["categories"]
FX = [(e["id"], e["category"], e["name_ko"], e["term_en"], e["when_ko"], e["demo"], e["prompt_ko"], e["pairs"]) for e in _DATA["effects"]]
BYID = {f[0]: f for f in FX}
PROMPT_EN = {e["id"]: e["prompt_en"] for e in _DATA["effects"]}
IMG_TIPS = {e["id"]: e["image_tip_ko"] for e in _DATA["effects"]}
IMG_MOTION = {e["id"]: e["image_motion_ko"] for e in _DATA["effects"]}
IMG_MOTION_EN = {e["id"]: e.get("image_motion_en", "") for e in _DATA["effects"]}
SCENARIOS = _DATA.get("scenarios", [])
META = {e["id"]: (e.get("scenarios", []), e.get("industries", [])) for e in _DATA["effects"]}

def demo_html(kind, fid):
    # 효과 전용 데모를 먼저 확인한다 (종류 기본값보다 우선)
    if fid == "letters": return '<p class="demo-text letters-demo">예약은 여기서</p>'
    if fid == "word-swap": return '<p class="demo-text">오늘은 <span class="wswap"><span class="wswap-in"><i>미용</i><i>네일</i><i>케어</i><i>미용</i></span></span> 하는 날</p>'
    if fid == "letter-decode": return '<p class="demo-text decode-demo" data-text="예약 오픈">예약 오픈</p>'
    if fid == "marquee": return '<div class="marquee"><div class="marquee-in"><span>예약제 운영 · 1:1 전담 · 당일 예약 가능 · 주차 안내 · </span><span>예약제 운영 · 1:1 전담 · 당일 예약 가능 · 주차 안내 · </span></div></div>'
    if fid == "reading-sweep": return '<p class="demo-text readingsweep">예약하시면 대기 없이 바로 안내해 드립니다</p>'
    if fid == "line-draw": return '<p class="demo-text lined">첫 방문 혜택<span class="drawline"></span></p>'
    if fid == "underline": return '<p class="demo-text"><a class="ulink" href="#" onclick="return false">가격 안내 보기</a></p>'
    if fid == "wave": return '<p class="demo-text wave-demo">어서 오세요</p>'
    if fid == "typewriter": return '<p class="demo-text type-demo" data-text="예약은 여기서"></p>'
    if fid == "scroll-hint": return '<p class="demo-text scrollhint">아래로<span class="hintarrow">⌄</span></p>'
    if fid == "open-badge": return '<p class="demo-text"><span class="openbadge"><i></i>영업중</span></p>'
    if fid == "menu-indicator": return '<div class="menutabs"><span class="mtab on">커트</span><span class="mtab">펌</span><span class="mtab">염색</span><i class="mtab-bar"></i></div>'
    if fid == "before-after":
        return '<div class="ba-wrap"><div class="ba-after">후</div><div class="ba-before">전</div><input type="range" class="ba-range" min="0" max="100" value="50" aria-label="전후 비교 슬라이더"></div>'
    if fid == "map-pin":
        return '<div class="pinwrap"><div class="pin"></div><div class="pinshadow"></div><span>여기예요</span></div>'
    if fid == "price-stamp":
        return '<div class="stamp">첫 방문 20% 할인</div>'
    if fid == "coupon-tear":
        return '<div class="coupon"><span class="cp-main">첫 방문 쿠폰</span><span class="cp-stub">뜯기</span></div>'
    if fid == "seats-left":
        return '<div class="seats"><span class="seatdots"></span><small class="seatlabel">남은 자리</small></div>'
    if fid == "chat-rise":
        return '<button class="demo-btn chatbtn" type="button">카톡 문의하기</button>'
    if fid == "fly-cart":
        return '<div class="flywrap"><span class="flythumb">상품</span><span class="flycart">장바구니 <b class="cartcount">0</b></span></div>'
    if fid == "skeleton":
        return '<div class="skel"><i></i><i></i><i></i></div>'
    if fid == "accordion":
        return '<div class="acc"><button type="button" class="acc-q">주차 되나요?<span>▾</span></button><div class="acc-a">건물 뒤편에 2시간 무료 주차가 됩니다.</div><button type="button" class="acc-q">예약 없이 가도 되나요?<span>▾</span></button><div class="acc-a">예약하시면 대기 없이 안내해 드립니다.</div></div>'
    if fid == "toast":
        return '<div class="toastdemo">예약이 완료됐어요</div>'
    if fid == "review-stars":
        return '<div class="stars"><span class="starfill"></span><small>후기 평점 4.8</small></div>'
    if fid == "flip":
        return '<div class="flipcard"><div class="flip-in"><div class="flip-f">앞면<br><small>눌러보세요</small></div><div class="flip-b">뒷면<br><small>가격 안내</small></div></div></div>'
    if fid == "unfold-card":
        return '<div class="unfoldrow"><div class="ufcard on">기본</div><div class="ufcard">확장</div><div class="ufcard">프리미엄</div></div>'
    if fid == "sticky-swap":
        return '<div class="swapbox"><div class="swap-a">사진 1</div><div class="swap-b">사진 2</div></div>'
    if fid == "parallax":
        return '<div class="parabox"><div class="para-bg"></div><span>배경은 느리게</span></div>'
    # 종류 기본 데모
    if kind == "btn":
        return '<button class="demo-btn" type="button">예약하기</button>'
    if kind == "num":
        return '<div class="demo-num"><span class="count-num" data-target="128">0</span><small>건의 후기</small></div>'
    if kind == "bar":
        return '<div class="demo-barwrap"><div class="demo-bar"></div><p>읽는 중입니다</p></div>'
    if kind == "text":
        return '<p class="demo-text">예약은 여기서</p>'
    return '<div class="demo-card"><b>첫 방문 혜택</b><span>상담 후 가격 안내</span></div>'


def img_prompt(f):
    fid, cat, name, eng, when, kind, body, pairs = f
    return f"[이미지→영상: {name} ({eng})] 첨부한 이미지를 {IMG_MOTION[fid]} 3초 영상으로 만들어줘. 카메라는 고정하고, 글자와 얼굴은 변형하지 말아줘. 크레딧을 쓰기 전에 모델·길이·해상도를 먼저 알려줘."

def prompt_text(f):
    fid, cat, name, eng, when, kind, body, pairs = f
    return f"[모션: {name} ({eng})] {body} 움직임은 전환 지점에만 쓰고, 본문 읽기를 방해하지 않게 해줘. 모바일에서도 동작하는지 확인해줘."

def prompt_text_en(f):
    fid, cat, name, eng, when, kind, body, pairs = f
    return f"[Motion: {eng}] {PROMPT_EN[fid]} Apply the motion only at transition points so it does not interfere with reading, and make sure it works on mobile too."

def img_prompt_en(f):
    fid, cat, name, eng, when, kind, body, pairs = f
    return f"[Image to video: {eng}] Turn the attached image into a 3-second video where {IMG_MOTION_EN[fid]}. Keep the camera locked and do not distort text or faces. Before spending any credits, tell me the model, duration, and resolution first."

cards = []
for f in FX:
    fid, cat, name, eng, when, kind, body, pairs = f
    pair_chips = "".join(
        f'<button type="button" class="pair-chip" data-pair="{fid}+{p}">{name} + {BYID[p][2]}</button>' for p in pairs)
    sc_list, ind_list = META[fid]
    cards.append(f"""
    <article class="fx-card" data-cat="{cat}" data-id="{fid}" data-scenarios="{','.join(sc_list)}" data-search="{name} {eng} {when} {' '.join(sc_list)} {' '.join(ind_list)}">
      <div class="fx-stage fx-{fid}">{demo_html(kind, fid)}</div>
      <div class="fx-body">
        <div class="fx-title"><h3>{name}</h3><span class="fx-eng">{eng}</span>
        <button type="button" class="fav-btn" data-fav="{fid}" aria-label="{name} 즐겨찾기"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M12 3l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-3-5.4 3 1.1-6L3.2 9.4l6.1-.8z" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button></div>
        <p class="fx-when">{when}</p>
        <p class="fx-meta">상황 {sc_list[0] if sc_list else "-"} · 어울리는 업종 {", ".join(ind_list)}</p>
        <p class="fx-prompt">{prompt_text(f)}</p>
        <div class="fx-img"><b>이미지 적용</b> {IMG_TIPS[fid]}<br><span>움직이는 이미지로 만들려면 아래 버튼으로 영상 프롬프트를 복사하세요.</span></div>
        <div class="fx-actions">
          <button type="button" class="copy-btn" data-copy="{fid}">프롬프트 복사</button>
          <button type="button" class="replay-btn" data-copy-en="{fid}">English</button>
          <button type="button" class="replay-btn" data-replay="{fid}">다시 재생</button><button type="button" class="img-btn" data-imgcopy="{fid}">이미지 움직이기 프롬프트</button>
        </div>
        <div class="fx-pairs"><span>조합 예시</span>{pair_chips}</div>
      </div>
    </article>""")

options = "".join(f'<option value="{f[0]}">{f[2]} ({f[3]})</option>' for f in FX)
cat_btns = "".join(f'<button type="button" class="cat-btn" data-cat="{c}">{c}</button>' for c in CATS)
scen_btns = "".join(f'<button type="button" class="cat-btn scen-btn" data-scen="{s}">{s}</button>' for s in SCENARIOS)

FAQ = [
 ("모션딕은 어떻게 쓰나요?", "위쪽 상황 버튼으로 지금 만드는 화면(첫인상·가격·예약 등)에 맞는 효과를 고르고, 카드에서 움직임을 눈으로 확인한 뒤 프롬프트 복사 버튼을 눌러 AI 코딩 도구나 영상 제작 도구에 붙여넣으면 됩니다. 효과 두 개를 섞고 싶으면 조합 예시를 누르거나 아래 조합 만들기를 쓰세요."),
 ("왜 상황별로 나눴나요?", "움직임 이름만으로는 어디에 써야 할지 알기 어렵기 때문입니다. 이 사전은 사장님 홈페이지 제작 경험을 바탕으로 효과를 첫인상·가격·혜택·예약·문의·후기·신뢰·메뉴·상품·안내·이동 상황으로 나눠, 만드는 화면에 맞는 움직임을 바로 고를 수 있게 했습니다."),
 ("모션을 많이 넣으면 좋은가요?", "아닙니다. 모션은 예약 버튼, 가격 카드, 예약 단계처럼 행동이 일어나는 전환 지점에만 쓰는 것이 좋습니다. 본문 읽기를 방해하는 움직임은 빼고, 검색 노출 구조를 먼저 잡은 뒤 모션을 얹으세요."),
 ("홈페이지 빌더(아임웹 등)에도 쓸 수 있나요?", "프롬프트는 AI 코딩 도구에 붙여넣는 지시문이라, 코드 위젯이나 커스텀 코드를 넣을 수 있는 빌더에서 적용할 수 있습니다. 적용 전에는 시안에서 먼저 검증하고, 모바일에서도 동작하는지 확인하세요."),
 ("이 사전의 효과를 고객 사이트에 써도 되나요?", "네. 이 저장소의 프롬프트와 데모 코드는 MIT 라이선스라 고객 사이트를 포함해 자유롭게 사용할 수 있습니다. 새 효과를 추가하고 싶다면 GitHub 저장소에 PR을 보내주세요."),
]
faq_html = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in FAQ)
faq_ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
    {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}, ensure_ascii=False)

PROMPTS_JSON = json.dumps({f[0]: prompt_text(f) for f in FX}, ensure_ascii=False)
PROMPTS_EN_JSON = json.dumps({f[0]: prompt_text_en(f) for f in FX}, ensure_ascii=False)
IMG_PROMPTS_JSON = json.dumps({f[0]: img_prompt(f) for f in FX}, ensure_ascii=False)
IMG_PROMPTS_EN_JSON = json.dumps({f[0]: img_prompt_en(f) for f in FX}, ensure_ascii=False)
NAMES_JSON = json.dumps({f[0]: f[2] for f in FX}, ensure_ascii=False)

HTML = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>모션딕 (MotionDict) — 사장님 홈페이지 상황별 모션 프롬프트 사전</title>
<meta name="description" content="사장님 홈페이지 상황별로 고르는 모션 효과 {len(FX)}종을 카드에서 바로 재생해 눈으로 고르고, 프롬프트를 복사해 홈페이지 제작과 영상 제작에 바로 쓰는 오픈소스 모션 사전 모션딕(MotionDict)입니다. 첫인상·가격·예약·후기·메뉴·안내 상황별 추천과 조합 예시를 제공합니다.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Motion Prompt Dictionary">
<meta property="og:title" content="모션딕 (MotionDict) — 사장님 홈페이지 상황별 모션 프롬프트 사전">
<meta property="og:description" content="사장님 홈페이지 상황별로 고르는 모션 효과 {len(FX)}종. 눈으로 보고 골라 프롬프트까지 복사하는 오픈소스 사전 모션딕.">
<meta property="og:url" content="https://destinykim.github.io/motion-prompt-dict/">
<link rel="canonical" href="https://destinykim.github.io/motion-prompt-dict/">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<script type="application/ld+json">{faq_ld}</script>
<style>
:root{{--navy:#12284B;--cream:#F7F3EA;--ink:#1B2432;--muted:#5B7186;--line:#DDD6C7;--accent:#C8432B;--white:#fff;--card:#fff}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:Pretendard,-apple-system,"Malgun Gothic",sans-serif;background:var(--cream);color:var(--ink);line-height:1.6}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 20px}}
header.site{{background:var(--navy);color:#fff}}
header.site .wrap{{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-top:16px;padding-bottom:16px;flex-wrap:wrap}}
.logo{{font-weight:800;font-size:18px;color:#fff;text-decoration:none}}
.logo small{{display:block;font-size:11px;font-weight:500;color:#B9C9DE}}
nav.site a{{color:#EAF0F8;text-decoration:none;margin-left:18px;font-size:14px}}
nav.site a:hover{{text-decoration:underline}}
nav.site a.on{{color:#fff;font-weight:700;border-bottom:2px solid var(--accent);padding-bottom:2px}}
.hero{{padding:44px 0 8px}}
.hero .kicker{{display:flex;align-items:center;gap:10px;color:var(--accent);font-weight:700;font-size:13px}}
.hero .kicker::before{{content:"";width:28px;height:2px;background:var(--accent)}}
.hero h1{{font-size:34px;margin:10px 0 8px;line-height:1.3}}
.hero p{{color:var(--muted);max-width:720px;margin:0}}
.toolbar{{position:sticky;top:0;background:var(--cream);padding:16px 0 12px;z-index:5;border-bottom:1px solid var(--line)}}
.toolbar .row{{display:flex;gap:8px;flex-wrap:wrap;align-items:center}}
.search{{flex:1;min-width:200px;padding:11px 14px;border:1px solid var(--line);border-radius:10px;font-size:14px;background:#fff}}
.cat-btn{{border:1px solid var(--line);background:#fff;border-radius:10px;padding:9px 14px;font-size:13px;font-weight:600;cursor:pointer;color:var(--ink)}}
.cat-btn.on{{background:var(--navy);color:#fff;border-color:var(--navy)}}
.count-note{{font-size:12.5px;color:var(--muted);margin-top:8px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:16px;padding:22px 0 8px}}
.fx-card{{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}}
.fx-stage{{height:150px;background:#FBF8F1;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative}}
.fx-body{{padding:16px;display:flex;flex-direction:column;gap:8px;flex:1}}
.fx-title{{display:flex;align-items:center;gap:8px}}
.fx-title h3{{margin:0;font-size:17px}}
.fx-eng{{font-size:12px;color:var(--muted)}}
.fav-btn{{margin-left:auto;border:1px solid var(--line);background:#fff;border-radius:8px;width:30px;height:30px;display:flex;align-items:center;justify-content:center;cursor:pointer;color:var(--muted)}}
.fav-btn.on{{color:var(--accent);border-color:var(--accent)}}
.fav-btn.on svg path{{fill:var(--accent)}}
.fx-when{{margin:0;font-size:13px;color:var(--muted)}}
.fx-meta{{margin:0;font-size:11.5px;color:var(--accent);font-weight:600}}
.fx-prompt{{margin:0;font-size:12.5px;background:#FBF8F1;border:1px solid var(--line);border-radius:10px;padding:10px;line-height:1.55;color:#3A4656}}
.fx-actions{{display:flex;gap:8px;margin-top:auto;flex-wrap:wrap}}
.copy-btn{{flex:1;background:var(--navy);color:#fff;border:0;border-radius:10px;padding:10px;font-weight:700;font-size:13px;cursor:pointer}}
.copy-btn:hover{{background:#1B3A68}}
.replay-btn{{background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 14px;font-size:13px;cursor:pointer}}
.fx-img{{font-size:12px;color:#3A4656;background:#FDF6EE;border:1px solid #EFDCC3;border-radius:10px;padding:9px 10px;line-height:1.55}}
.fx-img span{{color:var(--muted)}}
.img-btn{{background:#fff;border:1px solid #E5C98A;border-radius:10px;padding:10px 12px;font-size:12.5px;cursor:pointer;color:#7A5A20;font-weight:700}}
.fx-pairs{{display:flex;gap:6px;flex-wrap:wrap;align-items:center;font-size:11.5px;color:var(--muted)}}
.pair-chip{{border:1px solid var(--line);background:#fff;border-radius:8px;padding:5px 9px;font-size:11.5px;cursor:pointer;color:var(--ink)}}
.pair-chip:hover{{border-color:var(--accent);color:var(--accent)}}
/* 데모 요소 */
.demo-btn{{background:var(--accent);color:#fff;border:0;border-radius:10px;padding:12px 26px;font-size:15px;font-weight:700;cursor:pointer}}
.demo-card{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px;text-align:center;box-shadow:0 4px 14px rgba(18,40,75,.07)}}
.demo-card b{{display:block;font-size:16px}}
.demo-card span{{font-size:12.5px;color:var(--muted)}}
.demo-text{{font-size:20px;font-weight:700;margin:0;text-align:center}}
.demo-num{{text-align:center}}
.demo-num .count-num{{font-size:36px;font-weight:800;color:var(--navy)}}
.demo-num small{{display:block;color:var(--muted);font-size:12px}}
.demo-barwrap{{width:70%;text-align:center}}
.demo-barwrap p{{font-size:12px;color:var(--muted);margin:8px 0 0}}
.demo-bar{{height:4px;background:var(--accent);border-radius:2px;width:0}}
/* 효과 애니메이션 (루프 재생) */
.fx-fade-in .demo-text{{animation:kFadeIn 2.6s ease infinite}}
@keyframes kFadeIn{{0%{{opacity:0}}35%,80%{{opacity:1}}100%{{opacity:0}}}}
.fx-rise-up .demo-card{{animation:kRise 2.6s ease infinite}}
@keyframes kRise{{0%{{opacity:0;transform:translateY(24px)}}35%,80%{{opacity:1;transform:none}}100%{{opacity:0}}}}
.fx-slide-in .demo-card{{animation:kSlideIn 2.6s ease infinite}}
@keyframes kSlideIn{{0%{{opacity:0;transform:translateX(-40px)}}35%,80%{{opacity:1;transform:none}}100%{{opacity:0}}}}
.fx-scale-in .demo-btn{{animation:kScaleIn 2.6s ease infinite}}
@keyframes kScaleIn{{0%{{opacity:0;transform:scale(.85)}}35%,80%{{opacity:1;transform:scale(1)}}100%{{opacity:0}}}}
.fx-rotate-in .demo-card{{animation:kRotIn 2.6s ease infinite}}
@keyframes kRotIn{{0%{{opacity:0;transform:rotate(-6deg)}}35%,80%{{opacity:1;transform:none}}100%{{opacity:0}}}}
.fx-blur-in .demo-text{{animation:kBlur 2.6s ease infinite}}
@keyframes kBlur{{0%{{opacity:0;filter:blur(8px)}}35%,80%{{opacity:1;filter:none}}100%{{opacity:0}}}}
.letters-demo span{{display:inline-block;animation:kLetter 2.6s ease infinite}}
@keyframes kLetter{{0%{{opacity:0;transform:translateY(10px)}}30%,85%{{opacity:1;transform:none}}100%{{opacity:0}}}}
.lined{{position:relative;display:inline-block}}
.drawline{{position:absolute;left:0;bottom:-6px;height:3px;background:var(--accent);width:100%;transform-origin:left;animation:kLine 2.6s ease infinite}}
@keyframes kLine{{0%{{transform:scaleX(0)}}40%,85%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}
.fx-fade-out .demo-text{{animation:kFadeOut 2.6s ease infinite}}
@keyframes kFadeOut{{0%,25%{{opacity:1}}60%,90%{{opacity:0}}100%{{opacity:1}}}}
.fx-sink-out .demo-card{{animation:kSink 2.6s ease infinite}}
@keyframes kSink{{0%,25%{{opacity:1;transform:none}}60%,90%{{opacity:0;transform:translateY(16px)}}100%{{opacity:1;transform:none}}}}
.fx-scale-out .demo-card{{animation:kScaleOut 2.6s ease infinite}}
@keyframes kScaleOut{{0%,25%{{opacity:1;transform:scale(1)}}60%,90%{{opacity:0;transform:scale(.9)}}100%{{opacity:1;transform:scale(1)}}}}
.fx-slide-out .demo-card{{animation:kSlideOut 2.6s ease infinite}}
@keyframes kSlideOut{{0%,25%{{opacity:1;transform:none}}60%,90%{{opacity:0;transform:translateX(40px)}}100%{{opacity:1;transform:none}}}}
.fx-bounce .demo-btn{{animation:kBounce 2.2s ease infinite}}
@keyframes kBounce{{0%,100%{{transform:none}}20%{{transform:translateY(-8px)}}40%{{transform:none}}55%{{transform:translateY(-4px)}}70%{{transform:none}}}}
.fx-shake .demo-btn{{animation:kShake 2.2s ease infinite}}
@keyframes kShake{{0%,60%,100%{{transform:none}}65%{{transform:translateX(-6px)}}72%{{transform:translateX(6px)}}79%{{transform:translateX(-5px)}}86%{{transform:translateX(5px)}}93%{{transform:none}}}}
.fx-pulse .demo-btn{{animation:kPulse 1.6s ease-in-out infinite}}
@keyframes kPulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.05)}}}}
.fx-shine .demo-card{{position:relative;overflow:hidden}}
.fx-shine .demo-card::after{{content:"";position:absolute;top:0;left:-60%;width:45%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.75),transparent);transform:skewX(-18deg);animation:kShine 2.4s ease infinite}}
@keyframes kShine{{0%{{left:-60%}}55%,100%{{left:130%}}}}
.fx-tilt .demo-card{{transition:transform .35s ease}}
.fx-tilt .demo-card:hover{{transform:perspective(500px) rotateY(-7deg) rotateX(4deg)}}
.wave-demo span{{display:inline-block;animation:kWave 1.6s ease infinite}}
@keyframes kWave{{0%,100%{{transform:none}}50%{{transform:translateY(-6px)}}}}
.fx-reveal .demo-card{{animation:kReveal 3s ease infinite}}
@keyframes kReveal{{0%{{opacity:0;transform:translateY(20px)}}30%,85%{{opacity:1;transform:none}}100%{{opacity:0}}}}
.parabox{{position:relative;width:220px;height:100px;border-radius:12px;overflow:hidden;border:1px solid var(--line);display:flex;align-items:center;justify-content:center}}
.para-bg{{position:absolute;inset:-18px;background:repeating-linear-gradient(45deg,#E9DFC9 0 14px,#F3EBD8 14px 28px);animation:kPara 3.4s ease-in-out infinite alternate}}
.parabox span{{position:relative;background:#fff;padding:4px 10px;border-radius:8px;font-size:12.5px;font-weight:700}}
@keyframes kPara{{from{{transform:translateY(-8px)}}to{{transform:translateY(8px)}}}}
.swapbox{{position:relative;width:200px;height:100px}}
.swapbox div{{position:absolute;inset:0;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:700;border:1px solid var(--line)}}
.swap-a{{background:#EAF0F8;animation:kSwapA 3.4s ease infinite}}
.swap-b{{background:#FBE9E2;animation:kSwapB 3.4s ease infinite}}
@keyframes kSwapA{{0%,40%{{opacity:1}}55%,90%{{opacity:0}}100%{{opacity:1}}}}
@keyframes kSwapB{{0%,40%{{opacity:0}}55%,90%{{opacity:1}}100%{{opacity:0}}}}
.fx-progress .demo-bar{{animation:kProg 3s ease infinite}}
@keyframes kProg{{0%{{width:0}}70%,90%{{width:100%}}100%{{width:0}}}}
.marquee{{overflow:hidden;width:100%}}
.marquee-in{{display:flex;width:max-content;animation:kMarq 9s linear infinite;font-weight:700;font-size:15px;white-space:nowrap}}
.marquee:hover .marquee-in{{animation-play-state:paused}}
@keyframes kMarq{{from{{transform:none}}to{{transform:translateX(-50%)}}}}
.fx-pull-button .demo-btn{{transition:transform .18s ease}}
.fx-press .demo-btn{{transition:transform .12s ease,box-shadow .12s ease;box-shadow:0 4px 0 #9E3220}}
.fx-press .demo-btn:active{{transform:scale(.97);box-shadow:0 1px 0 #9E3220}}
.flipcard{{width:180px;height:100px;perspective:600px}}
.flip-in{{position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .6s ease}}
.flipcard:hover .flip-in,.flipcard:active .flip-in{{transform:rotateY(180deg)}}
.flip-f,.flip-b{{position:absolute;inset:0;backface-visibility:hidden;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700;border:1px solid var(--line)}}
.flip-f{{background:#fff}}
.flip-b{{background:var(--navy);color:#fff;transform:rotateY(180deg)}}
.unfoldrow{{display:flex;gap:8px;width:88%}}
.ufcard{{flex:1;background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px 6px;text-align:center;font-weight:700;font-size:13px;transition:flex .45s ease;cursor:pointer}}
.ufcard.on{{flex:2.2;background:var(--navy);color:#fff}}
.ulink{{color:var(--navy);text-decoration:none;background:linear-gradient(var(--accent),var(--accent)) left bottom/0% 2px no-repeat;transition:background-size .3s ease;padding-bottom:3px}}
.ulink:hover{{background-size:100% 2px}}
.wswap{{display:inline-block;height:1.35em;overflow:hidden;vertical-align:bottom;color:var(--accent)}}
.wswap-in{{display:flex;flex-direction:column;animation:kWswap 5.4s ease infinite}}
.wswap-in i{{font-style:normal;height:1.35em;line-height:1.35em}}
@keyframes kWswap{{0%,22%{{transform:none}}33%,55%{{transform:translateY(-1.35em)}}66%,88%{{transform:translateY(-2.7em)}}100%{{transform:translateY(-4.05em)}}}}
.readingsweep{{background:linear-gradient(90deg,rgba(200,67,43,.16),rgba(200,67,43,.16)) left/0% 100% no-repeat;animation:kRead 3.4s linear infinite;padding:2px 4px;border-radius:6px}}
@keyframes kRead{{0%{{background-size:0% 100%}}80%,100%{{background-size:100% 100%}}}}
/* 사장님 상황 효과 데모 */
.ba-wrap{{position:relative;width:230px;height:104px;border-radius:12px;overflow:hidden;border:1px solid var(--line)}}
.ba-after,.ba-before{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px}}
.ba-after{{background:#FBE9E2;color:var(--accent)}}
.ba-before{{background:#EAF0F8;color:var(--navy);clip-path:inset(0 50% 0 0)}}
.ba-range{{position:absolute;inset:auto 0 6px 0;width:100%;accent-color:var(--accent);cursor:ew-resize}}
.pinwrap{{position:relative;text-align:center;height:110px}}
.pin{{width:22px;height:22px;background:var(--accent);border-radius:50% 50% 50% 0;transform:rotate(-45deg);margin:26px auto 0;animation:kPin 2.6s ease infinite}}
.pinshadow{{width:34px;height:7px;background:rgba(18,40,75,.18);border-radius:50%;margin:8px auto 2px;animation:kPinSh 2.6s ease infinite}}
.pinwrap span{{font-size:12.5px;font-weight:700;color:var(--navy)}}
@keyframes kPin{{0%{{transform:rotate(-45deg) translate(18px,-34px);opacity:0}}30%{{opacity:1}}42%{{transform:rotate(-45deg) translate(0,3px)}}52%,85%{{transform:rotate(-45deg)}}100%{{opacity:0}}}}
@keyframes kPinSh{{0%,30%{{transform:scale(.4);opacity:.3}}45%,85%{{transform:scale(1);opacity:1}}100%{{opacity:0}}}}
.stamp{{border:2.5px solid var(--accent);color:var(--accent);font-weight:800;font-size:17px;padding:12px 20px;border-radius:10px;animation:kStamp 2.8s ease infinite;background:#fff}}
@keyframes kStamp{{0%{{transform:scale(1.4) rotate(2deg);opacity:0}}18%{{transform:scale(1) rotate(-4deg);opacity:1}}80%{{opacity:1}}100%{{opacity:0}}}}
.coupon{{display:flex;border:1.5px dashed #C9A86A;border-radius:10px;overflow:hidden;background:#FFF9EC;cursor:pointer}}
.cp-main{{padding:16px 18px;font-weight:700}}
.cp-stub{{padding:16px 12px;border-left:1.5px dashed #C9A86A;color:#7A5A20;font-weight:700;transition:transform .3s ease;transform-origin:left center}}
.coupon:hover .cp-stub,.coupon:active .cp-stub{{transform:rotate(-7deg) translateY(-3px)}}
.openbadge{{display:inline-flex;align-items:center;gap:7px;background:#E7F5EC;color:#177245;border:1px solid #BFE3CF;border-radius:9px;padding:7px 14px;font-size:15px;animation:kOpen 2.8s ease infinite}}
.openbadge i{{width:8px;height:8px;border-radius:50%;background:#22A35C;animation:kDot 2s ease infinite}}
@keyframes kOpen{{0%{{transform:rotateX(80deg);opacity:0}}25%,85%{{transform:none;opacity:1}}100%{{opacity:0}}}}
@keyframes kDot{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.seats{{text-align:center}}
.seatdots i{{display:inline-block;width:13px;height:13px;border-radius:50%;background:var(--accent);margin:0 3px}}
.seatdots i.off{{background:#E3DCCB}}
.seatlabel{{display:block;margin-top:7px;color:var(--muted);font-size:12px}}
.chatbtn{{animation:kChat 3.4s ease infinite}}
@keyframes kChat{{0%{{opacity:0;transform:translateY(18px)}}18%{{opacity:1;transform:none}}62%{{transform:none}}68%{{transform:rotate(-2deg)}}74%{{transform:rotate(2deg)}}80%,100%{{transform:none}}}}
.flywrap{{position:relative;width:240px;height:96px}}
.flythumb{{position:absolute;left:8px;bottom:16px;background:#fff;border:1px solid var(--line);border-radius:9px;padding:9px 13px;font-weight:700;font-size:13px;animation:kFly 3s ease infinite}}
.flycart{{position:absolute;right:8px;top:14px;background:var(--navy);color:#fff;border-radius:9px;padding:8px 12px;font-size:12.5px;font-weight:700}}
.cartcount{{background:var(--accent);border-radius:50%;padding:1px 6px;margin-left:3px}}
@keyframes kFly{{0%,15%{{transform:none;opacity:1}}45%{{transform:translate(120px,-46px) scale(.55);opacity:.9}}60%,85%{{transform:translate(168px,-52px) scale(.3);opacity:0}}100%{{transform:none;opacity:0}}}}
.type-demo{{min-height:1.4em}}
.type-demo::after{{content:"|";color:var(--accent);animation:kDot 1s steps(1) infinite}}
.skel{{width:200px}}
.skel i{{display:block;height:16px;border-radius:6px;background:linear-gradient(90deg,#E9E2D2 25%,#F6F0E0 50%,#E9E2D2 75%);background-size:200% 100%;margin-bottom:9px;animation:kSkel 1.4s linear infinite}}
.skel i:first-child{{height:44px}}
@keyframes kSkel{{from{{background-position:200% 0}}to{{background-position:-200% 0}}}}
.acc{{width:250px;text-align:left}}
.acc-q{{width:100%;display:flex;justify-content:space-between;background:#fff;border:1px solid var(--line);border-radius:9px;padding:9px 12px;font-size:13px;font-weight:700;cursor:pointer;margin-bottom:6px}}
.acc-q span{{transition:transform .3s ease}}
.acc-q.on span{{transform:rotate(180deg)}}
.acc-a{{max-height:0;overflow:hidden;transition:max-height .3s ease;font-size:12.5px;color:var(--muted);padding:0 12px}}
.acc-a.on{{max-height:60px;padding-bottom:9px}}
.toastdemo{{background:var(--navy);color:#fff;border-radius:10px;padding:11px 18px;font-weight:700;font-size:13.5px;animation:kToast 3.2s ease infinite}}
@keyframes kToast{{0%{{opacity:0;transform:translateY(16px)}}18%,75%{{opacity:1;transform:none}}92%,100%{{opacity:0}}}}
.scrollhint{{display:flex;flex-direction:column;align-items:center;gap:2px;font-size:15px}}
.hintarrow{{color:var(--accent);font-size:22px;animation:kHint 1.4s ease infinite}}
@keyframes kHint{{0%,100%{{transform:none}}50%{{transform:translateY(6px)}}}}
.stars{{text-align:center}}
.stars small{{display:block;color:var(--muted);font-size:12px;margin-top:6px}}
.starfill i{{font-style:normal;font-size:24px;color:#E3DCCB}}
.starfill i.on{{color:#E8A33D}}
.menutabs{{position:relative;display:flex;gap:22px;padding-bottom:7px}}
.mtab{{font-weight:700;font-size:15px;cursor:pointer;color:var(--muted)}}
.mtab.on{{color:var(--navy)}}
.mtab-bar{{position:absolute;bottom:0;height:3px;background:var(--accent);border-radius:2px;transition:left .3s ease,width .3s ease}}
/* 조합 만들기 */
.builder{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px;margin:26px 0}}
.builder h2{{margin:0 0 6px;font-size:21px}}
.builder p{{margin:0 0 14px;color:var(--muted);font-size:13.5px}}
.builder .cols{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.builder select{{width:100%;padding:11px;border:1px solid var(--line);border-radius:10px;font-size:14px;background:#fff;margin-bottom:10px}}
.builder textarea{{width:100%;min-height:110px;border:1px solid var(--line);border-radius:10px;padding:12px;font-size:13px;line-height:1.6;background:#FBF8F1}}
.builder .stage2{{height:150px;background:#FBF8F1;border:1px solid var(--line);border-radius:12px;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.builder .go{{margin-top:10px;background:var(--accent);color:#fff;border:0;border-radius:10px;padding:11px 18px;font-weight:700;cursor:pointer}}
.note-box{{background:#fff;border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:12px;padding:16px 18px;margin:22px 0;font-size:13.5px;color:#3A4656}}
.faq{{padding:10px 0 30px}}
.faq h2{{font-size:21px}}
.faq-item{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin-bottom:10px}}
.faq-item h3{{margin:0 0 6px;font-size:15.5px}}
.faq-item p{{margin:0;color:var(--muted);font-size:13.5px}}
footer.site{{background:var(--navy);color:#D6E0EF;padding:30px 0 36px;font-size:13.5px;margin-top:20px}}
footer.site a{{color:#fff}}
footer.site .wrap{{display:flex;flex-wrap:wrap;gap:12px 30px;justify-content:space-between}}
.toast{{position:fixed;left:50%;bottom:22px;transform:translate(-50%,20px);background:var(--navy);color:#fff;padding:11px 18px;border-radius:11px;font-size:13.5px;opacity:0;pointer-events:none;transition:.3s;z-index:50}}
.toast.on{{opacity:1;transform:translate(-50%,0)}}
@media (max-width:760px){{.hero h1{{font-size:26px}}.builder .cols{{grid-template-columns:1fr}}.grid{{grid-template-columns:1fr}}}}
@media (prefers-reduced-motion:reduce){{.fx-stage *,.stage2 *{{animation:none!important}}}}
</style>
</head>
<body>
<header class="site"><div class="wrap">
<a class="logo" href="./">모션딕<small>MotionDict</small></a>
<nav class="site"><a href="https://github.com/DestinyKim/motion-prompt-dict">GitHub 저장소</a><a href="https://github.com/DestinyKim/motion-prompt-dict/blob/main/CONTRIBUTING.md">효과 추가하기</a></nav>
</div></header>
<main class="wrap">
<section class="hero">
<div class="kicker">모션딕 · MotionDict</div>
<h1>사장님 홈페이지에 맞는 움직임을<br>상황별로 골라 복사하세요</h1>
<p>모션 효과 {len(FX)}종을 첫인상·가격·혜택·예약·문의·후기·신뢰·메뉴·상품·안내·이동, 여섯 가지 사장님 홈페이지 상황으로 나눠 보여드립니다. 위쪽 상황 버튼으로 지금 만드는 화면에 맞는 효과만 골라 보고, 카드의 프롬프트를 복사해 Claude Code 같은 AI 코딩 도구나 영상 제작 도구에 붙여넣으면 됩니다. 비포애프터 슬라이더, 남은 자리, 영업중 배지처럼 소상공인 홈페이지에서 바로 쓰는 효과도 함께 들어 있습니다. 모션은 예약 버튼·가격 카드처럼 행동이 일어나는 곳에만 쓰는 것이 좋습니다.</p>
</section>
<div class="toolbar"><div class="row">
<input class="search" id="q" type="search" placeholder="효과 이름이나 상황으로 찾기 (예: 예약, 가격, 후기)" aria-label="모션 효과 검색">
</div><div class="row" style="margin-top:8px">
<button type="button" class="cat-btn scen-btn on" data-scen="전체 상황">전체 상황</button>{scen_btns}
</div><div class="row" style="margin-top:8px">
<button type="button" class="cat-btn on" data-cat="전체">전체 움직임</button>{cat_btns}
<button type="button" class="cat-btn" data-cat="즐겨찾기">즐겨찾기</button>
</div><div class="count-note" id="countNote"></div></div>
<div class="grid" id="grid">{''.join(cards)}</div>
<section class="builder" id="builder">
<h2>조합 만들기</h2>
<p>효과 두 개를 골라 섞어보세요. 아래 미리보기에서 두 효과가 차례로 재생되고, 합친 프롬프트를 복사할 수 있습니다. 예를 들어 "아래서 떠오르기 + 반짝임"은 가격표 등장에, "숫자 카운트업 + 맥박 뛰기"는 후기 숫자 강조에 어울립니다.</p>
<div class="cols">
<div>
<label>첫 번째 효과<select id="selA">{options}</select></label>
<label>두 번째 효과<select id="selB">{options}</select></label>
<textarea id="comboPrompt" readonly></textarea>
<button type="button" class="go" id="comboCopy">조합 프롬프트 복사</button>
</div>
<div class="stage2" id="comboStage"></div>
</div>
</section>
<div class="note-box"><b>라이선스 안내.</b> 이 사전의 프롬프트와 데모 코드는 MIT 라이선스로 공개됩니다. 고객 사이트를 포함해 자유롭게 쓰고 고칠 수 있습니다. 새 효과를 제안하거나 영어 프롬프트를 다듬는 기여는 GitHub 저장소의 CONTRIBUTING.md를 참고하세요.</div>
<section class="faq"><h2>자주 묻는 질문</h2>{faq_html}</section>
</main>
<footer class="site"><div class="wrap">
<span>모션딕 (MotionDict) — MIT License</span>
<span><a href="https://github.com/DestinyKim/motion-prompt-dict">GitHub</a> · <a href="https://github.com/DestinyKim/motion-prompt-dict/blob/main/LICENSE">라이선스</a></span>
</div></footer>
<div class="toast" id="toast"></div>
<script>
var PROMPTS={PROMPTS_JSON};
var PROMPTS_EN={PROMPTS_EN_JSON};
var IMG_PROMPTS_EN={IMG_PROMPTS_EN_JSON};
var IMG_PROMPTS={IMG_PROMPTS_JSON};
var NAMES={NAMES_JSON};
var $=function(id){{return document.getElementById(id)}};
function toast(msg){{var t=$("toast");t.textContent=msg;t.classList.add("on");setTimeout(function(){{t.classList.remove("on")}},2200)}}
function copyText(txt,msg){{
  function done(){{toast(msg||"프롬프트를 복사했어요")}}
  if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(txt).then(done).catch(function(){{fallback()}})}}
  else fallback();
  function fallback(){{var ta=document.createElement("textarea");ta.value=txt;document.body.appendChild(ta);ta.select();try{{document.execCommand("copy")}}catch(e){{}}document.body.removeChild(ta);done()}}
}}
/* 데모 초기화 — 스테이지 단위로 묶어 재생 시 다시 실행할 수 있게 한다 */
var stageTimers=new WeakMap();
function stageTimer(stage,fn,ms){{var id=setInterval(fn,ms);var arr=stageTimers.get(stage)||[];arr.push(id);stageTimers.set(stage,arr);return id}}
function clearStageTimers(stage){{(stageTimers.get(stage)||[]).forEach(clearInterval);stageTimers.delete(stage)}}
function runCount(el){{
  var target=parseInt(el.getAttribute("data-target"),10)||0,t0=null;
  function step(ts){{if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1200);el.textContent=Math.round(target*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(step)}}
  requestAnimationFrame(step);
}}
var CHARS="가나다라마바사아자차카타파하0123456789";
function initStage(stage){{
  /* 글자 분리 데모 */
  stage.querySelectorAll(".letters-demo,.wave-demo").forEach(function(el){{
    var txt=el.textContent;el.textContent="";
    txt.split("").forEach(function(ch,i){{var sp=document.createElement("span");sp.textContent=ch===" "?"\u00a0":ch;sp.style.animationDelay=(i*0.07)+"s";el.appendChild(sp)}});
  }});
  /* 숫자 카운트업 */
  stage.querySelectorAll(".count-num").forEach(function(el){{runCount(el);stageTimer(stage,function(){{runCount(el)}},3400)}});
  /* 글자 해독 */
  stage.querySelectorAll(".decode-demo").forEach(function(el){{
    var target=el.getAttribute("data-text");
    function run(){{
      var frame=0;
      var iv=setInterval(function(){{
        frame++;
        el.textContent=target.split("").map(function(ch,i){{return i<frame/2?ch:CHARS[Math.floor(Math.random()*CHARS.length)]}}).join("");
        if(frame/2>=target.length){{el.textContent=target;clearInterval(iv)}}
      }},50);
    }}
    run();stageTimer(stage,run,3400);
  }});
  /* 비포애프터 슬라이더 */
  stage.querySelectorAll(".ba-range").forEach(function(r){{
    function upd(){{var w=r.closest(".ba-wrap");w.querySelector(".ba-before").style.clipPath="inset(0 "+(100-r.value)+"% 0 0)"}}
    r.addEventListener("input",upd);upd();
  }});
  /* 남은 자리 점 */
  stage.querySelectorAll(".seatdots").forEach(function(el){{
    var n=5;el.innerHTML="<i></i><i></i><i></i><i></i><i></i>";
    function paint(){{el.querySelectorAll("i").forEach(function(d,i){{d.classList.toggle("off",i>=n)}});var lab=el.parentNode.querySelector(".seatlabel");if(lab)lab.textContent=n>0?"남은 자리 "+n:"마감"}}
    paint();stageTimer(stage,function(){{n=n<=0?5:n-1;paint()}},1400);
  }});
  /* 후기 별 채우기 */
  stage.querySelectorAll(".starfill").forEach(function(el){{
    el.innerHTML="<i>★</i><i>★</i><i>★</i><i>★</i><i>★</i>";
    var stars=el.querySelectorAll("i");
    function run(){{stars.forEach(function(s){{s.classList.remove("on")}});stars.forEach(function(s,i){{if(i<5)setTimeout(function(){{s.classList.add("on")}},180*(i+1))}})}}
    run();stageTimer(stage,run,3200);
  }});
  /* 타이핑 */
  stage.querySelectorAll(".type-demo").forEach(function(el){{
    var txt=el.getAttribute("data-text");
    function run(){{el.textContent="";var i=0;var iv=setInterval(function(){{i++;el.textContent=txt.slice(0,i);if(i>=txt.length)clearInterval(iv)}},110)}}
    run();stageTimer(stage,run,3600);
  }});
  /* 아코디언 */
  stage.querySelectorAll(".acc-q").forEach(function(q){{
    q.addEventListener("click",function(){{
      var acc=q.closest(".acc");var a=q.nextElementSibling;var was=a.classList.contains("on");
      acc.querySelectorAll(".acc-a").forEach(function(x){{x.classList.remove("on")}});
      acc.querySelectorAll(".acc-q").forEach(function(x){{x.classList.remove("on")}});
      if(!was){{a.classList.add("on");q.classList.add("on")}}
    }});
  }});
  /* 메뉴 표시 이동 */
  stage.querySelectorAll(".menutabs").forEach(function(wrap){{
    var bar=wrap.querySelector(".mtab-bar");var tabs=wrap.querySelectorAll(".mtab");
    function move(t){{bar.style.left=t.offsetLeft+"px";bar.style.width=t.offsetWidth+"px";tabs.forEach(function(x){{x.classList.remove("on")}});t.classList.add("on")}}
    tabs.forEach(function(t){{t.addEventListener("click",function(){{move(t)}})}});
    if(tabs.length)move(tabs[0]);
  }});
  /* 끌어당기는 버튼 */
  stage.querySelectorAll(".fx-pull-button .demo-btn").forEach(function(btn){{
    btn.addEventListener("mousemove",function(e){{var r=btn.getBoundingClientRect();var x=(e.clientX-r.left-r.width/2)/r.width*12;var y=(e.clientY-r.top-r.height/2)/r.height*8;btn.style.transform="translate("+x+"px,"+y+"px)"}});
    btn.addEventListener("mouseleave",function(){{btn.style.transform=""}});
  }});
  /* 펼침 카드 */
  stage.querySelectorAll(".ufcard").forEach(function(c){{c.addEventListener("click",function(){{c.parentNode.querySelectorAll(".ufcard").forEach(function(x){{x.classList.remove("on")}});c.classList.add("on")}})}});
}}
document.querySelectorAll(".fx-stage").forEach(initStage);
/* 복사·재생·즐겨찾기 */
var favs={{}};try{{favs=JSON.parse(localStorage.getItem("motion-dict.favs")||"{{}}")}}catch(e){{}}
function paintFavs(){{document.querySelectorAll("[data-fav]").forEach(function(b){{b.classList.toggle("on",!!favs[b.getAttribute("data-fav")])}})}}
paintFavs();
document.addEventListener("click",function(e){{
  var ic=e.target.closest("[data-imgcopy]");
  if(ic){{copyText(IMG_PROMPTS[ic.getAttribute("data-imgcopy")],"이미지 움직이기 프롬프트를 복사했어요");return}}
  var ce=e.target.closest("[data-copy-en]");
  if(ce){{copyText(PROMPTS_EN[ce.getAttribute("data-copy-en")],"English prompt copied");return}}
  var cp=e.target.closest("[data-copy]");
  if(cp){{copyText(PROMPTS[cp.getAttribute("data-copy")]);return}}
  var rp=e.target.closest("[data-replay]");
  if(rp){{var card=rp.closest(".fx-card");var st=card.querySelector(".fx-stage");clearStageTimers(st);var clone=st.cloneNode(true);st.replaceWith(clone);
    initStage(clone);
    toast("다시 재생해요");return}}
  var fv=e.target.closest("[data-fav]");
  if(fv){{var id=fv.getAttribute("data-fav");favs[id]=!favs[id];try{{localStorage.setItem("motion-dict.favs",JSON.stringify(favs))}}catch(err){{}}paintFavs();applyFilter();return}}
  var pr=e.target.closest("[data-pair]");
  if(pr){{var parts=pr.getAttribute("data-pair").split("+");$("selA").value=parts[0];$("selB").value=parts[1];renderCombo();document.getElementById("builder").scrollIntoView({{behavior:"smooth"}});return}}
}});
/* 필터·검색 */
var curCat="전체";var curScen="전체 상황";
function applyFilter(){{
  var q=($("q").value||"").trim().toLowerCase();var n=0;
  document.querySelectorAll(".fx-card").forEach(function(card){{
    var okCat=curCat==="전체"||card.getAttribute("data-cat")===curCat||(curCat==="즐겨찾기"&&favs[card.getAttribute("data-id")]);
    var okScen=curScen==="전체 상황"||(card.getAttribute("data-scenarios")||"").split(",").indexOf(curScen)!==-1;
    var okQ=!q||card.getAttribute("data-search").toLowerCase().indexOf(q)!==-1;
    var show=okCat&&okScen&&okQ;card.style.display=show?"":"none";if(show)n++;
  }});
  $("countNote").textContent=n+"개 효과를 보여주고 있어요. 카드를 눌러 움직임을 확인하고 프롬프트를 복사하세요.";
}}
document.querySelectorAll(".cat-btn:not(.scen-btn)").forEach(function(b){{b.addEventListener("click",function(){{document.querySelectorAll(".cat-btn:not(.scen-btn)").forEach(function(x){{x.classList.remove("on")}});b.classList.add("on");curCat=b.getAttribute("data-cat");applyFilter()}})}});
document.querySelectorAll(".scen-btn").forEach(function(b){{b.addEventListener("click",function(){{document.querySelectorAll(".scen-btn").forEach(function(x){{x.classList.remove("on")}});b.classList.add("on");curScen=b.getAttribute("data-scen");applyFilter()}})}});
$("q").addEventListener("input",applyFilter);
applyFilter();
/* 조합 만들기 */
function comboText(){{
  var a=$("selA").value,b=$("selB").value;
  return "[모션 조합: "+NAMES[a]+" + "+NAMES[b]+"] 먼저 "+NAMES[a]+" 효과를 재생하고, 이어서 "+NAMES[b]+" 효과를 재생해줘. 두 효과가 겹치지 않게 순서를 나눠주고, 전체 재생은 2초를 넘기지 말아줘.\\n\\n1) "+PROMPTS[a]+"\\n2) "+PROMPTS[b];
}}
function renderCombo(){{
  $("comboPrompt").value=comboText();
  var stage=$("comboStage");stage.querySelectorAll(".fx-stage").forEach(clearStageTimers);stage.innerHTML="";
  var srcA=document.querySelector('[data-id="'+$("selA").value+'"] .fx-stage');
  var srcB=document.querySelector('[data-id="'+$("selB").value+'"] .fx-stage');
  var wrap=document.createElement("div");wrap.style.cssText="display:flex;gap:14px;align-items:center";
  if(srcA)wrap.appendChild(srcA.cloneNode(true));
  var plus=document.createElement("span");plus.textContent="+";plus.style.cssText="font-size:20px;font-weight:800;color:#C8432B";wrap.appendChild(plus);
  if(srcB)wrap.appendChild(srcB.cloneNode(true));
  wrap.querySelectorAll(".fx-stage").forEach(function(s){{s.style.cssText="height:auto;border:0;background:transparent"}});
  stage.appendChild(wrap);
  wrap.querySelectorAll(".fx-stage").forEach(initStage);
}}
$("selA").addEventListener("change",renderCombo);
$("selB").addEventListener("change",renderCombo);
$("selB").value="shine";
renderCombo();
$("comboCopy").addEventListener("click",function(){{copyText(comboText(),"조합 프롬프트를 복사했어요")}});
</script>
</body>
</html>
"""

OUT.write_text(HTML, encoding="utf-8")
print(f"written {OUT} {len(HTML)} bytes, effects={len(FX)}")
