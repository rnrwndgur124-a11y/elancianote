# -*- coding: utf-8 -*-
# /review/ : 출시 첫 주 평가 정리 (공식 수치 + 매체·이용자 반응 요약, 우리 말로)
_RVV=[("tJNo-476jLc","무과금 이틀 플레이 후기 (궁사 전직까지)","지쿠폰"),("Dz7lT25Y01c","광고 없는 솔직 리뷰","리전드"),("2gmKAvklT0w","리플레이 첫 작품 리뷰","메탈킴"),("QLoIovT6Vk8","리니지식 과금 구조 비판","센터로드TV"),("GOTCtg-e840","왜 비판받는지 정리","테스터훈")]
_rvv="".join(f'<li><a href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener" style="color:var(--sky);font-weight:700">{t}</a> <small>· {c}</small></li>' for i,t,c in _RVV)
_RVFAQ=[("일랜시아 모바일 할 만한가요?","원작 추억과 느긋한 생활형 성장(낚시·채광·수집)을 좋아하면 무과금으로도 즐길 만하다는 후기가 많아요. 반대로 빠른 성장과 PK·보스 경쟁을 원하면 패스·소환 같은 과금 부담이 크다는 평이 많아요."),
("일랜시아 모바일 무과금 가능한가요?","가능하다는 후기가 많아요. 쿠폰, 게임 허브 14일 보상, 출석 28일, 패스 무료 보상, 시간제 사냥터, AI 모드, 수집을 꾸준히 챙기면 시간으로 따라갈 수 있어요. 다만 성장 속도는 느린 편이에요."),
("일랜시아 모바일 과금은 얼마나 되나요?","탐험가 월정액은 9,900원(28일)이에요. 펫·탈것 소환은 1회 다이아 100개(약 1,375원)라서, 전설 확정이 나오는 1,200회까지 모으면 현금 약 165만 원이에요. 자세한 가격은 상점 페이지에 정리했어요."),
("왜 리니지 같다는 말이 나오나요?","패스·소환·강화 위주 과금, 파티 던전과 PK 같은 경쟁 요소가 일반적인 한국 모바일 MMORPG 방식과 비슷하다는 이유예요. 원작의 자유로운 분위기를 기대한 이용자들이 특히 아쉬워해요.")]
import json as _j3
RVB=TCSS+'''<p>2026년 12월 1일 출시 후 첫 주, <strong>숫자</strong>와 <strong>이용자 반응</strong>을 한 페이지에 모았어요. 좋다는 말과 아쉽다는 말을 똑같이 정리했으니 시작할지 고민될 때 참고하세요. <small>(12월 5일 기준)</small></p>
<h2 id="num">숫자로 보는 첫 주</h2>
<div class="tbl"><table><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody>
<tr><td>사전예약</td><td>약 5주 만에 <strong>30만 명</strong> 넘음</td></tr>
<tr><td>사전 다운로드</td><td>애플 앱스토어 <strong>무료 게임 1위</strong></td></tr>
<tr><td>출시 다음 날</td><td>애플 앱스토어 <strong>매출 2위</strong> (게임듀오 발표)</td></tr>
<tr><td>서버</td><td>처음 12개 → 사전 생성 16시간 만에 마감 → <strong>20개</strong>로 늘림, 12월 8일 신규 서버 <a href="/precreate/" style="color:var(--sky)">크투가</a></td></tr>
<tr><td>구글 플레이</td><td>평점 <strong>4.4</strong> · 다운로드 10만+ · 리뷰 4천여 개</td></tr>
<tr><td>첫 업데이트</td><td>12월 3일: 파티 던전 개편 · 반복 업적 추가 · 버그 수정</td></tr>
</tbody></table></div>
<h2 id="good">👍 좋다는 평</h2><ul>
<li><strong>원작 그대로의 마을과 도트</strong> → 로랜시아·에필로리아 풍경과 음악이 반갑다는 말이 가장 많아요</li>
<li><strong>AI 모드</strong> → 게임을 꺼도 최대 24시간 사냥이 이어져서 바쁜 직장인도 따라갈 수 있어요</li>
<li><strong>생활 콘텐츠로도 성장</strong> → 낚시·채광·수집만 해도 능력치가 쌓여요</li>
<li><strong>무과금도 할 만하다</strong> → 빨리 세지진 않지만 시간을 들이면 된다는 후기가 이어져요</li>
<li><strong>직업마다 역할이 분명</strong> → 탱커 검사, 힐러 악사처럼 파티에서 할 일이 나뉘어요</li></ul>
<h2 id="bad">👎 아쉽다는 평</h2><ul>
<li><strong>과금 구조</strong> → 패스·소환·강화 위주라 "원작 이름을 쓴 리니지식 게임"이라는 비판 영상이 조회수 수십만을 기록했어요</li>
<li><strong>자유도</strong> → 원작은 길이 정해지지 않았는데, 모바일은 메인 퀘스트가 동선을 강하게 끌고 간다는 평이 있어요 (게임메카 시승기)</li>
<li><strong>전투 타깃</strong> → 대상 지정이 불편하고 가끔 엉뚱하게 잡힌다는 지적이 있어요 (게임메카 시승기)</li>
<li><strong>PC 런처</strong> → 공식 안내는 게임듀오 런처 지원이지만, 한국 서버 PC 접속을 기다린다는 방송·영상이 많아요</li>
<li><strong>초반 벽</strong> → <a href="/quests/#luka" style="color:var(--sky)">루카의 사냥 시험</a>에서 여러 번 막혔다는 후기가 많아요</li></ul>
<h2 id="who">이런 분께 맞아요 / 이런 분은 고민</h2>
<div class="box" style="margin:8px 0"><strong>✅ 맞아요</strong><br>원작 추억이 있는 분 · 하루 30분씩 꾸준히 하는 분 · 낚시·제작·수집을 좋아하는 분 · 자동 사냥 위주로 편하게 하고 싶은 분</div>
<div class="box" style="margin:8px 0"><strong>🤔 고민해 보세요</strong><br>짧은 기간에 랭킹·PK 상위권을 노리는 분 · 확률형 소환이 싫은 분 · PC로만 하려는 분(런처 공지 확인 필요)</div>
<h2 id="money">과금 한눈에</h2><ul><li>탐험가 월정액 <strong>9,900원</strong> (28일, 마일리지 495)</li><li>펫·탈것 소환 1회 = 다이아 100개 ≈ <strong>1,375원</strong></li><li>전설 확정(1,200회)까지 ≈ <strong>165만 원</strong></li></ul><p>👉 계산기는 <a href="/shop/" style="color:var(--sky)">상점·소환</a>, 무료로 받는 것은 <a href="/coupon/" style="color:var(--sky)">쿠폰·보상</a>과 <a href="/events/" style="color:var(--sky)">출시 이벤트</a>에 있어요.</p>
<h2 id="free">무과금이라면 이것만은 챙기세요</h2><ol><li><a href="/coupon/" style="color:var(--sky)">쿠폰 ELOPEN1201</a> (12/15까지) + 게임 허브 14일 보상</li><li>출석 28일 · <a href="/events/#pass" style="color:var(--sky)">패스 무료 보상</a></li><li><a href="/mainquest/" style="color:var(--sky)">메인 퀘스트 선택 상자</a> 바로 열기</li><li><a href="/growth/#timed" style="color:var(--sky)">시간제 사냥터</a> 매일 · 잘 때 AI 모드</li><li>남는 장비·물고기는 <a href="/collect/" style="color:var(--sky)">수집 등록</a></li></ol>
<h2 id="video">영상으로 보는 평가</h2><ul>'''+_rvv+'''</ul><p><small>영상은 각 유튜버의 개인 의견이에요. 위 정리는 일랜시아노트가 여러 반응을 우리 말로 요약한 것이에요.</small></p>
<h2>자주 묻는 질문</h2>'''+"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in _RVFAQ)
RVB+='<script type="application/ld+json">'+_j3.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in _RVFAQ]},ensure_ascii=False)+'</script>'
simple("/review/","일랜시아 모바일 평가·후기: 할 만한가? 무과금 체감·과금 구조·유저 반응 정리 | 일랜시아노트","일랜시아 모바일 출시 첫 주 평가 정리. 사전예약 30만·앱스토어 매출 2위·구글 평점 4.4, 좋다는 평과 아쉽다는 평(과금·자유도·PC 런처), 무과금 가능 여부, 과금 금액, 이런 분께 맞아요.","일랜시아 모바일 평가 · 후기","시작할지 고민될 때, 좋은 점과 아쉬운 점을 한 번에.",RVB)
