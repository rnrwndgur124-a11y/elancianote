# -*- coding: utf-8 -*-
# exec()로 gen.py 안에서 실행 (craft_gen.py 다음). /lifecraft/ 세공·연금술·요리 + 계산기
import json as _jl
path = "/lifecraft/"; pages.append(path)
GEM1 = [("테스시온", "테스"), ("엘리시온", "엘"), ("브리시온", "브리깃드"), ("브라키시온", "브라키"), ("마호시온", "마하"), ("다니시온", "다뉴")]
GEM2 = {"테스시온": "테사리온", "엘리시온": "엘사리온", "브리시온": "브리디온", "브라키시온": "브라키디온", "마호시온": "마하디온", "다니시온": "다니온"}
CONF = {"엘리시온", "브리시온", "마호시온", "다니시온"}
gem1 = "".join(CARD(n, "고급", "세공 재료 · 석판 · 상위 보석 재료", {"%s(원석)" % n: 10}, 0, "세공 Lv.0 · EXP +3", "%s 2개" % n,
                    "원석은 채광·길드 던전·퀘스트") for n, _ in GEM1)
gem2 = "".join(CARD(GEM2[n], "희귀", "석판 재료 (%s의 힘)" % god, {n: 10}, 0, "세공 Lv.20 필요", "%s 2개" % GEM2[n], "제작") for n, god in GEM1)
gem1 = gem1.replace("갈리드 확인 중", "갈리드 없음")
gem2 = gem2.replace("갈리드 확인 중", "갈리드 없음")
POT = [("마나 포션 (1ml)", "일반", "마나 회복 10 · 재사용 10초", {"별가루": 2}, 200, "", "한 번에 5개 · 퀘스트로도 얻음"),
       ("마나 포션 (2ml)", "일반", "마나 회복 20 · 재사용 10초", {"마나 포션 (1ml)": 2}, 250, "", "제작"),
       ("마나 포션 (3ml)", "고급", "마나 회복 40 · 재사용 10초", {"마나 포션 (2ml)": 2}, 500, "연금술 Lv.10", "제작"),
       ("마나 포션 (4ml)", "고급", "마나 회복 80 · 재사용 10초", {"마나 포션 (3ml)": 2}, 1000, "연금술 Lv.10", "제작"),
       ("마나 포션 (5ml)", "희귀", "마나 회복 120 · 재사용 10초", {"마나 포션 (4ml)": 2}, 2000, "연금술 Lv.20", "제작"),
       ("마나 포션 (6ml)", "희귀", "마나 회복 160 · 재사용 10초", {"마나 포션 (5ml)": 2}, 4000, "연금술 Lv.20", "제작")]
pot = "".join(CARD(*p[:5], p[5], "", p[6], not p[3]) for p in POT)
star = CARD("별의 영혼", "고급", "별자리 재료", {"별가루": 10}, 1000, "연금술 Lv.10 · 실패 가능", "별의 영혼 2개", "제작, 게임 허브 1일차 보상") + CARD("별의 정수", "희귀", "별자리 재료", {"별의 영혼": 10}, 10000, "연금술 Lv.20 · 실패 가능", "별의 정수 2개", "제작, 분해, 보스")
FOOD = [("생선구이", "일반", "체력 회복 80 · 재사용 1초", {"물고기(빙어·치어·실치·붕어 중 하나)": 3, "소금": 1, "후추": 1}, "레벨 제한 없음 · EXP +4"),
        ("홍합탕", "희귀", "10분 · 치명타 +3 · 공격속도 +0.03x", {"홍합": 3, "소금": 1, "후추": 1}, "요리 Lv.20"),
        ("오징어구이", "희귀", "10분 · 공격력 +1 · 방어력 +1 · 명중 +0.5", {"오징어": 3, "소금": 1, "후추": 1}, "요리 Lv.20"),
        ("한치구이", "희귀", "10분 · PvE 공격력 +3 · PvE 방어력 +2 · PvE 명중 +1 · PvE 회피 +1", {"한치": 3, "소금": 1, "후추": 1}, "요리 Lv.20"),
        ("문어숙회", "희귀", "10분 · 보스 공격력 +3 · 보스 방어력 +2 · PvE 명중 +1", {"문어": 3, "소금": 1, "후추": 1}, "요리 Lv.20")]
food = "".join(CARD(n, g, s, m, 0, c, "", "제작") for n, g, s, m, c in FOOD).replace("갈리드 확인 중", "갈리드 없음")
LCSS = ('<style>.lc2{display:grid;grid-template-columns:1fr 1fr;gap:10px}.lc2 .gcalc{margin:0}.gcalc select,.gcalc input[type=number]{font-size:17px;padding:8px;border:1px solid var(--line);border-radius:8px;background:#fffdf5;max-width:100%}'
        '.gcalc .gout{margin-top:10px;font-size:15px;line-height:1.8}.gcalc .gout b{color:var(--goldtx)}.gcalc .gout img{width:22px;height:22px;vertical-align:-5px;image-rendering:pixelated;margin-right:3px}'
        '.tip3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:8px 0 14px}.tip3 div{border:1px solid var(--line);background:var(--card);border-radius:12px;padding:10px 12px;font-size:14px}.tip3 b{display:block;font-size:15px;color:var(--forest2)}'
        '@media(max-width:700px){.lc2,.tip3{grid-template-columns:1fr}}</style>')
I = lambda n: ICONS.get(n, "")
CALC1 = ('<div class="gcalc"><label for="pn">마나 포션 계산기</label><select id="pk"><option value="6">마나 포션 (6ml)</option><option value="5">마나 포션 (5ml)</option><option value="4" selected>마나 포션 (4ml)</option><option value="3">마나 포션 (3ml)</option><option value="2">마나 포션 (2ml)</option><option value="1">마나 포션 (1ml)</option></select> '
         '<input type="number" id="pn" min="1" value="10" inputmode="numeric" style="width:90px"> 개<div class="gout" id="po"></div></div>')
CALC2 = ('<div class="gcalc"><label for="gn">상위 보석 계산기</label><select id="gk">' + "".join('<option value="%s">%s</option>' % (GEM2[n], GEM2[n]) for n, _ in GEM1) + '</select> '
         '<input type="number" id="gn" min="1" value="1" inputmode="numeric" style="width:90px"> 개<div class="gout" id="go"></div></div>')
LJS = ('<script>(function(){var IC=' + _jl.dumps({"별가루": "", "갈리드": "", **{k: v for k, v in ICONS.items() if "포션" in k or "시온" in k or "리온" in k or "디온" in k or k == "다니온"}}, ensure_ascii=False) + ',B=' + _jl.dumps({v: k for k, v in GEM2.items()}, ensure_ascii=False) + ';'
       'function F(x){return x.toLocaleString("ko-KR")}function im(n){return IC[n]?"<img src=\\""+IC[n]+"\\" alt=\\"\\">":""}'
       'function p(){var k=+document.getElementById("pk").value,n=Math.max(1,parseInt(document.getElementById("pn").value)||1),need={6:0,5:0,4:0,3:0,2:0,1:0},g=0;need[k]=n;'
       'var cost={2:250,3:500,4:1000,5:2000,6:4000};for(var l=k;l>=2;l--){g+=need[l]*cost[l];need[l-1]+=need[l]*2}var c1=Math.ceil(need[1]/5);g+=c1*200;'
       'var s="필요: 별가루 <b>"+F(c1*2)+"</b> · 갈리드 <b>"+F(g)+"</b><br>제작 순서: ";var st=[];st.push(im("마나 포션 (1ml)")+"1ml "+F(c1)+"번(=" +F(c1*5)+"개)");for(var l=2;l<=k;l++)st.push(im("마나 포션 ("+l+"ml)")+l+"ml "+F(need[l])+"번");'
       's+=st.join(" → ");if(k>=5)s+="<br>5ml부터는 연금술 Lv.20, 3ml부터는 Lv.10이 필요해요.";else if(k>=3)s+="<br>3ml부터는 연금술 Lv.10이 필요해요.";document.getElementById("po").innerHTML=s}'
       'function q(){var k=document.getElementById("gk").value,n=Math.max(1,parseInt(document.getElementById("gn").value)||1),lo=B[k];'
       'document.getElementById("go").innerHTML=im(k)+"<b>"+k+" "+F(n)+"개</b><br>"+im(lo)+lo+" <b>"+F(n*10)+"</b>개 → "+lo+"(원석) <b>"+F(n*100)+"</b>개<br>대성공(2개)이 나오면 덜 들어요. 상위 보석은 세공 Lv.20 필요."}'
       '["pk","pn"].forEach(function(i){document.getElementById(i).addEventListener("input",p)});["gk","gn"].forEach(function(i){document.getElementById(i).addEventListener("input",q)});p();q()})();</script>')
qs = [("일랜시아 모바일 보석은 어떻게 만드나요?", "세공으로 만들어요. 테스시온·엘리시온 같은 하위 보석은 같은 이름의 원석 10개로, 테사리온·엘사리온 같은 상위 보석은 하위 보석 10개로 만들어요. 상위 보석은 세공 Lv.20이 필요해요."),
      ("상위 보석 하나에 원석이 몇 개 필요한가요?", "원석 100개예요. 원석 10개 → 하위 보석 1개, 하위 보석 10개 → 상위 보석 1개라서요. 대성공하면 2개가 나와 조금 줄어요."),
      ("마나 포션 4ml는 어떻게 만드나요?", "별가루 2개와 갈리드 200으로 1ml를 5개 만들고, 아래 단계 포션 2개씩 합쳐 2ml → 3ml → 4ml로 올려요. 3ml부터 연금술 Lv.10이 필요해요."),
      ("요리 버프 음식은 뭐가 좋나요?", "사냥엔 한치구이(PvE 공격력 +3 등), 보스엔 문어숙회(보스 공격력 +3), 치명타 위주라면 홍합탕(치명타 +3, 공격속도)이 좋아요. 모두 10분 지속, 요리 Lv.20이 필요해요."),
      ("생선구이 재료는 뭐예요?", "빙어·치어·실치·붕어 중 하나 3마리, 소금 1, 후추 1이에요. 어떤 물고기로 만들어도 체력 80을 회복하는 같은 생선구이가 나와요.")]
body = (GCSS + LCSS + '<p>낚시·채광으로 모은 재료를 쓰는 <b>세공(보석)</b>, <b>연금술(포션·별자리)</b>, <b>요리(버프 음식)</b> 레시피를 아이콘과 함께 정리했어요. 무기·방어구 제작은 <a href="/craft/" style="color:var(--sky)">제작 재료표</a>, 스킬북은 <a href="/skillbook/" style="color:var(--sky)">스킬북</a>에 있어요.</p>'
 '<div class="tip3"><div><b>🍲 사냥 전엔 한치구이</b>PvE 공격력 +3, 10분</div><div><b>🐙 보스 전엔 문어숙회</b>보스 공격력 +3, 10분</div><div><b>💎 상위 보석 = 원석 100개</b>석판 강화용, 세공 Lv.20</div></div>'
 '<h2 id="calc">계산기</h2><div class="lc2">' + CALC1 + CALC2 + '</div>' + LJS +
 '<h2 id="food">요리 (버프 음식)</h2><p>모든 요리에 <b>소금 1 · 후추 1</b>이 들어가요. 희귀 요리는 10분짜리 버프라 사냥·보스 전에 먹으면 좋아요.</p><div class="icg">' + food + '</div>'
 '<h2 id="potion">연금술: 마나 포션</h2><p>1ml는 별가루로 만들고, 그 위는 <b>아래 단계 포션 2개 + 갈리드</b>로 올려요. 회복량은 10 → 20 → 40 → 80 → 120 → 160이에요. 3·4ml는 연금술 Lv.10, 5·6ml는 Lv.20이 필요해요.</p><div class="icg">' + pot + '</div>'
 '<h2 id="star">연금술: 별자리 재료</h2><p>별가루 10 → 별의 영혼, 별의 영혼 10 → 별의 정수. 별의 영혼은 상급 비급·악보·도안에도 1개씩 들어가요. 중간 재료 전체는 <a href="/craft/#mat" style="color:var(--sky)">제작 재료 사전</a>에 있어요.</p><div class="icg">' + star + '</div>'
 '<h2 id="gem">세공: 하위 보석 (고급)</h2><p>보석 이름과 같은 <b>원석 10개</b>로 만들어요. 실패할 수 있고, 대성공하면 2개가 나와요. 석판과 상위 보석 재료예요.</p><div class="icg">' + gem1 + '</div>'
 '<h2 id="gem2">세공: 상위 보석 (희귀)</h2><p>하위 보석 10개 → 상위 보석 1개. <b>세공 Lv.20</b>이 필요하고 석판에 써요.</p><div class="icg">' + gem2 + '</div>'
 '<div class="shot"><img src="/img/events/craft_jewel.webp" alt="일랜시아 모바일 세공 보석 제작 화면" loading="lazy"></div>' + COPY +
 '<h2>자주 묻는 질문</h2>' + faq_html(qs) + SHARE)
write(path, head("일랜시아 모바일 생활 제작: 보석 세공·마나 포션·요리 버프 + 계산기 | 일랜시아노트",
  "일랜시아 모바일 세공(테스시온·엘리시온·테사리온 등 보석 12종), 연금술(마나 포션 1~6ml, 별의 영혼), 요리(생선구이·홍합탕·오징어구이·한치구이·문어숙회 버프) 재료와 효과. 마나 포션·상위 보석 계산기.",
  path, [faq_ld(qs)], "/img/events/craft_jewel.webp")
  + phero(path, "생활 제작: 세공·연금술·요리", "보석, 마나 포션, 버프 음식 레시피를 아이콘으로 한눈에. 몇 개 만들지 넣으면 재료를 계산해 드려요.")
  + '<div class="wrap art" id="main"><main>' + body + '</main>' + SIDE + '</div>' + FOOT)
