# -*- coding: utf-8 -*-
# exec()로 gen.py 안에서 실행. /skillbook/ 스킬북 제작·재료 계산기·배운 것 체크
import json as _jsb
path = "/skillbook/"; pages.append(path)
COST = {"일반": [(10, 2, 5000), (20, 5, 10000)], "고급": [(20, 5, 10000), (40, 10, 30000)],
        "희귀": [(30, 10, 30000), (60, 20, 50000)], "영웅": [(50, 20, 50000), (100, 40, 100000)]}
GC = {"일반": "#8a8a8a", "고급": "#2f8a3a", "희귀": "#2a6fc0", "영웅": "#8a3fc0"}
GI = {"일반": "/img/items/sb_n.webp", "고급": "/img/items/sb_r.webp", "희귀": "/img/items/sb_b.webp", "영웅": "/img/items/sb_p.webp"}
SB = {
 "공용": [("신체 단련", "일반", "방어 +2", "방어 +3"),
          ("정밀 감각", "일반", "명중 +2", "명중 +3"),
          ("더블어택", "고급", "300초 동안 추가타 확률 +7", "300초 동안 추가타 확률 +10"),
          ("리메듐", "고급", "체력 즉시 회복 (25 + 최대 MP 18%)", "체력 즉시 회복 (50 + 최대 MP 21%)"),
          ("궤적 간파", "고급", "치명타 +4", "치명타 +6"),
          ("시선 흘리기", "고급", "회피 +2", "회피 +3"),
          ("끈질긴 의지", "희귀", "방어무시 +4", "방어무시 +6"),
          ("압도", "희귀", "상태이상적중 +4", "상태이상적중 +6")],
 "무도가": [("몸통 지르기", "일반", "먼 대상에게 순간 접근, 공격력 100% 피해", "먼 대상에게 순간 접근, 공격력 110% 피해"),
          ("우렁찬 기합", "일반", "최대체력 +40", "최대체력 +50"),
          ("주먹 단련", "일반", "600초 동안 평타 공격력 +2", ""),
          ("정신 집중", "고급", "", "")],
 "투사": [("질풍격", "일반", "대상에게 공격력 160% 피해", "대상에게 공격력 180% 피해"),
          ("재생", "일반", "체력회복 +0.6", "체력회복 +0.9"),
          ("결의", "일반", "600초 동안 스킬 공격력 +2", "600초 동안 스킬 공격력 +3"),
          ("격파", "고급", "방어관통 +3", "방어관통 +5"),
          ("절제된 힘", "고급", "상태이상적중 +4 · 최대체력 +210", "상태이상적중 +6 · 최대체력 +315"),
          ("섬멸격", "희귀", "범위 공격력 145% 피해 + 확률 밀쳐냄", "범위 공격력 165% 피해 + 확률 밀쳐냄"),
          ("구속의 창", "희귀", "공격력 160% 피해 + 확률 3초 속박", "공격력 180% 피해 + 확률 3초 속박"),
          ("연속 타격", "희귀", "추가타 +6", "추가타 +9"),
          ("갑주 분쇄", "희귀", "방어관통 +4", "방어관통 +6"),
          ("대지 파쇄", "영웅", "대상에게 공격력 190% 피해", "대상에게 공격력 220% 피해"),
          ("비천의 창", "영웅", "공격범위 +2.0", "공격범위 +3.0"),
          ("전장 장악", "영웅", "상태이상적중 +4 · 명중 +2", "상태이상적중 +5 · 명중 +3")],
 "검사": [("강타", "일반", "대상에게 공격력 150% 피해", "대상에게 공격력 170% 피해"),
          ("견고한 자세", "일반", "방어 +2", "방어 +3"),
          ("철괴", "일반", "600초 동안 받는 피해 감소 +2", "600초 동안 받는 피해 감소 +3"),
          ("고통 인내", "고급", "방어력 +2 · 최대체력 +80", "방어력 +3 · 최대체력 +120"),
          ("감각 개방", "고급", "회피 +2", "회피 +3"),
          ("가호의 방패", "희귀", "자신과 파티원에게 8초 보호막 (35 + 최대체력 15%)", ""),
          ("균열의 일격", "희귀", "평타 적중 시 확률로 5초간 대상 기본 피해 -5", "평타 적중 시 확률로 5초간 대상 기본 피해 -7"),
          ("강인한 체력", "희귀", "최대체력 +160 · 방어력 +2", "최대체력 +240 · 방어력 +3"),
          ("응전", "희귀", "공격력 145% 피해 + 4초간 방어 +8", "공격력 170% 피해 + 5초간 방어 +12"),
          ("강철 방벽", "영웅", "방어 +6", "방어 +9"),
          ("굳건한 의지", "영웅", "상태이상저항 +4 · 방어력 +4 · 최대체력 +150", "상태이상저항 +5 · 방어력 +6 · 최대체력 +225"),
          ("권위", "영웅", "범위 공격력 85% × 2회 + 높은 확률로 5초 이동속도 -4.0", "범위 공격력 95% × 2회 + 높은 확률로 5초 이동속도 -5.0")],
 "검객": [("질풍참", "일반", "대상에게 공격력 195% 피해", "대상에게 공격력 240% 피해"),
          ("전투 회복", "일반", "체력 즉시 회복 (25 + 최대체력 7.5%)", "체력 즉시 회복 (30 + 최대체력 9%)"),
          ("진격", "일반", "이동속도 +0.3", "이동속도 +0.4"),
          ("굳센 투지", "고급", "방어력 +2 · 최대체력 +80", "방어력 +3 · 최대체력 +120"),
          ("불퇴의 의지", "고급", "상태이상적중 +4 · 최대체력 +210", "상태이상적중 +6 · 최대체력 +315"),
          ("올려베기", "희귀", "", "공격력 215% 피해 + 확률로 2초 기절"),
          ("절명참", "희귀", "공격력 195% 피해, 대상이 기절이면 한 번 더 피해", "공격력 240% 피해, 대상이 기절이면 한 번 더 피해"),
          ("무자비", "희귀", "극대화 +3 · 방어관통 +4", "극대화 +4 · 방어관통 +6"),
          ("노련함", "희귀", "상태이상적중 +3 · 방어력 +4", "상태이상적중 +4 · 방어력 +6"),
          ("열상참", "영웅", "공격력 115% × 2회 + 높은 확률로 5초 출혈·느려짐", "공격력 140% × 2회 + 높은 확률로 5초 출혈·느려짐"),
          ("불굴의 투혼", "영웅", "체력회복 +1.5 · 방어력 +4", "체력회복 +2.0 · 방어력 +6"),
          ("검의 기도", "영웅", "상태이상적중 +4 · 명중 +2", "상태이상적중 +5 · 명중 +3")],
 "자객": [("암습", "일반", "대상에게 공격력 185% 피해", "대상에게 공격력 230% 피해"),
          ("표적 포착", "일반", "치명타 +2", ""),
          ("빈틈 탐색", "일반", "600초 동안 치명타 +1", "600초 동안 치명타 +1.5"),
          ("허점 공략", "고급", "방어관통 +2 · 치명타 +4", ""),
          ("야수의 감각", "고급", "약화효과적중 +3 · 명중 +2", "약화효과적중 +4 · 명중 +3"),
          ("상처 헤집기", "희귀", "공격력 100% × 2회 + 확률로 5초 중독", "공격력 120% × 2회 + 확률로 5초 중독"),
          ("비열함", "희귀", "치명타 +4 · 회피 +2", "치명타 +6 · 회피 +3"),
          ("예리한 칼날", "희귀", "치명피해 +3 · 방어관통 +4", "치명피해 +4 · 방어관통 +6"),
          ("숨통 끊기", "희귀", "치명타 +5 상태로 공격력 205% 피해", "치명타 +5 상태로 공격력 250% 피해"),
          ("침묵의 칼날", "영웅", "치명타 +12 상태로 공격력 185% 피해 + 높은 확률로 5초 침묵", "치명타 +14 상태로 공격력 230% 피해 + 높은 확률로 5초 침묵"),
          ("치명상", "영웅", "중독된 대상에게 치명피해 +6", "중독된 대상에게 치명피해 +8"),
          ("칼날 난무", "영웅", "추가타 +6 · 방어관통 +4", "추가타 +9 · 방어관통 +6")],
 "궁사": [("집중 공격", "일반", "대상에게 공격력 135% 피해", "대상에게 공격력 150% 피해"),
          ("사수의 마음", "일반", "치명타 +2", "치명타 +3"),
          ("제련", "일반", "600초 동안 무기 피해 +2", "600초 동안 무기 피해 +3"),
          ("궁수의 가호", "고급", "무기 피해 +6", "무기 피해 +9"),
          ("갑주 관통", "고급", "방어관통 +2", "방어관통 +3"),
          ("이연사", "희귀", "", ""),
          ("질풍의 시위", "희귀", "추가타 +5", ""),
          ("가벼운 발걸음", "희귀", "", "이동속도 +0.5"),
          ("교란 화살", "희귀", "공격력 145% 피해 + 확률로 5초간 방어 -3 · PvP 방어 -4", ""),
          ("출혈 화살", "영웅", "공격력 155% 피해 + 높은 확률로 5초 출혈", "공격력 180% 피해 + 높은 확률로 5초 출혈"),
          ("급소 간파", "영웅", "치명피해 +5 · 방어관통 +4", "치명피해 +6 · 방어관통 +6"),
          ("냉철한 조준", "영웅", "공격 4회마다 공격력 20% 추가 피해", "공격 4회마다 공격력 25% 추가 피해")],
 "악사": [("축복의 선율", "일반", "300초 동안 자신과 파티원 기본 피해 +5", "300초 동안 자신과 파티원 기본 피해 +8"),
          ("영감", "일반", "MP 회복 +0.4", "MP 회복 +0.5"),
          ("불협화음", "일반", "공격력 135% + 최대 MP 2% 피해", "공격력 150% + 최대 MP 2.5% 피해"),
          ("상쇄의 화음", "고급", "치명저항 +2 · 추가타저항 +2 · 회피 +2", "치명저항 +3 · 추가타저항 +3 · 회피 +3"),
          ("흐름 읽기", "고급", "공격력 +3 · 명중 +2", "공격력 +4 · 명중 +3"),
          ("생명의 울림", "희귀", "자신과 파티원 체력 즉시 회복 (64 + 최대 MP 10%)", "자신과 파티원 체력 즉시 회복 (66 + 최대 MP 14%)"),
          ("치유의 손길", "희귀", "자신 또는 파티원 1명 체력 회복 (45 + 최대 MP 22%)", "자신 또는 파티원 1명 체력 회복 (50 + 최대 MP 26%)"),
          ("치유의 권능", "희귀", "치유량 +3 · 방어력 +4", "치유량 +4 · 방어력 +6"),
          ("수정의 장막", "희귀", "체력 10% 이하가 되면 1초 무적 (재사용 300초)", "체력 10% 이하가 되면 1.5초 무적 (재사용 300초)"),
          ("진실의 공명", "영웅", "20초간 자신과 파티원 치명저항 +7 · 은신 감지", "20초간 자신과 파티원 치명저항 +10 · 은신 감지"),
          ("신성한 울림", "영웅", "치유량 +7 · 방어력 +6", "치유량 +10 · 방어력 +9"),
          ("고요한 선율", "영웅", "약화효과저항 +4 · 회피 +2", "약화효과저항 +5 · 회피 +3")],
}
def fm(n): return format(n, ",")
cards = ""
for cls, rows in SB.items():
    cards += '<section class="sbc" id="c-%s" data-cls="%s"><h2 style="scroll-margin-top:70px">%s 스킬북 <span class="cnt">%d종</span></h2>' % (cls, cls, cls if cls != "공용" else "공용 (모든 직업)", len(rows))
    cards += '<div class="sbg">'
    for nm, g, e2, e3 in rows:
        c2, c3 = COST[g]
        def lv(tag, e, c):
            return ('<label class="sbl"><input type="checkbox" data-k="%s|%s"><span class="t">%s</span><span class="e">%s</span>'
                    '<span class="m"><img src="/img/items/mat_life.webp" alt="생명의 결정" width="18" height="18">%d <img src="/img/items/mat_know.webp" alt="지식의 결정" width="18" height="18">%d <b>💰%s</b></span></label>') % (nm, tag, tag, e or '<i>효과 확인 중</i>', c[0], c[1], fm(c[2]))
        cards += ('<div class="sbd" style="--gc:%s"><div class="sbh"><img src="%s" alt="%s 스킬북" width="48" height="48" loading="lazy"><div><b>%s</b><span class="gd" style="background:%s">%s</span>%s</div></div>%s%s</div>'
                  % (GC[g], GI[g], g, nm, GC[g], g, (' <span class="fail">실패 가능</span>' if g in ("희귀", "영웅") else ""), lv("II", e2, c2), lv("III", e3, c3)))
    cards += '</div></section>'
DATA = {cls: [[nm, g] for nm, g, _, _ in rows] for cls, rows in SB.items()}
SBCSS = ('<style>.sbtabs{position:sticky;top:0;z-index:5;background:var(--bg);display:flex;gap:6px;overflow-x:auto;padding:10px 0 8px;border-bottom:1px solid var(--line);margin-bottom:10px}'
 '.sbtabs button{flex:0 0 auto;white-space:nowrap;border:1px solid var(--line);background:var(--card);border-radius:99px;padding:8px 14px;font:inherit;font-size:14.5px;font-weight:700;color:var(--ink);cursor:pointer}.sbtabs button[aria-pressed=true]{background:#2f4a28;color:#fff;border-color:#2f4a28}'
 '.sbsum{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:0 0 6px}.sbsum>div{border:1px solid var(--line);background:var(--card);border-radius:12px;padding:10px 12px;display:flex;align-items:center;gap:8px}.sbsum img{width:32px;height:32px;image-rendering:pixelated}.sbsum b{display:block;font-size:20px;color:var(--goldtx);line-height:1.1}.sbsum span{font-size:12.5px;color:var(--dim)}'
 '.sbg{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:10px}.sbd{border:1px solid var(--line);border-left:4px solid var(--gc);border-radius:12px;background:var(--card);padding:12px;display:flex;flex-direction:column;gap:6px}'
 '.sbh{display:flex;align-items:center;gap:10px}.sbh img{width:48px;height:48px;border-radius:8px;background:#0f1530;image-rendering:pixelated}.sbh b{display:block;font-size:17px;color:var(--ink)}.sbd .gd{display:inline-block;font-size:11px;font-weight:700;color:#fff;border-radius:4px;padding:0 6px}.fail{font-size:11px;font-weight:700;color:#c4442b;margin-left:4px}'
 '.sbl{display:grid;grid-template-columns:22px 34px minmax(0,1fr);grid-template-rows:auto auto;column-gap:6px;align-items:start;padding:8px 9px;border:1px solid var(--line);border-radius:9px;background:#fffdf5;cursor:pointer}.sbl input{grid-row:1/3;width:20px;height:20px;margin:2px 0 0}.sbl .t{grid-row:1/3;font-weight:800;color:var(--forest2);font-size:15px}.sbl .e{font-size:14px;color:var(--ink);line-height:1.4}.sbl .e i{color:var(--dim)}.sbl .m{grid-column:3;font-size:13px;color:var(--dim);display:flex;align-items:center;gap:3px;flex-wrap:wrap}.sbl .m img{width:18px;height:18px;image-rendering:pixelated}.sbl .m b{margin-left:6px;color:#8a5a00}'
 '.sbl.on{background:#e6f0da;border-color:#b9d29f}.sbl.on .e{text-decoration:line-through;color:var(--dim)}.sbc h2 .cnt{font-size:14px;color:var(--dim);font-weight:600}'
 '@media(max-width:600px){.sbsum>div{flex-direction:column;text-align:center;gap:2px;padding:8px 4px}.sbsum b{font-size:17px;white-space:nowrap}.sbsum span{white-space:nowrap}.sbsum img{width:26px;height:26px}}</style>')
SBJS = ('<script>(function(){var C=' + _jsb.dumps(COST, ensure_ascii=False) + ',K="el_sb",s;try{s=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){s={}}var cur="all";'
 'var L=document.querySelectorAll(".sbl input");function F(x){return x.toLocaleString("ko-KR")}'
 'function d(){var a=0,b=0,g=0,n=0,t=0;L.forEach(function(i){var k=i.dataset.k,sec=i.closest(".sbc"),on=!!s[k];i.checked=on;i.parentNode.classList.toggle("on",on);if(cur!=="all"&&sec.dataset.cls!==cur&&sec.dataset.cls!=="공용")return;t++;if(on){n++;return}'
 'var gr=i.closest(".sbd").querySelector(".gd").textContent,c=C[gr][k.split("|")[1]==="II"?0:1];a+=c[0];b+=c[1];g+=c[2]});'
 'document.getElementById("sa").textContent=F(a);document.getElementById("sbb").textContent=F(b);document.getElementById("sg").textContent=F(g);document.getElementById("sn").textContent=n+" / "+t+" 배움"}'
 'L.forEach(function(i){i.addEventListener("change",function(){if(i.checked)s[i.dataset.k]=1;else delete s[i.dataset.k];try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}d()})});'
 'document.querySelectorAll(".sbtabs button").forEach(function(btn){btn.onclick=function(){cur=btn.dataset.c;document.querySelectorAll(".sbtabs button").forEach(function(x){x.setAttribute("aria-pressed",x===btn)});'
 'document.querySelectorAll(".sbc").forEach(function(sec){sec.hidden=!(cur==="all"||sec.dataset.cls===cur||sec.dataset.cls==="공용")});d()}});d()})();</script>')
CT = gtbl(["등급", "II 재료", "III 재료", "II + III 합계"], [
  ['<b style="color:%s">%s</b>' % (GC[g], g), "생명 %d · 지식 %d · %s 갈리드" % (c[0][0], c[0][1], fm(c[0][2])), "생명 %d · 지식 %d · %s 갈리드" % (c[1][0], c[1][1], fm(c[1][2])),
   "<b>생명 %d · 지식 %d · %s 갈리드</b>" % (c[0][0] + c[1][0], c[0][1] + c[1][1], fm(c[0][2] + c[1][2]))] for g, c in COST.items()])
qs = [("일랜시아 모바일 스킬북은 어디서 만드나요?", "제작 메뉴의 스킬북 탭에서 만들어요. 공용과 직업별(무도가·투사·검사·검객·자객·궁사·악사) 탭이 나뉘어 있어요."),
      ("스킬북 재료는 뭐가 필요한가요?", "생명의 결정, 지식의 결정, 갈리드 세 가지예요. 등급이 오를수록 양이 늘고, 영웅 III은 생명 100·지식 40·갈리드 10만이에요."),
      ("생명의 결정과 지식의 결정은 어디서 얻나요?", "둘 다 몬스터 드롭, 업적, 보스에서 나와요. 지식의 결정은 생명의 결정 10개로 만들 수도 있어요(실패할 수 있지만 10번 실패하면 성공 보장). 모두 귀속이라 거래는 안 돼요."),
      ("스킬북 II를 바로 쓸 수 있나요?", "아니요. II는 I 스킬북을, III은 II 스킬북을 먼저 사용해야 해요. 순서대로 올려야 해요."),
      ("스킬북 제작이 실패하기도 하나요?", "희귀·영웅 등급 스킬북은 제작에 실패할 수 있다고 나와요. 일반·고급은 실패 표시가 없어요.")]
body = (SBCSS + '<p>스킬을 강화하는 스킬북을 직업별로 정리했어요. <b>배운 것을 체크하면 남은 재료가 자동으로 계산</b>되고 이 기기에 저장돼요.</p>'
 '<div class="sbsum"><div><img src="/img/items/mat_life.webp" alt=""><div><b id="sa">0</b><span>생명의 결정</span></div></div><div><img src="/img/items/mat_know.webp" alt=""><div><b id="sbb">0</b><span>지식의 결정</span></div></div><div><span style="font-size:24px">💰</span><div><b id="sg">0</b><span>갈리드</span></div></div></div>'
 '<p style="font-size:13.5px;color:var(--dim);margin:0 0 4px">남은 재료 = 아직 체크 안 한 스킬북 합계 · <b id="sn" style="color:var(--forest2)"></b></p>'
 '<div class="sbtabs" role="toolbar" aria-label="직업 고르기"><button type="button" data-c="all" aria-pressed="true">전체</button>' +
 "".join('<button type="button" data-c="%s" aria-pressed="false">%s</button>' % (c, c) for c in SB if c != "공용") +
 '<button type="button" data-c="공용" aria-pressed="false">공용만</button></div>' + cards + SBJS +
 '<div class="shot"><img src="/img/events/sb_shot.webp" alt="일랜시아 모바일 검사 스킬북 제작 화면" loading="lazy"></div><h2 id="cost">등급별 재료표</h2><p>같은 등급이면 스킬 종류와 상관없이 재료가 같아요. 희귀·영웅은 제작에 실패할 수 있어요.</p>' + CT +
 '<div class="note2"><b>팁:</b> 공용 스킬북은 직업을 바꿔도 그대로 남아요. 생명의 결정이 부족하면 효과가 큰 공용 <b>궤적 간파(치명타)</b>, <b>끈질긴 의지(방어무시)</b>부터 올리는 걸 추천해요.</div>'
 '<div class="note2"><b>7개 직업 스킬북 확인 완료.</b> 궁사는 냉철한 조준(4회마다 추가 피해)과 급소 간파(치명피해·방어관통)가 핵심, 악사는 축복의 선율(파티 기본 피해), 생명의 울림·치유의 손길(회복), 진실의 공명(파티 치명저항 +10·은신 감지), 수정의 장막(위기 때 무적)까지 갖춘 파티 필수 서포터예요. 검객은 올려베기로 기절시키고 절명참으로 한 번 더 때리는 콤보형, 자객은 상처 헤집기로 중독을 건 뒤 치명상으로 치명피해를 올리는 치명타형이에요. 검사는 강인한 체력·굳건한 의지·고통 인내로 최대체력이 크게 오르는 탱커형이고, 영웅 <b>권위</b>는 범위 2연타 + 이동속도 감소예요.</div><p>검객 희귀·영웅 효과와 질풍참, 자객·궁사·악사 스킬북, 검사 가호의 방패 III 효과, 무도가 고급 이상은 화면을 확인하는 대로 추가할게요. 무기·방어구 제작은 <a href="/craft/" style="color:var(--sky)">제작 재료표</a>에 있어요.</p>' + COPY +
 '<h2>자주 묻는 질문</h2>' + faq_html(qs) + SHARE)
write(path, head("일랜시아 모바일 스킬북 제작 총정리: 전 직업(투사·검사·검객·자객·궁사·악사·무도가·공용) 재료와 효과 + 남은 재료 계산 | 일랜시아노트",
  "일랜시아 모바일 스킬북 제작 재료(생명의 결정·지식의 결정·갈리드)와 II·III 효과. 투사 영웅 스킬북(대지 파쇄·비천의 창·전장 장악), 검사 영웅 스킬북(강철 방벽·굳건한 의지·권위), 검객 열상참·검의 기도, 자객 침묵의 칼날·치명상·칼날 난무, 공용 궤적 간파·끈질긴 의지 등. 배운 것 체크하면 남은 재료 자동 계산.",
  path, [faq_ld(qs)], "/img/items/sb_p.webp")
  + phero(path, "스킬북 제작 총정리", "직업별 스킬북 효과와 재료를 한눈에. 배운 것만 체크하면 앞으로 필요한 결정과 갈리드를 바로 계산해 드려요.")
  + '<div class="wrap art" id="main"><main>' + body + '</main>' + SIDE + '</div>' + FOOT)
