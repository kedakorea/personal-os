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


def fr(f, p, t, y, g='', cap='', dy=0, m='', y0=None, sc=None, nb=False):
    # y = 1920×1080 화면 기준 '모션이 다 끝난' 위치 · g = 같은 묶음이면 클릭 때 제자리에서 펼쳐짐 · cap = 제목이 위로 밀려나는 장은 제목을 따로 띄움
    return (f'<section class="s fr" data-t="{t}" data-f="{f}" data-p="{p}" data-y="{y}"' + (f' data-g="{g}"' if g else '') +
            (f' data-cap="{cap}"' if cap else '') + (f' data-dy="{dy}"' if dy else '') + (f' data-m="{m}"' if m else '') + (f' data-y0="{y0}"' if y0 else '') + (f' data-sc="{sc}"' if sc else '') + (' data-nb="1"' if nb else '') + '></section>')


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
dots = ''.join(f'<g class="pt" style="animation-delay:{.7 + k * .15:.2f}s"><circle cx="{P(t, mg(t))[0]:.1f}" cy="{P(t, mg(t))[1]:.1f}" r="7"/>'
               f'<text x="{P(t, mg(t))[0] - 14:.1f}" y="{P(t, mg(t))[1] - 18:.1f}" text-anchor="middle">{w}</text></g>'
               for k, (t, w) in enumerate(((.13, '+지침'), (.24, '+단가'), (.5, '+말투'), (.72, '+거래처'))))
xl = ''.join(f'<text x="{P(t, 0)[0]:.1f}" y="{YB + 30}" text-anchor="middle" class="ax">{w}</text>'
             for t, w in ((0, '설치 날'), (.15, '1주'), (.3, '2주'), (.6, '1달'), (.97, '3달~')))
DASH = """<section class="s" data-t="대시보드는 내 업무에 맞게" id="dash">
 <div class="dw">
  <div class="dl">
   <div class="lab">YOUR DASHBOARD</div>
   <h2>대시보드는<br><em>내 업무에 맞게</em><br>직접 키워요</h2>
   <p class="lead">처음엔 기본 화면으로 드려요 — 왼쪽 할 일 · 가운데 오늘 한눈에 · 오른쪽 매니저와 대화. 쓰다가 <b>"이것도 화면에 붙여 줘"</b> 한마디면 필요한 칸이 늘어나 <b>나만의 업무 대시보드</b>가 돼요.</p>
   <p class="wt">이런 칸을 붙일 수 있어요</p>
   <div class="wg"><span>📋 할 일</span><span>📅 일정·달력</span><span>🔔 마감 알림</span><span>☀️ 아침 브리핑</span><span>📌 메모판</span><span>📁 최근 만든 파일</span><span>💰 받을 돈 장부</span><span>📊 콘텐츠 일정표</span><span>🗂 거래처 목록</span><span>📨 메일 요약</span><span>✅ 체크리스트</span><span>➕ 필요한 건 뭐든</span></div>
  </div>
  <div class="dr"><img class="pc" src="../img/os_page_pc.jpg" alt="퍼스널 OS 실제 화면 — 컴퓨터"><img class="ph" src="../img/os_page_phone.jpg" alt="퍼스널 OS 실제 화면 — 휴대폰"><p>컴퓨터·휴대폰 같은 화면 · 예시 데이터</p></div>
 </div>
</section>"""
FOUND = """<section class="s" data-t="AI를 어떻게 잘 쓰지? 고민하지 마세요" id="found">
 <div class="fw">
  <div class="fl2">
   <div class="lab">TIP · 매니저와 일하는 법</div>
   <h2>AI를 어떻게 잘 쓰지?<br><em>고민하지 마세요</em></h2>
   <p class="lead">내 매니저가 다른 사람 AI보다 덜 똑똑해 보여도 괜찮아요. 믿고 계속 <b>나에 대해 알려 주고</b>, 단순한 일이라도 <b>꾸준히 맡겨</b> 보세요. 고민이 생기면 친구에게 말하듯 매니저와 상담하세요.</p>
   <ol class="ftips">
    <li><i>1</i><div><b>처음 몇 주는 일부러 많이</b><span>매니저가 대표님을 알아 가는 시간이에요</span></div></li>
    <li><i>2</i><div><b>컴퓨터로 하던 일이면 먼저 매니저에게</b><span>설마 싶은 일도 한 번 맡겨 보세요</span></div></li>
    <li><i>3</i><div><b>막히면 "어떻게 하면 돼?"</b><span>방법부터 찾아 와요 · 로그인·결제·인증 같은 마지막 단추만 대표님이</span></div></li>
   </ol>
  </div>
  <div class="fr2">
   <div class="fst">
    <p class="sk">FOUNDER'S NOTE · 브랜디움 대표의 실제 이야기</p>
    <ol>
     <li><em>🤔</em><b>의심</b><span>"설마 이것도<br>해 주겠어?"</span></li>
     <li><em>💡</em><b>확신</b><span>끝까지 해 주는 걸<br>한 번 보고 나니</span></li>
     <li class="hl"><em>🚀</em><b>도전</b><span>매니저와 둘이<br>해냈어요</span><u>🌐 지금 보시는 이 사이트</u><u>📄 특허 출원</u></li>
     <li><em>😌</em><b>지금</b><span>처음 해 보는 일도<br>무섭지 않아요</span></li>
    </ol>
   </div>
   <div class="fduo">
    <p class="sk">HUMAN &amp; MANAGER · 역할을 나눠요</p>
    <div class="dg">
     <div class="d me"><em>🙋</em><b>대표님</b><small>방향 · 판단</small><div><span>💬 하고 싶은 일 말하기</span><span>👀 결과 보고 고르기</span><span>🔑 로그인·결제·제출</span></div></div>
     <div class="dx">+</div>
     <div class="d mg"><em>🧑‍💼</em><b>매니저</b><small>방법 · 실행</small><div><span>🔎 방법 찾기</span><span>🛠 문서·화면 만들기</span><span>📒 연결·기록</span></div></div>
    </div>
    <div class="dgo">🎯 하고 싶은 일, 끝까지</div>
   </div>
  </div>
 </div>
</section>"""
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

# ── PART 4 새 장(12/24 대표님): 채팅 AI가 아니라 일을 하는 거라, 일의 양만큼 시간이 걸리는 게 당연하다는 것 ──
WT = [('💬', '간단한 질문 · 일정 확인', '몇 초 ~ 1분', 4),
      ('📨', '메일 답장 초안 · 할 일 정리', '1 ~ 5분', 14),
      ('📄', '견적서 · 기획안 같은 문서', '10 ~ 30분', 36),
      ('🎨', '카드뉴스 · 포스터 시안', '30분 ~ 1시간', 62),
      ('🌐', '홈페이지 한 채 만들기', '1 ~ 2시간 이상', 100)]
WAIT = '''<section class="s" data-t="일의 양만큼 시간이 걸려요" id="wait">
 <div class="lab">IT WORKS, NOT CHATS · 기다림도 일의 일부</div>
 <div class="ww">
  <div class="wl">
   <h2>답이 늦는 건<br><em>일하는 중</em>이라서예요</h2>
   <p class="lead">매니저는 채팅 AI처럼 <b>말로만 대답하지 않아요.</b> 직접 자료를 찾고, 파일을 만들고, 열어서 확인하고 고친 다음에 보고해요. 그래서 <b>맡긴 일의 양만큼 시간이 걸리는 게 정상</b>이에요.</p>
   <div class="wv">
    <div class="a"><em>💬</em><div><b>채팅 AI</b><span>말로 답해요 → <u>몇 초</u></span></div></div>
    <div class="b"><em>🧑‍💼</em><div><b>퍼스널 OS 매니저</b><span>결과물을 만들어요 → <u>일의 양만큼</u></span></div></div>
   </div>
   <div class="wf"><span>🔎 찾기</span><i>→</i><span>🛠 만들기</span><i>→</i><span>👀 확인</span><i>→</i><span>✏️ 고치기</span><i>→</i><span class="ok">✅ 보고</span></div>
  </div>
  <div class="wr">
   <p class="wt">이 정도 걸려요 <small>(예시)</small></p>
''' + ''.join(f'''   <div class="wb" style="--w:{w}%;--d:{.25 + k * .18:.2f}s"><div class="wn"><span><em>{ic}</em>{t}</span><b>{tm}</b></div><div class="wtr"><div class="wfl"></div></div></div>
''' for k, (ic, t, tm, w) in enumerate(WT)) + '''  </div>
 </div>
 <div class="box">맡겨 두고 대표님은 다른 일 보세요 — <b>2분 넘게 걸린 일은 끝나면 휴대폰으로 알려 드려요.</b> 그동안 <b>컴퓨터는 켜 두세요.</b> <span style="opacity:.6;font-size:.8em">(시간은 예시 · 일의 양과 자료에 따라 달라요)</span></div>
</section>'''

S1 = [dv('1'),
      fr(1, 1, 'AI 위의 OS', 'hero'),
      fr(1, 1, '채팅창 AI엔 겨우 40%', 4200, y0=2600),
      fr(1, 1, 'AI를 잘 쓰는 사람들은 이미 이렇게', 6600, y0=5450),
      fr(1, 1, 'AI 회사 3곳이 내놓은 일하는 AI', 8200, y0=7000),
      fr(1, 1, 'Claude는 엔진, 퍼스널 OS는 회사', 11400, y0=9400),
      fr(1, 1, '새 AI가 나와도 조급하지 않은 이유', 17400, y0=16800),
      fr(1, 1, '차이는 그 다음 — AI 에이전트', 18600, y0=18000),
      fr(1, 1, '배우지 말고 시키세요', 21000, y0=20400),
      fr(1, 1, '한 장 요약 — 내 컴퓨터에 설치된 우리 회사', 31200, y0=29600),
      fr(1, 1, '내 컴퓨터가 우리 회사 본사', 32400)]
S2 = [dv('2'),
      fr(2, 2, '이런 장면, 익숙하시죠?', 'pain'),
      fr(2, 2, 'AI도 계단이 있어요', 1030, m='40,0'),
      fr(2, 2, '이유 1 · 쓸수록 나를 아는 매니저', 2150, 'why', y0=1800),
      fr(2, 2, '이유 2 · 배우는 게 아니라 맡기는 것', 2850, 'why'),
      fr(2, 2, '이유 3 · 엔진은 누구나, 회사는 지어야', 4100, 'why'),
      DASH,
      fr(2, 2, '말은 한 사람에게, 일은 부서가', 7500, 'team', y0=6900),
      fr(2, 2, '부서로 나누면', 8150, 'team'),
      fr(2, 2, '같은 AI도 키우는 사람이 차이', 11750, '', 'IT GROWS WITH YOU|같은 AI도, <em>키우는 사람</em>이 차이를 만들어요', 175, '200,860', y0=10200),
      FOUND]
p3 = [OLD[k] for k in OLD if 'data-part' not in OLD[k]]
t3 = ['오늘 이렇게 진행해요', '설계도 확인']   # 12/22 밤 대표님: 준비물 장 뺌(안내 끝난 뒤 설명)
S3 = [dv('3')] + [OLD[k] for k in t3]
r4 = [x for x in p3 if re.search(r'data-t="([^"]*)"', x).group(1) not in t3 + ['준비물 · 시작 전 체크']]
k2 = next(k for k, x in enumerate(r4) if '버티는 요령' in x)
k1 = next(k for k, x in enumerate(r4) if 'data-t="일하는 방식 4가지"' in x) + 1   # 12/24 '일의 양만큼 시간' 장은 일하는 방식 바로 뒤
S4 = [dv('4')] + r4[:k1] + [WAIT] + r4[k1:k2] + [LEARN] + r4[k2:]
SL = [COVER] + S1 + S2 + S3 + S4

DECK_CSS = '''<style id="deckx">
#deck{flex:none!important}#stage{overflow:hidden}   /* 12/23 창을 확대(좁게)하면 덱이 줄어들어 오른쪽으로 밀리던 것 */
.fl{position:absolute;left:0;top:0;width:1600px;height:900px;overflow:hidden;visibility:hidden;pointer-events:none;background:#0d0a09;border-radius:6px;z-index:1}
.fl.on{visibility:visible;pointer-events:auto;z-index:3}
.mk{position:absolute;left:0;width:1600px;z-index:4;pointer-events:none;display:none}#mt{top:0;background:linear-gradient(#0d0a09 75%,rgba(13,10,9,0))}#mb{bottom:0;background:linear-gradient(rgba(13,10,9,0),#0d0a09 25%)}
#plab{z-index:5!important}#cap{z-index:5!important}
.fl iframe{width:1920px;height:1080px;border:0;transform:scale(.833333);transform-origin:0 0;display:block}
#cap{position:absolute;left:150px;top:84px;z-index:4;display:none;pointer-events:none}#cap .k{font:700 13px 'Josefin Sans';letter-spacing:.42em;color:#7FEFBD}#cap h2{font-size:42px;font-weight:900;letter-spacing:-.03em;line-height:1.18;margin:12px 0 0;color:#fff8e6}#cap h2 em{font-style:normal;color:#7FEFBD;background:none}#cap p{font-size:20px;line-height:1.6;color:#CBBBAD;margin-top:12px;max-width:1300px;word-break:keep-all}.s{z-index:2}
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
#dash{padding:56px 64px 92px}
#dash .dw{display:grid;grid-template-columns:470px 1fr;gap:44px;align-items:center;flex:1}
#dash .lab{margin-bottom:18px}
#dash h2{font-size:56px;line-height:1.16;margin-bottom:22px}
#dash h2 em{color:#7FEFBD;font-style:normal}
#dash .lead{font-size:19px;line-height:1.62;opacity:.86;margin-bottom:24px}
#dash .wt{font-size:15px;font-weight:700;color:#7FEFBD;margin:0 0 10px}
#dash .wg{display:flex;flex-wrap:wrap;gap:8px}
#dash .wg span{font-size:15px;font-weight:600;background:#1c1615;border:1px solid #2e2523;border-radius:99px;padding:7px 13px}
#dash .dr{position:relative;padding:0 70px 30px 0}
#dash .dr .pc{display:block;width:100%;border-radius:14px;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.08)}
#dash .dr .ph{position:absolute;right:0;bottom:0;width:27%;border-radius:22px;border:5px solid #1a1a1a;box-shadow:0 24px 60px rgba(0,0,0,.65)}
#dash .dr p{position:absolute;left:0;bottom:-6px;font-size:14px;opacity:.5;margin:0}
#found{padding:56px 70px 92px}
#found .fw{display:grid;grid-template-columns:1fr 1.12fr;gap:52px;align-items:center;flex:1}
#found .lab{margin-bottom:18px}
#found h2{font-size:58px;line-height:1.16;margin-bottom:22px}
#found h2 em{color:#7FEFBD;font-style:normal}
#found .lead{font-size:20px;line-height:1.6;opacity:.86;margin-bottom:28px}
#found .ftips{list-style:none;display:flex;flex-direction:column;gap:12px;padding:0;margin:0}
#found .ftips li{display:flex;gap:16px;align-items:center;background:#1c1615;border:1px solid #2e2523;border-radius:16px;padding:15px 20px}
#found .ftips i{flex:none;width:36px;height:36px;border-radius:50%;background:#7FEFBD;color:#0d0a09;font:800 19px/36px Pretendard;text-align:center;font-style:normal}
#found .ftips b{display:block;font-size:20px;margin-bottom:3px}
#found .ftips span{font-size:16px;opacity:.7}
#found .sk{font:700 13px 'Josefin Sans',Pretendard;letter-spacing:.18em;color:#7FEFBD;margin:0 0 16px}
#found .fst{background:linear-gradient(135deg,#1c1615,#22141a);border:1px solid #2e2523;border-radius:22px;padding:24px 26px 22px;margin-bottom:16px}
#found .fst ol{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:0;margin:0;position:relative}
#found .fst ol:before{content:'';position:absolute;left:28px;right:28px;top:27px;height:2px;background:linear-gradient(90deg,#7FEFBD,#E5137E)}
#found .fst li{position:relative;display:flex;flex-direction:column;gap:6px}
#found .fst li em{width:56px;height:56px;border-radius:50%;background:#0d0a09;border:2px solid #7FEFBD;display:grid;place-items:center;font-size:27px;font-style:normal;margin-bottom:6px}
#found .fst li b{font-size:23px}
#found .fst li span{font-size:15px;line-height:1.45;opacity:.75}
#found .fst li.hl em{border-color:#E5137E;background:#E5137E}
#found .fst li.hl b{color:#ff5aa8}
#found .fst li u{text-decoration:none;font-size:13px;font-weight:700;border-radius:99px;padding:5px 10px;margin-top:2px;width:max-content;background:#7FEFBD;color:#0d0a09}
#found .fst li u+u{background:#E5137E;color:#fff}
#found .fduo{background:#fff;color:#1d1715;border-radius:22px;padding:22px 24px 20px;text-align:center}
#found .fduo .sk{color:#1a9e66;text-align:left}
#found .dg{display:grid;grid-template-columns:1fr 44px 1fr;gap:12px;align-items:center}
#found .d{border-radius:16px;padding:16px 12px 14px;display:flex;flex-direction:column;align-items:center;gap:2px}
#found .d.me{background:#fbe1ec}#found .d.mg{background:#0d0a09;color:#fff8e6}
#found .d em{font-style:normal;font-size:30px;width:56px;height:56px;border-radius:50%;display:grid;place-items:center;background:#fff;margin-bottom:6px}
#found .d.mg em{background:#7FEFBD}
#found .d b{font-size:24px}
#found .d small{font-size:14px;font-weight:700;color:#E5137E;margin-bottom:10px}
#found .d.mg small{color:#7FEFBD}
#found .d div{display:flex;flex-wrap:wrap;justify-content:center;gap:6px}
#found .d span{font-size:14.5px;font-weight:600;background:#fff;color:#1d1715;border-radius:99px;padding:6px 11px}
#found .d.mg span{background:#2a2321;color:#fff8e6}
#found .dx{width:44px;height:44px;border-radius:50%;background:#0d0a09;color:#fff;font:700 26px/42px Pretendard}
#found .dgo{display:inline-block;margin-top:14px;background:#E5137E;color:#fff;font-size:19px;font-weight:800;border-radius:99px;padding:12px 30px}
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
.s.on .lc .ln{animation:lcDraw 1s .1s cubic-bezier(.4,.1,.2,1) forwards}.s.on .lc .lmg{animation-delay:.25s}
.s.on .lc .ar{animation:lcFade .8s .6s forwards}.s.on .lc .pt{animation:lcPop .4s forwards}.s.on .lc .cx{animation:lcPop .4s 1.4s forwards}
@keyframes lcDraw{to{stroke-dashoffset:0}}@keyframes lcFade{to{opacity:1}}@keyframes lcPop{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
#wait .ww{display:grid;grid-template-columns:1fr 1.02fr;gap:56px;align-items:center;flex:1}
#wait h2{font-size:58px;line-height:1.16;margin-bottom:22px}#wait h2 em{color:#7FEFBD;font-style:normal}
#wait .lead{font-size:21px;line-height:1.62;margin-bottom:24px}
#wait .wv{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:18px}
#wait .wv>div{display:flex;gap:12px;align-items:center;border-radius:16px;padding:14px 16px;background:#1c1615;border:1px solid #2e2523}
#wait .wv .b{background:#13201b;border-color:#2f6b53}
#wait .wv em{font-style:normal;font-size:28px}#wait .wv b{display:block;font-size:19px;margin-bottom:3px}
#wait .wv span{font-size:16px;color:#CBBBAD}#wait .wv u{text-decoration:none;font-weight:800;color:#fff8e6}#wait .wv .b u{color:#7FEFBD}
#wait .wf{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
#wait .wf span{font-size:16px;font-weight:700;background:#1c1615;border:1px solid #2e2523;border-radius:99px;padding:8px 13px}
#wait .wf span.ok{background:#7FEFBD;color:#0d0a09;border-color:#7FEFBD}#wait .wf i{font-style:normal;color:#8F7D75}
#wait .wr{background:#161211;border:1px solid #2e2523;border-radius:24px;padding:30px 32px 26px}
#wait .wt{font-size:20px;font-weight:800;color:#7FEFBD;margin:0 0 18px}#wait .wt small{font-size:15px;color:#8F7D75;font-weight:600}
#wait .wb{margin-bottom:22px}#wait .wb:last-child{margin-bottom:0}
#wait .wn{display:flex;justify-content:space-between;align-items:baseline;gap:16px;font-size:21px;font-weight:700;margin-bottom:10px}#wait .wn em{font-style:normal;margin-right:10px}
#wait .wtr{height:18px;border-radius:99px;background:#2a2321;overflow:hidden}
#wait .wfl{height:100%;width:var(--w);border-radius:99px;background:linear-gradient(90deg,#2f6b53,#7FEFBD);transform-origin:0 50%}
#wait .wb:last-child .wfl{background:linear-gradient(90deg,#7FEFBD,#E5137E)}
#wait .wb b{font-size:21px;color:#7FEFBD;white-space:nowrap}#wait .wb:last-child b{color:#ff5aa8}
.s.on#wait .wfl{animation:wGrow .9s var(--d) cubic-bezier(.2,.8,.2,1) both}
@keyframes wGrow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
#ui{z-index:7}
</style>'''

DECK_JS = '''<script>
/* 12/22 밤 대표님 2차: 장을 넘기면 모션이 '다 끝난' 화면이 바로 · 스크롤 움직임 안 보이게 · 카드 묶음(g)은 클릭마다 제자리에서 펼쳐짐 */
const S=[...document.querySelectorAll('.s')],deck=document.getElementById('deck'),PL=document.getElementById('plab'),CAP=document.getElementById('cap');
const FL=[...document.querySelectorAll('.fl')];FL.forEach(c=>{c.at=-1;c.fr=c.querySelector('iframe');});
const PN={1:'PART 1 · 퍼스널 OS는 무엇인가요',2:'PART 2 · 왜 퍼스널 OS인가요',3:'PART 3 · 오늘 진행 순서',4:'PART 4 · 미리 알아 두세요'};
let i=-1,tok=0,cur=null,raf=0;
function fit(){const k=Math.min(innerWidth/1600,(innerHeight-8)/900);deck.style.transform='scale('+k+')';}
const tf=s=>{const sc=+(s.dataset.sc||.833333);return 'translate('+((1600-1920*sc)/2)+'px,'+(+s.dataset.dy||0)+'px) scale('+sc+')'};
const win=c=>{try{return c.fr.contentWindow}catch(e){return null}};
function yOf(s,c){const v=s.dataset.y;if(/^\\d+$/.test(v))return +v;const w=win(c),e=w&&w.document.getElementById(v);return e?Math.round(e.getBoundingClientRect().top+w.scrollY)-(v==='hero'?0:40):0;}
function ready(c){const w=win(c);return w&&w.document.readyState==='complete';}
/* 12/23 대표님 '파트1-2 작게 보여 → 꽉 차게': 그 장 내용(글·그림·카드) 테두리를 재서 화면에 맞게 확대 */
function bbox(w,y,nb){const d=w.document;let sec=null,best=1e9;d.querySelectorAll('section').forEach(e=>{const r=e.getBoundingClientRect();if(r.top<=540&&r.bottom>=540&&r.height<best){best=r.height;sec=e}});sec=sec||d.body;if(!sec)return null;
 let L=1e9,T=1e9,Rr=-1e9,B=-1e9;const add=r=>{if(r.width<2||r.height<2||r.bottom<8||r.top>1072||r.right<0||r.left>1920||(r.width>1700&&r.height>860))return;L=Math.min(L,Math.max(0,r.left));T=Math.min(T,Math.max(0,r.top));Rr=Math.max(Rr,Math.min(1920,r.right));B=Math.max(B,nb?r.bottom:Math.min(1080,r.bottom));};
 const hid=e=>{for(let n=e,j=0;n&&n.nodeType===1&&j<12;n=n.parentElement,j++){const cs=w.getComputedStyle(n);if(cs.display==='none'||cs.visibility==='hidden')return true;}return false;};
 const tw=d.createTreeWalker(sec,NodeFilter.SHOW_TEXT),rg=d.createRange();let n;while(n=tw.nextNode()){if(!n.nodeValue.trim()||hid(n.parentElement))continue;rg.selectNodeContents(n);for(const r of rg.getClientRects())add(r);}
 sec.querySelectorAll('img,svg,canvas,video,picture,*').forEach(e=>{const tg=e.tagName;let m=/^(IMG|SVG|CANVAS|VIDEO|PICTURE)$/i.test(tg);if(!m){const cs=w.getComputedStyle(e);m=(cs.backgroundColor!=='rgba(0, 0, 0, 0)'&&cs.backgroundColor!=='transparent')||cs.backgroundImage!=='none'||parseFloat(cs.borderTopWidth)>0&&cs.borderStyle!=='none';}
  if(m&&!hid(e))add(e.getBoundingClientRect());});
 const bg=w.getComputedStyle(sec).backgroundColor;return L<Rr?{L,T,R:Rr,B,bg}:null;}
const SC0=.833333,TOP=84,BOT=846;
function fitAt(s,c,y){if(s.dataset.sc||s.dataset.dy||s.dataset.cap||s.dataset.nofit)return {t:tf(s)};const w=win(c);if(!w)return {t:tf(s)};
 const was=w.scrollY;if(Math.abs(was-y)>1)w.scrollTo({top:y,behavior:'instant'});const b=bbox(w,y,!!s.dataset.nb);if(Math.abs(was-y)>1)w.scrollTo({top:was,behavior:'instant'});if(!b)return {t:tf(s)};
 const P=34,bw=b.R-b.L+P*2,bh=b.B-b.T+P*2;let S=Math.min(1500/bw,(BOT-TOP)/bh);S=Math.max(.5,Math.min(SC0*1.8,S));
 let tx=800-(b.L+b.R)/2*S,ty=(TOP+BOT)/2-(b.T+b.B)/2*S;if(1920*S>=1600)tx=Math.min(0,Math.max(1600-1920*S,tx));if(1080*S>=900)ty=Math.min(0,Math.max(900-1080*S,ty));
 return {t:'translate('+tx.toFixed(1)+'px,'+ty.toFixed(1)+'px) scale('+S.toFixed(4)+')',m:[Math.round(ty+(b.T-P)*S),Math.round(ty+(b.B+P)*S)]};}
function mask(b){const MT=document.getElementById('mt'),MB=document.getElementById('mb');let mm=(b.dataset.m||'0,0').split(',').map(Number);
 if(!b.dataset.m&&b._fm){mm=[b._fm[0]>70?b._fm[0]:0,b._fm[1]<880?b._fm[1]:0];}
 MT.style.display=b.dataset.f&&mm[0]?'block':'none';MT.style.height=(mm[0]+40)+'px';MB.style.display=b.dataset.f&&mm[1]?'block':'none';MB.style.height=(900-mm[1]+40)+'px';MB.style.top=(mm[1]-40)+'px';MB.style.bottom='auto';}
function put(c,k,fin){const w=win(c);if(!w)return;c.at=k;c.t=Date.now();c.fr.style.transition='none';const y=yOf(S[k],c);const F=fitAt(S[k],c,y);c.fr.style.transform=F.t;S[k]._fm=F.m;if(k===i)mask(S[k]);w.scrollTo({top:(!fin&&S[k].dataset.y0)?+S[k].dataset.y0:y,behavior:'instant'});c.fin=!!fin||!S[k].dataset.y0;}
function slot(k,avoid){const s=S[k];if(!s||!s.dataset.f)return null;const L=FL.filter(c=>c.dataset.pg===s.dataset.f);
 return L.find(c=>c.at===k&&c!==avoid)||L.find(c=>c!==avoid&&c!==cur)||L.find(c=>c!==avoid);}
function prep(k,fin){const s=S[k];if(!s||!s.dataset.f)return;const c=slot(k,cur);if(c&&(c.at!==k||c.fin!==!!fin)&&ready(c))put(c,k,fin);}
let playing=null;
function play(c,k,t){const s=S[k];if(!s.dataset.y0)return;const w=win(c),y0=+s.dataset.y0,y1=yOf(s,c);if(y0===y1)return;const D=Math.min(3800,Math.max(1400,(y1-y0)*1.5));let st=0;playing={c,y1};
 const f=ts=>{if(t!==tok||!playing)return;if(!st)st=ts+250;const p=Math.min(1,Math.max(0,(ts-st)/D)),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;w.scrollTo({top:y0+(y1-y0)*e,behavior:'instant'});if(p<1)raf=requestAnimationFrame(f);else{playing=null;c.fin=true;}};raf=requestAnimationFrame(f);}
function finish(){if(!playing)return false;cancelAnimationFrame(raf);const {c,y1}=playing;playing=null;c.fin=true;win(c).scrollTo({top:y1,behavior:'instant'});return true;}
const IN=d=>[{transform:'translateX('+(70*d)+'px)',opacity:0},{transform:'none',opacity:1}],OUT=d=>[{transform:'none',opacity:1},{transform:'translateX('+(-70*d)+'px)',opacity:0}];
function ui(b){document.getElementById('pn').textContent=(i+1)+' / '+S.length;document.getElementById('bar').style.width=((i+1)/S.length*100)+'%';
 history.replaceState(null,'','#'+(i+1));if(b.dataset.f){PL.textContent=PN[b.dataset.p];PL.style.display='block'}else PL.style.display='none';
 mask(b);
 const cp=b.dataset.cap;if(cp){const [k,h,pp]=cp.split('|');CAP.innerHTML='<div class="k">'+k+'</div><h2>'+h+'</h2>'+(pp?'<p>'+pp+'</p>':'');CAP.style.display='block'}else CAP.style.display='none';}
function glide(c,y0,y1,t){cancelAnimationFrame(raf);const w=win(c);let st=0;const D=950;playing={c,y1};
 const f=ts=>{if(t!==tok||!playing)return;if(!st)st=ts;const p=Math.min(1,(ts-st)/D),e=1-Math.pow(1-p,3);w.scrollTo({top:y0+(y1-y0)*e,behavior:'instant'});if(p<1)raf=requestAnimationFrame(f);else playing=null;};raf=requestAnimationFrame(f);}
function go(n,inst){n=Math.max(0,Math.min(S.length-1,n));if(n===i)return;if(!inst&&n===i+1&&finish())return;playing=null;const d=n>i?1:-1,a=S[i],b=S[n],t=++tok;cancelAnimationFrame(raf);
 const prev=i;i=n;ui(b);
 // 같은 묶음 카드: 보이는 화면에서 그대로 펼침
 if(!inst&&a&&b.dataset.f&&a.dataset.g&&a.dataset.g===b.dataset.g&&cur&&cur.at===prev){const c=cur;c.at=n;c.fin=true;c.fr.style.transition='transform .95s cubic-bezier(.2,.8,.2,1)';const F=fitAt(b,c,yOf(b,c));b._fm=F.m;mask(b);c.fr.style.transform=F.t;glide(c,yOf(a,c),yOf(b,c),t);setTimeout(()=>{if(t===tok)prep(n+1)},1000);return;}
 const old=a?(a.dataset.f?cur:a):null;
 const fin=d<0||inst&&false;let nx;if(b.dataset.f){nx=slot(n,null);if(nx.at!==n||nx.fin!==(fin||!b.dataset.y0))put(nx,n,fin);}else nx=b;
 const wait=b.dataset.f?Math.max(0,420-(Date.now()-(nx.t||0))):0;
 const show=()=>{if(t!==tok)return;if(b.dataset.f){cur=nx;if(!fin)setTimeout(()=>{if(t===tok)play(nx,n,t)},inst?600:200);}nx.classList.add('on');if(!inst)nx.animate(IN(d),{duration:380,easing:'cubic-bezier(.2,.8,.2,1)'});
  FL.forEach(c=>{if(c!==nx&&c!==old)c.classList.remove('on')});S.forEach(s=>{if(s!==nx&&s!==old)s.classList.remove('on')});
  setTimeout(()=>{if(t===tok){prep(n+1);prep(n-1,true)}},450);};
 if(old&&old!==nx&&!inst){const o=old.animate(OUT(d),{duration:240,easing:'ease-in',fill:'forwards'});o.onfinish=()=>{old.classList.remove('on');o.cancel();};setTimeout(show,Math.max(wait,120));}
 else{if(old&&old!==nx)old.classList.remove('on');setTimeout(show,inst?0:wait);}
 if(!b.dataset.f)cur=null;}
let lock=0;function wheel(e){e.preventDefault();const now=Date.now(),q=now>lock;lock=now+380;if(!q)return;const v=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY;if(Math.abs(v)<4)return;go(i+(v>0?1:-1));}
function key(e){if(document.getElementById('toc').style.display==='block'){if(e.key==='Escape')toc(false);return}
 if(['ArrowRight','ArrowDown',' ','PageDown','Enter'].includes(e.key)){e.preventDefault();go(i+1)}
 if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(e.key)){e.preventDefault();go(i-1)}
 if(e.key==='Home')go(0);if(e.key==='End')go(S.length-1);if(e.key==='m'||e.key==='M')toc(true);if(e.key==='f'||e.key==='F')full();}
let tx=null;const ts=e=>tx=e.touches[0].clientX,te=e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>40)go(i+(d<0?1:-1));tx=null;};
addEventListener('resize',fit);fit();
const unshift=()=>{if(scrollX||scrollY)scrollTo(0,0);const st=document.getElementById('stage');if(st.scrollLeft||st.scrollTop){st.scrollLeft=0;st.scrollTop=0}};addEventListener('scroll',unshift,true);setInterval(unshift,500);addEventListener('keydown',key);addEventListener('wheel',wheel,{passive:false});
addEventListener('touchstart',ts,{passive:true});addEventListener('touchend',te);
document.getElementById('nx').onclick=()=>go(i+1);document.getElementById('pv').onclick=()=>go(i-1);
document.getElementById('stage').addEventListener('click',e=>{if(e.target.closest('a,button'))return;(e.clientX>innerWidth*0.3?go(i+1):go(i-1));});
document.querySelectorAll('[data-goto]').forEach(a=>a.onclick=e=>{e.preventDefault();e.stopPropagation();go(S.findIndex(s=>s.dataset.part===a.dataset.goto))});
FL.forEach(c=>c.fr.addEventListener('load',()=>{const w=win(c);
 w.addEventListener('keydown',key);w.addEventListener('wheel',wheel,{passive:false});w.addEventListener('touchstart',ts,{passive:true});w.addEventListener('touchend',te);
 w.document.addEventListener('click',e=>{if(e.target.closest('a,button'))return;e.preventDefault();go(i+(e.clientX>576?1:-1))},true);
 setTimeout(()=>{if(c===cur&&S[i].dataset.f)put(c,i);else{prep(i);prep(i+1);}},300);}));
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
d = d[:a0] + '<div class="fl" data-pg="1"><iframe src="/brief/p1/?c=1" title="퍼스널 OS 소개 1"></iframe></div><div class="fl" data-pg="1"><iframe src="/brief/p1/?c=2" title="퍼스널 OS 소개 1"></iframe></div><div class="fl" data-pg="2"><iframe src="/brief/p2/?c=1" title="퍼스널 OS 소개 2"></iframe></div><div class="fl" data-pg="2"><iframe src="/brief/p2/?c=2" title="퍼스널 OS 소개 2"></iframe></div><div id="plab"></div><div id="cap"></div><div class="mk" id="mt"></div><div class="mk" id="mb"></div>\n' + '\n\n'.join(SL) + d[a1:]
d = re.sub(r'<script>\s*const S=\[\.\.\.document.*?</script>', lambda mm: DECK_JS, d, 1, re.S)
d = re.sub(r'<title>.*?</title>', '<title>퍼스널 OS 설치 당일 안내 — 브랜디움 BRAND!UM</title>', d, 1)
d = d.replace('</head>', NEWTONE + '\n' + DECK_CSS + '\n<meta name="robots" content="noindex">\n</head>', 1)
wr('brief/index.html', d)
RD = '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><script>location.replace("/brief/")</script><a href="/brief/">브리프로</a>'
wr('brief/2/index.html', RD); wr('brief/3/index.html', RD)
print('deck slides', len(SL), 'part3', len(S3), 'part4', len(S4))
