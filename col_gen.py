# -*- coding: utf-8 -*-
# exec()로 gen.py 안에서 실행. /collect/ 수집 플래너 (능력치로 찾기 · 체크 · 효과 합계)
import json as _jc, re as _rc
exec(open("/home/claude/elancia/col_data.py").read())
path = "/collect/"; pages.append(path)
ROWS = []
for ser, need, items in COLS:
    for no, eff, n in items:
        ROWS.append({"k": "%s %s" % (ser, no), "t": "장비", "s": ser, "need": "장비 %d개 %s 강화" % (n, need), "e": eff})
for ser, kind, items in ICOLS:
    for no, eff, n in items:
        ROWS.append({"k": ("%s %s" % (ser, no)).strip(), "t": kind, "s": ("탈것 수집 85종 (얻으면 자동 완료)" if kind == "탈것" else ser), "need": n if kind in ("탈것", "수집품", "낚시", "펫") else (("아이템 %s" if kind == "아이템" else "같은 채집물 %s") % n), "e": eff})
STATS = []
for r in ROWS:
    for part in r["e"].split(", "):
        nm = _rc.sub(r"\s*\+[\d.]+$", "", part).strip()
        if nm and nm not in STATS: STATS.append(nm)
STATS.sort(key=lambda s: -sum(1 for r in ROWS if s in r["e"]))
def rid(i): return "c%d" % i
cards = ""
cur = None
for i, r in enumerate(ROWS):
    if r["s"] != cur:
        if cur is not None: cards += '</div>'
        cur = r["s"]
        cards += '<h3 class="cs" data-s="%s" data-t="%s">%s <span>%s 수집</span></h3><div class="clg">' % (E(cur), r["t"], E(cur), r["t"])
    effs = "".join('<span>%s</span>' % E(p) for p in r["e"].split(", "))
    cards += ('<label class="clc" data-e="%s" data-s="%s" data-t="%s"><input type="checkbox" data-id="%s"><div><b>%s</b><div class="ce">%s</div><small>%s</small></div></label>'
              % (E(r["e"]), E(r["s"]), r["t"], rid(i), E(r["k"]), effs, E(r["need"])))
cards += '</div>'
CCSS = ('<style>.cbar{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0 8px;border-bottom:1px solid var(--line);margin-bottom:10px}'
 '.cbar input[type=search]{width:100%;font:inherit;font-size:16px;padding:12px 14px;border:2px solid var(--gold);border-radius:12px;background:#fffdf5}'
 '.cst{display:flex;gap:6px;overflow-x:auto;margin-top:8px;padding-bottom:2px}.cst button{flex:0 0 auto;white-space:nowrap;border:1px solid var(--line);background:var(--card);border-radius:99px;padding:7px 12px;font:inherit;font-size:14px;font-weight:700;color:var(--ink);cursor:pointer}.cst button[aria-pressed=true]{background:#2f4a28;color:#fff;border-color:#2f4a28}'
 '.csum{border:2px solid #d29b2e;border-radius:14px;background:#fff8e6;padding:12px 14px;margin:0 0 14px}.csum h3{margin:0 0 6px;font-size:16px}.csum .bar{height:10px;background:#efe5cb;border-radius:99px;overflow:hidden;border:1px solid var(--line);margin:6px 0}.csum .bar i{display:block;height:100%;background:linear-gradient(90deg,#5d8c3e,#8fbf5a);width:0}'
 '.csum .tot{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.csum .tot span{background:#fff;border:1px solid var(--line);border-radius:8px;padding:3px 9px;font-size:14px;font-weight:700;color:#2f4a28}.csum .none{color:var(--dim);font-size:14px}'
 '.cs{margin:20px 0 8px;font-size:17px;scroll-margin-top:150px}.cs span{font-size:12.5px;color:var(--dim);font-weight:600;margin-left:6px}'
 '.clg{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px}.clc{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:var(--card);cursor:pointer}'
 '.clc input{width:20px;height:20px;margin-top:2px;flex:0 0 auto}.clc b{display:block;font-size:15px;color:var(--ink)}.ce{display:flex;flex-wrap:wrap;gap:4px;margin:4px 0}.ce span{font-size:13px;font-weight:700;background:#eef3e4;color:#2f4a28;border-radius:6px;padding:2px 7px}.clc small{font-size:12.5px;color:var(--dim)}'
 '.clc.on{background:#e6f0da;border-color:#b9d29f}.clc.on b{color:var(--dim);text-decoration:line-through}.clc.hit .ce span.m{background:#d29b2e;color:#fff}</style>')
CJS = ('<script>(function(){var K="el_collect",s;try{s=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){s={}}'
 'var L=[].slice.call(document.querySelectorAll(".clc")),q=document.getElementById("cq"),st="",tt="",H=[].slice.call(document.querySelectorAll(".cs"));'
 'function sum(){var t={},n=0;L.forEach(function(l){var i=l.querySelector("input");if(!s[i.dataset.id])return;n++;l.dataset.e.split(", ").forEach(function(p){var m=p.match(/^(.*?)\\s*\\+([\\d.]+)$/);if(m)t[m[1]]=(t[m[1]]||0)+parseFloat(m[2])})});'
 'var ks=Object.keys(t);document.getElementById("cn").textContent=n+" / "+L.length;document.getElementById("cb").style.width=(n/L.length*100)+"%";'
 'document.getElementById("ct").innerHTML=ks.length?ks.map(function(k){return"<span>"+k+" +"+(Math.round(t[k]*10)/10)+"</span>"}).join(""):"<span class=\\"none\\">완료한 수집을 체크하면 효과 합계가 여기 나와요</span>"}'
 'function f(){var v=q.value.replace(/\\s/g,""),shown={};L.forEach(function(l){var e=l.dataset.e,ok=(!tt||l.dataset.t===tt)&&(!st||e.indexOf(st+" +")>-1||e.indexOf(st+" +")===0)&&(!v||(l.textContent.replace(/\\s/g,"")).indexOf(v)>-1);l.hidden=!ok;if(ok)shown[l.dataset.s]=1;'
 'l.querySelectorAll(".ce span").forEach(function(sp){sp.classList.toggle("m",!!st&&sp.textContent.indexOf(st+" +")===0)})});H.forEach(function(h){h.hidden=!shown[h.dataset.s];h.nextElementSibling.hidden=!shown[h.dataset.s]});'
 'document.getElementById("cv").textContent=L.filter(function(l){return!l.hidden}).length}'
 'L.forEach(function(l){var i=l.querySelector("input");i.checked=!!s[i.dataset.id];l.classList.toggle("on",i.checked);i.addEventListener("change",function(){if(i.checked)s[i.dataset.id]=1;else delete s[i.dataset.id];l.classList.toggle("on",i.checked);try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}sum()})});'
 'q.addEventListener("input",f);document.querySelectorAll("[data-st]").forEach(function(b){b.onclick=function(){st=b.dataset.st;document.querySelectorAll("[data-st]").forEach(function(x){x.setAttribute("aria-pressed",x===b)});f()}});document.querySelectorAll("[data-tt]").forEach(function(b){b.onclick=function(){tt=b.dataset.tt;document.querySelectorAll("[data-tt]").forEach(function(x){x.setAttribute("aria-pressed",x===b)});f()}});'
 'document.getElementById("creset").onclick=function(){if(!Object.keys(s).length)return;s={};try{localStorage.removeItem(K)}catch(e){}L.forEach(function(l){l.querySelector("input").checked=false;l.classList.remove("on")});sum()};sum();f()})();</script>')
nE = sum(len(x[2]) for x in COLS); nI = sum(len(x[2]) for x in ICOLS if x[1]=='아이템'); nG = sum(len(x[2]) for x in ICOLS if x[1]=='채집물'); nM = sum(len(x[2]) for x in ICOLS if x[1]=='탈것'); nS = sum(len(x[2]) for x in ICOLS if x[1]=='수집품'); nF = sum(len(x[2]) for x in ICOLS if x[1]=='낚시'); nP = sum(len(x[2]) for x in ICOLS if x[1]=='펫'); globals()['COL_TOTAL']=len(ROWS)
qs = [("일랜시아 모바일 수집은 뭔가요?", "정해진 장비나 아이템을 모아 등록하면 능력치가 영구로 붙는 도감이에요. 전체 1,105개이고 장비 140개, 아이템 453개, 낚시·펫·탈것·수집품 탭으로 나뉘어 있어요. 등록한 장비·아이템은 사라지니 쓰지 않는 것만 넣으세요."),
      ("장비 수집에 붙은 +5, +8은 뭔가요?", "그 강화 단계 이상인 장비를 넣어야 한다는 뜻이에요. 예를 들어 '어둠을 가르는 빛'은 +8 장비가 필요해요."),
      ("수집으로 어떤 능력치를 올릴 수 있나요?", "치명타, 추가타, 방어관통, 최대체력, 명중, 회피, 치유량 등 거의 모든 능력치가 있어요. 이 페이지에서 능력치 버튼을 누르면 그 능력치를 주는 수집만 골라 볼 수 있어요."),
      ("수집 진행은 어디에 저장되나요?", "체크한 내용은 이 기기 브라우저에 저장돼요. 다른 기기에서는 따로 체크해야 해요.")]
body = (CCSS + '<p>게임 화면에서 확인한 <b>장비 수집 %d개 · 아이템 수집 %d개 · 채집물 수집 %d개 · 탈것 수집 %d개(전부) · 수집품 %d개(전부) · 낚시 %d개 · 펫 %d개</b>를 정리했어요. <b>능력치로 찾고</b>, 완료한 것을 체크하면 <b>내 수집 효과 합계</b>를 계산해 드려요. 게임에서는 전체 1,105개 수집이 있고 계속 추가하는 중이에요.</p>' % (nE, nI, nG, nM, nS, nF, nP) +
 '<div class="csum"><h3>✅ 내 수집 효과 합계 <small id="cn" style="color:var(--goldtx);margin-left:6px"></small></h3><div class="bar"><i id="cb"></i></div><div class="tot" id="ct"></div>'
 '<p style="margin:8px 0 0"><button type="button" class="btn sec sm" id="creset">체크 초기화</button></p></div>'
 '<div class="cbar"><input type="search" id="cq" placeholder="수집 이름 또는 능력치 (예: 치명타, 명장)" aria-label="수집 검색" autocomplete="off">'
 '<div class="cst" role="toolbar" aria-label="종류"><button type="button" data-tt="" aria-pressed="true">전체 종류</button><button type="button" data-tt="장비" aria-pressed="false">장비</button><button type="button" data-tt="아이템" aria-pressed="false">아이템</button><button type="button" data-tt="채집물" aria-pressed="false">채집물</button><button type="button" data-tt="탈것" aria-pressed="false">탈것 85</button><button type="button" data-tt="수집품" aria-pressed="false">수집품 120</button><button type="button" data-tt="낚시" aria-pressed="false">낚시</button><button type="button" data-tt="펫" aria-pressed="false">펫</button></div><div class="cst" role="toolbar" aria-label="능력치로 찾기"><button type="button" data-st="" aria-pressed="true">전체</button>' +
 "".join('<button type="button" data-st="%s" aria-pressed="false">%s</button>' % (E(x), E(x)) for x in STATS) + '</div></div>'
 '<p class="itn" style="font-size:14px;color:var(--sub)"><b id="cv" style="color:var(--goldtx)"></b>개 표시 중</p>' + cards + CJS +
 '<div class="shot"><img src="/img/events/collect.webp" alt="일랜시아 모바일 수집 화면" loading="lazy"></div>'
 '<div class="note2"><b>팁:</b> 채집물 수집(남문 햇보리·모래장미 등)은 같은 채집물을 3 → 5 → 12 → 30 → 50개 넣는 5단계예요. 아이템 수집은 숫자가 큰 단계(예: 4종 각 75개)가 효과도 같아서, <b>작은 단계부터</b> 채우는 게 효율적이에요. 토벌 증표·송곳니는 보스와 사냥터에서 모아요.</div><div class="note2"><b>탈것 수집:</b> 탈것은 <b>얻기만 하면 자동으로 수집 완료</b>돼요(따로 등록해 없앨 필요 없음). 소환으로 탈것이 나올 때마다 여기서 체크하면 효과 합계가 바로 보여요. 등급은 테두리 색: 회색 일반 · 초록 고급 · 파랑 희귀 · 보라 영웅 · 주황 전설 · 노랑 최상급.</div><div class="note2"><b>팁:</b> 장비 수집은 같은 장비를 <b>강화해서</b> 넣어야 해요. 강화 패스·장비 정비 주간과 함께 하면 효율이 좋아요. → <a href="/events/" style="color:var(--sky)">출시 이벤트</a></div>' + COPY +
 '<h2>자주 묻는 질문</h2>' + faq_html(qs) + SHARE)
write(path, head("일랜시아 모바일 수집 플래너: 능력치로 찾기·효과 합계 계산 | 일랜시아노트",
  "일랜시아 모바일 수집(장비·아이템) %d개의 효과와 필요 장비. 치명타·추가타·방어관통 등 능력치로 수집 찾기, 완료 체크하면 내 수집 효과 합계 자동 계산." % (nE + nI + nG),
  path, [faq_ld(qs)], "/img/events/collect.webp")
  + phero(path, "수집 플래너", "어떤 수집이 무슨 능력치를 주는지, 내가 모은 효과는 합쳐서 얼마인지 한눈에.")
  + '<div class="wrap art" id="main"><main>' + body + '</main>' + SIDE + '</div>' + FOOT)
