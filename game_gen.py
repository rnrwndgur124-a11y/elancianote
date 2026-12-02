# -*- coding: utf-8 -*-
# exec()로 gen.py 안에서 실행됨. /shop/ /wardrobe/ /ability/ 3페이지
def gtbl(head_, rows, cls="tbl"):
    return ('<div class="%s"><table><thead><tr>' % cls + "".join("<th>%s</th>" % h for h in head_) + '</tr></thead><tbody>' +
            "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows) + '</tbody></table></div>')

GCSS = ('<style>.tbl td b{color:var(--forest2)}.toc a{color:var(--sky)}.gcalc{border:1px solid var(--line);background:var(--card);border-radius:12px;padding:14px 16px;margin:12px 0}'
        '.gcalc label{font-weight:700;display:block;margin-bottom:6px}.gcalc input[type=number]{width:120px;font-size:18px;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:#fffdf5}'
        '.gcalc .gout{margin-top:10px;font-size:15px;line-height:1.7}.gcalc .gout b{color:var(--goldtx)}.gchips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.gchips button{border:1px solid var(--line);background:#fffdf5;border-radius:99px;padding:6px 12px;font-size:14px;cursor:pointer}'
        '.bon li{padding:3px 0}.bon li.got{color:var(--jade);font-weight:700}.bon li.got:before{content:"✔ "}.bon li.nx{color:var(--goldtx);font-weight:700}.bon li.nx:before{content:"▶ "}.bon li.unk{color:var(--dim)}'
        '.slots{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}.slots>div{border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:var(--card)}.slots b{display:block;font-size:13px;color:var(--goldtx)}.slots input[type=number]{width:64px;font-size:16px;padding:4px 6px;border:1px solid var(--line);border-radius:6px}.slots span{font-size:13px;color:var(--dim)}'
        '.wprog{height:10px;background:#efe5cb;border-radius:99px;overflow:hidden;border:1px solid var(--line);margin-top:6px}.wprog i{display:block;height:100%;background:linear-gradient(90deg,#5d8c3e,#8fbf5a)}</style>')
SHARE = '<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div>'
COPY = '<div class="note2">12월 1일 정식 출시 당일 게임 화면을 직접 보고 정리했어요. 운영 사정에 따라 바뀔 수 있어요. 게임 이미지 © NEXON Korea Corp. &amp; GAMEDUO Inc.</div>'

# ───────── /shop/ 상점·소환·교환소 ─────────
path = "/shop/"; pages.append(path)
DIA = gtbl(["다이아", "가격", "다이아 1개당"], [["240", "3,300원", "13.75원"], ["400", "5,500원", "13.75원"], ["800", "11,000원", "13.75원"], ["2,400", "33,000원", "13.75원"], ["4,000", "55,000원", "13.75원"], ["7,200", "99,000원", "13.75원"]])
SUM = gtbl(["누적 소환 횟수", "추가 보상", "다이아로 치면", "현금으로 치면(약)"], [
  ["100회", "희귀 확정 소환권", "10,000", "137,500원"], ["200회", "영웅 확정 소환권 (교체 불가)", "20,000", "275,000원"],
  ["300회", "찬란한 소환권 10장", "30,000", "412,500원"], ["400회", "영웅 확정 소환권", "40,000", "550,000원"], ["1,200회", "<b>전설 확정 소환권</b>", "120,000", "1,650,000원"]])
MIL = gtbl(["교환 상품", "마일리지", "구매 제한", "결제로 모으려면(약)"], [
  ["골드바", "500", "-", "10,000원"], ["광산 이용권", "500", "주 6회", "10,000원"], ["스킬북 재료 던전 이용권", "500", "주 6회", "10,000원"],
  ["경험치 던전 이용권", "500", "주 6회", "10,000원"], ["갈리드 던전 이용권", "500", "주 6회", "10,000원"],
  ["얼굴장식 강화 주문서", "1,000", "주 5회", "20,000원"], ["다니시온 원석 상자", "1,000", "주 5회", "20,000원"],
  ["축복받은 방어구 강화 주문서", "2,000", "주 3회", "40,000원"], ["축복받은 무기 강화 주문서", "3,000", "주 2회", "60,000원"],
  ["강화 장신구 상자", "5,000", "월 3회", "100,000원"], ["영웅 펫 확정 소환권", "6,000", "월 1회", "120,000원"], ["영웅 탈것 확정 소환권", "6,000", "월 1회", "120,000원"],
  ["전설 펫 도전 소환권", "30,000", "월 1회", "600,000원"], ["전설 탈것 도전 소환권", "30,000", "월 1회", "600,000원"]])
PKG = gtbl(["상품", "가격", "구매 제한", "비고"], [
  ["<b>탐험가 월정액</b> (28일 이용권)", "9,900원", "-", "마일리지 495 적립"],
  ["엘의 강화 장신구 패키지", "33,000원", "캐릭터당 2회", "이벤트 탭 한정"],
  ["올드스미스의 강화 주문서 꾸러미", "33,000원", "캐릭터당 5회", "이벤트 탭, 12월 1일 기준 6일 남음"],
  ["루비 네클리스", "다이아 200", "-", "일반 교환"], ["다니움 링", "다이아 200", "-", "일반 교환"]])
SCALC = ('<div class="gcalc"><label for="pulls">몇 번 소환할 생각인가요?</label><input type="number" id="pulls" min="0" value="100" inputmode="numeric">'
  '<div class="gchips"><button type="button" data-p="10">10회</button><button type="button" data-p="100">100회</button><button type="button" data-p="200">200회</button><button type="button" data-p="400">400회</button><button type="button" data-p="1200">1,200회</button></div>'
  '<div class="gout" id="pout"></div></div>'
  '<script>(function(){var i=document.getElementById("pulls"),o=document.getElementById("pout"),M=[[100,"희귀 확정"],[200,"영웅 확정"],[300,"찬란한 소환권 10장"],[400,"영웅 확정"],[1200,"전설 확정"]];'
  'function f(n){return n.toLocaleString("ko-KR")}function d(){var p=Math.max(0,parseInt(i.value)||0),dia=p*100,won=Math.round(dia*13.75),mil=Math.round(won*0.05),g=M.filter(function(m){return p>=m[0]}).map(function(m){return m[1]}),nx=M.filter(function(m){return p<m[0]})[0];'
  'o.innerHTML="필요 다이아 <b>"+f(dia)+"</b>개 · 현금으로 약 <b>"+f(won)+"원</b><br>같이 쌓이는 마일리지 약 <b>"+f(mil)+"</b><br>누적 보상: "+(g.length?g.join(", "):"아직 없음")+(nx?"<br>다음 누적 보상까지 <b>"+(nx[0]-p)+"회</b> ("+nx[1]+")":"")}'
  'i.addEventListener("input",d);document.querySelectorAll(".gcalc [data-p]").forEach(function(b){b.onclick=function(){i.value=b.dataset.p;d()}});d()})();</script>')
qs = [("일랜시아 모바일 다이아 가격은?", "240개 3,300원부터 7,200개 99,000원까지 6단계예요. 어느 상품이든 다이아 1개당 13.75원으로 같아서, 많이 산다고 더 싸지지는 않아요."),
      ("소환 1회는 다이아 몇 개인가요?", "펫과 탈것 모두 1회 100다이아, 10회 1,000다이아예요. 현금으로 치면 1회 약 1,375원이에요."),
      ("전설 확정 소환권은 몇 번 뽑아야 하나요?", "누적 1,200회예요. 다이아로 120,000개, 현금으로 약 165만 원에 해당해요."),
      ("마일리지는 어떻게 모으나요?", "현금 결제 금액의 5%가 마일리지로 쌓여요. 5,500원 스타터 패키지는 275, 9,900원 월정액은 495가 들어와요."),
      ("마일리지로 뭘 사는 게 좋나요?", "주간 이용권(광산·경험치·갈리드·스킬북 재료 던전)은 500씩이라 부담이 적고, 매주 다시 살 수 있어 효율이 좋아요. 마일리지를 크게 모았다면 월 1회 영웅 확정 소환권(6,000)이 다음 목표예요.")]
body = (GCSS + '<p class="toc">바로가기: <a href="#calc">소환 비용 계산기</a> · <a href="#dia">다이아 가격</a> · <a href="#summon">소환 누적 보상</a> · <a href="#mile">마일리지 교환소</a> · <a href="#pkg">월정액·이벤트 상품</a></p>'
 '<h2 id="calc">소환 비용 계산기</h2><p>소환 횟수를 넣으면 다이아, 현금, 같이 쌓이는 마일리지와 누적 보상을 바로 보여줘요. 다이아 1개 13.75원 기준이에요.</p>' + SCALC +
 '<h2 id="dia">다이아 가격표</h2><p>여섯 가지 상품이 있는데 <b>모든 상품의 다이아 단가가 같아요</b>. 큰 상품을 산다고 할인이 붙지 않으니 필요한 만큼만 사면 돼요. 첫 결제라면 <a href="/events/#shop" style="color:var(--sky)">5,500원 스타터 패키지</a>가 같은 돈으로 훨씬 많이 줘요.</p>' + DIA +
 '<h2 id="summon">펫·탈것 소환과 누적 보상</h2><p>소환은 <b>1회 100다이아, 10회 1,000다이아</b>예요. 펫과 탈것이 따로 세지고, 누적 횟수에 따라 확정 소환권이 나와요. 아래 표의 현금 환산은 다이아를 전부 사서 뽑는다고 쳤을 때예요.</p>' + SUM +
 '<div class="note2">200회 보상인 영웅 확정 소환권은 <b>교체 불가</b>라고 적혀 있어요. 받기 전에 원하는 펫·탈것인지 확인하세요.</div>'
 '<h2 id="mile">마일리지 교환소</h2><p>현금으로 결제하면 금액의 5%가 마일리지로 쌓여요. 오른쪽 칸은 그 마일리지를 결제로만 모은다면 얼마를 써야 하는지 계산한 값이에요. 제한 횟수는 매주·매월 초기화돼요.</p>' + MIL +
 '<div class="note2"><b>추천 순서:</b> 주 6회 이용권 4종(500씩) → 다니시온 원석 상자·얼굴장식 주문서(1,000) → 축복받은 주문서. 전설 도전 소환권(30,000)은 결제액 60만 원어치라 무리하지 마세요.</div>'
 '<h2 id="pkg">월정액·이벤트 상품</h2>' + PKG +
 '<p>출석·패스·스텝업 같은 출시 한정 상품은 <a href="/events/" style="color:var(--sky)">출시 이벤트 총정리</a>에 따로 정리했어요.</p>' + COPY +
 '<h2>자주 묻는 질문</h2>' + faq_html(qs) + SHARE)
write(path, head("일랜시아 모바일 상점 총정리: 다이아 가격·소환 비용 계산기·마일리지 교환 | 일랜시아노트",
  "일랜시아 모바일 다이아 가격표, 펫·탈것 소환 1회 비용과 100·200·1200회 누적 보상, 마일리지 교환소 목록, 탐험가 월정액 9,900원까지. 소환 비용 계산기로 현금 환산까지 한 번에.",
  path, [faq_ld(qs)], "/img/events/shop.webp")
  + phero(path, "상점·소환·마일리지 총정리", "다이아 가격, 소환 누적 보상, 마일리지 교환 목록을 한 페이지에. 몇 번 뽑으면 얼마인지 계산기로 바로 확인하세요.")
  + '<div class="wrap art" id="main"><main>' + body + '</main>' + SIDE + '</div>' + FOOT)

# ───────── /wardrobe/ 의상실 ─────────
path = "/wardrobe/"; pages.append(path)
SLOTS = [("모자", 71), ("상의", 142), ("하의", 170), ("얼굴장식", 15), ("신발", 23), ("등장식", 6), ("탈것", 22)]
BON = {1:"치명타 +0.5",2:"최대 마나 +10",3:"상태이상 적중 +0.5",4:"방어력 +0.5",5:"최대 체력 +10",6:"약화효과 적중 +0.5",7:"체력 회복 +0.1",8:"방어 관통 +0.5",9:"스킬 공격력 +0.5",10:"치명 저항 +0.5",
       16:"회피 +0.5",17:"치명타 +0.5",18:"최대 마나 +10",19:"상태이상 적중 +0.5",20:"마나 회복 +0.1",21:"PvE 대미지 감소 +0.5",22:"약화효과 적중 +0.5",23:"PvP 대미지 감소 +0.5",24:"보스 몬스터 공격력 +0.5",25:"대미지 감소 +0.5",
       26:"PvE 추가 대미지 +0.5",27:"PvP 추가 대미지 +0.5",28:"추가 대미지 +0.5",29:"스킬 공격력 +0.5",30:"일반 공격력 +0.5"}
import json as _j
BT = gtbl(["등록 수", "성장 보너스", "등록 수", "성장 보너스", "등록 수", "성장 보너스"],
  [[str(n), BON.get(n, "확인 중"), str(n+10), BON.get(n+10, "확인 중"), str(n+20), BON.get(n+20, "확인 중")] for n in range(1, 11)])
slots_html = "".join('<div><b>%s</b><input type="number" min="0" max="%d" data-s="%s" inputmode="numeric"> <span>/ %d</span><div class="wprog"><i></i></div></div>' % (n, m, n, m) for n, m in SLOTS)
WJS = ('<script>(function(){var B=' + _j.dumps(BON, ensure_ascii=False) + ',K="el_wardrobe",s;try{s=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){s={}}'
  'var I=document.querySelectorAll("#slots input"),hat=document.getElementById("bonlist"),sum=document.getElementById("wsum");'
  'function d(){var t=0,T=0;I.forEach(function(x){var m=+x.max,v=Math.min(m,Math.max(0,parseInt(x.value)||0));t+=v;T+=m;x.parentNode.querySelector("i").style.width=(v/m*100)+"%"});'
  'sum.textContent="전체 "+t+" / "+T+"개 등록 ("+Math.round(t/T*100)+"%)";var h=Math.max(0,parseInt(document.querySelector("[data-s=모자]").value)||0),out="",nx=0;'
  'for(var n=1;n<=30;n++){var b=B[n],c=n<=h?"got":(!nx&&b?(nx=1,"nx"):"");if(!b)c=n<=h?"got":"unk";out+="<li class=\\""+c+"\\">"+n+"개: "+(b||"확인 중")+"</li>"}hat.innerHTML=out}'
  'I.forEach(function(x){if(s[x.dataset.s]!=null)x.value=s[x.dataset.s];x.addEventListener("input",function(){s[x.dataset.s]=x.value;try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}d()})});d()})();</script>')
qs = [("일랜시아 모바일 의상실은 뭔가요?", "모은 옷과 탈것의 외형을 슬롯별로 등록하는 도감이에요. 등록 개수가 늘 때마다 치명타, 방어력, 추가 대미지 같은 능력치가 영구로 붙어요."),
      ("의상실 슬롯마다 몇 개씩 있나요?", "출시일 기준 모자 71, 상의 142, 하의 170, 얼굴장식 15, 신발 23, 등장식 6, 탈것 22개예요. 주무기와 방패 칸도 있지만 아직 등록할 외형이 0개로 나와요."),
      ("의상실 보너스는 얼마나 되나요?", "등록 수 하나마다 보너스가 하나씩 붙어요. 대부분 +0.5(%)이고 최대 체력·마나는 +10, 체력·마나 회복은 +0.1이에요. 모자 기준 30개까지 확인했어요."),
      ("외형은 어떻게 등록하나요?", "의상실을 열고 슬롯을 누르면 오른쪽에 외형 목록이 나와요. 가진 옷을 골라 등록하면 되고, 성장 탭에서 다음 보너스를 미리 볼 수 있어요.")]
body = (GCSS + '<p class="toc">바로가기: <a href="#me">내 의상실 기록</a> · <a href="#bonus">등록 보너스 표</a> · <a href="#how">사용법</a></p>'
 '<h2 id="me">내 의상실 기록</h2><p>슬롯별로 지금 몇 개 등록했는지 적어 두세요. 이 기기에 저장되고, 오른쪽 목록에 <b>이미 받은 보너스</b>와 <b>다음에 받을 보너스</b>가 표시돼요.</p>'
 '<div class="gcalc"><div class="slots" id="slots">' + slots_html + '</div><div class="gout"><b id="wsum"></b></div></div>'
 '<h3 style="margin:16px 0 8px">모자 등록 보너스 진행</h3><ul class="bon" id="bonlist"></ul>' + WJS +
 '<h2 id="bonus">등록 보너스 표 (모자 기준)</h2><p>등록 개수가 늘 때마다 아래 보너스가 하나씩 쌓여요. 11~15번째는 아직 화면으로 확인하지 못해 비워 뒀어요.</p>' + BT +
 '<div class="note2"><b>팁:</b> 하의(170)와 상의(142)는 외형 수가 많아 보너스가 오래 이어져요. 사냥하다 나온 옷은 팔기 전에 의상실에 먼저 등록하세요.</div>'
 '<div class="note2"><b>👗 입혀보기:</b> 신발·얼굴장식을 캐릭터에 직접 입혀 보려면 <a href="/avatar/" style="color:var(--sky)">코디 시뮬레이터</a>로 가세요.</div><h2 id="list">슬롯별 외형 이름 (게임 화면 확인)</h2><div class="tbl"><table><thead><tr><th>슬롯</th><th>외형</th></tr></thead><tbody><tr><td><b>모자 (71)</b></td><td>올드 헬멧(구리), 일동·이동·삼동 모자(빨강), 관리자 모자, 캐터스 투구, 부모의 모자(빨강·연두·주황), 용자의 투구, 루돌프 모자, 모험가 모자, 개구리 헬멧, 산타 모자, 해적 모자, 카우보이 모자, 강시 모자, 마법사 모자, 복건, 조바위, 십이지 모자(쥐·소·호랑이) 외</td></tr><tr><td><b>신발 (23)</b></td><td>울 슈즈(기본·연두·황토·보라·분홍·자주·검정·연자·주황·군청·파랑·노랑·연갈·빨강·흰색), 축구 유니폼 신발, 교복 신발(기본·핑크), 산타 신발(기본·청록·진한 갈색·연한 갈색·보라)</td></tr><tr><td><b>등장식 (6)</b></td><td>나비 날개, 흰 고양이 꼬리, 검은 고양이 꼬리, 로마 망토(검정), 펭귄 가방, 흰머리 독수리 날개</td></tr><tr><td><b>얼굴장식 (15)</b></td><td>산타 수염, 엘프 귀, 나비 더듬이, 간호사 모자, 흰 고양이 귀, 해바라기 머리핀, 검은 고양이 귀, 선글라스, 문어 머리 장식, 엔젤 머리 장식, 코스모스 머리핀, 토끼 귀, 쥐 머리띠, 고양이 머리 장식, 팬더 머리 장식</td></tr></tbody></table></div><h2 id="hatb">모자 등록 보너스 1~30</h2><div class="tbl"><table><thead><tr><th>등록 수</th><th>보너스</th></tr></thead><tbody><tr><td>1</td><td>치명타 +0.5</td></tr><tr><td>2</td><td>최대마나 +10</td></tr><tr><td>3</td><td>상태이상적중 +0.5</td></tr><tr><td>4</td><td>방어력 +0.5</td></tr><tr><td>5</td><td>최대체력 +10</td></tr><tr><td>6</td><td>약화효과적중 +0.5</td></tr><tr><td>7</td><td>체력회복 +0.1</td></tr><tr><td>8</td><td>방어관통 +0.5</td></tr><tr><td>9</td><td>스킬 공격력 +0.5</td></tr><tr><td>10</td><td>치명저항 +0.5</td></tr><tr><td>11</td><td>공격력 +0.5</td></tr><tr><td>12</td><td>명중 +0.5</td></tr><tr><td>13</td><td>상태이상저항 +0.5</td></tr><tr><td>14</td><td>무기공격력 +0.5</td></tr><tr><td>15</td><td>약화효과저항 +0.5</td></tr><tr><td>16</td><td>회피 +0.5</td></tr><tr><td>17</td><td>치명타 +0.5</td></tr><tr><td>18</td><td>최대마나 +10</td></tr><tr><td>19</td><td>상태이상적중 +0.5</td></tr><tr><td>20</td><td>마나회복 +0.1</td></tr><tr><td>21</td><td>PvE 대미지감소 +0.5</td></tr><tr><td>22</td><td>약화효과적중 +0.5</td></tr><tr><td>23</td><td>PvP 대미지감소 +0.5</td></tr><tr><td>24</td><td>보스몬스터 공격력 +0.5</td></tr><tr><td>25</td><td>대미지감소 +0.5</td></tr><tr><td>26</td><td>PvE 추가대미지 +0.5</td></tr><tr><td>27</td><td>PvP 추가대미지 +0.5</td></tr><tr><td>28</td><td>추가대미지 +0.5</td></tr><tr><td>29</td><td>스킬 공격력 +0.5</td></tr><tr><td>30</td><td>일반 공격력 +0.5</td></tr></tbody></table></div><h2 id="topb">상의 등록 보너스 1~30</h2><div class="tbl"><table><thead><tr><th>등록 수</th><th>보너스</th></tr></thead><tbody><tr><td>1</td><td>치명저항 +0.5</td></tr><tr><td>2</td><td>무기공격력 +0.5</td></tr><tr><td>3</td><td>약화효과저항 +0.5</td></tr><tr><td>4</td><td>방어관통 +0.5</td></tr><tr><td>5</td><td>치명타 +0.5</td></tr><tr><td>6</td><td>PvE 대미지감소 +0.5</td></tr><tr><td>7</td><td>상태이상적중 +0.5</td></tr><tr><td>8</td><td>명중 +0.5</td></tr><tr><td>9</td><td>대미지감소 +0.5</td></tr><tr><td>10</td><td>약화효과적중 +0.5</td></tr><tr><td>11</td><td>최대체력 +10</td></tr><tr><td>12</td><td>회피 +0.5</td></tr><tr><td>13</td><td>보스몬스터 공격력 +0.5</td></tr><tr><td>14</td><td>최대마나 +10</td></tr><tr><td>15</td><td>PvE 추가대미지 +0.5</td></tr><tr><td>16</td><td>마나회복 +0.1</td></tr><tr><td>17</td><td>체력회복 +0.1</td></tr><tr><td>18</td><td>PvP 추가대미지 +0.5</td></tr><tr><td>19</td><td>치명저항 +0.5</td></tr><tr><td>20</td><td>방어력 +0.5</td></tr><tr><td>21</td><td>추가대미지 +0.5</td></tr><tr><td>22</td><td>상태이상저항 +0.5</td></tr><tr><td>23</td><td>스킬 공격력 +0.5</td></tr><tr><td>24</td><td>약화효과저항 +0.5</td></tr><tr><td>25</td><td>일반 공격력 +0.5</td></tr><tr><td>26</td><td>PvE 대미지감소 +0.5</td></tr><tr><td>27</td><td>공격력 +0.5</td></tr><tr><td>28</td><td>PvP 대미지감소 +0.5</td></tr><tr><td>29</td><td>대미지감소 +0.5</td></tr><tr><td>30</td><td>최대체력 +10</td></tr></tbody></table></div><h2 id="shoe">신발 등록 보너스 1~30</h2><div class="tbl"><table><thead><tr><th>등록 수</th><th>보너스</th></tr></thead><tbody><tr><td>1</td><td>PvP 추가대미지 +0.5</td></tr><tr><td>2</td><td>상태이상저항 +0.5</td></tr><tr><td>3</td><td>일반 공격력 +0.5</td></tr><tr><td>4</td><td>회피 +0.5</td></tr><tr><td>5</td><td>PvP 대미지감소 +0.5</td></tr><tr><td>6</td><td>상태이상적중 +0.5</td></tr><tr><td>7</td><td>체력회복 +0.1</td></tr><tr><td>8</td><td>마나회복 +0.1</td></tr><tr><td>9</td><td>약화효과적중 +0.5</td></tr><tr><td>10</td><td>치명저항 +0.5</td></tr><tr><td>11</td><td>보스몬스터 공격력 +0.5</td></tr><tr><td>12</td><td>방어력 +0.5</td></tr><tr><td>13</td><td>약화효과저항 +0.5</td></tr><tr><td>14</td><td>PvE 추가대미지 +0.5</td></tr><tr><td>15</td><td>PvE 대미지감소 +0.5</td></tr><tr><td>16</td><td>방어관통 +0.5</td></tr><tr><td>17</td><td>PvP 추가대미지 +0.5</td></tr><tr><td>18</td><td>상태이상저항 +0.5</td></tr><tr><td>19</td><td>추가대미지 +0.5</td></tr><tr><td>20</td><td>명중 +0.5</td></tr><tr><td>21</td><td>PvP 대미지감소 +0.5</td></tr><tr><td>22</td><td>스킬 공격력 +0.5</td></tr><tr><td>23</td><td>대미지감소 +0.5</td></tr><tr><td>24</td><td>일반 공격력 +0.5</td></tr><tr><td>25</td><td>최대체력 +10</td></tr><tr><td>26</td><td>공격력 +0.5</td></tr><tr><td>27</td><td>최대마나 +10</td></tr><tr><td>28</td><td>무기공격력 +0.5</td></tr><tr><td>29</td><td>체력회복 +0.1</td></tr><tr><td>30</td><td>치명타 +0.5</td></tr></tbody></table></div><div class="note2"><b>팁:</b> 신발은 23종뿐이라 울 슈즈 색깔만 모아도 15개예요. 슬롯마다 보너스 목록이 달라요.</div>'+'<h2 id="how">의상실 사용법</h2><p>메뉴에서 <b>의상실</b>을 열면 캐릭터 주변에 슬롯이 보여요. 슬롯을 누르면 오른쪽에 외형 목록이 열리고, <b>외형</b> 탭에서 등록, <b>성장</b> 탭에서 개수별 보너스를 확인해요.</p>'
 '<div class="shot"><img src="/img/events/wardrobe.webp" alt="일랜시아 모바일 의상실 슬롯 화면" loading="lazy"></div>'
 '<div class="shot"><img src="/img/events/wardrobe_bonus.webp" alt="의상실 모자 성장 보너스 21~30" loading="lazy"></div>' + COPY +
 '<h2>자주 묻는 질문</h2>' + faq_html(qs) + SHARE)
write(path, head("일랜시아 모바일 의상실 총정리: 슬롯별 개수·등록 보너스·진행 기록 | 일랜시아노트",
  "일랜시아 모바일 의상실(외형 도감) 슬롯별 등록 개수(모자 71·상의 142·하의 170 등)와 등록 수에 따른 성장 보너스 표, 내 등록 현황을 저장하는 진행 기록 기능까지.",
  path, [faq_ld(qs)], "/img/events/wardrobe.webp")
  + phero(path, "의상실 등록 보너스 총정리", "옷을 모을수록 능력치가 붙는 의상실. 슬롯별 개수와 보너스를 정리하고, 내 진행 상황을 기록할 수 있게 만들었어요.")
  + '<div class="wrap art" id="main"><main>' + body + '</main>' + SIDE + '</div>' + FOOT)

# ───────── /ability/ 직업·어빌리티 ─────────
path = "/ability/"; pages.append(path)
AB = [("격투", "양손 글러브", "근거리", "공격 속도가 빨라 붙어서 연타로 몰아치는 무기", "monk"),
      ("창", "양손 창", "중거리", "긴 사거리로 거리를 두고 때리며 속박으로 적을 묶음", "fighter"),
      ("도", "양손도", "근거리", "기절을 걸고 그 틈에 큰 한 방을 이어 넣음", "swordmaster"),
      ("단검", "한손 단검", "근거리", "빈틈을 노리는 치명타와 중독이 강점", "assassin"),
      ("활", "양손 활", "원거리", "멀리서 안전하게 적을 맞히는 사거리형", "archer"),
      ("검", "한손검 + 방패", "근거리", "방패를 같이 들어 공격과 방어를 함께 함", "swordsman"),
      ("현금", "양손 하프", "중거리", "중거리 공격에 더해 아군 치유·버프 역할", "bard"),
      ("낚시", "낚싯대", "생활", "낚싯대를 들면 켜짐. 경험치가 오를수록 좋은 물고기", "angler"),
      ("발굴", "곡괭이(픽액스)", "생활", "광석 채굴. 레벨이 오르면 한 번에 깊게 파서 빨라짐", "miner")]
JOBN = {j["slug"]: j["name"] for j in FIGHT + LIFE}
abt = gtbl(["어빌리티", "무기", "거리", "특징 (우리말 요약)", "관련 직업"],
  [["<b>%s</b>" % a, w, r, d, '<a href="/jobs/%s/" style="color:var(--sky)">%s</a>' % (s, JOBN.get(s, s))] for a, w, r, d, s in AB])
jl = gtbl(["구분", "직업 (출시일 직업 목록 순서)"], [
  ["시작", "평민 (모든 캐릭터의 첫 직업)"],
  ["전투", "무도가 · 투사 · 검사 · 검객 · 자객 · 궁사 · 악사"],
  ["생활", "자연인 · 광부 · 재단사 · 세공사 · 대장장이 · 미용사 · 목공사 · 연금술사"]])
qs = [("일랜시아 모바일 어빌리티가 뭔가요?", "무기나 도구를 쓰면 오르는 숙련도예요. 글러브를 쓰면 격투, 활을 쓰면 활 어빌리티가 오르는 식이고, 직업을 바꾸는 조건이 돼요."),
      ("처음 직업은 뭔가요?", "모든 캐릭터는 평민으로 시작해요. 무기를 쓰며 어빌리티를 올린 뒤 직업 화면에서 직업변경을 눌러 바꿔요."),
      ("무도가 전직 조건은?", "출시일 화면 기준 격투 어빌리티 15가 필요해요. 글러브를 끼고 사냥하면 격투가 올라요."),
      ("직업은 몇 개인가요?", "평민을 빼고 전투 직업 7개, 생활 직업 8개로 모두 15개예요."),
      ("하프 어빌리티 이름이 왜 현금인가요?", "현악기(하프)의 현금(絃琴)이에요. 돈이 아니라 악사가 쓰는 무기 어빌리티예요.")]
body = (GCSS + '<p class="toc">바로가기: <a href="#how">전직 방식</a> · <a href="#ab">어빌리티 9종</a> · <a href="#jobs">직업 목록</a></p>'
 '<h2 id="how">직업은 어빌리티로 바뀌어요</h2><p>모든 캐릭터는 <b>평민</b>으로 시작해요. 원하는 무기를 들고 사냥하면 그 무기의 <b>어빌리티</b> 레벨이 오르고, 조건을 채우면 직업 화면에서 <b>직업변경</b>을 눌러 바꿀 수 있어요. 레벨이 아니라 숙련도로 직업이 정해지는 원작 방식 그대로예요.</p>'
 '<div class="note2"><b>확인된 조건:</b> 무도가는 <b>격투 15</b>가 필요해요 (출시일 직업 화면 기준). 다른 직업도 대응하는 어빌리티를 올리면 열리는 구조라 조건이 확인되는 대로 추가할게요.</div>'
 '<div class="shot"><img src="/img/events/job_monk.webp" alt="일랜시아 모바일 무도가 직업변경 조건 격투 15" loading="lazy"></div>'
 '<h2 id="ab">어빌리티 9종 한눈에</h2><p>출시일 평민 화면에서 확인한 주요 어빌리티예요. 설명은 게임 문구를 우리말로 짧게 줄였어요.</p>' + abt +
 '<div class="note2"><b>초보 팁:</b> 처음엔 무기 하나만 정해서 꾸준히 쓰는 게 빨라요. 여러 무기를 번갈아 쓰면 어빌리티가 나눠 오르니 전직이 늦어져요. 고민되면 <a href="/recommend/" style="color:var(--sky)">직업 추천</a>을 먼저 보세요.</div>'
 '<div class="shot"><img src="/img/events/ab_fishing.webp" alt="낚시 어빌리티 설명 화면" loading="lazy"></div>'
 '<h2 id="jobs">직업 목록</h2>' + jl +
 '<div class="shot"><img src="/img/events/jobs_list.webp" alt="일랜시아 모바일 직업 목록 화면" loading="lazy"></div>'
 '<p>직업마다 스킬과 장단점은 <a href="/jobs/" style="color:var(--sky)">직업 도감</a>에 정리돼 있어요.</p>' + COPY +
 '<h2>자주 묻는 질문</h2>' + faq_html(qs) + SHARE)
write(path, head("일랜시아 모바일 어빌리티·전직 총정리: 무도가 격투 15 등 직업변경 조건 | 일랜시아노트",
  "일랜시아 모바일 어빌리티 9종(격투·창·도·단검·활·검·현금·낚시·발굴)과 관련 직업, 평민에서 직업변경하는 방법, 무도가 격투 15 등 확인된 전직 조건, 전투 7·생활 8 직업 목록.",
  path, [faq_ld(qs)], "/img/events/job_monk.webp")
  + phero(path, "어빌리티·전직 총정리", "평민에서 시작해 무기 숙련도로 직업을 바꾸는 방식. 어빌리티 9종과 관련 직업, 확인된 전직 조건을 정리했어요.")
  + '<div class="wrap art" id="main"><main>' + body + '</main>' + SIDE + '</div>' + FOOT)
