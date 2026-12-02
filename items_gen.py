# -*- coding: utf-8 -*-
# exec()로 gen.py 안에서 실행 (craft/sb/life 다음). /items/ 일랜시아 모바일 아이템 도감
import json as _ji2, hashlib as _h
path = "/items/"; pages.append(path)
CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
def cho(s): return "".join(CHO[(ord(c) - 0xAC00) // 588] if "가" <= c <= "힣" else c for c in s)
GRANK = {"일반": 1, "고급": 2, "희귀": 3, "영웅": 4}
def mstr(m): return ", ".join("%s %s" % (k, format(v, ",")) for k, v in m.items())
IT = []
def add(n, cat, sub, g, stat, mat, gold, cond, src, url, ic=None):
    IT.append(dict(n=n, c=cat, s=sub, g=g, st=stat, m=mat, gold=gold, cond=cond, src=src, u=url, ic=ic or ICONS.get(n, "")))
for i, (cat_, rows) in enumerate(CR.items()):
    sub = cat_.split(" (")[0]
    for r in rows:
        add(r[0], "무기", sub, r[1], st(r), mstr(r[6]), r[7], ("숙련 Lv.%d" % r[8]) if r[8] else "", r[11] or "제작", "/craft/#w%d" % i)
for i, (part, rows) in enumerate(ARMS.items()):
    sub = part.split(" (")[0]
    for a in rows:
        add(a[0], "방어구", sub, a[1], a[2], mstr(a[3]), a[4], (("목공" if "목공" in part else "재단") + " Lv.%d" % a[5]) if a[5] else "", "제작", "/craft/#a%d" % i)
RAWSRC = {"주괴": "몬스터 드롭, 분해, 퀘스트", "천": "몬스터 드롭, 분해, 퀘스트", "가죽": "몬스터 드롭, 분해, 퀘스트", "목재": "몬스터 드롭",
          "별가루": "몬스터 드롭, 출석·패스 보상", "생명의 결정": "몬스터 드롭, 업적, 보스"}
for k, s in RAWSRC.items():
    add(k, "재료", "기본 재료", "일반" if k != "생명의 결정" else "희귀", "제작 기본 재료", "", 0, "", s, "/craft/#mat")
for k, v in MATREC.items():
    add(k, "재료", "중간 재료" if k not in ("별의 영혼", "별의 정수") else "별자리", v[4], "", mstr(v[0]), v[1], (("%s Lv.%d" % (v[2], v[3])) if v[3] else ""), "제작, 보스", "/craft/#mat" if "별" not in k else "/lifecraft/#star")
for n, god in GEM1:
    add(n, "보석", "하위 보석", "고급", "석판·상위 보석 재료", "%s(원석) 10" % n, 0, "세공", "제작 (원석은 채광)", "/lifecraft/#gem")
    add(GEM2[n], "보석", "상위 보석", "희귀", "석판 재료 (%s의 힘)" % god, "%s 10" % n, 0, "세공 Lv.20", "제작", "/lifecraft/#gem2")
for n, g, s, m, c in FOOD:
    add(n, "요리", "버프 음식" if g != "일반" else "회복 음식", g, s, mstr(m), 0, c, "제작 (요리)", "/lifecraft/#food")
for p in POT:
    add(p[0], "포션", "마나 포션", p[1], p[2], mstr(p[3]) if p[3] else "", p[4], p[5], "제작 (연금술)", "/lifecraft/#potion")
for cls, rows in SB.items():
    for nm, g, e2, e3 in rows:
        add("%s 스킬북" % nm, "스킬북", cls, g, " / ".join(x for x in (("II: " + e2) if e2 else "", ("III: " + e3) if e3 else "") if x) or "효과 확인 중",
            "생명의 결정 %d · 지식의 결정 %d (II)" % (COST[g][0][0], COST[g][0][1]), COST[g][0][2], "", "제작 (스킬북)", "/skillbook/#c-%s" % cls, GI[g])
CATS = ["무기", "방어구", "스킬북", "재료", "보석", "요리", "포션"]
cnt = {c: sum(1 for x in IT if x["c"] == c) for c in CATS}
def card(x):
    gc = GB[x["g"]]
    im = ('<img src="%s" alt="%s" width="48" height="48" loading="lazy">' % (x["ic"], E(x["n"]))) if x["ic"] else '<span class="ph"></span>'
    meta = " · ".join(t for t in (x["c"], x["s"]) if t)
    body = ""
    if x["st"]: body += '<p class="ist">%s</p>' % E(x["st"])
    if x["m"]: body += '<p class="imt"><b>재료</b> %s%s</p>' % (E(x["m"]), (" · 갈리드 %s" % format(x["gold"], ",")) if x["gold"] else "")
    tail = " · ".join(t for t in (x["cond"], "획득: " + x["src"]) if t)
    hid = "i-" + _h.md5(x["n"].encode()).hexdigest()[:6]
    return ('<article class="itc" id="%s" style="--gc:%s" data-n="%s" data-k="%s" data-c="%s" data-g="%d">'
            '<div class="ih">%s<div><b>%s</b><span class="gd" style="background:%s">%s</span><span class="im2">%s</span></div></div>%s'
            '<p class="isr">%s</p><a class="more" href="%s">자세히 ›</a></article>') % (
        hid, gc, E(x["n"]), E(cho(x["n"].replace(" ", ""))), x["c"], GRANK[x["g"]], im, E(x["n"]), gc, x["g"], E(meta), body, E(tail), x["u"])
grid = "".join(card(x) for x in IT)
ICSS = ('<style>.itbar{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0 8px;border-bottom:1px solid var(--line);margin-bottom:10px}'
 '.itbar input{width:100%;font:inherit;font-size:16px;padding:12px 14px;border:2px solid var(--gold);border-radius:12px;background:#fffdf5}'
 '.chr{display:flex;gap:6px;overflow-x:auto;margin-top:8px;padding-bottom:2px}.chr button{flex:0 0 auto;white-space:nowrap;border:1px solid var(--line);background:var(--card);border-radius:99px;padding:7px 12px;font:inherit;font-size:14px;font-weight:700;color:var(--ink);cursor:pointer}'
 '.chr button[aria-pressed=true]{background:#2f4a28;color:#fff;border-color:#2f4a28}.chr .gb[aria-pressed=true]{background:var(--gc);border-color:var(--gc)}'
 '.itn{font-size:14px;color:var(--sub);margin:8px 0}.itn b{color:var(--goldtx)}.itg{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}'
 '.itc{border:1px solid var(--line);border-left:4px solid var(--gc);border-radius:12px;background:var(--card);padding:12px;display:flex;flex-direction:column;gap:6px;scroll-margin-top:150px}'
 '.itc .ih{display:flex;gap:10px;align-items:center}.itc img,.itc .ph{width:48px;height:48px;border-radius:8px;background:#0f1530;image-rendering:pixelated;border:2px solid var(--gc);flex:0 0 auto}'
 '.itc .ih b{display:block;font-size:16px;color:var(--ink);line-height:1.25}.itc .gd{display:inline-block;font-size:12.5px;font-weight:700;color:#fff;border-radius:4px;padding:0 6px;margin-right:6px}.im2{font-size:13px;color:var(--dim)}'
 '.ist{margin:0;font-size:14px;font-weight:700;color:#2f4a28;background:#eef3e4;border-radius:8px;padding:5px 8px}.imt{margin:0;font-size:13.5px;color:#5b4a1e}.imt b{color:#8a5a00;margin-right:4px}.isr{margin:0;font-size:12.5px;color:var(--dim)}'
 '.itc .more{align-self:flex-end;font-size:13.5px;font-weight:700;color:var(--sky);text-decoration:none}.itc.hl{box-shadow:0 0 0 3px #d29b2e}.empty2{padding:30px;text-align:center;color:var(--dim)}</style>')
IJS = (r'<script>(function(){var C="ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ";function ch(s){var o="";for(var i=0;i<s.length;i++){var c=s.charCodeAt(i);o+=(c>=44032&&c<=55203)?C[Math.floor((c-44032)/588)]:s[i]}return o}'
 r'var q=document.getElementById("iq"),L=[].slice.call(document.querySelectorAll(".itc")),cat="",gr=0,n=document.getElementById("icnt"),em=document.getElementById("iem");'
 r'function f(){var v=q.value.replace(/\s/g,""),vc=ch(v),k=0;L.forEach(function(e){var ok=(!cat||e.dataset.c===cat)&&(!gr||+e.dataset.g===gr)&&(!v||e.dataset.n.replace(/\s/g,"").indexOf(v)>-1||e.dataset.k.indexOf(vc)>-1);e.hidden=!ok;if(ok)k++});n.textContent=k;em.hidden=k>0}'
 r'q.addEventListener("input",f);document.querySelectorAll("[data-cat]").forEach(function(b){b.onclick=function(){cat=b.dataset.cat;document.querySelectorAll("[data-cat]").forEach(function(x){x.setAttribute("aria-pressed",x===b)});f()}});'
 r'document.querySelectorAll("[data-gr]").forEach(function(b){b.onclick=function(){gr=+b.dataset.gr===gr?0:+b.dataset.gr;document.querySelectorAll("[data-gr]").forEach(function(x){x.setAttribute("aria-pressed",+x.dataset.gr===gr)});f()}});'
 r'var p=new URLSearchParams(location.search).get("q");if(p){q.value=p;}f();if(location.hash){var t=document.querySelector(location.hash);if(t)t.classList.add("hl")}})();</script>')
qs = [("일랜시아 모바일 아이템 도감은 어떤 아이템이 있나요?", "무기 %d종, 방어구 %d종, 스킬북 %d권, 재료 %d종, 보석 %d종, 요리 %d종, 포션 %d종을 게임 화면에서 확인해 정리했어요." % tuple(cnt[c] for c in CATS)),
      ("초성으로도 검색되나요?", "네. 'ㄷㅂㄹㅅㄷ'처럼 초성만 넣어도 데브롱소드가 나와요."),
      ("원작 PC 아이템도 있나요?", "이 도감은 2026년 12월 출시된 일랜시아 모바일 아이템만 다뤄요. 원작 이야기는 리플레이·ER 페이지에 정리했어요."),
      ("아이템 재료는 어디서 보나요?", "카드의 '자세히'를 누르면 제작 재료표, 생활 제작, 스킬북 페이지의 해당 위치로 바로 이동해요. 제작 재료표 계산기에서는 원재료까지 풀어서 계산할 수 있어요.")]
body = (ICSS + '<p>게임 화면에서 직접 확인한 <b>일랜시아 모바일 아이템 %d종</b>을 한곳에 모았어요. 이름이나 <b>초성</b>으로 찾고, 분류와 등급으로 거를 수 있어요.</p>' % len(IT) +
 '<div class="itbar"><input type="search" id="iq" placeholder="아이템 이름 또는 초성 (예: 데브, ㅎㅊㄱㅇ)" aria-label="아이템 검색" autocomplete="off">'
 '<div class="chr" role="toolbar" aria-label="분류"><button type="button" data-cat="" aria-pressed="true">전체 %d</button>' % len(IT) +
 "".join('<button type="button" data-cat="%s" aria-pressed="false">%s %d</button>' % (c, c, cnt[c]) for c in CATS) + '</div>'
 '<div class="chr" role="toolbar" aria-label="등급">' + "".join('<button type="button" class="gb" style="--gc:%s" data-gr="%d" aria-pressed="false">%s</button>' % (GB[g], GRANK[g], g) for g in GRANK) + '</div></div>'
 '<p class="itn"><b id="icnt">%d</b>개 표시 중</p><div class="itg">' % len(IT) + grid + '</div><p class="empty2" id="iem" hidden>찾는 아이템이 없어요. 다른 이름이나 초성으로 찾아보세요.</p>' + IJS +
 '<div class="note2">계속 추가하는 중이에요. 빠진 아이템이나 틀린 정보는 <a href="/contact/" style="color:var(--sky)">문의하기</a>로 알려 주세요.</div>' + COPY +
 '<h2>자주 묻는 질문</h2>' + faq_html(qs) + SHARE)
ild = {"@context": "https://schema.org", "@type": "ItemList", "name": "일랜시아 모바일 아이템 도감", "numberOfItems": len(IT),
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x["n"]} for i, x in enumerate(IT[:100])]}
write(path, head("일랜시아 모바일 아이템 도감: 무기·방어구·스킬북·재료 %d종 검색 | 일랜시아노트" % len(IT),
  "일랜시아 모바일 아이템 도감. 무기 %d·방어구 %d·스킬북 %d·재료·보석·요리·포션까지 %d종을 아이콘과 능력치, 재료, 획득처로 정리. 이름·초성 검색, 분류·등급 필터." % (cnt["무기"], cnt["방어구"], cnt["스킬북"], len(IT)),
  path, [faq_ld(qs), ild], "/img/events/craft_os.webp")
  + phero(path, "아이템 도감", "일랜시아 모바일 아이템 %d종. 이름이나 초성으로 바로 찾으세요." % len(IT))
  + '<div class="wrap art" id="main"><main>' + body + '</main>' + SIDE + '</div>' + FOOT)
