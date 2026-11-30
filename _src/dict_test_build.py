"""OS 활용 사전(dict/) · 나의 OS 유형 테스트(test/) 페이지 만들기 (2026-11-30 대표님)
use/index.html 의 머리(메뉴·글꼴·색)와 꼬리(푸터)를 그대로 빌려 와서 본문만 바꾼다. 데이터는 use/dict.json.
2026-11-30 2판(대표님): 사전 = 문장형 고르기("나는 [직업 ▾] 이고, [업무 ▾] 일이 제일 번거로워요") + 업무별 묶음 + 접힌 카드,
  메뉴에 TEST 를 따로(PERSONAL OS 묶음에서 뺌), 메인에 테스트 바로 해 보기 칸(#ostest, 1번 질문을 메인에서 고르면 test/?j= 로 이어짐).
  메뉴·메인 칸은 이 스크립트가 다른 페이지에도 넣어 준다(여러 번 돌려도 한 번만 들어감).
다시 만들 때: python3 _src/dict_test_build.py"""
import os, re, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAV_PAGES = ['index.html', 'os/index.html', 'how/index.html', 'setup/index.html', 'use/index.html', 'chips/index.html', 'class/index.html']

def nav_fix(t):
    """PERSONAL OS 묶음의 '유형 테스트'를 빼고, 위 메뉴에 TEST 를 따로 둔다(SETUP 앞)."""
    t = t.replace('<a href="test/">유형 테스트</a>', '').replace('<a href="test/" class="cur">유형 테스트</a>', '')
    if '>TEST</a>' not in t:
        t = re.sub(r'(<a href="setup/"[^>]*>SETUP</a>)', r'<a href="test/">TEST</a>\1', t, count=1)
    if 'id="navtest"' not in t:   # 메뉴 5개가 휴대폰 한 줄에 들어가게
        t = t.replace('</head>', '<style id="navtest">@media(max-width:700px){nav .links>a,nav .links .ddt{white-space:nowrap}}@media(max-width:430px){nav .links{font-size:13px;letter-spacing:0}nav .links>a,nav .links .ddt{padding:4px 2px 5px}}</style>\n</head>', 1)
    return t

for f in NAV_PAGES:
    fp = os.path.join(R, f)
    t0 = open(fp, encoding='utf-8').read(); t1 = nav_fix(t0)
    if t1 != t0: open(fp, 'w', encoding='utf-8').write(t1)
bp = os.path.join(R, '_src/build.py')   # 원본 메뉴(build.py NAV_HTML)도 같게
b0 = open(bp, encoding='utf-8').read()
b1 = b0.replace('<a href=\\"test/\\">유형 테스트</a>', '')
if '>TEST</a>' not in b1:
    b1 = b1.replace('<a href=\\"setup/\\">SETUP</a>', '<a href=\\"test/\\">TEST</a><a href=\\"setup/\\">SETUP</a>')
if b1 != b0: open(bp, 'w', encoding='utf-8').write(b1)

src = open(os.path.join(R, 'use/index.html'), encoding='utf-8').read()
L = src.split('\n')
i_wrap = next(i for i, l in enumerate(L) if l.strip() == '<div class="wrap">')
head = '\n'.join(L[:i_wrap + 1])
foot_i = next(i for i, l in enumerate(L) if l.startswith('<footer>'))
footer = '\n'.join(L[foot_i:foot_i + 3])
nav_js = src[src.index('<script id="ddnavjs">'):src.index('</body>')]

def page(pg, title, desc, body, css, js):
    h = head.replace('<body data-pg="use">', f'<body data-pg="{pg}">')
    h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', h, count=1)
    h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', h, count=1)
    h = h.replace('<a href="use/" class="cur">활용 사례</a>', '<a href="use/">활용 사례</a>')
    if pg == 'test':
        h = h.replace('class="ddt on"', 'class="ddt"').replace('<a href="test/">TEST</a>', '<a href="test/" class="on">TEST</a>')
    else:
        h = h.replace('<a href="%s/">' % pg, '<a href="%s/" class="cur">' % pg)
    h = h.replace('</head>', f'<style>{css}</style>\n</head>', 1)
    return h + '\n' + body + '\n</div>\n' + footer + '\n<script>' + js + '</script>\n' + nav_js + '</body>\n</html>\n'

COMMON_CSS = """
.dhead{background:var(--cream);padding:64px calc(var(--frame) + 14px) 46px;border-radius:0 0 28px 28px}
.dhead .label{display:inline-block;margin-bottom:12px}.dhead h1{font-size:clamp(32px,5.6vw,58px);line-height:1.15;letter-spacing:-.02em}
.dhead p{margin-top:14px;font-size:16.5px;opacity:.78;max-width:680px;line-height:1.7}
.dbody{background:#fffbea;border-radius:28px;margin-top:14px;padding:34px max(28px,calc((100% - 1180px)/2)) 80px}
.chipset{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 18px}
.chipset button{font:700 14px Pretendard;padding:8px 14px;border-radius:99px;border:2px solid var(--ink);background:#fff;color:var(--ink);cursor:pointer}
.chipset button.on{background:var(--ink);color:#fffaf0}
.flabel{font:800 13px Pretendard;letter-spacing:.06em;opacity:.6;margin-top:6px}
.srch{width:100%;max-width:420px;font:600 15px Pretendard;padding:12px 16px;border:2px solid var(--ink);border-radius:14px;background:#fff;margin:4px 0 14px}
.dcount{font-size:14px;opacity:.65;margin:6px 0 14px}
.dgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
@media(max-width:980px){.dgrid{grid-template-columns:1fr 1fr}}@media(max-width:640px){.dgrid{grid-template-columns:1fr}}
.dc{background:#fff;border:2px solid var(--ink);border-radius:20px;padding:18px 18px 16px;display:flex;flex-direction:column;gap:8px;scroll-margin-top:90px}
.dc:target{box-shadow:0 0 0 4px var(--butter2)}
.dc .bd{position:static;display:flex;gap:6px;flex-wrap:wrap;background:none;padding:0;font-size:inherit;letter-spacing:0;color:inherit}
.dc .bd span{font:800 11.5px Pretendard;padding:3px 9px;border-radius:99px;border:1.5px solid var(--ink)}
.dc .bd .case{background:var(--ink);color:#fffaf0}.dc .bd .ex{background:#fffaf0}.dc .bd .ok{background:#cfe3c4}.dc .bd .warn{background:#feefb8}
.dc h3{font-size:18px;line-height:1.4}
.dc .row{font-size:14px;line-height:1.65}.dc .row b{display:inline-block;min-width:68px;font-size:12.5px;opacity:.6}
.dc .bef{opacity:.7}.dc .hm{background:#fff7e6;border-radius:10px;padding:7px 10px;font-size:13.5px}
.dc .cd{font-size:12.5px;opacity:.7}
.dc .tg{font-size:12px;font-weight:600;opacity:.55;margin-top:auto}
.dcta{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;background:var(--ink);color:#fffaf0;border-radius:22px;padding:22px 24px;margin:30px 0 0}
.dcta b{font-size:19px}.dcta a{background:var(--butter2);color:var(--ink);font:800 15px Pretendard;padding:12px 20px;border-radius:14px;text-decoration:none}
.dnote{font-size:13px;opacity:.65;margin-top:16px;line-height:1.7}
"""

DICT_CSS = """
.sent{background:#fff;border:2px solid var(--ink);border-radius:24px;padding:22px 26px;font-size:clamp(20px,3vw,31px);font-weight:800;line-height:2;letter-spacing:-.015em;box-shadow:6px 6px 0 var(--ink);word-break:keep-all}
.sent .pk{font:inherit;font-size:.9em;display:inline-flex;align-items:center;gap:6px;padding:0 12px 0 14px;margin:0 3px;border:2px solid var(--ink);border-radius:14px;background:var(--butter2);color:var(--ink);cursor:pointer;line-height:1.55;vertical-align:baseline;transition:transform .12s}
.sent .pk i{font-style:normal}.sent .pk:after{content:"▾";font-size:.62em;opacity:.65;margin-left:2px}
.sent .pk.empty{background:#fffbea;border-style:dashed;color:rgba(67,47,46,.62)}
.sent .pk:hover{transform:translateY(-2px)}
.stools{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin:20px 0 4px}
.stools .srch{margin:0;max-width:340px;border:1.5px solid rgba(67,47,46,.35);font-size:14.5px;padding:10px 14px}
.stools .rs{font:700 14px Pretendard;background:none;border:0;text-decoration:underline;cursor:pointer;color:var(--ink);opacity:.7;padding:4px}
.stools .tlink{margin-left:auto;font:800 14.5px Pretendard;color:var(--ink);text-decoration:none;border-bottom:2px solid var(--butter2)}
.dcount{font-size:15px;opacity:.8;margin:14px 0 0}.dcount b{font-weight:800}
.grp{margin-top:30px}
.gh{display:flex;align-items:center;gap:10px;font-size:20px;font-weight:900;padding-bottom:10px;border-bottom:2px solid var(--ink);margin-bottom:12px}
.gh i{font-style:normal;font-size:23px}.gh small{font:800 12.5px Pretendard;background:var(--ink);color:#fffaf0;border-radius:99px;padding:2px 9px}
.grp.real .gh small{background:var(--butter2);color:var(--ink);border:1.5px solid var(--ink)}
.grp.real .gh span{font:600 13.5px Pretendard;opacity:.6;margin-left:2px}
.acc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;align-items:start}
@media(max-width:760px){.acc{grid-template-columns:minmax(0,1fr)}}
.ac{min-width:0;background:#fff;border:2px solid var(--ink);border-radius:16px;scroll-margin-top:96px;transition:box-shadow .15s}
.ac summary{list-style:none;cursor:pointer;padding:13px 50px 13px 16px;position:relative;display:block}
.ac summary::-webkit-details-marker{display:none}
.ac summary b{display:block;font-size:16px;line-height:1.45}
.ac summary .st{display:inline-block;font:800 11px Pretendard;padding:2px 7px;border-radius:99px;border:1.5px solid var(--ink);background:#feefb8;margin-left:6px;vertical-align:2px;white-space:nowrap}
.ac summary em{display:block;font-style:normal;font-size:13.5px;opacity:.6;margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ac summary:after{content:"+";position:absolute;right:14px;top:50%;transform:translateY(-50%);width:26px;height:26px;border-radius:50%;border:1.5px solid var(--ink);display:flex;align-items:center;justify-content:center;font:800 17px Pretendard;line-height:1}
.ac[open] summary:after{content:"−";background:var(--ink);color:#fffaf0;top:24px}
.ac[open] summary em{display:none}
.ac[open]{box-shadow:4px 4px 0 var(--butter2)}
.ac:hover{box-shadow:3px 3px 0 rgba(67,47,46,.18)}.ac[open]:hover{box-shadow:4px 4px 0 var(--butter2)}
.ac .in{margin:0 16px;padding:12px 0 16px;border-top:1.5px dashed #e3d8c7;display:flex;flex-direction:column;gap:8px}
.ac .row{font-size:14px;line-height:1.65}.ac .row b{display:inline-block;min-width:68px;font-size:12.5px;opacity:.6}
.ac .bef{opacity:.72}.ac .hm{background:#fff7e6;border-radius:10px;padding:7px 10px;font-size:13.5px}
.ac .cd{font-size:12.5px;opacity:.72}.ac .tg{font-size:12px;font-weight:600;opacity:.55;line-height:1.7}
.ac.hl{box-shadow:0 0 0 4px var(--butter2)}
.dempty{background:#fff;border:2px dashed rgba(67,47,46,.35);border-radius:16px;padding:22px;margin-top:22px;font-size:15px}
.spop{position:absolute;z-index:200;background:#fffaf0;border:2px solid var(--ink);border-radius:18px;box-shadow:6px 6px 0 rgba(67,47,46,.25);padding:14px;max-height:72vh;overflow:auto}
.spop .gt{font:800 12.5px Pretendard;letter-spacing:.04em;opacity:.55;margin:12px 2px 6px}
.spop .go{display:flex;flex-wrap:wrap;gap:6px}
.spop button{font:700 14.5px Pretendard;padding:8px 12px;border-radius:12px;border:1.5px solid var(--ink);background:#fff;color:var(--ink);cursor:pointer;display:inline-flex;gap:6px;align-items:center}
.spop button i{font-style:normal}.spop button:hover{background:var(--cream)}.spop button.on{background:var(--ink);color:#fffaf0}
.spop .sh{font:900 17px Pretendard;margin-bottom:12px;display:flex;justify-content:space-between;align-items:center}
.spop .sh .x{font-size:13px;padding:6px 12px}
.spop.sheet{position:fixed;left:0;right:0;bottom:0;border-radius:22px 22px 0 0;max-height:80vh;padding:18px 16px calc(18px + env(safe-area-inset-bottom))}
.sdim{position:fixed;inset:0;background:rgba(40,28,27,.35);z-index:199}
"""

DICT_BODY = """<section class="dhead"><span class="label">OS DICTIONARY</span><h1>OS 활용 사전</h1><p>"내 일에도 쓸 수 있을까?" 아래 문장 한 줄만 채우면, 내 일에 맞는 활용법만 남겨 보여 드려요. <b>실제 사례</b>는 브랜디움이 실제로 한 일, 나머지는 같은 기능으로 할 수 있는 <b>활용 예시</b>예요.</p></section>
<div class="dbody">
 <div class="sent">나는 <button class="pk empty" id="pj">직업 고르기</button> 이고,<br><button class="pk empty" id="pw">업무 고르기</button> 일이 제일 번거로워요.</div>
 <div class="stools"><input class="srch" id="fq" placeholder="🔍 단어로 찾기 — 견적서, 문자, 블로그"><button class="rs" id="rs" hidden>처음부터 다시</button><a class="tlink" href="test/">잘 모르겠다면? 1분 유형 테스트 →</a></div>
 <div class="dcount" id="fc"></div>
 <div id="dg"></div>
 <div class="dcta"><b>내 일에 맞는 활용법만 골라 보고 싶다면?</b><a href="test/">1분 유형 테스트 하기 →</a></div>
 <p class="dnote">✅ 기본 설치에 들어 있고 시험한 기능 · ⚠ 조건이 있는 기능(서비스 연결·컴퓨터 켜짐·처음 한 번 로그인·확장 설치 등). 로그인·결제·발송·제출 같은 마지막 단계는 언제나 사람이 합니다. 새 활용법은 계속 더해집니다.</p>
</div>"""

DICT_JS = r"""
(async()=>{const D=await (await fetch('use/dict.json?v='+Date.now())).json();
const Jm=Object.fromEntries(D.jobs.map(x=>[x[0],x])),Wm=Object.fromEntries(D.works.map(x=>[x[0],x]));
const JG=(D.jobGroups||[['',D.jobs.map(x=>x[0])]]).map(g=>({t:g[0],o:g[1].map(k=>Jm[k]).filter(Boolean)}));
const q=new URLSearchParams(location.search);let sj=Jm[q.get('j')]?q.get('j'):'',sw=Wm[q.get('w')]?q.get('w'):'';
const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const $=id=>document.getElementById(id),pj=$('pj'),pw=$('pw'),fq=$('fq'),fc=$('fc'),dg=$('dg'),rs=$('rs');
let popEl=null,dimEl=null;
function closePop(){if(popEl){popEl.remove();popEl=null}if(dimEl){dimEl.remove();dimEl=null}document.removeEventListener('click',outside,true)}
function outside(e){if(popEl&&!popEl.contains(e.target)&&!e.target.closest('.pk'))closePop()}
function pop(a,title,groups,cur,allLabel,on){const same=popEl&&popEl._a===a;closePop();if(same)return;
 const p=document.createElement('div');p.className='spop';p._a=a;const sheet=innerWidth<640;
 const bt=o=>'<button data-k="'+o[0]+'" class="'+(cur===o[0]?'on':'')+'"><i>'+o[2]+'</i>'+esc(o[1])+'</button>';
 p.innerHTML=(sheet?'<div class="sh">'+title+'<button class="x" data-x="1">닫기</button></div>':'')+'<div class="go"><button data-k="" class="'+(cur?'':'on')+'">'+allLabel+'</button></div>'+groups.map(g=>(g.t?'<div class="gt">'+g.t+'</div>':'<div class="gt"></div>')+'<div class="go">'+g.o.map(bt).join('')+'</div>').join('');
 document.body.appendChild(p);popEl=p;
 if(sheet){p.classList.add('sheet');dimEl=document.createElement('div');dimEl.className='sdim';document.body.appendChild(dimEl)}
 else{const r=a.getBoundingClientRect(),W=Math.min(600,innerWidth-24);p.style.width=W+'px';let l=r.left+scrollX;l=Math.min(l,scrollX+innerWidth-12-W);l=Math.max(scrollX+12,l);p.style.left=l+'px';p.style.top=(r.bottom+scrollY+10)+'px'}
 p.onclick=e=>{const b=e.target.closest('button');if(!b)return;closePop();if(!b.dataset.x)on(b.dataset.k)};
 setTimeout(()=>document.addEventListener('click',outside,true),0)}
document.addEventListener('keydown',e=>{if(e.key==='Escape')closePop()});
function setPk(el,m,k,ph){if(k&&m[k]){el.innerHTML='<i>'+m[k][2]+'</i>'+esc(m[k][1]);el.classList.remove('empty')}else{el.textContent=ph;el.classList.add('empty')}}
function card(x){const ok=x.st==='✅';const jobs=x.jobs.includes('all')?'누구나':x.jobs.map(j=>Jm[j]?Jm[j][1]:'').filter(Boolean).join(' · ');
 return '<details class="ac" id="'+x.id+'"><summary><b>'+esc(x.title)+(ok?'':'<span class="st">⚠ 조건 있음</span>')+'</b><em>'+esc(x.did)+'</em></summary><div class="in"><div class="row bef"><b>예전엔</b>'+esc(x.before)+'</div><div class="row"><b>퍼스널 OS</b>'+esc(x.did)+'</div>'+(x.human?'<div class="hm">🙋 사람이 하는 일 · '+esc(x.human)+'</div>':'')+(x.cond?'<div class="cd">⚠ '+esc(x.cond)+'</div>':'')+'<div class="tg">'+(ok?'✅ 기본 기능':'⚠ 조건 있음')+' · '+x.works.map(w=>Wm[w]?Wm[w][2]+' '+Wm[w][1]:'').filter(Boolean).join(' · ')+'<br>👤 '+esc(jobs)+'</div></div></details>'}
function grp(cls,ic,t,sub,list){return list.length?'<div class="grp '+cls+'"><h3 class="gh"><i>'+ic+'</i>'+t+'<small>'+list.length+'</small>'+(sub?'<span>'+sub+'</span>':'')+'</h3><div class="acc">'+list.map(card).join('')+'</div></div>':''}
function draw(){setPk(pj,Jm,sj,'직업 고르기');setPk(pw,Wm,sw,'업무 고르기');
 const t=fq.value.trim().toLowerCase();
 const its=D.items.filter(x=>(!sj||x.jobs.includes('all')||x.jobs.includes(sj))&&(!sw||x.works.includes(sw))&&(!t||(x.title+x.before+x.did+(x.human||'')+(x.cond||'')).toLowerCase().includes(t)));
 const rk=x=>(sj&&x.jobs.includes(sj)?0:1);its.sort((a,b)=>rk(a)-rk(b));
 const cs=its.filter(x=>x.kind==='case'),ex=its.filter(x=>x.kind!=='case');
 let h=grp('real','⭐','이렇게 썼어요','브랜디움이 실제로 한 일',cs);
 D.works.forEach(w=>{h+=grp('',w[2],w[1],'',ex.filter(x=>sw?w[0]===sw:x.works[0]===w[0]))});
 dg.innerHTML=h||'<div class="dempty">이 조합에 맞는 활용법은 아직 없어요. 다른 걸 골라 보시거나, <a href="test/">1분 유형 테스트</a>로 찾아보세요.</div>';
 const sel=[sj&&Jm[sj][1],sw&&Wm[sw][1]].filter(Boolean);
 fc.innerHTML=(sel.length?'<b>'+esc(sel.join(' · '))+'</b>에 맞는 활용법 ':'전체 활용법 ')+'<b>'+its.length+'개</b>'+(sel.length||t?'':' — 위 문장을 채우면 내 일에 맞는 것만 남아요');
 rs.hidden=!(sj||sw||t);
 const u=new URLSearchParams();if(sj)u.set('j',sj);if(sw)u.set('w',sw);history.replaceState(null,'',location.pathname+(u.toString()?'?'+u:'')+location.hash);}
pj.onclick=()=>pop(pj,'어떤 일을 하세요?',JG,sj,'🌐 모든 직업',k=>{sj=k;draw()});
pw.onclick=()=>pop(pw,'어떤 일이 제일 번거로우세요?',[{t:'',o:D.works}],sw,'🌐 모든 업무',k=>{sw=k;draw()});
rs.onclick=()=>{sj='';sw='';fq.value='';draw()};fq.oninput=draw;draw();
if(location.hash){const el=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(el&&el.tagName==='DETAILS'){el.open=true;el.classList.add('hl');setTimeout(()=>el.scrollIntoView({behavior:'smooth',block:'center'}),80)}}})();
"""

TEST_CSS = """
.tbox{background:#fffbea;border-radius:28px;margin-top:14px;padding:34px max(22px,calc((100% - 720px)/2)) 80px;min-height:60vh}
.tbar{height:8px;background:#eee4cf;border-radius:99px;overflow:hidden;margin-bottom:22px}.tbar i{display:block;height:100%;background:var(--ink);transition:width .3s}
.tq h2{font-size:clamp(24px,4.2vw,34px);line-height:1.35;margin:6px 0 6px}.tq .hint{font-size:14px;opacity:.65;margin-bottom:16px}
.tq .no{font:800 13px Pretendard;letter-spacing:.08em;opacity:.55}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:560px){.opts{grid-template-columns:1fr}}
.opts button{text-align:left;font:700 16px Pretendard;padding:16px 16px;border-radius:16px;border:2px solid var(--ink);background:#fff;color:var(--ink);cursor:pointer;display:flex;gap:10px;align-items:center}
.opts button.on{background:var(--butter2)}.opts button i{font-style:normal;font-size:22px}
.opts .og{grid-column:1/-1;font:800 12.5px Pretendard;letter-spacing:.05em;opacity:.55;margin:12px 2px -2px}.opts .og:first-child{margin-top:0}
.opts.job button{padding:12px 14px;font-size:15px}.opts.job button i{font-size:19px}
.tnav{display:flex;justify-content:space-between;margin-top:20px}.tnav button{font:800 15px Pretendard;padding:12px 20px;border-radius:14px;border:2px solid var(--ink);background:#fff;cursor:pointer}
.tnav .nx{background:var(--ink);color:#fffaf0}.tnav button[disabled]{opacity:.35;cursor:default}
.rcard{background:var(--ink);color:#fffaf0;border-radius:26px;padding:30px 26px 26px;text-align:center}
.rcard .em{font-size:66px;line-height:1}.rcard .k{font:800 13px Pretendard;letter-spacing:.12em;opacity:.7;margin-top:10px}
.rcard h2{font-size:clamp(28px,5vw,40px);margin:6px 0 10px;color:var(--butter2)}.rcard p{font-size:16px;line-height:1.7;opacity:.92}
.rhrs{margin:14px auto 0;display:inline-block;background:#fffaf0;color:var(--ink);font:800 15px Pretendard;padding:9px 16px;border-radius:99px}
.rsec{margin-top:26px}.rsec h3{font-size:20px;margin-bottom:12px}
.rprod{background:#fff;border:2px solid var(--ink);border-radius:20px;padding:18px 20px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between}
.rprod b{font-size:19px}.rprod small{display:block;font-size:13.5px;opacity:.7;margin-top:4px;line-height:1.6}
.rprod a{background:var(--ink);color:#fffaf0;font:800 15px Pretendard;padding:12px 18px;border-radius:14px;text-decoration:none;white-space:nowrap}
.rcond{font-size:13.5px;line-height:1.75;background:#fff7e6;border-radius:14px;padding:12px 16px;margin-top:12px}
.racts{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}.racts a,.racts button{font:800 15px Pretendard;padding:12px 18px;border-radius:14px;border:2px solid var(--ink);background:#fff;color:var(--ink);text-decoration:none;cursor:pointer}
.racts .p{background:var(--butter2)}
"""

TEST_BODY = """<section class="dhead"><span class="label">WHAT'S MY OS TYPE?</span><h1>나의 OS 유형 테스트</h1><p>7가지만 톡톡 고르면, 나는 어떤 유형인지와 <b>퍼스널 OS를 이렇게 쓰면 된다</b>는 활용법을 바로 보여 드려요. 1분이면 끝나요.</p></section>
<div class="tbox"><div class="tbar"><i id="tb" style="width:0"></i></div><div id="tm"></div></div>"""

TEST_JS = r"""
(async()=>{const D=await (await fetch('use/dict.json?v='+Date.now())).json();
const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const TYPES={
 docs:['📄','문서 폭탄 처리반','견적서·보고서·제안서가 끝없이 쏟아지는 당신. 양식 찾고 숫자 고치다 하루가 가죠. 이제 "그거 만들어 줘" 한마디면 파일로 나와요.'],
 sched:['🤹','일정 저글러','약속·마감·연락을 머릿속으로 돌리는 저글링 장인. 공 하나 떨어뜨릴까 늘 조마조마했죠? 이제 OS가 먼저 챙겨서 알려 줘요.'],
 content:['🏭','콘텐츠 공장장','오늘도 뭐 올리지 고민하는 1인 공장. 기획·디자인·업로드를 혼자 다 돌리고 있다면, 공장 라인을 OS에게 맡겨 보세요.'],
 admin:['🧾','서류 울렁증 대표','세금·지원사업·관공서 서류만 보면 머리가 지끈. 읽고 정리하고 초안 쓰는 건 OS가, 대표님은 확인하고 제출만.'],
 cs:['💬','응대 만렙 고수','문의·예약·문자에 하루 종일 답장 중인 친절 끝판왕. 같은 말 또 쓰지 마세요. 가게 말투 그대로 초안이 나와요.'],
 files:['🗂','폴더 지옥 탈출러','"최종_진짜최종_수정2"가 바탕화면을 덮고 있나요? 정리 규칙만 한 번 정하면 OS가 알아서 줄 세워요.'],
 event:['🎤','행사 총감독','행사 하나에 문서가 열두 개. 큐시트·체크리스트·안내 문자까지 혼자 뛰는 감독님, 같은 정보로 한 번에 뽑아요.'],
 all:['🦸','혼자 다 하는 슈퍼맨','문서도, 일정도, 콘텐츠도, 응대도 전부 내 손에. 이것저것 다 하는 당신에겐 부서를 통째로 차려 주는 게 답이에요.']};
const JOBW={ceo:['docs','admin'],free:['docs','files'],coach:['event','docs'],edu:['cs','content'],shop:['cs','content'],seller:['content','cs'],office:['docs','sched'],lead:['sched','docs'],public:['docs','admin'],event:['event','docs'],b2b:['docs','cs'],sales:['cs','sched'],creator:['content','files'],clinic:['cs','sched'],writer:['files','docs'],student:['sched','files']};
const Q=[
 {k:'job',t:'어떤 일을 하세요?',h:'가장 가까운 걸 하나 골라 주세요',o:D.jobs.map(x=>[x[0],x[1],x[2]])},
 {k:'team',t:'일은 주로 어떻게 하세요?',h:'',o:[['solo','혼자 다 해요','🙋'],['small','2~5명이 같이','👥'],['corp','회사에 다녀요(팀원)','🏢'],['mgr','팀을 이끌어요','🧭']]},
 {k:'sink',t:'하루 중 시간을 제일 많이 잡아먹는 일은?',h:'최대 3개까지 골라 주세요',multi:3,o:[['docs','견적·보고서·문서 만들기','📄'],['sched','일정·약속·마감 챙기기','📅'],['content','SNS·블로그 콘텐츠','📣'],['admin','세금·지원사업·관공서 서류','🧾'],['cs','고객 문의·예약·문자 응대','💬'],['files','파일·자료 정리하고 찾기','🗂'],['event','행사·교육 준비','🎤'],['mail','메일 쓰기·답장','✉️']]},
 {k:'hrs',t:'그 일들에 일주일에 몇 시간쯤 쓰세요?',h:'대충이어도 괜찮아요',o:[['2','3시간 안쪽','🙂'],['6','3~10시간','😐'],['15','10~20시간','😵'],['25','20시간 넘게','🫠']]},
 {k:'tool',t:'평소에 자주 쓰는 건?',h:'여러 개 골라도 돼요',multi:7,o:[['cal','구글 캘린더','📆'],['gmail','지메일','📮'],['kakao','카카오톡','💛'],['office','엑셀·한글·워드','📊'],['sns','인스타·블로그','📷'],['notion','노션','📓'],['none','딱히 없어요','🤷']]},
 {k:'pc',t:'일할 때 쓰는 컴퓨터는?',h:'쓰는 걸 모두 골라 주세요 (예: 아이맥 + 맥북)',multi:4,o:[['mac-d','맥 · 데스크톱(아이맥 등)','🖥'],['mac-n','맥 · 노트북(맥북)','💻'],['win-d','윈도우 · 데스크톱','🖥'],['win-n','윈도우 · 노트북','💻']]},
 {k:'ai',t:'AI는 어디까지 써 보셨어요?',h:'',o:[['none','거의 안 써 봤어요','🐣'],['chat','챗봇에 물어보는 정도','💬'],['pro','파일도 만들게 하고 꽤 써요','🧠']]}];
let A={},n=0;const tm=document.getElementById('tm'),tb=document.getElementById('tb');
function opts(x,cur){const bt=o=>'<button data-k="'+o[0]+'" class="'+((x.multi?cur.includes(o[0]):cur===o[0])?'on':'')+'"><i>'+o[2]+'</i>'+o[1]+'</button>';
 if(x.k==='job'&&D.jobGroups)return D.jobGroups.map(g=>'<div class="og">'+g[0]+'</div>'+g[1].map(k=>x.o.find(o=>o[0]===k)).filter(Boolean).map(bt).join('')).join('');return x.o.map(bt).join('')}
function q(){const x=Q[n];tb.style.width=(n/Q.length*100)+'%';const cur=A[x.k]||(x.multi?[]:'');
 tm.innerHTML='<div class="tq"><div class="no">Q'+(n+1)+' / '+Q.length+'</div><h2>'+x.t+'</h2><div class="hint">'+(x.h||'&nbsp;')+'</div><div class="opts'+(x.k==='job'?' job':'')+'">'+opts(x,cur)+'</div><div class="tnav"><button id="pv" '+(n?'':'disabled')+'>‹ 이전</button>'+(x.multi?'<button class="nx" id="nx" '+(cur.length?'':'disabled')+'>다음 ›</button>':'<span></span>')+'</div></div>';
 tm.querySelector('.opts').onclick=e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;
  if(x.multi){let a=A[x.k]||[];if(a.includes(k))a=a.filter(v=>v!==k);else{if(k==='none')a=[];a=a.filter(v=>v!=='none');if(a.length<x.multi)a.push(k)}A[x.k]=a;q()}
  else{A[x.k]=k;setTimeout(()=>{n<Q.length-1?(n++,q()):res()},160);b.classList.add('on')}};
 document.getElementById('pv').onclick=()=>{if(n){n--;q()}};const nx=document.getElementById('nx');if(nx)nx.onclick=()=>{n<Q.length-1?(n++,q()):res()};scrollTo({top:0,behavior:'smooth'})}
function typeOf(a){const s={docs:0,sched:0,content:0,admin:0,cs:0,files:0,event:0};(a.sink||[]).forEach(k=>{if(k==='mail'){s.docs+=1.5;s.cs+=1.5}else s[k]+=3});(JOBW[a.job]||[]).forEach((k,i)=>s[k]+=i?1:1.5);
 const tl=a.tool||[];if(tl.includes('cal'))s.sched+=.5;if(tl.includes('sns'))s.content+=.5;if(tl.includes('office'))s.docs+=.5;if(tl.includes('kakao'))s.cs+=.5;
 const r=Object.entries(s).sort((x,y)=>y[1]-x[1]);if((a.sink||[]).length>=3&&r[0][1]-r[2][1]<=1.5)return['all',r.slice(0,3).map(x=>x[0])];return[r[0][0],r.slice(0,3).map(x=>x[0])]}
function picks(top,job){const sc=x=>{let v=0;top.forEach((w,i)=>{if(x.works.includes(w))v+=3-i});if(x.jobs.includes(job))v+=2;else if(x.jobs.includes('all'))v+=.5;else v-=2;if(x.kind==='case')v+=.3;return v};
 return D.items.map(x=>[sc(x),x]).sort((a,b)=>b[0]-a[0]).slice(0,3).map(x=>x[1])}
function res(r){tb.style.width='100%';const a=r||A;const [t,top]=r?[r.t,r.top]:typeOf(a);const T=TYPES[t];const job=a.job;const J=(D.jobs.find(x=>x[0]===job)||[])[1]||'';
 const its=picks(top,job);const hrs=+a.hrs||0;
 let prod;if(!a.ai)prod=['퍼스널 OS 시작하기','275,000원부터','매니저 설치 · 셀프 플러스 · 셀프형 중에서 나에게 맞는 방법을 고를 수 있어요.','setup/'];else if(a.ai==='none')prod=['매니저 설치','원격형 880,000원 · 방문형 990,000원','인터뷰부터 설치·휴대폰 연결·30일 A/S까지 매니저가 다 해 드려요. 컴퓨터가 낯설어도 괜찮아요.','setup/#mgr'];
 else if(a.ai==='chat')prod=['셀프 플러스','450,000원','AI 인터뷰는 직접, 설치는 브랜디움 매니저가 원격으로 끝까지 해 드려요.','setup/#self'];
 else prod=['셀프형','275,000원','인터뷰부터 설치까지 직접. 화면마다 따라 하는 셀프 설치 가이드를 드려요.','setup/#self'];
 const cond=[];const pc=[].concat(a.pc||[]);const hasD=pc.some(x=>/-d$/.test(x)),hasN=pc.some(x=>/-n$/.test(x));
 if(pc.length>1&&hasD)cond.push('🖥💻 컴퓨터가 여러 대면 <b>늘 켜 두는 데스크톱을 본사</b>로 두고, 노트북·휴대폰에서는 본사에 접속해 같이 지시하면 가장 좋아요(본사 컴퓨터가 켜져 있을 때).');
 else if(pc.length>1)cond.push('💻💻 노트북이 여러 대면 그중 <b>가장 오래 켜 두는 한 대를 본사</b>로 두고, 나머지에서는 접속해서 같이 써요(본사가 켜져 있을 때).');
 else if(hasN)cond.push('💻 노트북이면 <b>켜 둔 동안만</b> 일해요. 늘 켜 두는 데스크톱이면 출근 브리핑·밤 백업까지 가장 좋아요.');
 if(pc.some(x=>/^win/.test(x)))cond.push('🪟 윈도우도 설치돼요. 맥과 기능 차이가 있는 일부 확장은 상담 때 확인해 드려요.');
 const tl=a.tool||[];if(tl.includes('cal')||tl.includes('gmail'))cond.push('📆 구글 캘린더·지메일은 <b>연결하면</b> 일정 브리핑·메일 초안까지 해요(메일은 임시보관함까지, 보내기는 직접).');
 const share=location.origin+location.pathname+'?t='+t+'&j='+job+'&top='+top.join(',');
 tm.innerHTML='<div class="rcard"><div class="em">'+T[0]+'</div><div class="k">'+(J?esc(J)+' · ':'')+'나의 OS 유형은</div><h2>'+T[1]+'</h2><p>'+T[2]+'</p>'+(hrs?'<div class="rhrs">이 일들에 매주 약 '+hrs+'시간 쓰고 계세요</div>':'')+'</div>'
 +'<div class="rsec"><h3>✨ 이렇게 쓰면 딱이에요</h3><div class="dgrid" style="grid-template-columns:1fr">'+its.map(x=>'<div class="dc"><div class="bd"><span class="'+x.kind+'">'+(x.kind==='case'?'실제 사례':'활용 예시')+'</span><span class="'+(x.st==='✅'?'ok':'warn')+'">'+x.st+(x.st==='✅'?' 기본 기능':' 조건 있음')+'</span></div><h3>'+esc(x.title)+'</h3><div class="row bef"><b>예전엔</b>'+esc(x.before)+'</div><div class="row"><b>퍼스널 OS</b>'+esc(x.did)+'</div>'+(x.human?'<div class="hm">🙋 사람이 하는 일 · '+esc(x.human)+'</div>':'')+(x.cond?'<div class="cd">⚠ '+esc(x.cond)+'</div>':'')+'</div>').join('')+'</div></div>'
 +'<div class="rsec"><h3>🛠 나에게 맞는 시작 방법</h3><div class="rprod"><div><b>'+prod[0]+' · '+prod[1]+'</b><small>'+prod[2]+'</small></div><a href="'+prod[3]+'">자세히 보기 →</a></div>'+(cond.length?'<div class="rcond">'+cond.join('<br>')+'</div>':'')+'</div>'
 +'<div class="racts"><a class="p" href="dict/?j='+job+'">'+(J?esc(J)+' ':'')+'활용법 더 보기</a><button id="sh">결과 공유하기</button><a href="https://forms.gle/RVWVXJx6NLJqftPLA" target="_blank" rel="noopener">무료 상담 신청(선택)</a><button id="re">다시 하기</button></div>';
 document.getElementById('re').onclick=()=>{A={};n=0;history.replaceState(null,'',location.pathname);q()};
 document.getElementById('sh').onclick=async()=>{const txt='나의 OS 유형은 '+T[0]+' '+T[1]+'! 너는 무슨 유형?';try{if(navigator.share){await navigator.share({title:'나의 OS 유형 테스트',text:txt,url:share});return}}catch(_){}try{await navigator.clipboard.writeText(txt+' '+share);document.getElementById('sh').textContent='✓ 링크 복사됨'}catch(_){prompt('이 링크를 복사하세요',share)}};
 history.replaceState(null,'',share.replace(location.origin,''));scrollTo({top:0,behavior:'smooth'})}
const p=new URLSearchParams(location.search);if(p.get('t')&&TYPES[p.get('t')]){res({t:p.get('t'),top:(p.get('top')||p.get('t')).split(',').filter(k=>JOBW.ceo.concat(['sched','content','cs','files','event']).includes(k)),job:p.get('j')||''})}else if(p.get('j')&&D.jobs.some(x=>x[0]===p.get('j'))){A.job=p.get('j');n=1;q()}else q();})();
"""

open(os.path.join(R, 'dict/index.html'), 'w', encoding='utf-8').write(page('dict', 'OS 활용 사전 — 업종·업무별 퍼스널 OS 활용법 | 브랜디움 BRAND!UM', '1인 대표·직장인·강사·학원·매장·프리랜서… 업종과 하는 일별로 퍼스널 OS를 이렇게 쓸 수 있어요. 실제 사례와 활용 예시를 백과사전처럼 모았습니다.', DICT_BODY, COMMON_CSS + DICT_CSS, DICT_JS))
open(os.path.join(R, 'test/index.html'), 'w', encoding='utf-8').write(page('test', '나의 OS 유형 테스트 — 1분이면 내 활용법이 나와요 | 브랜디움 BRAND!UM', '7가지만 고르면 나의 OS 유형과 퍼스널 OS 활용법, 맞는 시작 방법을 알려 드려요.', TEST_BODY, COMMON_CSS + TEST_CSS, TEST_JS))

# ── 메인에 테스트 바로 해 보기 칸 (#ostest) — '교육이 아닙니다' 다음, '지금 바로 구매하세요' 앞 ──
D = json.load(open(os.path.join(R, 'use/dict.json'), encoding='utf-8'))
JM = {j[0]: j for j in D['jobs']}
chips = ''.join('<div class="otg"><b>%s</b><div>%s</div></div>' % (g[0], ''.join('<a href="test/?j=%s"><i>%s</i>%s</a>' % (k, JM[k][2], JM[k][1]) for k in g[1])) for g in D['jobGroups'])
OSTEST = """<!--ostest-->
<style>
.ost{display:grid;grid-template-columns:1fr 1.08fr;gap:52px;align-items:center;max-width:1240px;margin:0 auto}
.ost .types{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px}
.ost .types span{font:700 14px Pretendard;background:#fffaf0;border:1.5px solid var(--ink);border-radius:99px;padding:6px 12px}
.ost .meta{margin-top:18px;font:700 14.5px Pretendard;opacity:.7}
.otc{background:#fff;border:2px solid var(--ink);border-radius:26px;padding:26px 26px 22px;box-shadow:8px 8px 0 var(--ink)}
.otc .no{font:800 13px 'Josefin Sans',Pretendard;letter-spacing:.1em;opacity:.55}
.otc .bar{height:7px;background:#eee4cf;border-radius:99px;overflow:hidden;margin:8px 0 14px}.otc .bar i{display:block;width:14%;height:100%;background:var(--ink)}
.otc h3{font-size:clamp(22px,2.6vw,28px);font-weight:900;line-height:1.3}
.otc .hint{font-size:14px;opacity:.6;margin:4px 0 6px}
.otg{margin-top:12px}.otg b{display:block;font:800 12px Pretendard;letter-spacing:.05em;opacity:.55;margin-bottom:6px}
.otg div{display:flex;flex-wrap:wrap;gap:6px}
.otg a{display:inline-flex;align-items:center;gap:6px;font:700 14.5px Pretendard;padding:8px 12px;border:1.5px solid var(--ink);border-radius:12px;background:#fffbea;color:var(--ink);text-decoration:none;transition:transform .12s,background .12s}
.otg a i{font-style:normal}.otg a:hover{background:var(--butter2);transform:translateY(-2px)}
.otc .go{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:20px;padding-top:16px;border-top:1.5px dashed #e3d8c7;font-size:14px}
.otc .go span{opacity:.6}.otc .go a{background:var(--ink);color:#fffaf0;font:800 15px Pretendard;padding:12px 18px;border-radius:14px;text-decoration:none;white-space:nowrap}
@media(max-width:900px){.ost{grid-template-columns:1fr;gap:30px}.otc{padding:22px 18px 18px;box-shadow:6px 6px 0 var(--ink)}.otc .go{flex-direction:column;align-items:stretch;text-align:center}}
</style>
<section data-pg="home" class="pad cream" id="ostest">
 <div class="ost reveal">
  <div><span class="label">TEST · WHAT'S MY OS TYPE?</span><h2>내 일에는<br>어떻게 쓰일까?</h2>
   <p class="lead">7가지만 톡톡 고르면 <b>나의 OS 유형</b>과 바로 써먹을 활용법, 나에게 맞는 시작 방법까지 알려 드려요.</p>
   <div class="types"><span>📄 문서 폭탄 처리반</span><span>🤹 일정 저글러</span><span>🏭 콘텐츠 공장장</span><span>🧾 서류 울렁증 대표</span><span>💬 응대 만렙 고수</span><span>🗂 폴더 지옥 탈출러</span><span>🎤 행사 총감독</span><span>🦸 혼자 다 하는 슈퍼맨</span></div>
   <p class="meta">⏱ 1분 · 7문항 · 회원가입 없이 바로</p></div>
  <div class="otc"><div class="no">Q1 / 7</div><div class="bar"><i></i></div><h3>어떤 일을 하세요?</h3><p class="hint">가장 가까운 걸 누르면 바로 다음 질문으로 넘어가요</p>
   __CHIPS__
   <div class="go"><span>업종별 활용법만 먼저 보고 싶다면 <a href="dict/" style="background:none;color:var(--ink);padding:0;font-weight:800;text-decoration:underline">OS 활용 사전</a></span><a href="test/">처음부터 테스트하기 →</a></div></div>
 </div>
</section>
<!--/ostest-->""".replace('__CHIPS__', chips)
ip = os.path.join(R, 'index.html')
t = open(ip, encoding='utf-8').read()
if '<!--ostest-->' in t:
    t = re.sub(r'<!--ostest-->.*?<!--/ostest-->', lambda m: OSTEST, t, count=1, flags=re.S)
else:
    k = t.index('<section class="pad light" data-pg="home" id="buy">')
    t = t[:k] + OSTEST + '\n' + t[k:]
open(ip, 'w', encoding='utf-8').write(t)
print('ok')
