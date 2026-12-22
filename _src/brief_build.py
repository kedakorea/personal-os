# 퍼스널 OS 설치 당일 브리프 만들기 — 2026-12-22 밤 대표님:
#  예전 brief 는 통이미지 같은 슬라이드라 이해가 어렵고 톤이 옛 브랜디움과 섞임 →
#  홈페이지 메인(/)·소개(/os/)의 그래픽·모션을 그대로 잘라 넣고, 새 톤으로 맞춤.
#  1부 /brief/   = 메인 페이지(히어로·40%·터미널·엔진·장면·한 장 요약·본사) + 맨 앞 '이 자료를 먼저 보는 이유'
#  2부 /brief/2/ = 소개 페이지(이런 장면·계단·이유 카드·대시보드·부서·쓸수록·창업자 노트)
#  3부 /brief/3/ = 오늘 진행 순서 · 미리 알아 두세요(예전 brief PART 2·3을 새 톤으로)
#  사이트를 고치면 이 스크립트를 다시 돌리면 브리프도 같이 바뀜:  python3 _src/brief_build.py
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()


def wr(p, s):
    os.makedirs(os.path.dirname(os.path.join(R, p)), exist_ok=True)
    open(os.path.join(R, p), 'w', encoding='utf-8').write(s)


PARTS = [('1', '퍼스널 OS는 무엇인가요', '/brief/'), ('2', '왜 퍼스널 OS인가요', '/brief/2/'),
         ('3', '오늘 진행 순서', '/brief/3/'), ('4', '미리 알아 두세요', '/brief/3/#p4')]

# 공통: 브리프용 머리줄(사이트 메뉴·상담 버튼 숨김) + 부 표시
COMMON_CSS = """<style id="brf">
.brfbar{position:fixed;top:14px;right:18px;z-index:9999;display:flex;gap:6px;font:700 12px/1 'Josefin Sans',Pretendard,sans-serif;letter-spacing:.14em}
.brfbar a{color:#CBBBAD;text-decoration:none;border:1px solid rgba(255,248,230,.16);background:rgba(13,10,9,.7);backdrop-filter:blur(8px);padding:8px 11px 7px;border-radius:99px}
.brfbar a.on{color:#0d0a09;background:#7FEFBD;border-color:#7FEFBD}
@media(max-width:760px){.brfbar{top:auto;bottom:12px;right:50%;transform:translateX(50%)}}
.brfnx{background:#0d0a09;color:#fff8e6;text-align:center;padding:120px 24px 140px;font-family:Pretendard,sans-serif}
.brfnx .k{font:700 14px 'Josefin Sans',sans-serif;letter-spacing:.42em;color:#7FEFBD}
.brfnx h2{font-size:clamp(34px,4.2vw,58px);font-weight:900;letter-spacing:-.03em;line-height:1.2;margin:18px 0 34px}
.brfnx h2 em{font-style:normal;color:#7FEFBD}
.brfnx a.go{display:inline-flex;align-items:center;gap:10px;font-size:20px;font-weight:800;color:#0d0a09;background:#7FEFBD;border-radius:99px;padding:18px 34px;text-decoration:none;box-shadow:0 0 40px rgba(127,239,189,.35)}
.brfnx a.go:hover{transform:translateY(-2px)}
</style>"""

HIDE_JS = """<script>/* 브리프: 사이트 메뉴·카톡 문의·APPLY·마이페이지는 숨김(설명 화면만) */
(function(){const T=['카톡 문의','상담 신청','마이페이지','로그인'];
function hide(){document.querySelectorAll('header .links,header nav,.links').forEach(e=>e.style.display='none');
document.querySelectorAll('a,button').forEach(e=>{const t=(e.textContent||'').trim();if(T.some(w=>t.includes(w))&&!e.closest('.brfbar,.brfnx,#brfIntro'))e.style.display='none'});}
document.addEventListener('DOMContentLoaded',hide);let n=0;const iv=setInterval(()=>{hide();if(++n>12)clearInterval(iv)},400);})();
</script>"""


def bar(on):
    return '<nav class="brfbar">' + ''.join(f'<a href="{u}"{" class=on" if k == on else ""}>{k} {"" if k != on else n}</a>' for k, n, u in PARTS) + '</nav>'


def nxt(k, title, url):
    return f'<section class="brfnx"><div class="k">NEXT · PART {k}</div><h2>다음은,<br><em>{title}</em></h2><a class="go" href="{url}">PART {k} 보기 →</a></section>'


FRAME = """<style id="frm">/* 브리프 덱 안에 끼워 보는 화면(iframe) — 메뉴·머리줄·스크롤바 숨김 */
.brfbar{display:none!important}header,header.mn,body>nav,nav:has(img[src*=logo]){visibility:hidden!important}::-webkit-scrollbar{display:none}html{scrollbar-width:none;scroll-behavior:auto!important}
</style><script>if(window!==top){addEventListener('wheel',e=>e.preventDefault(),{passive:false});addEventListener('keydown',e=>{if(['ArrowDown','ArrowUp','ArrowLeft','ArrowRight',' ','PageDown','PageUp','Home','End'].includes(e.key))e.preventDefault()});}</script>"""

# ── 1부: 메인 페이지 ──
INTRO = """<section id="brfIntro">
<style>
#brfIntro{background:radial-gradient(ellipse at 50% 0%,#14251d 0%,#0d0a09 60%);color:#fff8e6;min-height:100vh;display:flex;align-items:center;justify-content:center;padding:110px 24px 90px;font-family:Pretendard,sans-serif;word-break:keep-all}
#brfIntro .w{max-width:1080px;width:100%}
#brfIntro .k{font:700 14px 'Josefin Sans',sans-serif;letter-spacing:.42em;color:#7FEFBD}
#brfIntro h1{font-size:clamp(40px,5.4vw,78px);font-weight:900;letter-spacing:-.035em;line-height:1.16;margin:22px 0 26px}
#brfIntro h1 em{font-style:normal;color:#7FEFBD}
#brfIntro p.l{font-size:clamp(17px,1.5vw,21px);line-height:1.75;color:#CBBBAD;max-width:820px}
#brfIntro p.l b{color:#fff8e6}
#brfIntro .pt{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:44px}
#brfIntro .pt a{display:block;text-decoration:none;color:#fff8e6;background:#24201E;border:1px solid rgba(255,248,230,.1);border-radius:18px;padding:22px 22px 24px;transition:border-color .3s,transform .3s;opacity:0;transform:translateY(18px);animation:brfUp .7s ease forwards}
#brfIntro .pt a:hover{border-color:#7FEFBD;transform:translateY(-3px)}
#brfIntro .pt i{font:700 13px 'Josefin Sans',sans-serif;letter-spacing:.3em;color:#7FEFBD;font-style:normal}
#brfIntro .pt b{display:block;font-size:20px;font-weight:800;margin:10px 0 6px;letter-spacing:-.02em}
#brfIntro .pt span{font-size:14.5px;color:#8F7D75;line-height:1.5}
#brfIntro .pt a.hl{background:#13201b;border-color:#2f6b53}
#brfIntro .down{margin-top:46px;font-size:15px;color:#8F7D75;display:flex;align-items:center;gap:10px}
#brfIntro .down:before{content:'';width:1px;height:34px;background:linear-gradient(#7FEFBD,transparent);animation:brfDn 1.6s ease-in-out infinite}
@keyframes brfUp{to{opacity:1;transform:none}}@keyframes brfDn{0%,100%{transform:scaleY(.4);transform-origin:top}50%{transform:scaleY(1)}}
@media(max-width:820px){#brfIntro .pt{grid-template-columns:1fr 1fr}}
</style>
<div class="w">
 <div class="k">BEFORE WE START · 설치 전에 5분</div>
 <h1>오늘 이 컴퓨터에<br><em>무엇을 설치하는지</em><br>먼저 보여드릴게요</h1>
 <p class="l">설치를 시작하기 전에, 지금부터 이 컴퓨터에 들어갈 <b>퍼스널 OS가 무엇이고 어떻게 일하는지</b> 짧게 같이 볼게요.<br>알고 시작하면 설치하는 동안 <b>무엇이 생기는지 하나씩 보이고</b>, 끝나자마자 바로 일을 맡기실 수 있어요.</p>
 <div class="pt">
  <a class="hl" href="#hero" style="animation-delay:.15s"><i>PART 1</i><b>퍼스널 OS는<br>무엇인가요</b><span>AI 위의 OS · 채팅 AI와 다른 점</span></a>
  <a href="/brief/2/" style="animation-delay:.3s"><i>PART 2</i><b>왜<br>퍼스널 OS인가요</b><span>계단 · 부서 · 쓸수록 나를 아는 매니저</span></a>
  <a href="/brief/3/" style="animation-delay:.45s"><i>PART 3</i><b>오늘<br>진행 순서</b><span>설계도 확인 → 설치 → 연결 → 첫 대화</span></a>
  <a href="/brief/3/#p4" style="animation-delay:.6s"><i>PART 4</i><b>미리<br>알아 두세요</b><span>설치가 돌아가는 동안 같이 봐요</span></a>
 </div>
 <div class="down">아래로 내리면 그림이 움직이며 설명돼요</div>
</div>
</section>
"""

m = rd('index.html')
m = m.replace('<head>', '<head>\n<script>try{sessionStorage.setItem("brdIntro","1")}catch(e){}</script>', 1)   # 오프닝 영상 건너뜀
m = re.sub(r'<title>.*?</title>', '<title>퍼스널 OS 설치 당일 안내 · PART 1 — 브랜디움 BRAND!UM</title>', m, 1)
m = m.replace('<meta property="og:url" content="https://mybrandium.com/">', '<meta property="og:url" content="https://mybrandium.com/brief/"><meta name="robots" content="noindex">')
m = m.replace('</head>', COMMON_CSS + '\n<style>#outputs,#end,#about,footer.sf{display:none!important}</style>\n</head>', 1)
m = m.replace('<div id="heroWrap">', bar('1') + INTRO + '<div id="heroWrap">', 1)
i = m.index('<section id="end"')
m = m[:i] + nxt('2', '왜 퍼스널 OS인가요', '/brief/2/') + '\n' + m[i:]
m = m.replace('</body>', HIDE_JS + '\n</body>', 1).replace('</head>', FRAME + '\n</head>', 1)
wr('brief/p1/index.html', m)

# ── 2부: 소개 페이지 ──
KEEP = ['pain', 'why', 'screen', 'team', 'grow']   # 대표님 캡처 12~19
o = rd('os/index.html')
o = re.sub(r'<title>.*?</title>', '<title>퍼스널 OS 설치 당일 안내 · PART 2 — 브랜디움 BRAND!UM</title>', o, 1)
hide = 'section[data-pg]:not(' + ','.join('#' + k for k in KEEP) + '){display:none!important}footer{display:none!important}'
top = ('<section class="brfnx" style="padding:130px 24px 40px"><div class="k">PART 2</div><h2>왜<br><em>퍼스널 OS</em>인가요</h2>'
       '<p style="color:#CBBBAD;font-size:18px;line-height:1.7">AI는 이미 많은데, 왜 하필 이 방식인지 같이 볼게요.</p></section>')
o = o.replace('</head>', COMMON_CSS + f'\n<style>{hide}</style>\n<meta name="robots" content="noindex">\n</head>', 1)
o = re.sub(r'(<body[^>]*>)', r'\1' + bar('2'), o, 1)
k0 = o.index('<section data-pg="os" class="o1" id="pain">')
o = o[:k0] + top + o[k0:]
j = o.index('<footer')
o = o[:j] + nxt('3', '오늘 진행 순서', '/brief/3/') + '\n' + o[j:]
o = o.replace('</body>', HIDE_JS + '\n</body>', 1).replace('</head>', FRAME + '\n</head>', 1)
wr('brief/p2/index.html', o)

# ── 3부: 예전 brief 의 PART 2·3 을 새 톤으로 ──
b = rd('_src/brief_old.html')
sec = re.findall(r'<section class="s[^"]*"[^>]*>.*?</section>', b, re.S)
start = next(k for k, s in enumerate(sec) if 'data-part="2"' in s)
keep = sec[start:]
keep = [s.replace('data-t="PART 2 · 오늘 진행 순서" data-part="2"', 'data-t="PART 3 · 오늘 진행 순서" data-part="3"')
         .replace('data-t="PART 3 · 미리 알아 두세요" data-part="3"', 'data-t="PART 4 · 미리 알아 두세요" data-part="4" id="p4"')
         .replace('>PART 2<', '>PART 3<').replace('>PART 3<', '>PART 3<') for s in keep]
keep = [s.replace('<div class="lab">PART 3</div><h1>미리', '<div class="lab">PART 4</div><h1>미리') for s in keep]
a0 = b.index(sec[0]); a1 = b.index(sec[-1]) + len(sec[-1])
keep = [re.sub(r'<div class="lab">PART \d</div>', '<div class="lab">PART 4</div>', s) if 'data-part="4"' in s else s for s in keep]
keep = [s.replace('<p>이 자료 PART 3</p>', '<p>이 자료 PART 4</p>') for s in keep]
b = b[:a0] + '\n\n'.join(keep) + b[a1:]
# 옛 크림·흰 바탕 → 새 톤(짙은 카드)
for c, d in (('#fff8e6', '#1c1816'), ('#efe5da', '#1c1816'), ('#f4ebe1', '#1c1816'), ('#f3ece4', '#1c1816'), ('#efe7dc', '#1c1816'),
             ('#ffd9d2', '#3a1d22')):
    b = b.replace('background:' + c, 'background:' + d)
b = re.sub(r'background:#fff(?![0-9a-fA-F])', 'background:#24201E', b)
b = re.sub(r'background:#(efe|f7f|fff8)(?![0-9a-fA-F])', 'background:#1c1816', b)
b = b.replace('src="../guide/', 'src="/guide/').replace("src='../guide/", "src='/guide/")
b = re.sub(r'(<div class="lab">)<b>\d+</b>', r'\1', b)   # 옛 장 번호 배지 뺌
b = re.sub(r'<title>.*?</title>', '<title>퍼스널 OS 설치 당일 안내 · PART 3·4 — 브랜디움 BRAND!UM</title>', b, 1)
NEWTONE = """<style id="newtone">/* 12/22 대표님: 새 브랜디움 톤(검정·민트·크림)으로 통일 */
.s{background:#0d0a09!important;color:#fff8e6}
.s:not(.dark){background:radial-gradient(ellipse at 80% 0%,#17140f 0%,#0d0a09 55%)!important}
.lab{color:#7FEFBD!important;letter-spacing:.42em!important}
.lab b{background:#7FEFBD;color:#0d0a09}
h2 em,h1 em{background:none!important;color:#7FEFBD}
p.lead{color:#CBBBAD!important}p.lead b{color:#fff8e6!important}
.small{color:#8F7D75!important}
.card,.step{background:#24201E!important;border:1px solid rgba(255,248,230,.1)!important;color:#fff8e6}
.card p,.step p{color:#CBBBAD!important}
.card b,.step b{color:#fff8e6}
.step .n{background:#7FEFBD!important;color:#0d0a09!important}
.box{background:#13201b!important;color:#e9fbf2!important;border:1px solid #2f6b53}
.box b{color:#7FEFBD!important}
.cmp .a{background:#24201E!important;color:#CBBBAD}.cmp .b{background:#13201b!important;border:2px solid #7FEFBD!important;color:#fff8e6}
.cmp li{border-top-color:rgba(255,248,230,.12)!important}
.cmp .b li:before{color:#7FEFBD!important}
.tag{background:#7FEFBD!important;color:#0d0a09!important}
.shot{border-color:rgba(255,248,230,.12)!important;box-shadow:0 10px 40px rgba(0,0,0,.5)!important}
.foot{color:#8F7D75!important}
:root{--ink:#fff8e6;--sand:rgba(255,248,230,.12);--mute:#8F7D75}
.s.dark,.s{color:#fff8e6}
.t h3,.card h3,.step h3,.cmp h3{color:#fff8e6!important}
.t p{color:#CBBBAD!important}.t .k{color:#7FEFBD!important}
.t.hl{background:#7FEFBD!important;border-color:#7FEFBD!important}.t.hl *{color:#0d0a09!important}
.news{border-color:#7FEFBD!important;color:#fff8e6}
.step .n,.box,.lab b,.tag{--ink:#0d0a09}
.box{color:#e9fbf2!important}
table td,table th{border-color:rgba(255,248,230,.12)!important;color:#fff8e6}
.s [style*="color:#5"],.s [style*="color: #5"]{color:#CBBBAD!important}
.s [style*="background:#fff"],.s [style*="background: #fff"]{background:#24201E!important;color:#fff8e6!important}
.s [style*="background:#efe"],.s [style*="background:#f7f"],.s [style*="background:#fff8"],.s [style*="background:var(--paper)"]{background:#24201E!important;color:#fff8e6!important}
</style>"""
exec(open(os.path.join(R, '_src/brief_deck.py'), encoding='utf-8').read())
