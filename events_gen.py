# -*- coding: utf-8 -*-
# exec()로 gen.py 안에서 실행됨 (head, phero, write, faq_ld, faq_html, SIDE, FOOT, pages, E 사용)
path = "/events/"; pages.append(path)

ATT = [("갈리드","5,000"),("별가루","10"),("무기 강화 주문서","1"),("오란의 깃","5"),("테스시온(원석)","6"),("생명의 결정","10"),("소박한 펫 소환권","5"),
       ("갈리드","10,000"),("별가루","15"),("방어구 강화 주문서","2"),("광산 이용권","1"),("엘리시온(원석)","6"),("지식의 결정","4"),("고급재화 선택상자","2"),
       ("갈리드","15,000"),("별가루","20"),("무기 강화 주문서","3"),("오란의 깃","10"),("브리시온(원석)","12"),("생명의 결정","20"),("소박한 펫 소환권","5"),
       ("갈리드","20,000"),("별의 영혼","1"),("방어구 강화 주문서","4"),("광산 이용권","1"),("테스시온(원석)","6"),("라스의 깃","3"),("소박한 탈것 소환권","10")]
att = "".join('<label class="hubd" data-d="%d"><input type="checkbox"><b>%d일차</b><span>%s <em>x%s</em></span></label>' % (i+1, i+1, E(n), q) for i,(n,q) in enumerate(ATT))

def tbl(head_, rows):
    return ('<div class="tbl"><table><thead><tr>' + "".join("<th>%s</th>" % h for h in head_) + '</tr></thead><tbody>' +
            "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows) + '</tbody></table></div>')

PASS = tbl(["패스", "점수 얻는 방법", "무료 보상 (1~5단계)", "프리미엄 보상 (1~5단계)"], [
 ["<b>토벌 패스</b>", "몬스터를 처치할 때마다", "갈리드 1,000 → 힐링 포션(2ml) 20 → 마나 포션(1ml) 5 → 갈리드 2,000 → 힐링 포션 30", "갈리드 100,000 → 힐링 포션 60 → 마나 포션 15 → 갈리드 30,000 → 힐링 포션 90"],
 ["<b>성장 패스</b>", "어떤 어빌리티든 레벨이 오를 때마다", "단계마다 생명의 결정", "지식의 결정 → 생명의 결정 3개씩"],
 ["<b>강화 패스</b>", "장비 강화를 시도할 때마다 (성공 여부 상관없음)", "갈리드 1,000 → 무기 강화 주문서 → 방어구 강화 주문서 → 무기 강화 주문서 2 → 기초재화 선택상자 2", "갈리드 3,000 → 무기 강화 주문서 3 → 방어구 강화 주문서 3 → 무기 강화 주문서 4 → 무기 강화 주문서 5"],
 ["<b>소환 패스</b>", "펫이나 탈것을 소환할 때마다 (10회 소환 = 10포인트)", "소박한 펫·탈것 소환권 번갈아", "찬란한 펫·탈것 소환권 2~3장씩"],
])
STEPS_PASS = tbl(["패스", "1단계", "2단계", "3단계", "4단계", "5단계", "6단계"], [
 ["토벌", "50", "100", "150", "200", "250", "350"],
 ["성장", "2", "3", "5", "6", "8", "9"],
 ["강화", "3", "4", "6", "9", "11", "15"],
 ["소환", "1", "2", "4", "6", "8", "10"],
])
MAINT = tbl(["누적 점수", "보상"], [["3점","갈리드 5,000"],["10점","무기 강화 주문서"],["20점","방어구 강화 주문서 2"],["40점","무기 강화 주문서 3"],["70점","방어구 강화 주문서 5"]])
SHOP1 = tbl(["상품", "가격", "구매 제한", "구성·비고"], [
 ["<b>스타터 패키지</b>", "5,500원", "캐릭터당 최초 1회", "다이아 400, 찬란한 펫 소환권 11, 찬란한 탈것 소환권 11, 다니움 링 1, 루비 네클리스 1, 라스의 깃 5, 마일리지 275"],
 ["엘의 펫 패키지", "33,000원", "캐릭터당 최초 1회", "마일리지 1,650 적립"],
 ["엘의 탈것 패키지", "33,000원", "캐릭터당 최초 1회", "마일리지 1,650 적립"],
 ["스타터 장비 패키지", "55,000원", "캐릭터당 최초 1회", "마일리지 2,750 적립"],
 ["주간 펫 소환 패키지", "55,000원", "캐릭터당 매주 2회", "마일리지 2,750 적립"],
 ["주간 탈것 소환 패키지", "55,000원", "캐릭터당 매주 2회", "마일리지 2,750 적립"],
 ["월간 펫 소환 패키지", "99,000원", "캐릭터당 매월 1회", "마일리지 4,950 적립"],
 ["월간 탈것 소환 패키지", "99,000원", "캐릭터당 매월 1회", "마일리지 4,950 적립"],
 ["주간 찬란한 펫 소환권 묶음", "다이아 2,000", "주 4회", ""],
 ["주간 찬란한 탈것 소환권 묶음", "다이아 2,000", "주 4회", ""],
])
SHOP2 = tbl(["스텝업 (펫·탈것 각각)", "가격", "구매 제한"], [
 ["1단계", "33,000원", "캐릭터당 최초 2회"],["2단계", "55,000원", "캐릭터당 최초 1회"],["3단계", "99,000원", "캐릭터당 최초 1회"],["4단계", "갈리드 100", "캐릭터당 최초 1회"],
])

qas = [("일랜시아 모바일 출시 이벤트는 뭐가 있나요?", "12월 1일 기준 일일 출석 체크(28일), 토벌·성장·강화·소환 패스 4종, 장비 정비 주간 이벤트가 진행 중이에요. 12월 7일(월) 09:00부터는 낚시 주간 이벤트가 이어서 열려요."),
       ("출석 체크 보상은 언제까지 받나요?", "매일 접속하면 하루에 하나씩 받아요. 28일차까지 있고, 놓친 보상은 일괄 수령 버튼으로 한 번에 받을 수 있어요."),
       ("패스 이벤트는 언제 끝나나요?", "12월 1일 기준 12일 남아 있어요. 토벌·성장·강화·소환 패스 모두 같은 기간이에요."),
       ("장비 정비 주간은 언제까지인가요?", "2026년 11월 30일 09:00부터 12월 7일 09:00까지예요. 장비를 강화하면 점수가 쌓이고, 단계 보상은 종료 후 24시간까지 받을 수 있어요."),
       ("무과금도 패스 보상을 받나요?", "네. 각 패스의 무료 줄 보상은 누구나 받아요. 프리미엄 패스를 사면 아래 줄 보상이 추가돼요.")]

CSS = ('<style>.hubgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}.hubd{display:flex;flex-direction:column;gap:2px;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--card);cursor:pointer;position:relative;box-shadow:0 1px 0 #e9dcb9}.hubd input{position:absolute;right:10px;top:10px;width:18px;height:18px}.hubd b{font-size:13px;color:var(--goldtx)}.hubd span{font-size:14px;font-weight:600;color:var(--ink)}.hubd em{font-style:normal;color:var(--jade)}.hubd.on{background:#e6f0da;border-color:#b9d29f}.hubd.on span{text-decoration:line-through;color:var(--dim)}.hubprog{display:flex;align-items:center;gap:10px;margin:6px 0 12px}.hubprog div{flex:1;height:10px;background:#efe5cb;border-radius:99px;overflow:hidden;border:1px solid var(--line)}.hubprog i{display:block;height:100%;width:0;background:linear-gradient(90deg,#5d8c3e,#8fbf5a);transition:width .3s}.hubprog span{font-size:13px;font-weight:700;color:var(--forest2)}.toc a{color:var(--sky)}.tbl td b{color:var(--forest2)}</style>')
JS = ('<script>(function(){var K="el_att28",N=28,s;try{s=JSON.parse(localStorage.getItem(K)||"[]")}catch(e){s=[]}var L=document.querySelectorAll("#att .hubd");function draw(){var n=0;L.forEach(function(l){var d=+l.dataset.d,on=s.indexOf(d)>-1;l.classList.toggle("on",on);l.querySelector("input").checked=on;if(on)n++});document.getElementById("attbar").style.width=(n/N*100)+"%";document.getElementById("atttxt").textContent=n+" / "+N+"일"+(n===N?" 완료!":"")}L.forEach(function(l){l.querySelector("input").addEventListener("change",function(e){var d=+l.dataset.d;s=e.target.checked?s.concat(d):s.filter(function(x){return x!==d});try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}draw()})});document.getElementById("attreset").onclick=function(){s=[];try{localStorage.removeItem(K)}catch(e){}draw()};draw()})();</script>')

body = (CSS +
 '<p class="toc">바로가기: <a href="#sch">일정</a> · <a href="#att-h">출석 28일</a> · <a href="#pass">패스 4종</a> · <a href="#maint">장비 정비 주간</a> · <a href="#shop">상점 패키지</a> · <a href="/shop/">다이아·소환·마일리지 ↗</a> · <a href="/wardrobe/">의상실 ↗</a></p>' +
 '<h2 id="sch">이벤트 일정 (12월 1일 기준)</h2>' +
 tbl(["이벤트", "기간", "한 줄 요약"], [
   ["일일 출석 체크", "출시일부터 28일", "매일 접속하면 하나씩, 28일치"],
   ["토벌 · 성장 · 강화 · 소환 패스", "12일 남음", "사냥·어빌리티·강화·소환으로 점수 쌓기"],
   ["장비 정비 주간", "11.30 09:00 ~ 12.07 09:00", "장비 강화로 누적 점수, 랭킹도 있음"],
   ["낚시 주간 (예정)", "12.07(월) 09:00 시작", "다음 주 이벤트"]]) +
 '<div class="shot"><img src="/img/events/schedule.webp" alt="일랜시아 모바일 이벤트 일정 화면" loading="lazy"></div>' +
 '<h2 id="att-h">일일 출석 체크 (28일)</h2><p>매일 접속하면 보상을 하나씩 받아요. 놓친 날은 <b>일괄 수령</b>으로 한 번에 받을 수 있어요. 받은 날을 체크해 두면 이 기기에 저장돼요. 공식 <a href="/coupon/#hub" style="color:var(--sky)">게임 허브 14일 보상</a>과는 별개라 둘 다 챙기세요.</p>' +
 '<div class="hubprog"><div><i id="attbar"></i></div><span id="atttxt">0 / 28일</span></div><div class="hubgrid" id="att">' + att + '</div>' +
 '<p style="margin-top:10px"><button type="button" class="btn sec sm" id="attreset">체크 초기화</button></p>' + JS +
 '<h2 id="pass">패스 이벤트 4종</h2><p>네 가지 패스 모두 <b>무료 줄</b>은 누구나 받고, 프리미엄 패스를 사면 아래 줄이 추가돼요. 지금 남은 기간은 12일이에요.</p>' + PASS +
 '<h3 style="margin:16px 0 8px">단계별 필요 점수</h3>' + STEPS_PASS +
 '<div class="note2">팁: 강화 패스는 <b>성공하든 실패하든</b> 시도만 해도 점수가 올라요. 장비 정비 주간과 같이 챙기면 강화 주문서를 두 번 받는 셈이에요.</div>' +
 '<h2 id="maint">장비 정비 주간</h2><p>2026년 11월 30일 09:00부터 12월 7일 09:00까지 열려요. 보상을 받아도 누적 점수는 줄지 않고, 단계 보상은 이벤트가 끝난 뒤 24시간까지 받을 수 있어요. 따로 랭킹 탭도 있어요.</p>' + MAINT +
 '<div class="shot"><img src="/img/events/maintenance.webp" alt="장비 정비 주간 누적 보상 화면" loading="lazy"></div>' +
 '<h2 id="shop">상점 패키지 (12월 1일 기준)</h2><p>재화는 세 가지예요. <b>갈리드</b>(게임 머니), <b>다이아</b>(유료 재화), <b>마일리지</b>(현금 결제 시 적립). 한정 패키지는 출시일 기준 약 14일 동안 팔아요.</p>' + SHOP1 +
 '<h3 style="margin:16px 0 8px">스타터 한정 소환 스텝업</h3><p>펫과 탈것이 따로 있고, 이전 단계를 사야 다음 단계가 열려요. 4단계는 갈리드 100이라 3단계까지 산 사람에게는 사실상 덤이에요.</p>' + SHOP2 +
 '<div class="note2"><b>가성비 메모:</b> 5,500원 스타터 패키지는 찬란한 소환권 22장(펫 11, 탈것 11)에 다이아 400까지 들어 있어, 소액 결제를 고민한다면 가장 먼저 볼 만해요. 결제는 꼭 필요할 때만 하세요.</div>' +
 '<p>다이아 가격, 소환 누적 보상, 마일리지 교환 목록은 <a href="/shop/" style="color:var(--sky)">상점·소환 총정리</a>에서 계산기와 함께 볼 수 있어요.</p>' +
 '<div class="shot"><img src="/img/events/shop.webp" alt="일랜시아 모바일 상점 추천 패키지 화면" loading="lazy"></div>' +
 '<div class="note2">12월 1일 정식 출시 당일 게임 화면을 직접 보고 정리했어요. 이벤트와 가격은 운영 사정에 따라 바뀔 수 있어요. 게임 이미지 © NEXON Korea Corp. &amp; GAMEDUO Inc.</div>' +
 '<h2>자주 묻는 질문</h2>' + faq_html(qas) +
 '<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div>')

write(path, head("일랜시아 모바일 출시 이벤트 총정리: 출석 28일·패스 4종·상점 패키지 | 일랜시아노트",
                 "일랜시아 모바일 출시 이벤트 총정리. 일일 출석 28일 보상표(체크 기능), 토벌·성장·강화·소환 패스 보상과 필요 점수, 장비 정비 주간, 스타터 패키지와 상점 가격까지 게임 화면으로 확인해 정리했어요.",
                 path, [faq_ld(qas)], "/img/events/schedule.webp")
      + phero(path, "출시 이벤트 총정리", "12월 1일 출시 당일 게임 안 이벤트 화면을 직접 확인해 정리했어요. 출석, 패스, 상점까지 한 페이지에.")
      + '<div class="wrap art" id="main"><main>' + body + '</main>' + SIDE + '</div>' + FOOT)
