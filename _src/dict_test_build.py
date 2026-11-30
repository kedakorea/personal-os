"""OS 활용 사전(dict/) · 나의 OS 유형 테스트(test/) 페이지 만들기 (2026-11-30 대표님)
use/index.html 의 머리(메뉴·글꼴·색)와 꼬리(푸터)를 그대로 빌려 와서 본문만 바꾼다. 데이터는 use/dict.json.
다시 만들 때: python3 _src/dict_test_build.py"""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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
    h = h.replace('<a href="use/" class="cur">활용 사례</a>', '<a href="use/">활용 사례</a>').replace('<a href="%s/">' % pg, '<a href="%s/" class="cur">' % pg)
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

DICT_BODY = """<section class="dhead"><span class="label">OS DICTIONARY</span><h1>OS 활용 사전</h1><p>"내 일에도 쓸 수 있을까?" 업종과 하는 일을 고르면, 퍼스널 OS로 이렇게 쓸 수 있다는 장면을 모아 보여 드려요. <b>실제 사례</b>는 브랜디움이 실제로 한 일, <b>활용 예시</b>는 같은 기능으로 할 수 있는 일이에요.</p></section>
<div class="dbody">
 <div class="flabel">어떤 일을 하세요?</div><div class="chipset" id="fj"></div>
 <div class="flabel">어떤 일이 제일 번거로우세요?</div><div class="chipset" id="fw"></div>
 <input class="srch" id="fq" placeholder="찾아보기 — 예: 견적서, 문자, 블로그">
 <div class="dcount" id="fc"></div>
 <div class="dgrid" id="dg"></div>
 <div class="dcta"><b>내 일에 맞는 활용법만 골라 보고 싶다면?</b><a href="test/">1분 유형 테스트 하기 →</a></div>
 <p class="dnote">✅ 기본 설치에 들어 있고 시험한 기능 · ⚠ 조건이 있는 기능(서비스 연결·컴퓨터 켜짐·처음 한 번 로그인·확장 설치 등). 로그인·결제·발송·제출 같은 마지막 단계는 언제나 사람이 합니다. 새 활용법은 계속 더해집니다.</p>
</div>"""

DICT_JS = r"""
(async()=>{const D=await (await fetch('use/dict.json?v='+Date.now())).json();
const J=Object.fromEntries(D.jobs.map(x=>[x[0],x])),Wk=Object.fromEntries(D.works.map(x=>[x[0],x]));
const q=new URLSearchParams(location.search);let sj=q.get('j')||'',sw=q.get('w')||'';
const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function chips(el,list,cur,on){el.innerHTML='<button data-k="" class="'+(cur?'':'on')+'">전체</button>'+list.map(x=>'<button data-k="'+x[0]+'" class="'+(cur===x[0]?'on':'')+'">'+x[2]+' '+x[1]+'</button>').join('');el.onclick=e=>{const b=e.target.closest('button');if(!b)return;on(b.dataset.k)}}
function draw(){chips(fj,D.jobs,sj,k=>{sj=k;draw()});chips(fw,D.works,sw,k=>{sw=k;draw()});
 const t=fq.value.trim();const its=D.items.filter(x=>(!sj||x.jobs.includes('all')||x.jobs.includes(sj))&&(!sw||x.works.includes(sw))&&(!t||(x.title+x.before+x.did+x.human).includes(t)));
 its.sort((a,b)=>(a.kind==='case'?0:1)-(b.kind==='case'?0:1));
 fc.textContent=its.length+'개의 활용법';
 dg.innerHTML=its.map(x=>'<div class="dc" id="'+x.id+'"><div class="bd"><span class="'+x.kind+'">'+(x.kind==='case'?'실제 사례':'활용 예시')+'</span><span class="'+(x.st==='✅'?'ok':'warn')+'">'+x.st+(x.st==='✅'?' 기본 기능':' 조건 있음')+'</span></div><h3>'+esc(x.title)+'</h3><div class="row bef"><b>예전엔</b>'+esc(x.before)+'</div><div class="row"><b>퍼스널 OS</b>'+esc(x.did)+'</div>'+(x.human?'<div class="hm">🙋 사람이 하는 일 · '+esc(x.human)+'</div>':'')+(x.cond?'<div class="cd">⚠ '+esc(x.cond)+'</div>':'')+'<div class="tg">'+x.works.map(w=>Wk[w]?Wk[w][2]+' '+Wk[w][1]:'').join(' · ')+'</div></div>').join('')||'<p>조건에 맞는 활용법이 아직 없어요. 다른 걸 골라 보세요.</p>';
 const u=new URLSearchParams();if(sj)u.set('j',sj);if(sw)u.set('w',sw);history.replaceState(null,'',location.pathname+(u.toString()?'?'+u:'')+location.hash);}
fq.oninput=draw;draw();if(location.hash){const el=document.querySelector(location.hash);if(el)el.scrollIntoView()}})();
"""

TEST_CSS = """
.tbox{background:#fffbea;border-radius:28px;margin-top:14px;padding:34px max(22px,calc((100% - 720px)/2)) 80px;min-height:60vh}
.tbar{height:8px;background:#eee4cf;border-radius:99px;overflow:hidden;margin-bottom:22px}.tbar i{display:block;height:100%;background:var(--ink);transition:width .3s}
.tq h2{font-size:clamp(24px,4.2vw,34px);line-height:1.35;margin:6px 0 6px}.tq .hint{font-size:14px;opacity:.65;margin-bottom:16px}
.tq .no{font:800 13px Pretendard;letter-spacing:.08em;opacity:.55}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:560px){.opts{grid-template-columns:1fr}}
.opts button{text-align:left;font:700 16px Pretendard;padding:16px 16px;border-radius:16px;border:2px solid var(--ink);background:#fff;color:var(--ink);cursor:pointer;display:flex;gap:10px;align-items:center}
.opts button.on{background:var(--butter2)}.opts button i{font-style:normal;font-size:22px}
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
function q(){const x=Q[n];tb.style.width=(n/Q.length*100)+'%';const cur=A[x.k]||(x.multi?[]:'');
 tm.innerHTML='<div class="tq"><div class="no">Q'+(n+1)+' / '+Q.length+'</div><h2>'+x.t+'</h2><div class="hint">'+(x.h||'&nbsp;')+'</div><div class="opts">'+x.o.map(o=>'<button data-k="'+o[0]+'" class="'+((x.multi?cur.includes(o[0]):cur===o[0])?'on':'')+'"><i>'+o[2]+'</i>'+o[1]+'</button>').join('')+'</div><div class="tnav"><button id="pv" '+(n?'':'disabled')+'>‹ 이전</button>'+(x.multi?'<button class="nx" id="nx" '+(cur.length?'':'disabled')+'>다음 ›</button>':'<span></span>')+'</div></div>';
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
const p=new URLSearchParams(location.search);if(p.get('t')&&TYPES[p.get('t')]){res({t:p.get('t'),top:(p.get('top')||p.get('t')).split(',').filter(k=>JOBW.ceo.concat(['sched','content','cs','files','event']).includes(k)),job:p.get('j')||''})}else q();})();
"""

open(os.path.join(R, 'dict/index.html'), 'w', encoding='utf-8').write(page('dict', 'OS 활용 사전 — 업종·업무별 퍼스널 OS 활용법 | 브랜디움 BRAND!UM', '1인 대표·직장인·강사·학원·매장·프리랜서… 업종과 하는 일별로 퍼스널 OS를 이렇게 쓸 수 있어요. 실제 사례와 활용 예시를 백과사전처럼 모았습니다.', DICT_BODY, COMMON_CSS, DICT_JS))
open(os.path.join(R, 'test/index.html'), 'w', encoding='utf-8').write(page('test', '나의 OS 유형 테스트 — 1분이면 내 활용법이 나와요 | 브랜디움 BRAND!UM', '7가지만 고르면 나의 OS 유형과 퍼스널 OS 활용법, 맞는 시작 방법을 알려 드려요.', TEST_BODY, COMMON_CSS + TEST_CSS, TEST_JS))
print('ok')
