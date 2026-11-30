"""브랜디움 사이트 페이지 나누기 (2026-10-23)
원본은 _src/onepage.html (한 장짜리). 고칠 때는 원본을 고치고 이걸 다시 돌린다:  python3 _src/build.py
→ index.html(메인) · os/ · how/ · shop/ · about/ 를 만든다. 각 페이지는 같은 원본에서 자기 칸만 보이게 한다."""
import re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(R, "_src/onepage.html")).read()

# 원본 칸 순서대로 어느 페이지에 보일지
PG = ["home", "home", "home", "home", "home", "os", "os", "home", "home", "os", "os", "os", "os", "os", "os", "os", "os",
      "shop", "how", "how", "home", "home os how shop chips use", "home", "how shop chips use"]
secs = list(re.finditer(r"<section\b", src))
assert len(secs) == len(PG), (len(secs), len(PG))
out, last = [], 0
for m, pg in zip(secs, PG):
    out.append(src[last:m.end()]); out.append(' data-pg="%s"' % pg); last = m.end()
out.append(src[last:]); s = "".join(out)

PAGES = {
    "home": ("", "브랜디움 BRAND!UM — 퍼스널 OS, 나 대신 일하는 AI 시스템", None),
    "os": ("os/", "퍼스널 OS란? — 브랜디움 BRAND!UM", ("WHAT IS PERSONAL OS", "퍼스널 OS는<br>이렇게 일합니다", "도구가 아니라 조직. 대표님 업무에 맞춘 부서·매니저·업무 앱이 대표님 컴퓨터에서 움직이고, 데스크톱·노트북은 물론 휴대폰에서도 똑같이 지시할 수 있습니다.")),
    "how": ("how/", "진행 방식 · 자주 묻는 질문 — 브랜디움 BRAND!UM", ("HOW IT WORKS · FAQ", "어떻게<br>진행되나요?", "구매하면 날짜를 잡고, 설치하면 끝. 미리 알아 두실 것도 모았습니다.")),
    "shop": ("shop/", "스토어 — 퍼스널 OS 방문형·원격형 구매 | 브랜디움 BRAND!UM", ("STORE", "퍼스널 OS<br>세팅 상품", "대표님 업무에 맞춘 AI 비서 조직을 통째로 세팅해 드립니다. 방문형과 원격형 중에 고르세요.")),
    "use": ("use/", "USE — 퍼스널 OS 이렇게 씁니다 | 브랜디움 BRAND!UM", ("HOW TO USE", "잘 만드는 AI는 많습니다.<br>끝까지 해 주는 AI는 따로 있어요.", "ChatGPT·클로드도 문서·카드뉴스·이미지까지 훌륭하게 만들어 줍니다. 그런데 결과물을 받은 그다음, 다시 설명하고 내려받고 옮기고 보내고 챙기는 일은 아직 대표님 손에 남아 있죠. 퍼스널 OS는 그 '다음'까지 맡습니다.")),
    "chips": ("chips/", "OS 확장 상점 — 세팅 후에도 내 OS에 기능 더하기 | 브랜디움 BRAND!UM", ("OS PLUS STORE", "OS 확장<br>상점", "퍼스널 OS를 세팅받은 뒤에도, 필요한 기능을 하나씩 골라 내 OS에 더하는 곳입니다. 앱스토어처럼 고르고, 붙여넣으면 매니저가 설치해요.")),
}

CSS = """
__USECSS__/* 페이지 나누기 (2026-10-23) */
section[data-pg]{display:none}
body[data-pg=home] section[data-pg~=home],body[data-pg=os] section[data-pg~=os],body[data-pg=how] section[data-pg~=how],body[data-pg=shop] section[data-pg~=shop],body[data-pg=chips] section[data-pg~=chips],body[data-pg=use] section[data-pg~=use]{display:block}
body[data-pg=home] section[data-pg~=home][hidden],body[data-pg=os] section[data-pg~=os][hidden]{display:none}
.pghead{background:var(--cream);padding:70px calc(var(--frame) + 14px) 54px;border-radius:0 0 28px 28px}
.pghead .label{display:inline-block;margin-bottom:14px}
.pghead h1{font-size:clamp(34px,6vw,64px);line-height:1.15;letter-spacing:-.02em}
.pghead p{margin-top:16px;font-size:17px;opacity:.75;max-width:640px}
.more{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:26px}
.more a{display:block;background:#fff;border:2px solid var(--ink);border-radius:20px;padding:22px 20px;text-decoration:none;transition:transform .2s}
.more a:hover{transform:translateY(-3px)}
.more b{display:block;font-size:19px;margin:8px 0 6px}.more span{font-size:14px;opacity:.7;line-height:1.6}.more i{font-style:normal;font-size:26px}
@media(max-width:860px){.more{grid-template-columns:1fr 1fr}}
.chips-why{font-size:16px;opacity:.8;margin-top:12px;max-width:680px;line-height:1.75}
.packs{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:28px 0 10px}
.pack{background:#fff;border:2px solid var(--ink);border-radius:20px;padding:20px 18px;text-align:center;position:relative}
.pack .n{font-family:'Josefin Sans',Pretendard;font-weight:800;font-size:34px;line-height:1}.pack .n small{font-size:15px;margin-left:3px}
.pack .w{font-size:20px;font-weight:800;margin:10px 0 2px}.pack .per{font-size:12.5px;opacity:.6}
.pack a{display:block;margin-top:14px;padding:11px;border-radius:12px;background:var(--ink);color:#fffaf0;text-decoration:none;font-weight:800;font-size:15px}
.pack.best{background:var(--butter2)}.pack .rib{position:absolute;top:-11px;left:50%;transform:translateX(-50%);background:var(--ink);color:#fffaf0;font-size:11px;font-weight:800;padding:3px 10px;border-radius:99px;white-space:nowrap}
@media(max-width:860px){.packs{grid-template-columns:1fr 1fr}}
.wallet{display:flex;justify-content:space-between;align-items:center;gap:10px;background:var(--ink);color:#fffaf0;border-radius:16px;padding:14px 18px;margin:18px 0 6px;font-size:15px}
.wallet b{font-size:20px}.wallet a{color:var(--cream)}
.ftabs{display:flex;gap:8px;flex-wrap:wrap;margin:34px 0 18px}
.ftabs button{font:800 14px Pretendard;padding:9px 16px;border-radius:99px;border:2px solid var(--ink);background:#fff;color:var(--ink);cursor:pointer}
.ftabs button.on{background:var(--ink);color:#fffaf0}
@media(max-width:700px){.ftabs{flex-wrap:nowrap;overflow-x:auto;padding-bottom:4px;margin-right:calc(-1 * var(--frame) - 14px)}.ftabs button{flex:none}}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
@media(max-width:1000px){.grid{grid-template-columns:repeat(3,1fr)}}@media(max-width:700px){.grid{grid-template-columns:1fr 1fr;gap:12px}}
.prd{background:#fff;border:2px solid var(--ink);border-radius:20px;overflow:hidden;cursor:pointer;display:flex;flex-direction:column;transition:transform .18s,box-shadow .18s}
.prd:hover{transform:translateY(-4px);box-shadow:0 10px 0 var(--ink)}
.prd .th{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;position:relative;border-bottom:2px solid var(--ink)}
.prd .th i{font-style:normal;font-size:clamp(46px,7vw,72px);filter:drop-shadow(0 4px 0 rgba(67,47,46,.18))}
.prd .th em{position:absolute;left:10px;bottom:10px;font-style:normal;font-size:11px;font-weight:800;background:#fffaf0;border:1.5px solid var(--ink);border-radius:99px;padding:3px 9px}
.prd .bd{position:absolute;right:10px;top:10px;font-size:11px;font-weight:900;letter-spacing:.04em;padding:4px 9px;border-radius:99px;background:var(--ink);color:#fffaf0}
.prd .bd.NEW{background:#e8573f}.prd .bd.무료{background:#2f9e6b}.prd .bd.출시{background:#999}
.prd .tx{padding:14px 14px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.prd .nm{font-weight:800;font-size:15.5px;line-height:1.35}
.prd .sm{font-size:12.5px;opacity:.65;line-height:1.55;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.prd .pr{margin-top:auto;display:flex;align-items:baseline;gap:6px;padding-top:6px}
.prd .pr b{font-family:'Josefin Sans',Pretendard;font-size:21px}.prd .pr small{font-size:11.5px;opacity:.55}
.prd .go{margin-top:8px;font:800 14px Pretendard;padding:10px;border-radius:12px;border:0;background:var(--ink);color:#fffaf0;cursor:pointer}
.prd .go[disabled]{background:#ddd;color:#777;cursor:default}.prd.mine .go{background:var(--cream);color:var(--ink)}
.prd.soon{opacity:.6}
.t-지시서{background:#c4dae8}.t-업무{background:#feefb8}.t-디자인{background:#f6c9c0}.t-자동{background:#cfe3c4}.t-서비스{background:#d9cdea}.t-사진·영상{background:#f2c6d8}.t-행사{background:#c9e4dc}.t-맛보기{background:#fffaf0}.t-캐다{background:#ead9c6}
.pm{position:fixed;inset:0;background:rgba(30,20,20,.55);z-index:80;display:flex;align-items:center;justify-content:center;padding:18px}
.pm[hidden]{display:none}
.pm .box{background:#fffaf0;border:2px solid var(--ink);border-radius:24px;max-width:760px;width:100%;max-height:90vh;overflow:auto;display:grid;grid-template-columns:280px 1fr}
@media(max-width:700px){.pm .box{grid-template-columns:1fr}.pm .th{aspect-ratio:2/1!important}}
.pm .th{aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;border-right:2px solid var(--ink);position:relative}
.pm .th i{font-style:normal;font-size:96px}
.pm .in{padding:24px 24px 22px;position:relative}
.pm .x{position:absolute;right:14px;top:12px;border:0;background:none;font-size:24px;cursor:pointer;color:var(--ink)}
.pm .tg{font-size:12px;font-weight:800;opacity:.6}.pm h3{font-size:24px;margin:4px 0 6px;line-height:1.3}
.pm .pp{font-family:'Josefin Sans',Pretendard;font-weight:800;font-size:26px}.pm .pp small{font-family:Pretendard;font-size:13px;opacity:.55;margin-left:6px;font-weight:600}
.pm h4{font-size:14px;margin:18px 0 8px}.pm p.w{font-size:14.5px;line-height:1.7}
.pm .say span{display:inline-block;background:var(--ink);color:#fffaf0;border-radius:16px 16px 4px 16px;padding:7px 12px;font-size:13.5px;margin:0 6px 6px 0}
.pm ul{list-style:none;font-size:14px;line-height:1.9}.pm li:before{content:"✓ ";font-weight:800}.pm ul.need li:before{content:"• "}.pm ul.need{opacity:.8}
.pm .buy{width:100%;margin-top:18px;font:800 16px Pretendard;padding:15px;border-radius:14px;border:0;background:var(--ink);color:#fffaf0;cursor:pointer}
.pm .buy[disabled]{background:#ddd;color:#777}
.pm .nt{font-size:12px;opacity:.6;margin-top:10px;line-height:1.6}
.pm .steps3{padding-left:20px;font-size:14px;line-height:1.9}.pm .ptxt{width:100%;height:150px;margin-top:12px;border:1.5px solid var(--sand);border-radius:12px;padding:10px;font:12.5px/1.6 ui-monospace,Menlo,monospace;background:#fff;color:var(--ink);resize:vertical}
.chiprule{margin-top:22px;font-size:13.5px;line-height:1.8;opacity:.75}
.svc{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:22px}@media(max-width:760px){.svc{grid-template-columns:1fr}}
.sv{display:block;background:#fff;border:2px solid var(--ink);border-radius:24px;overflow:hidden;text-decoration:none;transition:transform .2s,box-shadow .2s}.sv:hover{transform:translateY(-4px);box-shadow:0 10px 0 var(--ink)}
.sv .im{aspect-ratio:16/9;background:#eee center/cover;border-bottom:2px solid var(--ink);position:relative}.sv .im span{position:absolute;right:14px;bottom:14px;background:var(--ink);color:#fffaf0;font-size:11.5px;font-weight:800;padding:4px 10px;border-radius:99px}
.sv .tx{padding:20px 22px 22px}.sv em{font-style:normal;font-size:12.5px;font-weight:800;opacity:.6}.sv b{display:block;font-size:22px;margin:4px 0 8px}.sv p{font-size:14.5px;opacity:.75;line-height:1.7}
.sv .pr{margin-top:14px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}.sv .pr s{opacity:.45;font-size:14px}.sv .pr strong{font-size:26px}.sv .pr small{font-size:12px;opacity:.55}
.sv .go{display:block;margin-top:14px;text-align:center;background:var(--ink);color:#fffaf0;font-weight:800;padding:13px;border-radius:14px}
.xsamp{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px}@media(max-width:760px){.xsamp{grid-template-columns:1fr}}
.xsamp div{background:#fff;border:2px solid var(--ink);border-radius:18px;padding:18px}.xsamp i{font-style:normal;font-size:30px}.xsamp b{display:block;margin:6px 0 4px;font-size:16.5px}.xsamp span{font-size:13.5px;opacity:.72}
.howx{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:22px 0 8px;counter-reset:hx}@media(max-width:760px){.howx{grid-template-columns:1fr}}
.howx div{background:var(--cream);border-radius:18px;padding:18px 20px;counter-increment:hx}.howx div:before{content:counter(hx);display:inline-flex;width:30px;height:30px;border-radius:50%;background:var(--ink);color:#fffaf0;font-weight:800;align-items:center;justify-content:center;margin-bottom:8px}.howx b{display:block;font-size:16.5px;margin-bottom:4px}.howx span{font-size:14px;opacity:.75}
.teaser-chip{display:flex;gap:20px;align-items:center;justify-content:space-between;flex-wrap:wrap;background:#fff;border:2px solid var(--ink);border-radius:24px;padding:26px 28px;margin-top:26px}
.teaser-chip b{font-size:22px}.teaser-chip p{opacity:.75;margin-top:6px}
.teaser-chip a{background:var(--ink);color:#fffaf0;text-decoration:none;font-weight:800;padding:14px 22px;border-radius:14px}
"""

MORE = None   # 메인 "더 알아보기"는 바로 구매 카드(SVC)로 바꿈 (2026-11-02 대표님)

TEASER = """<section class="pad cream" data-pg="home" id="chipteaser">
 <div class="reveal"><span class="label">OS PLUS STORE</span><h2>세팅이 끝이 아닙니다.<br>내 OS는 계속 자라요</h2>
 <p class="chips-why">필요한 일이 생기면 <b>OS 확장 상점</b>에서 기능을 골라 더하세요. 받으면 나오는 설치 문구를 내 OS 채팅창에 붙여넣기만 하면, 매니저가 알아서 설치합니다.</p>
 <div class="xsamp">
  <div><i>📄</i><b>견적서 양식 세팅</b><span>"OO에 견적 보내 줘" 한마디에 우리 양식 견적서</span></div>
  <div><i>🧑‍🤝‍🧑</i><b>얼굴 그대로 인물사진 합성</b><span>배경만 바꾸고 얼굴은 원본 그대로</span></div>
  <div><i>🎤</i><b>행사 운영 문서 세트</b><span>체크리스트·배치도·큐시트·대본을 한 번에</span></div>
 </div>
 <div class="teaser-chip"><div><b>🧩 지금 30가지 기능이 준비돼 있어요</b><p>업무 규칙 · 디자인 · 사진·영상 · 행사 운영 · 자동 업무. 계속 늘어납니다.</p></div><a href="chips/">OS 확장 상점 보기 →</a></div></div>
</section>
"""

SVC = """<section class="pad light" data-pg="shop" id="svc">
 <div class="reveal"><span class="label">PRODUCTS</span><h2>두 가지 중에 고르세요</h2>
 <div class="svc">
  <a class="sv" href="product/?p=visit"><div class="im" style="background-image:url(img/thumb_visit.jpg?v=1102)"><span>LAUNCHING EVENT</span></div><div class="tx"><em>☕ VISIT · 방문형</em><b>퍼스널 OS 방문형 세팅</b><p>노트북 들고 브랜디움 라운지로. 마주 앉아 처음부터 끝까지 옆에서 세팅해 드려요. 컴퓨터가 낯선 분께 추천.</p><div class="pr"><s>2,500,000원</s><strong>990,000원</strong><small>VAT 포함</small></div><span class="go">구매하기 →</span></div></a>
  <a class="sv" href="product/?p=remote"><div class="im" style="background-image:url(img/thumb_remote.jpg?v=1102)"><span>LAUNCHING EVENT</span></div><div class="tx"><em>💻 REMOTE · 원격형</em><b>퍼스널 OS 원격형 세팅</b><p>화상 인터뷰와 원격 접속으로 전국 어디서나. 늘 켜 두는 데스크톱에 세팅하면 가장 좋아요.</p><div class="pr"><s>2,200,000원</s><strong>880,000원</strong><small>VAT 포함</small></div><span class="go">구매하기 →</span></div></a>
 </div>
 <p class="chiprule">두 상품 모두 업무 인터뷰 · 맞춤 설치 · 휴대폰 앱 연결 · 설치 후 30일 무상 A/S 포함 · 1회 결제(정기결제 없음) · Claude 구독료(월 $100)는 고객님이 Claude에 직접 결제</p>
 <p class="chiprule">구매 → 날짜 선택 → 설치 완료. 설치 시작 전이면 전액 환불됩니다. <a href="refund/">환불 규정</a></p>
 </div>
</section>
"""

SHOP = """<section class="pad light" data-pg="chips" id="chips">
 <div class="reveal">
 <span class="label">HOW IT WORKS</span><h2 style="margin-bottom:6px">이 상점에서 하는 일</h2>
 <p class="chips-why" style="margin-top:6px">퍼스널 OS는 처음 세팅할 때 대표님 업무에 맞춰 만들어져요. 쓰다 보면 "이것도 맡기고 싶다"는 일이 생기죠. 그때 여기서 <b>기능을 하나씩 골라 내 OS에 더합니다.</b> 휴대폰에 앱을 하나 까는 것과 비슷해요.</p>
 <div class="howx">
  <div><b>기능 고르기</b><span>업무 규칙·디자인·사진·영상·행사·자동 업무 중 필요한 것을 골라 설명을 확인해요.</span></div>
  <div><b>받기</b><span>상점 전용 포인트 '칩'으로 받아요. 칩이 모자라면 그 자리에서 충전하면 돼요.</span></div>
  <div><b>붙여넣으면 설치 끝</b><span>받으면 설치 문구가 나와요. 내 OS 채팅창에 붙여넣으면 매니저가 알아서 설치하고 "✅ 설치 완료"로 알려 줘요.</span></div>
 </div>
 <p class="chiprule" style="margin-top:4px">퍼스널 OS 세팅을 받으신 분이 쓰는 곳이에요 · 칩은 3개 1,000원부터(VAT 포함), 필요할 때 마이페이지나 받기 화면에서 충전 · <a href="refund/">환불 규정</a></p>
 <div class="wallet" id="wallet"><span>🪙 내 칩</span><span id="wbal"><a href="account/">로그인하면 보여요</a></span></div>
 <div class="ftabs" id="ftabs"></div>
 <div class="grid" id="items"><p style="padding:18px 0;opacity:.6">상품을 불러오는 중…</p></div>
 <p class="chiprule">· 칩은 충전 후 7일 안, 하나도 쓰지 않았으면 전액 환불됩니다. 일부를 쓴 뒤에는 쓴 칩을 1개 400원으로 계산해 뺀 나머지를 돌려드려요. 보너스 칩은 환불되지 않습니다.<br>· 칩으로 받은 상품은 받는 즉시 내 OS에 설치되는 디지털 상품이라 취소·환불되지 않습니다. 설명대로 작동하지 않으면 칩으로 돌려드립니다.<br>· 유효기간: 충전한 칩 5년 · 보너스 칩 1년. 자세한 내용은 <a href="refund/">환불 규정</a>을 확인해 주세요.</p>
 </div>
</section>
"""

SHOPJS = """<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script><script src="os.js"></script>
<div class="pm" id="pm" hidden><div class="box"><div class="th" id="pmth"></div><div class="in" id="pmin"></div></div></div>
<script>
/* OS 확장 상점 — 쇼핑몰형 (2026-10-23, 이름 바꿈 10-24) */
(async function(){
 const sb = supabase.createClient(OS_URL, OS_ANON), box = document.getElementById("items"), E = osEsc, pm = document.getElementById("pm");
 const [{ data: it }, { data: ss }] = await Promise.all([sb.from("shop_items").select("*").order("sort"), sb.auth.getSession()]);
 const u = ss.session && ss.session.user; let bal = null, mine = new Set(), cat = "전체";
 const TC = (t) => "t-" + String(t || "").split(" ")[0];
 const CATS = ["전체", ...[...new Set((it || []).map((x) => x.tier))]];
 async function load() {
  if (!u) return;
  const [{ data: b }, { data: l }] = await Promise.all([sb.rpc("chip_balance"), sb.from("chip_ledger").select("item_key,status").not("item_key", "is", null)]);
  bal = b || 0; mine = new Set((l || []).filter((x) => x.status !== "취소").map((x) => x.item_key));
  document.getElementById("wbal").innerHTML = `<b>${bal}</b> 칩 · <a href="order/?p=chip3">충전</a> · <a href="account/">내역</a>`;
 }
 const own = (x) => mine.has(x.key) && x.tier !== "서비스";
 const btn = (x) => !x.active ? ["출시 예정", true] : own(x) ? ["설치 문구 보기", false] : [x.chips ? "받기" : "무료로 받기", false];
 function draw() {
  document.getElementById("ftabs").innerHTML = CATS.map((c) => `<button class="${c === cat ? "on" : ""}" data-c="${E(c)}">${E(c)}</button>`).join("");
  document.querySelectorAll("#ftabs button").forEach((b) => b.onclick = () => { cat = b.dataset.c; draw(); });
  box.innerHTML = (it || []).filter((x) => cat === "전체" || x.tier === cat).map((x) => { const [bt, dis] = btn(x); return `<div class="prd ${x.active ? "" : "soon"} ${own(x) ? "mine" : ""}" data-k="${E(x.key)}">
   <div class="th ${TC(x.tier)}"><i>${x.icon || "📦"}</i><em>${E(x.tier || "")}</em>${x.badge ? `<span class="bd ${E(String(x.badge).split(" ")[0])}">${E(x.badge)}</span>` : ""}</div>
   <div class="tx"><div class="nm">${E(x.name)}</div><div class="sm">${E(x.summary || "")}</div>
   <div class="pr"><b>${x.chips ? "🪙 " + x.chips + "칩" : "무료"}</b>${x.chips ? "" : "<small>가입 선물</small>"}</div>
   <button class="go" data-b="${E(x.key)}" ${dis ? "disabled" : ""}>${bt}</button></div></div>`; }).join("");
  box.querySelectorAll(".prd").forEach((c) => c.onclick = (e) => { if (e.target.closest("button.go")) return; open(c.dataset.k); });
  box.querySelectorAll("button.go").forEach((b) => b.onclick = () => own(it.find((y) => y.key === b.dataset.b)) ? showPrompt(b.dataset.b) : get(b.dataset.b));
 }
 function open(k) {
  const x = it.find((y) => y.key === k), d = x.detail || {}, [bt, dis] = btn(x);
  document.getElementById("pmth").className = "th " + TC(x.tier);
  document.getElementById("pmth").innerHTML = `<i>${x.icon || "📦"}</i>`;
  document.getElementById("pmin").innerHTML = `<button class="x" aria-label="닫기">✕</button><div class="tg">${E(x.tier || "")}${x.badge ? " · " + E(x.badge) : ""}</div><h3>${E(x.name)}</h3>
   <div class="pp">${x.chips ? "🪙 " + x.chips + "칩" : "무료"}</div>
   <h4>무엇을 해 주나요</h4><p class="w">${E(d.what || x.summary || "")}</p>
   ${(d.say || []).length ? `<h4>이렇게 말하면 돼요</h4><div class="say">${d.say.map((s) => `<span>${E(s)}</span>`).join("")}</div>` : ""}
   ${(d.get || []).length ? `<h4>받으면 생기는 것</h4><ul>${d.get.map((s) => `<li>${E(s)}</li>`).join("")}</ul>` : ""}
   ${(d.need || []).length ? `<h4>필요한 것</h4><ul class="need">${d.need.map((s) => `<li>${E(s)}</li>`).join("")}</ul>` : ""}
   <button class="buy" ${dis ? "disabled" : ""}>${bt}</button>
   <p class="nt">${x.tier === "서비스" ? "받으면 담당자가 1영업일 안에 연락드려 일정을 잡습니다." : "받으면 바로 설치 문구가 나와요. 내 퍼스널 OS 채팅창에 붙여넣으면 매니저가 알아서 설치합니다."} 받은 상품은 디지털 상품이라 취소·환불되지 않습니다(작동하지 않으면 칩으로 돌려드림).</p>`;
  pm.hidden = false;
  pm.querySelector(".x").onclick = () => pm.hidden = true;
  pm.querySelector(".buy").onclick = () => own(x) ? showPrompt(k) : get(k);
 }
 pm.addEventListener("click", (e) => { if (e.target === pm) pm.hidden = true; });
 addEventListener("keydown", (e) => { if (e.key === "Escape") pm.hidden = true; });
 async function get(k) {
  const x = it.find((y) => y.key === k);
  if (!u) { sessionStorage.setItem("after_login", location.href); return location.href = "account/"; }
  if (!confirm(`'${x.name}'을(를) ${x.chips ? x.chips + "칩으로 " : ""}받을까요?\\n\\n받은 상품은 바로 내 OS에 설치되는 디지털 상품이라 취소·환불되지 않습니다.`)) return;
  const { data, error } = await sb.rpc("buy_item", { k });
  if (error) { if (error.message.includes("부족") && confirm(error.message + "\\n칩 충전 화면으로 갈까요?")) location.href = "order/?p=chip3"; else if (!error.message.includes("부족")) alert(error.message); return; }
  await load(); draw();
  if (data.prompt) return showPrompt(k, data.prompt, data.balance);
  alert(`받았습니다! 담당자가 1영업일 안에 연락드려 일정을 잡아 드려요.\\n남은 칩: ${data.balance}`); pm.hidden = true;
 }
 async function showPrompt(k, txt, left) {
  const x = it.find((y) => y.key === k);
  if (!txt) { const { data } = await sb.from("shop_contents").select("prompt").eq("key", k).maybeSingle(); txt = data && data.prompt; }
  if (!txt) { alert("이 상품은 담당자가 직접 진행합니다. 곧 연락드려요."); return; }
  document.getElementById("pmth").className = "th " + TC(x.tier);
  document.getElementById("pmth").innerHTML = `<i>${x.icon || "📦"}</i>`;
  document.getElementById("pmin").innerHTML = `<button class="x" aria-label="닫기">✕</button><div class="tg">${left != null ? "받기 완료 · 남은 칩 " + left : "받은 상품"}</div><h3>${E(x.name)}</h3>
   <h4>이렇게 설치하세요 — 1분이면 끝</h4>
   <ol class="steps3"><li><b>[설치 문구 복사]</b>를 누르세요</li><li>내 <b>퍼스널 OS 앱 채팅창</b>에 붙여넣고 보내세요</li><li>매니저가 스스로 설치하고 <b>"✅ 설치 완료"</b>로 알려 드려요</li></ol>
   <textarea class="ptxt" readonly>${E(txt)}</textarea>
   <button class="buy" id="cpy">📋 설치 문구 복사</button>
   <p class="nt">이 문구는 마이페이지·상점에서 언제든 다시 볼 수 있어요. 새 버전이 나오면 같은 문구를 다시 붙여넣으면 업데이트됩니다.</p>`;
  pm.hidden = false;
  pm.querySelector(".x").onclick = () => pm.hidden = true;
  document.getElementById("cpy").onclick = async () => { try { await navigator.clipboard.writeText(txt); } catch (e) { const t = pm.querySelector(".ptxt"); t.select(); document.execCommand("copy"); } document.getElementById("cpy").textContent = "✓ 복사했어요 — 채팅창에 붙여넣으세요"; };
 }
 await load(); draw();
 const q = new URLSearchParams(location.search).get("item"); if (q && it.some((y) => y.key === q)) (own(it.find((y) => y.key === q)) ? showPrompt(q) : open(q));
})();
</script>
"""

USE = r"""<section class="pad light" data-pg="use" id="use">
 <div class="reveal">
 <span class="label">SAME ASK, DIFFERENT ANSWER</span><h2 style="margin-bottom:10px">같은 부탁,<br>다른 대답</h2>
 <p class="chips-why" style="margin-top:6px">결과물은 요즘 AI도 충분히 훌륭해요. 차이는 <b>받은 다음 대표님 손에 남는 일</b>입니다. 똑같이 부탁했을 때 두 대화를 나란히 보세요.</p>
 <div class="u3"><span>🧠 매번 설명할 필요 없이 <b>기억합니다</b></span><span>💻 내 컴퓨터·메일함·캘린더에서 <b>끝까지 처리합니다</b></span><span>📱 먼저 말 걸고, <b>밖에서도 움직입니다</b></span></div>
 <div class="utabs" id="utabs"><button data-c="biz">💼 업무</button><button data-c="mob">📱 외출 중</button><button data-c="me">🏠 개인</button><button data-c="ev">💍 이벤트</button></div>
 <p class="ulead" id="ulead"></p>
 <div class="unavm"><button class="uarr2" id="uprev2" aria-label="이전">‹ 이전</button><span id="ucount2"></span><button class="uarr2" id="unext2" aria-label="다음">다음 ›</button></div>
 <div class="ucar"><button class="uarr l" id="uprev" aria-label="이전">‹</button><div class="uview" id="uview"><div class="utrack" id="utrack"></div></div><button class="uarr r" id="unext" aria-label="다음">›</button></div>
 <div class="unav"><span id="ucount"></span><span class="udots" id="udots"></span></div>
 <p class="unote">※ 퍼스널 OS도 클로드를 엔진으로 씁니다. 결과물의 수준이 아니라, <b>결과물을 받은 뒤 손에 남는 일</b>을 비교했어요. ⚠ 표시는 조건이 있는 기능(서비스 연결·컴퓨터 켜짐·처음 한 번 로그인 등)이고, 결제·발송·제출 같은 마지막 단계는 언제나 사람이 합니다.</p>
 </div>
</section>
<section class="pad cream" data-pg="use" id="realcases">
 <div class="reveal">
 <span class="label">REAL CASES</span><h2 style="margin-bottom:10px">실제로<br>이렇게 썼어요</h2>
 <p class="chips-why" style="margin-top:6px">브랜디움이 매일 쓰는 퍼스널 OS의 실제 기록입니다. 새 사례가 생길 때마다 계속 더해집니다. 사람이 한 단계(로그인·최종 제출·보내기)는 그대로 적었어요.</p>
 <div class="ctags" id="ctags"></div>
 <div class="cgrid" id="cgrid"></div>
 <p class="ucsub">인터뷰로 대표님 업무에 맞춘 <b>부서·지침·매니저</b>를 세팅해 드려요. 그다음부터는 쓸수록 내 일에 꼭 맞게 자랍니다.</p>
 <a class="ucta" href="shop/">나도 이렇게 쓰고 싶다면 — 퍼스널 OS 시작하기 →</a>
 <p class="ucta2" style="margin-top:14px;font-size:15px"><a href="dict/" style="font-weight:800">📚 업종·업무별 활용법 모아 보기(OS 활용 사전)</a> &nbsp;·&nbsp; <a href="test/" style="font-weight:800">🧪 1분 유형 테스트</a></p>
 </div>
</section>
"""
USECSS = """
/* USE 페이지 (2026-11-15) — 같은 부탁 다른 대답(메시지형·좌우 넘김) + 실제 사례 */
.u3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:22px 0 4px}
.u3 span{background:#fff;border:2px solid var(--ink);border-radius:16px;padding:14px 14px;font-size:15px;line-height:1.5}
.u3 b{display:block;font-size:17px;margin-top:2px}
.utabs{display:flex;flex-wrap:wrap;gap:8px;margin:30px 0 8px}
.utabs button{font:800 16px Pretendard;border:2px solid var(--ink);background:#fff;color:var(--ink);border-radius:999px;padding:10px 18px;cursor:pointer}
.utabs button.on{background:var(--ink);color:var(--butter2)}
.utabs button small{opacity:.55;margin-left:4px;font-weight:700}
.ulead{font-size:16px;opacity:.75;margin:6px 0 14px}
.ucar{position:relative;display:flex;align-items:center;gap:10px}
.uview{overflow:hidden;flex:1;border-radius:24px}
.utrack{display:flex;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.uslide{flex:0 0 100%;padding:4px}
.uarr{flex:none;width:52px;height:52px;border-radius:50%;border:2px solid var(--ink);background:var(--butter2);color:var(--ink);font:900 30px/1 Pretendard;cursor:pointer;box-shadow:3px 3px 0 var(--ink)}
.uarr:disabled{opacity:.3;cursor:default}
.unav{display:flex;justify-content:center;align-items:center;gap:14px;margin-top:14px;font:800 14px Pretendard}
.udots{display:flex;gap:6px}.udots i{width:9px;height:9px;border-radius:50%;background:var(--ink);opacity:.2;cursor:pointer}.udots i.on{opacity:1}
.ucard{background:#fff;border:2px solid var(--ink);border-radius:24px;overflow:hidden}
.uask{background:var(--sand);padding:20px 22px;border-bottom:2px solid var(--ink)}
.uask small{display:block;font-family:'Josefin Sans',Pretendard;font-weight:700;letter-spacing:.06em;font-size:12px;opacity:.6;margin-bottom:10px}
.uask .me{display:flex;justify-content:flex-end}
.uask .me div{background:#0a84ff;color:#fff;border-radius:20px 20px 4px 20px;padding:12px 16px;font-size:18px;font-weight:700;line-height:1.45;max-width:86%}
.uask .me div em{display:block;font-style:normal;font-size:13px;font-weight:500;opacity:.85;margin-top:4px}
.uvs{display:grid;grid-template-columns:1fr 1fr}
.uch{padding:18px 18px 20px;display:flex;flex-direction:column;gap:8px}
.uch.ai{background:#f1efec;border-right:2px dashed #d6ccc2}
.uch.os{background:#fffaf0;position:relative}
.uch .hd{display:flex;align-items:center;gap:8px;font-weight:900;font-size:15px;margin-bottom:4px}
.uch .hd i{font-style:normal;width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:16px;border:2px solid var(--ink)}
.uch.ai .hd i{background:#fff}.uch.os .hd i{background:var(--butter2)}
.uch .hd s{text-decoration:none;font-size:12px;font-weight:800;padding:2px 9px;border-radius:999px;margin-left:auto}
.uch.ai .hd s{background:#e3eed3;color:#5b7a3c}.uch.os .hd s{background:var(--ink);color:var(--butter2)}
.bb{max-width:92%;padding:11px 14px;font-size:15px;line-height:1.55;border-radius:18px 18px 18px 4px}
.uch.ai .bb{background:#fff;border:1px solid #ddd4ca;color:#4f4441}
.uch.os .bb{background:#fff;border:2px solid var(--butter2)}
.uch.os .bb.dp{background:var(--ink);color:#fffaf0;border-color:var(--ink);font-size:13px;font-weight:800;padding:7px 12px}
.bb small{display:block;font-size:12.5px;color:#8a6d00;margin-top:3px}
.bb .chip{display:inline-block;background:#f3efe8;border:1px solid #d8cdbd;border-radius:8px;padding:2px 7px;font-size:12px;font-weight:700;margin:4px 4px 0 0}
.left-ai{margin-top:6px;border:2px dashed #c9a49c;border-radius:16px;padding:10px 14px;background:#fff}
.left-ai b{display:block;font-size:13px;color:#a2493d;margin-bottom:4px}
.left-ai li{list-style:none;font-size:14px;line-height:1.55;color:#5c504d;padding-left:22px;position:relative}
.left-ai li:before{content:'✋';position:absolute;left:0}
.uwow{position:absolute;top:14px;right:14px;background:#ff5a3c;color:#fff;font-weight:900;font-size:13px;border-radius:999px;padding:5px 12px;transform:rotate(3deg);box-shadow:2px 2px 0 var(--ink)}
.uch.os .hd{padding-right:150px}.uch.os .hd s{display:none}
.unavm{display:none}
.uend{margin-top:auto;padding-top:6px;font-size:14px;font-weight:800}
.uend span{display:inline-block;background:var(--ink);color:var(--butter2);border-radius:12px;padding:9px 13px}
.uend span b{color:#fff}
.uch.os .bb{opacity:0;transform:translateY(8px);transition:opacity .35s,transform .35s}
.uslide.seen .uch.os .bb{opacity:1;transform:none}
.unote{font-size:13px;opacity:.65;line-height:1.7;margin-top:22px;max-width:820px}
.ctags{display:flex;flex-wrap:wrap;gap:6px;margin:24px 0 16px}
.ctags button{font:800 14px Pretendard;border:2px solid var(--ink);background:#fff;color:var(--ink);border-radius:999px;padding:7px 14px;cursor:pointer}.ctags button.on{background:var(--ink);color:var(--butter2)}
.cgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.cc{background:#fff;border:2px solid var(--ink);border-radius:20px;padding:18px}
.cc .m{display:flex;justify-content:space-between;font-size:12px;font-weight:800;opacity:.7;margin-bottom:8px}.cc .m i{font-style:normal;background:var(--sand);border-radius:999px;padding:2px 9px}
.cc h3{font-size:18px;line-height:1.4;font-weight:900;margin-bottom:6px}
.cc p{font-size:14px;line-height:1.6;margin-top:6px}.cc p b{display:inline-block;min-width:62px;font-size:12px;color:#a2493d}.cc p.d b{color:#7a5d00}.cc p.h b{color:#6f625f}
.ucsub{margin-top:30px;font-size:16px;line-height:1.6;opacity:.8}
.ucta{display:block;text-align:center;margin-top:12px;background:var(--butter2);color:var(--ink);font-weight:900;font-size:18px;text-decoration:none;border:2px solid var(--ink);border-radius:18px;padding:18px;box-shadow:4px 4px 0 var(--ink)}
@media(max-width:860px){.cgrid{grid-template-columns:1fr 1fr}}
@media(max-width:700px){.u3{grid-template-columns:1fr}.uvs{grid-template-columns:1fr}.uch.ai{border-right:0;border-bottom:2px dashed #d6ccc2}.uarr{display:none}.ucar{display:block}.unavm{display:flex;justify-content:space-between;align-items:center;margin:0 0 10px;font:800 14px Pretendard}.uarr2{font:800 14px Pretendard;border:2px solid var(--ink);background:var(--butter2);color:var(--ink);border-radius:999px;padding:8px 14px;box-shadow:2px 2px 0 var(--ink)}.uarr2:disabled{opacity:.3}.uch.os .hd{padding-right:0;margin-top:30px}.uwow{top:12px;left:18px;right:auto}.cgrid{grid-template-columns:1fr}.uask .me div{font-size:16.5px}}
"""
USEJS = r"""<script>
(async()=>{
 const [D,L]=await Promise.all([fetch('use/cards.json?v='+Date.now()).then(r=>r.json()),fetch('use/cases.json?v='+Date.now()).then(r=>r.json()).catch(()=>[])]);
 const C=D.cards, tr=document.getElementById('utrack'), tabs=[...document.querySelectorAll('#utabs button')];
 let cat='biz', idx=0, list=[];
 const slide=c=>`<div class="uslide"><div class="ucard"><div class="uask"><small>${c.cat==='mob'?'📱 밖에서 휴대폰으로':'🙋 이렇게 부탁했어요'}</small><div class="me"><div>${c.ask}${c.sub?`<em>${c.sub}</em>`:''}</div></div></div>
  <div class="uvs"><div class="uch ai"><div class="hd"><i>💬</i>요즘 AI<s>결과물 👍</s></div><div class="bb">${c.ai}</div>
   <div class="left-ai"><b>그다음, 내 손에 남는 일</b><ul>${c.chores.map(x=>`<li>${x}</li>`).join('')}</ul></div></div>
  <div class="uch os"><span class="uwow">${c.wow}</span><div class="hd"><i>🏢</i>퍼스널 OS<s>남는 일까지 끝</s></div><div class="bb dp">${c.dept}</div>
   ${c.acts.map(([ic,x,cc])=>`<div class="bb">${ic} ${x}${cc?`<small>${cc}</small>`:''}</div>`).join('')}
   <div class="uend"><span>내가 할 일 → <b>${c.left.replace(/<\/?b>/g,'')}</b></span></div></div></div></div></div>`;
 tabs.forEach(b=>{b.insertAdjacentHTML('beforeend',`<small>${C.filter(c=>c.cat===b.dataset.c).length}</small>`);b.onclick=()=>show(b.dataset.c,0);});
 function go(i){idx=Math.max(0,Math.min(list.length-1,i));tr.style.transform=`translateX(-${idx*100}%)`;
  document.getElementById('ucount').textContent=`${idx+1} / ${list.length}`;
  document.querySelectorAll('#udots i').forEach((d,j)=>d.classList.toggle('on',j===idx));
  uprev.disabled=uprev2.disabled=idx===0;unext.disabled=unext2.disabled=idx===list.length-1;document.getElementById('ucount2').textContent=`${idx+1} / ${list.length}`;
  const s=tr.children[idx];if(s&&!s.classList.contains('seen')){s.querySelectorAll('.uch.os .bb').forEach((b,j)=>b.style.transitionDelay=(.15+j*.3)+'s');setTimeout(()=>s.classList.add('seen'),60);}}
 function show(c,i){cat=c;list=C.filter(x=>x.cat===c);tabs.forEach(b=>b.classList.toggle('on',b.dataset.c===c));
  document.getElementById('ulead').innerHTML=D.lead[c];tr.innerHTML=list.map(slide).join('');
  document.getElementById('udots').innerHTML=list.map((_,j)=>`<i data-j="${j}"></i>`).join('');
  document.querySelectorAll('#udots i').forEach(d=>d.onclick=()=>go(+d.dataset.j));tr.style.transition='none';go(i);requestAnimationFrame(()=>tr.style.transition='');history.replaceState(null,'','#'+c);}
 const uprev=document.getElementById('uprev'),unext=document.getElementById('unext'),uprev2=document.getElementById('uprev2'),unext2=document.getElementById('unext2');uprev.onclick=uprev2.onclick=()=>go(idx-1);unext.onclick=unext2.onclick=()=>go(idx+1);
 let x0=null;const v=document.getElementById('uview');v.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{passive:true});
 v.addEventListener('touchend',e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)go(idx+(dx<0?1:-1));x0=null;});
 document.addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(idx+1);if(e.key==='ArrowLeft')go(idx-1);});
 show(['biz','mob','me','ev'].includes(location.hash.slice(1))?location.hash.slice(1):'biz',0);
 L.sort((a,b)=>b.date.localeCompare(a.date));const tg=['전체',...new Set(L.map(x=>x.tag))],T=document.getElementById('ctags'),G=document.getElementById('cgrid');
 const draw=t=>{T.querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.textContent===t));
  G.innerHTML=L.filter(x=>t==='전체'||x.tag===t).map(x=>`<article class="cc"><div class="m"><span>${x.date.replace(/-/g,'.')}</span><i>${x.tag}</i></div><h3>${x.title}</h3><p><b>예전엔</b>${x.before}</p><p class="d"><b>퍼스널 OS</b>${x.did}</p>${x.human?`<p class="h"><b>사람이</b>${x.human}</p>`:''}</article>`).join('');};
 T.innerHTML=tg.map(t=>`<button>${t}</button>`).join('');T.querySelectorAll('button').forEach(b=>b.onclick=()=>draw(b.textContent));draw('전체');
})();
</script>"""

NAV_HTML = {"home": "<div class=\"links\"><div class=\"dd\"><a href=\"os/\" class=\"ddt\">PERSONAL OS <i>▾</i></a><div class=\"ddm\"><a href=\"os/\">퍼스널 OS란</a><a href=\"use/\">활용 사례</a><a href=\"dict/\">활용 사전</a><a href=\"test/\">유형 테스트</a><a href=\"how/\">진행 방식</a><a href=\"how/#faq\">자주 묻는 질문</a></div></div><a href=\"setup/\">SETUP</a><div class=\"dd r\"><a href=\"class/\" class=\"ddt\">CLASS <i>▾</i></a><div class=\"ddm\"><a href=\"class/\">2급 자격과정 · 1기 모집</a><a href=\"class/#7d\">7D 프로세스</a><a href=\"class/#levels\">2급 vs 1급</a><a href=\"class/#price\">수강료 · 얼리버드</a><a href=\"class/room/\">내 강의실</a></div></div><a href=\"./#apply\">APPLY</a></div>", "os": "<div class=\"links\"><div class=\"dd\"><a href=\"os/\" class=\"ddt on\">PERSONAL OS <i>▾</i></a><div class=\"ddm\"><a href=\"os/\" class=\"cur\">퍼스널 OS란</a><a href=\"use/\">활용 사례</a><a href=\"dict/\">활용 사전</a><a href=\"test/\">유형 테스트</a><a href=\"how/\">진행 방식</a><a href=\"how/#faq\">자주 묻는 질문</a></div></div><a href=\"setup/\">SETUP</a><div class=\"dd r\"><a href=\"class/\" class=\"ddt\">CLASS <i>▾</i></a><div class=\"ddm\"><a href=\"class/\">2급 자격과정 · 1기 모집</a><a href=\"class/#7d\">7D 프로세스</a><a href=\"class/#levels\">2급 vs 1급</a><a href=\"class/#price\">수강료 · 얼리버드</a><a href=\"class/room/\">내 강의실</a></div></div><a href=\"./#apply\">APPLY</a></div>", "use": "<div class=\"links\"><div class=\"dd\"><a href=\"os/\" class=\"ddt on\">PERSONAL OS <i>▾</i></a><div class=\"ddm\"><a href=\"os/\">퍼스널 OS란</a><a href=\"use/\" class=\"cur\">활용 사례</a><a href=\"dict/\">활용 사전</a><a href=\"test/\">유형 테스트</a><a href=\"how/\">진행 방식</a><a href=\"how/#faq\">자주 묻는 질문</a></div></div><a href=\"setup/\">SETUP</a><div class=\"dd r\"><a href=\"class/\" class=\"ddt\">CLASS <i>▾</i></a><div class=\"ddm\"><a href=\"class/\">2급 자격과정 · 1기 모집</a><a href=\"class/#7d\">7D 프로세스</a><a href=\"class/#levels\">2급 vs 1급</a><a href=\"class/#price\">수강료 · 얼리버드</a><a href=\"class/room/\">내 강의실</a></div></div><a href=\"./#apply\">APPLY</a></div>", "how": "<div class=\"links\"><div class=\"dd\"><a href=\"os/\" class=\"ddt on\">PERSONAL OS <i>▾</i></a><div class=\"ddm\"><a href=\"os/\">퍼스널 OS란</a><a href=\"use/\">활용 사례</a><a href=\"dict/\">활용 사전</a><a href=\"test/\">유형 테스트</a><a href=\"how/\" class=\"cur\">진행 방식</a><a href=\"how/#faq\">자주 묻는 질문</a></div></div><a href=\"setup/\">SETUP</a><div class=\"dd r\"><a href=\"class/\" class=\"ddt\">CLASS <i>▾</i></a><div class=\"ddm\"><a href=\"class/\">2급 자격과정 · 1기 모집</a><a href=\"class/#7d\">7D 프로세스</a><a href=\"class/#levels\">2급 vs 1급</a><a href=\"class/#price\">수강료 · 얼리버드</a><a href=\"class/room/\">내 강의실</a></div></div><a href=\"./#apply\">APPLY</a></div>", "shop": "<div class=\"links\"><div class=\"dd\"><a href=\"os/\" class=\"ddt\">PERSONAL OS <i>▾</i></a><div class=\"ddm\"><a href=\"os/\">퍼스널 OS란</a><a href=\"use/\">활용 사례</a><a href=\"dict/\">활용 사전</a><a href=\"test/\">유형 테스트</a><a href=\"how/\">진행 방식</a><a href=\"how/#faq\">자주 묻는 질문</a></div></div><a href=\"setup/\" class=\"on\">SETUP</a><div class=\"dd r\"><a href=\"class/\" class=\"ddt\">CLASS <i>▾</i></a><div class=\"ddm\"><a href=\"class/\">2급 자격과정 · 1기 모집</a><a href=\"class/#7d\">7D 프로세스</a><a href=\"class/#levels\">2급 vs 1급</a><a href=\"class/#price\">수강료 · 얼리버드</a><a href=\"class/room/\">내 강의실</a></div></div><a href=\"./#apply\">APPLY</a></div>"}
NAV_OLD = re.search(r'<div class="links">.*?</div>', s).group(0)

def build(pg):
    path, title, head = PAGES[pg]
    t = s
    t = t.replace("</style>", CSS.replace("__USECSS__", USECSS) + "</style>", 1)
    t = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, t, 1)
    t = t.replace('<link rel="canonical" href="https://mybrandium.com/">', '<link rel="canonical" href="https://mybrandium.com/%s">' % path)
    t = t.replace("<head>", '<head>\n<base href="/">', 1)
    t = re.sub(r"<body([^>]*)>", lambda m: '<body%s data-pg="%s">' % (m.group(1), pg), t, 1)
    on = lambda p: ' class="on"' if p == pg else ""
    nav = NAV_HTML.get(pg, NAV_HTML['home'])   # 2026-11-17 메뉴 묶음 — 사이트에 올라간 메뉴와 같게
    t = t.replace(NAV_OLD, nav, 1)
    # 메인 섹션 링크(#what 등)가 다른 페이지로 옮겨간 것 바로잡기
    for a, b in [('href="#price"', 'href="shop/"'), ('href="#how"', 'href="how/"'), ('href="#faq"', 'href="how/#faq"'),
                 ('href="#what"', 'href="os/"'), ('href="#mobile"', 'href="os/#mobile"'), ('href="#screens"', 'href="os/#screens"'), ('href="#about"', 'href="/#about"' if pg != "home" else 'href="#about"')]:
        t = t.replace(a, b)
    # 새 칸 넣기
    price_end = t.index("</section>", t.index('id="price"')) + len("</section>")
    t = t[:price_end] + "\n" + SHOP + USE + t[price_end:]   # 상점 홍보칸(TEASER)은 PG 심사용으로 메인에서 뺌 (2026-11-02)
    price_start = t.rindex("<section", 0, t.index('id="price"'))
    t = t[:price_start] + SVC + t[price_start:]
    first = t.index("<section", t.index("<body"))
    if head:
        t = t[:first] + '<section class="pghead" data-pg="%s"><span class="label">%s</span><h1>%s</h1><p>%s</p></section>\n' % ((pg,) + head) + t[first:]
    else:
        notedu_end = t.index("</section>", t.index('id="notedu"')) + len("</section>")
        t = t[:notedu_end] + "\n" + SVC.replace('data-pg="shop" id="svc"', 'data-pg="home" id="buy"').replace('<span class="label">PRODUCTS</span><h2>두 가지 중에 고르세요</h2>', '<span class="label">STORE</span><h2>지금 바로 구매하세요</h2>') + t[notedu_end:]
    # 메뉴 표시: 같은 페이지 안 칸(#…)만 따라가고, 페이지 메뉴는 고정 표시
    t = t.replace("const as=[...document.querySelectorAll('nav .links a')],secs=as.map(a=>document.querySelector(a.getAttribute('href')));",
                  "const as=[...document.querySelectorAll('nav .links a')].filter(a=>a.getAttribute('href').startsWith('#')),secs=as.map(a=>document.querySelector(a.getAttribute('href')));")
    # <base href="/"> 때문에 #칸 링크가 메인으로 가지 않게: 이 페이지에 그 칸이 보이면 그 자리로 스크롤
    t = t.replace("</body>", """<script>document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;const el=document.querySelector(a.getAttribute('href'));if(el&&el.offsetParent!==null){e.preventDefault();el.scrollIntoView({behavior:'smooth'});history.replaceState(null,'',location.pathname+a.getAttribute('href'))}});</script>\n</body>""")
    if pg == "shop":   # 예전 주소(shop/#chips, shop/?item=) → OS 확장 상점
        t = t.replace("<head>", "<head>\n<script>if(location.hash=='#chips'||/[?&]item=/.test(location.search))location.replace('/chips/'+location.search)</script>", 1)
    if pg == "use":
        t = t.replace("</body>", USEJS + "</body>")
    if pg == "chips":
        t = t.replace("</body>", SHOPJS + "</body>")
    d = os.path.join(R, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(t)
    return path or "index.html"

for p in PAGES:
    print("만듦", build(p))
