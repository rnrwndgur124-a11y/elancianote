# -*- coding: utf-8 -*-
# /mainquest/ : 메인 퀘스트 보상 이정표 (이용자 확인 기준, 우리 말로 정리)
_MQ=[
("33","스킬 선택 상자","기본 패시브 스킬 하나를 골라요.","내 주력 직업이 쓰는 패시브부터 고르세요. 모르겠으면 명중·치명처럼 어느 직업이나 도움 되는 쪽이 무난해요.","/skillbook/","스킬북 보기"),
("34","길드 창설 해금","이때부터 길드를 직접 만들 수 있어요. 정원은 20명이에요.","길드 연구는 <strong>마나의 샘 → 마나 순환</strong>부터 올리는 길드가 많아요. 사냥 유지력이 바로 좋아져요.","#guild","길드 정리"),
("38","고급 방어구 선택 상자 ①","처음 받는 고급 방어구 상자예요.","<strong>명중이 붙은 신발</strong>을 많이 추천해요. 초반에는 빗나감이 가장 큰 손해라서요. <strong>아이언 실드는 고르지 마세요</strong>(무기와 같이 못 껴요).","/items/","방어구 도감"),
("42","고급 무기 선택 상자 ①","주력 무기를 고급으로 바꾸는 첫 기회예요.","지금 키우는 직업의 무기로 고르세요. 강화는 +3~4까지가 무난하다는 의견이 많아요.","/ability/","무기별 직업"),
("44","스킬 선택 상자 ②","두 번째 스킬 선택 상자예요.","33번에서 못 고른 패시브를 채우세요.","/skillbook/","스킬북 보기"),
("46","고급 무기 선택 상자 ②","두 번째 고급 무기 상자예요.","두 번째로 키울 직업 무기를 받아 두면 어빌리티 업적까지 같이 챙길 수 있어요.","/growth/","육성 공략"),
("49","고급 방어구 선택 상자 ②","방어구 상자가 이어서 나와요.","38번에서 신발을 골랐다면 다른 부위를 채우세요.","/items/","방어구 도감"),
("56","고급 방어구 선택 상자 ③","세 번째 방어구 상자예요.","빈 부위부터 채우고, 남는 장비는 팔지 말고 수집에 등록하세요.","/collect/","수집 플래너"),
("61","고급 방어구 선택 상자 ④","네 번째 방어구 상자예요.","이쯤이면 고급 장비로 한 벌이 거의 맞춰져요.","/collect/","수집 플래너"),
]
_EX=[("전직할 때마다","고급 무기 선택 상자 1개","직업마다 따로 받아요. 여러 직업을 전직할수록 상자도 늘어요.","/ability/"),
("다른 무기 어빌리티 15~35 업적","고급 무기 선택 상자 · 갈리드 · 생명의 결정 · 지식의 결정","생명의 결정과 지식의 결정은 2~3단계 스킬북 재료라 꼭 챙기세요.","/skillbook/")]
_cards="".join(f'<label class="box mqc" style="display:flex;gap:12px;align-items:flex-start;margin:8px 0;cursor:pointer"><input type="checkbox" data-mq="m{n}" style="width:24px;height:24px;flex:none;margin-top:4px"><span style="flex:1"><span class="tag" style="background:#c8963e;color:#fff;font-weight:800">메인 {n}번</span> <strong style="font-size:1.08em">{r}</strong><br>{a}<br>💡 {t}<br><a href="{u}" style="color:var(--sky);font-weight:700">{l} ›</a></span></label>' for n,r,a,t,u,l in _MQ)
_ex="".join(f'<div class="box" style="margin:8px 0"><strong>{w}</strong> → {r}<br><small>{t}</small> <a href="{u}" style="color:var(--sky);font-weight:700">자세히 ›</a></div>' for w,r,t,u in _EX)
_MQFAQ=[("일랜시아 모바일 메인 퀘스트 선택 상자는 언제 나오나요?","이용자 확인 기준으로 33·44번에 스킬 선택 상자, 38·49·56·61번에 고급 방어구 선택 상자, 42·46번에 고급 무기 선택 상자가 나와요. 전직할 때마다 고급 무기 선택 상자도 하나씩 받아요."),
("고급 방어구 선택 상자는 뭘 고르나요?","첫 상자(38번)는 명중이 붙은 신발을 많이 추천해요. 아이언 실드는 무기와 같이 낄 수 없어서 고르지 않는 게 좋아요."),
("길드는 언제 만들 수 있나요?","메인 퀘스트 34번을 끝내면 길드를 만들 수 있어요. 정원은 20명이고, 길드 연구는 마나의 샘과 마나 순환부터 올리는 경우가 많아요."),
("캐릭터는 몇 개까지 만들 수 있나요?","서버마다 2개까지 만들 수 있고, 만든 캐릭터는 지울 수 없다는 이용자 확인이 많아요. 서버와 이름을 신중하게 정하세요.")]
import json as _j2
MQB=TCSS+'''<p>메인 퀘스트를 따라가면 <strong>정해진 번호에서 장비 선택 상자와 스킬 상자</strong>가 나와요. 받아 놓고 가방에 그대로 두는 사람이 많은데, <strong>열어서 바로 끼우는 것</strong>만으로 초반 전투력이 크게 올라요.</p>
<div class="note2" id="mqprog" style="margin:10px 0;font-size:1.05em"></div>
<div style="display:flex;gap:6px;flex-wrap:wrap;margin:8px 0"><a class="tag" href="#list" style="text-decoration:none;font-size:1em;padding:8px 12px">🎁 번호별 보상</a><a class="tag" href="#extra" style="text-decoration:none;font-size:1em;padding:8px 12px">⚔ 전직·업적 상자</a><a class="tag" href="#pick" style="text-decoration:none;font-size:1em;padding:8px 12px">✅ 고르는 기준</a><a class="tag" href="#guild" style="text-decoration:none;font-size:1em;padding:8px 12px">🏰 길드</a><a class="tag" href="#stuck" style="text-decoration:none;font-size:1em;padding:8px 12px">🛠 막힐 때</a></div>
<h2 id="list" style="scroll-margin-top:120px">번호별 보상 (받으면 체크)</h2>'''+_cards+'''
<h2 id="extra" style="scroll-margin-top:120px">메인 말고도 상자가 나오는 곳</h2>'''+_ex+'''
<h2 id="pick" style="scroll-margin-top:120px">상자 고르는 기준 4가지</h2><ol><li><strong>명중이 먼저</strong> → 빗나가면 아무리 세도 못 잡아요. 명중 붙은 신발·장신구부터</li><li><strong>내 직업 무기인지 확인</strong> → 직업마다 쓰는 무기가 달라요. 잘못 고르면 되돌릴 수 없어요</li><li><strong>강화는 +3~4까지</strong> → 그 이상은 실패 부담이 커서 나중에 해도 돼요</li><li><strong>남는 장비는 팔지 말기</strong> → 수집에 등록하면 능력치가 영구로 올라요</li></ol>
<h2 id="guild" style="scroll-margin-top:120px">캐릭터 · 길드 기본 규칙</h2><ul><li><strong>캐릭터</strong>: 서버마다 2개까지. 만든 캐릭터는 지울 수 없어요 → 서버와 이름은 신중하게</li><li><strong>길드 창설</strong>: 메인 퀘스트 34번 이후, 정원 20명</li><li><strong>길드 연구</strong>: 마나의 샘 → 마나 순환부터 올리는 길드가 많아요</li><li><strong>길드 던전</strong>: 5단계, 단계별 권장 전투력은 <a href="/growth/#dungeon" style="color:var(--sky)">육성 공략</a>에서 확인</li></ul>
<h2 id="stuck" style="scroll-margin-top:120px">메인 퀘스트가 막힐 때</h2><ul><li>초반 가장 큰 벽: <a href="/quests/#luka" style="color:var(--sky)">루카의 사냥 시험 깨는 법</a></li><li>진행이 안 되는 퀘스트: <a href="/quests/#stuck" style="color:var(--sky)">퀘스트 막힘 해결</a></li><li>마을로 완료 보고하러 갈 때 순간이동은 무료, 마을 밖 사냥터로 갈 때만 오란의 깃이 들어요</li><li>퀘스트 몹이 안 잡히면 <a href="/growth/#hunt" style="color:var(--sky)">내 전투력 사냥터</a>에서 조금 더 키운 뒤 다시</li></ul>
<p><small>퀘스트 번호와 보상은 이용자 확인 기준이에요. 업데이트로 바뀔 수 있고, 다르면 <a href="/contact/" style="color:var(--sky)">알려 주세요</a>.</small></p>
<h2>자주 묻는 질문</h2>'''+"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in _MQFAQ)+'''
<script>(function(){var K="el_mq",S={};try{S=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}var B=document.querySelectorAll("[data-mq]");function up(){var n=0;B.forEach(function(b){if(b.checked)n++});var nx=[].find.call(B,function(b){return!b.checked});document.getElementById("mqprog").innerHTML="🎁 받은 상자 <strong>"+n+" / "+B.length+"</strong>"+(nx?" · 다음: <strong>"+nx.closest("label").querySelector(".tag").textContent+" "+nx.closest("label").querySelector("strong").textContent+"</strong>":" 🎉 다 받았어요!")}B.forEach(function(b){b.checked=!!S[b.dataset.mq];b.onchange=function(){S[b.dataset.mq]=b.checked?1:0;try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}up()}});up()})();</script>'''
MQB+='<script type="application/ld+json">'+_j2.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in _MQFAQ]},ensure_ascii=False)+'</script>'
simple("/mainquest/","일랜시아 모바일 메인 퀘스트 보상 총정리: 선택 상자 번호·고르는 법·길드 창설 | 일랜시아노트","일랜시아 모바일 메인 퀘스트 33·38·42·44·46·49·56·61번 선택 상자 보상과 고르는 법(명중 신발, 아이언 실드 주의), 34번 길드 창설, 전직 보상 상자, 서버당 캐릭터 2개 규칙까지.","메인 퀘스트 보상 총정리","선택 상자를 언제 받고 뭘 고르면 좋은지 한눈에.",MQB)
