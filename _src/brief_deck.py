# brief_build.py 가 마지막에 불러 씀(변수 b·NEWTONE·R·wr 사용)
# 12/22 밤 대표님: 스크롤 말고 옆으로 넘기며 한 섹션씩 · 파트마다 간지 · PART 4에 '쓸수록 매니저가 더 많이' 그래프
#  - 홈페이지 섹션은 /brief/p1/·/brief/p2/ 를 덱 안 화면(iframe)으로 띄우고, 장마다 그 섹션으로 옮겨 모션을 저절로 재생
#  - 섹션 위치(y0→y1)는 1600×900 화면 기준. 사이트 섹션 높이가 바뀌면 /tmp/sample.py 로 다시 재서 고침
import re, math

old = re.findall(r'<section class="s[^"]*"[^>]*>.*?</section>', b, re.S)
OLD = {re.search(r'data-t="([^"]*)"', x).group(1): x for x in old}
PN = [('1', '퍼스널 OS는<br><em>무엇인가요</em>', '퍼스널 OS는 무엇인가요', 'AI 위의 OS — 채팅 AI와 무엇이 다른지 볼게요'),
      ('2', '왜<br><em>퍼스널 OS</em>인가요', '왜 퍼스널 OS인가요', 'AI는 이미 많은데, 왜 하필 이 방식인지 볼게요'),
      ('3', '오늘<br><em>진행 순서</em>', '오늘 진행 순서', '설계도 확인 → 설치 → 연결 → 첫 대화 → 마무리'),
      ('4', '설치하는 동안,<br><em>미리 알아 두세요</em>', '미리 알아 두세요', '설치가 돌아가는 동안 같이 봐요. 기다리는 시간 없이 딱 맞게 끝나요')]


def dv(n):
    _, h, t, sub = PN[int(n) - 1]
    row = ''.join(f'<span class="{"on" if k == n else ""}"><i>0{k}</i>{tt}</span>' for k, _, tt, _ in PN)
    return (f'<section class="s dark dv" data-t="PART {n} · {t}" data-part="{n}" data-p="{n}">'
            f'<div class="dvn">0{n}</div><div class="dvw"><div class="lab">PART {n}</div><h1>{h}</h1><p class="lead">{sub}</p></div>'
            f'<div class="dvp">{row}</div></section>')


def fr(f, p, t, y0, y1=None):
    return f'<section class="s fr" data-t="{t}" data-f="{f}" data-p="{p}" data-y0="{y0}" data-y1="{y1 or y0}"></section>'


COVER = '''<section class="s dark cv" data-t="시작 · 이 자료를 먼저 보는 이유">
 <div class="lab">BEFORE WE START · 설치 전에 5분</div>
 <h1>오늘 이 컴퓨터에<br><em>무엇을 설치하는지</em><br>먼저 보여드릴게요</h1>
 <p class="lead">설치를 시작하기 전에, 이 컴퓨터에 들어갈 <b>퍼스널 OS가 무엇이고 어떻게 일하는지</b> 짧게 같이 볼게요.<br>알고 시작하면 설치하는 동안 <b>무엇이 생기는지 하나씩 보이고</b>, 끝나자마자 바로 일을 맡기실 수 있어요.</p>
 <div class="cps">''' + ''.join(
    f'<a href="#" data-goto="{n}"{" class=hl" if n == "1" else ""}><i>PART {n}</i><b>{t}</b><span>{sub}</span></a>' for n, _, t, sub in PN) + '''</div>
 <div class="hint">→ 키 · 클릭 · 옆으로 밀기로 넘겨요</div>
</section>'''

# ── PART 4 새 장: 쓸수록 내 일은 줄고, 매니저가 하는 일은 늘어요 ──
X0, X1, YB, YT = 70, 720, 450, 80
sg = lambda t: 1 / (1 + math.exp(-(t - .34) * 10))
me = lambda t: .88 - .76 * sg(t)
mg = lambda t: .12 + .76 * sg(t)
P = lambda t, v: (X0 + t * (X1 - X0), YB - v * (YB - YT))
ts = [k / 60 for k in range(61)]
line = lambda f: 'M' + ' L'.join(f'{P(t, f(t))[0]:.1f} {P(t, f(t))[1]:.1f}' for t in ts)
area = lambda f: line(f) + f' L{X1} {YB} L{X0} {YB} Z'
cx, cy = P(.34, .5)
dots = ''.join(f'<g class="pt" style="animation-delay:{1.1 + k * .25:.2f}s"><circle cx="{P(t, mg(t))[0]:.1f}" cy="{P(t, mg(t))[1]:.1f}" r="7"/>'
               f'<text x="{P(t, mg(t))[0] - 14:.1f}" y="{P(t, mg(t))[1] - 18:.1f}" text-anchor="middle">{w}</text></g>'
               for k, (t, w) in enumerate(((.13, '+지침'), (.24, '+단가'), (.5, '+말투'), (.72, '+거래처'))))
xl = ''.join(f'<text x="{P(t, 0)[0]:.1f}" y="{YB + 30}" text-anchor="middle" class="ax">{w}</text>'
             for t, w in ((0, '설치 날'), (.15, '1주'), (.3, '2주'), (.6, '1달'), (.97, '3달~')))
LEARN = f'''<section class="s" data-t="쓸수록 매니저가 더 많이 해요" id="learn">
 <div class="lab">LEARNING CURVE · 쓸수록</div>
 <div class="lw">
  <div class="lt">
   <h2>처음엔 <em>알려 주는 시간</em>,<br>그다음부턴 <em>맡기는 시간</em></h2>
   <p class="lead">처음엔 대표님이 내 일을 알려 주고, 매니저가 대표님을 배우는 시간이 필요해요.<br><b>지침·단가·말투·거래처가 쌓일수록</b> 대표님 손은 줄고, 매니저가 대신하는 일이 늘어나요.</p>
   <div class="lg"><span class="me">대표님이 직접 하는 일</span><span class="mg">매니저가 대신하는 일</span></div>
  </div>
  <svg viewBox="0 0 760 500" class="lc" aria-label="처음 2주는 대표님이 알려 주는 시간, 데이터가 쌓일수록 매니저가 대신하는 일이 늘어나요">
   <defs><linearGradient id="lcM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FEFBD" stop-opacity=".38"/><stop offset="1" stop-color="#7FEFBD" stop-opacity="0"/></linearGradient>
   <linearGradient id="lcP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E5137E" stop-opacity=".3"/><stop offset="1" stop-color="#E5137E" stop-opacity="0"/></linearGradient></defs>
   <rect x="{X0}" y="{YT - 30}" width="{P(.3, 0)[0] - X0:.1f}" height="{YB - YT + 30}" rx="10" class="zone"/>
   <text x="{(X0 + P(.3, 0)[0]) / 2:.1f}" y="{YB - 16}" text-anchor="middle" class="zt">알려 주는 시간 · 처음 2주</text>
   <line x1="{X0}" y1="{YB}" x2="{X1 + 10}" y2="{YB}" class="axl"/><line x1="{X0}" y1="{YT - 34}" x2="{X0}" y2="{YB}" class="axl"/>
   <text x="{X0 - 14}" y="{YT - 40}" class="ax" text-anchor="start">일의 양 ↑</text>{xl}
   <path d="{area(me)}" fill="url(#lcP)" class="ar"/><path d="{area(mg)}" fill="url(#lcM)" class="ar"/>
   <path d="{line(me)}" class="ln lme"/><path d="{line(mg)}" class="ln lmg"/>
   {dots}
   <g class="cx"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="11"/><rect x="{cx + 18:.1f}" y="{cy - 58:.1f}" width="236" height="40" rx="20"/><text x="{cx + 136:.1f}" y="{cy - 32:.1f}" text-anchor="middle">이때부터 맡기는 쪽이 더 커져요</text></g>
  </svg>
 </div>
 <div class="box">쌓인 기록이 곧 매니저의 실력이에요 — 그래서 <b>처음 몇 주는 일부러 많이 맡기고, 고쳐서 말해 주세요.</b> <span style="opacity:.6;font-size:.8em">(예시 그림)</span></div>
</section>'''

S1 = [dv('1'),
      fr(1, 1, 'AI 위의 OS', 982),
      fr(1, 1, '채팅창 AI엔 겨우 40%', 1882, 3382),
      fr(1, 1, 'AI를 잘 쓰는 사람들은 이미 이렇게', 4782, 5450),
      fr(1, 1, 'AI 회사 3곳이 내놓은 일하는 AI', 6182, 6882),
      fr(1, 1, 'Claude는 엔진, 퍼스널 OS는 회사', 7882, 9382),
      fr(1, 1, '새 AI가 나와도 조급하지 않은 이유', 13842, 14542),
      fr(1, 1, '차이는 그 다음 — AI 에이전트', 14942, 15242),
      fr(1, 1, '배우지 말고 시키세요', 17042, 17342),
      fr(1, 1, '한 장 요약 — 내 컴퓨터에 설치된 우리 회사', 24742, 25742),
      fr(1, 1, '내 컴퓨터가 우리 회사 본사', 27142, 27842)]
S2 = [dv('2'),
      fr(2, 2, '이런 장면, 익숙하시죠?', 360),
      fr(2, 2, 'AI도 계단이 있어요', 980, 1120),
      fr(2, 2, '그래서 퍼스널 OS여야 하는 이유', 1800, 4050),
      fr(2, 2, '대시보드는 내 업무에 맞게', 4420, 4700),
      fr(2, 2, '말은 한 사람에게, 일은 부서가', 6300, 7650),
      fr(2, 2, '같은 AI도 키우는 사람이 차이', 9000, 10350),
      fr(2, 2, '대표님과 매니저, 역할을 나눠요', 10800, 11250)]
p3 = [OLD[k] for k in OLD if 'data-part' not in OLD[k]]
t3 = ['오늘 이렇게 진행해요', '설계도 확인', '준비물 · 시작 전 체크']
S3 = [dv('3')] + [OLD[k] for k in t3]
r4 = [x for x in p3 if re.search(r'data-t="([^"]*)"', x).group(1) not in t3]
k2 = next(k for k, x in enumerate(r4) if '버티는 요령' in x)
S4 = [dv('4')] + r4[:k2] + [LEARN] + r4[k2:]
SL = [COVER] + S1 + S2 + S3 + S4

DECK_CSS = '''<style id="deckx">
.fl{position:absolute;left:0;top:0;width:1600px;height:900px;border:0;display:block;visibility:hidden;pointer-events:none;background:#0d0a09;border-radius:6px;z-index:1}
.fl.on{visibility:visible;pointer-events:auto}.s{z-index:2}
#plab{position:absolute;left:34px;top:26px;z-index:4;font:700 13px 'Josefin Sans',Pretendard;letter-spacing:.3em;color:#7FEFBD;background:rgba(13,10,9,.78);border:1px solid rgba(127,239,189,.35);padding:9px 14px 7px;border-radius:99px;display:none}
.cv h1{font-size:76px;margin:6px 0 26px}.cv .lead{font-size:24px;max-width:1100px}
.cps{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:40px}
.cps a{display:block;text-decoration:none;color:#fff8e6;background:#24201E;border:1px solid rgba(255,248,230,.1);border-radius:20px;padding:24px 26px 26px;transition:border-color .3s,transform .3s}
.cps a:hover{border-color:#7FEFBD;transform:translateY(-3px)}.cps a.hl{background:#13201b;border-color:#2f6b53}
.cps i{font:700 14px 'Josefin Sans';letter-spacing:.3em;color:#7FEFBD;font-style:normal}
.cps b{display:block;font-size:26px;font-weight:800;margin:10px 0 8px;letter-spacing:-.02em}.cps span{font-size:17px;color:#8F7D75;line-height:1.5}
.cv .hint{position:absolute;right:96px;bottom:40px;font-size:17px;color:#8F7D75}
.dv{justify-content:center}.dv .dvn{position:absolute;right:70px;top:50%;transform:translateY(-54%);font:700 520px/1 'Josefin Sans';letter-spacing:-.04em;color:transparent;-webkit-text-stroke:2px rgba(127,239,189,.28)}
.dv .dvw{position:relative}.dv h1{font-size:96px;margin:4px 0 26px}.dv .lead{font-size:26px}
.dv .dvp{position:absolute;left:96px;right:96px;bottom:54px;display:flex;gap:10px}
.dv .dvp span{flex:1;border-top:3px solid rgba(255,248,230,.14);padding-top:14px;font-size:17px;font-weight:700;color:#8F7D75}
.dv .dvp span i{font:700 14px 'Josefin Sans';font-style:normal;letter-spacing:.2em;margin-right:10px}
.dv .dvp span.on{border-color:#7FEFBD;color:#fff8e6}.dv .dvp span.on i{color:#7FEFBD}
.s.on.dv .dvn{animation:dvIn 1s cubic-bezier(.2,.8,.2,1) both}.s.on.dv .dvw{animation:dvUp .8s .1s cubic-bezier(.2,.8,.2,1) both}
@keyframes dvIn{from{opacity:0;transform:translate(60px,-54%)}to{opacity:1;transform:translate(0,-54%)}}@keyframes dvUp{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
#learn .lw{display:grid;grid-template-columns:.95fr 1.25fr;gap:40px;align-items:center;flex:1}
#learn h2{font-size:52px;margin-bottom:24px}#learn .lead{font-size:22px}
#learn .lg{display:flex;gap:22px;margin-top:28px;font-size:19px;font-weight:700}
#learn .lg span:before{content:'';display:inline-block;width:28px;height:5px;border-radius:3px;margin-right:10px;vertical-align:middle}
#learn .lg .me:before{background:#E5137E}#learn .lg .mg:before{background:#7FEFBD}
.lc{width:100%;height:auto;overflow:visible}
.lc .zone{fill:rgba(127,239,189,.06);stroke:rgba(127,239,189,.3);stroke-dasharray:6 6}
.lc .zt{fill:#7FEFBD;font:700 17px Pretendard}.lc .ax{fill:#8F7D75;font:600 16px Pretendard}.lc .axl{stroke:#3a322f;stroke-width:2}
.lc .ln{fill:none;stroke-width:5;stroke-linecap:round;stroke-dasharray:1400;stroke-dashoffset:1400}
.lc .lme{stroke:#E5137E}.lc .lmg{stroke:#7FEFBD}.lc .ar{opacity:0}
.lc .pt circle{fill:#0d0a09;stroke:#7FEFBD;stroke-width:3}.lc .pt text{fill:#7FEFBD;font:800 17px Pretendard}.lc .pt{opacity:0}
.lc .cx circle{fill:#fff8e6}.lc .cx rect{fill:#fff8e6}.lc .cx text{fill:#0d0a09;font:800 16px Pretendard}.lc .cx{opacity:0}
.s.on .lc .ln{animation:lcDraw 1.6s .2s cubic-bezier(.4,.1,.2,1) forwards}.s.on .lc .lmg{animation-delay:.45s}
.s.on .lc .ar{animation:lcFade 1s 1s forwards}.s.on .lc .pt{animation:lcPop .5s forwards}.s.on .lc .cx{animation:lcPop .5s 2.2s forwards}
@keyframes lcDraw{to{stroke-dashoffset:0}}@keyframes lcFade{to{opacity:1}}@keyframes lcPop{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
#ui{z-index:7}
</style>'''

DECK_JS = '''<script>
const S=[...document.querySelectorAll('.s')],deck=document.getElementById('deck'),FL={1:document.getElementById('f1'),2:document.getElementById('f2')},PL=document.getElementById('plab');
const PN={1:'PART 1 · 퍼스널 OS는 무엇인가요',2:'PART 2 · 왜 퍼스널 OS인가요',3:'PART 3 · 오늘 진행 순서',4:'PART 4 · 미리 알아 두세요'};
let i=-1,raf=0,tok=0;
function fit(){const k=Math.min(innerWidth/1600,(innerHeight-8)/900);deck.style.transform='scale('+k+')';}
const el=s=>s.dataset.f?FL[s.dataset.f]:s;
const win=s=>{try{return FL[s.dataset.f].contentWindow}catch(e){return null}};
function jump(s){const w=win(s);if(w)w.scrollTo({top:+s.dataset.y0,behavior:'instant'});}
function play(s,t){cancelAnimationFrame(raf);const y0=+s.dataset.y0,y1=+s.dataset.y1;if(y1===y0)return;const w=win(s);if(!w)return;
 const d=Math.min(6500,Math.max(1400,(y1-y0)*2.4));let st=0;
 const step=ts=>{if(t!==tok)return;if(!st)st=ts+450;const p=Math.min(1,Math.max(0,(ts-st)/d));const e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
  w.scrollTo({top:y0+(y1-y0)*e,behavior:'instant'});if(p<1)raf=requestAnimationFrame(step)};raf=requestAnimationFrame(step);}
const show=(e,on)=>e.classList.toggle('on',on);
const IN=d=>[{transform:'translateX('+(90*d)+'px)',opacity:0},{transform:'none',opacity:1}],OUT=d=>[{transform:'none',opacity:1},{transform:'translateX('+(-90*d)+'px)',opacity:0}];
function ui(b){document.getElementById('pn').textContent=(i+1)+' / '+S.length;document.getElementById('bar').style.width=((i+1)/S.length*100)+'%';
 history.replaceState(null,'','#'+(i+1));if(b.dataset.f){PL.textContent=PN[b.dataset.p];PL.style.display='block'}else PL.style.display='none';}
function go(n,inst){n=Math.max(0,Math.min(S.length-1,n));if(n===i)return;const d=n>i?1:-1,a=S[i],b=S[n],t=++tok;cancelAnimationFrame(raf);
 const ea=a?el(a):null,eb=el(b);i=n;ui(b);
 const enter=()=>{if(b.dataset.f)jump(b);show(eb,true);if(!inst)eb.animate(IN(d),{duration:430,easing:'cubic-bezier(.2,.8,.2,1)'});if(b.dataset.f){play(b,t);setTimeout(()=>{if(t!==tok)return;const w=win(b);if(w&&+b.dataset.y0===+b.dataset.y1&&Math.abs(w.scrollY-b.dataset.y0)>40)jump(b)},900);}};
 if(!ea||inst){S.forEach(s=>{const e=el(s);if(e!==eb)show(e,false)});enter();return;}
 if(ea===eb){const o=ea.animate(OUT(d),{duration:200,easing:'ease-in',fill:'forwards'});o.onfinish=()=>{o.cancel();if(t!==tok)return;enter();};}
 else{const o=ea.animate(OUT(d),{duration:280,easing:'ease-in'});o.onfinish=()=>{if(el(S[i])!==ea)show(ea,false)};enter();}}
let lock=0;function wheel(e){e.preventDefault();const now=Date.now(),q=now>lock;lock=now+380;if(!q)return;const v=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY;if(Math.abs(v)<4)return;go(i+(v>0?1:-1));}
function key(e){if(document.getElementById('toc').style.display==='block'){if(e.key==='Escape')toc(false);return}
 if(['ArrowRight','ArrowDown',' ','PageDown','Enter'].includes(e.key)){e.preventDefault();go(i+1)}
 if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(e.key)){e.preventDefault();go(i-1)}
 if(e.key==='Home')go(0);if(e.key==='End')go(S.length-1);if(e.key==='m'||e.key==='M')toc(true);if(e.key==='f'||e.key==='F')full();}
let tx=null;const ts=e=>tx=e.touches[0].clientX,te=e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>40)go(i+(d<0?1:-1));tx=null;};
addEventListener('resize',fit);fit();addEventListener('keydown',key);addEventListener('wheel',wheel,{passive:false});
addEventListener('touchstart',ts,{passive:true});addEventListener('touchend',te);
document.getElementById('nx').onclick=()=>go(i+1);document.getElementById('pv').onclick=()=>go(i-1);
document.getElementById('stage').addEventListener('click',e=>{if(e.target.closest('a,button'))return;(e.clientX>innerWidth*0.3?go(i+1):go(i-1));});
document.querySelectorAll('[data-goto]').forEach(a=>a.onclick=e=>{e.preventDefault();e.stopPropagation();go(S.findIndex(s=>s.dataset.part===a.dataset.goto))});
Object.entries(FL).forEach(([k,f])=>f.addEventListener('load',()=>{const w=f.contentWindow;
 w.addEventListener('keydown',key);w.addEventListener('wheel',wheel,{passive:false});w.addEventListener('touchstart',ts,{passive:true});w.addEventListener('touchend',te);
 w.document.addEventListener('click',e=>{if(e.target.closest('a,button'))return;e.preventDefault();go(i+(e.clientX>480?1:-1))},true);
 const c=S[i];if(c&&c.dataset.f===k){jump(c);play(c,tok)}}));
function full(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen();}
document.getElementById('fs').onclick=full;
function toc(on){document.getElementById('toc').style.display=on?'block':'none';}
document.getElementById('tb').onclick=()=>toc(true);document.getElementById('toc').onclick=e=>{if(e.target.id==='toc')toc(false)};
(function(){let h='';S.forEach((s,k)=>{if(s.dataset.part)h+='<h4>'+s.dataset.t+'</h4>';else if(k===0)h+='<h4>시작</h4>';
  if(!s.dataset.part)h+='<a href="#'+(k+1)+'" data-k="'+k+'"><i>'+(k+1)+'</i>'+s.dataset.t+'</a>';});
  const tin=document.getElementById('tocin');tin.innerHTML=h;tin.querySelectorAll('a').forEach(a=>a.onclick=e=>{e.preventDefault();go(+a.dataset.k);toc(false);});})();
go(Math.max(0,(parseInt(location.hash.slice(1))||1)-1),true);
</script>'''

d = b
a0 = d.index(old[0]); a1 = d.index(old[-1]) + len(old[-1])
d = d[:a0] + '<iframe class="fl" id="f1" src="/brief/p1/" title="퍼스널 OS 소개 1"></iframe><iframe class="fl" id="f2" src="/brief/p2/" title="퍼스널 OS 소개 2"></iframe><div id="plab"></div>\n' + '\n\n'.join(SL) + d[a1:]
d = re.sub(r'<script>\s*const S=\[\.\.\.document.*?</script>', lambda mm: DECK_JS, d, 1, re.S)
d = re.sub(r'<title>.*?</title>', '<title>퍼스널 OS 설치 당일 안내 — 브랜디움 BRAND!UM</title>', d, 1)
d = d.replace('</head>', NEWTONE + '\n' + DECK_CSS + '\n<meta name="robots" content="noindex">\n</head>', 1)
wr('brief/index.html', d)
RD = '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><script>location.replace("/brief/")</script><a href="/brief/">브리프로</a>'
wr('brief/2/index.html', RD); wr('brief/3/index.html', RD)
print('deck slides', len(SL), 'part3', len(S3), 'part4', len(S4))
