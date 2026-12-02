# -*- coding: utf-8 -*-
_mb='<div style="display:flex;gap:6px;flex-wrap:wrap;margin:10px 0">'+"".join('<a class="tag" href="#m-%s" style="text-decoration:none;font-size:1em;padding:8px 12px">%s</a>'%(j["slug"],j["name"]) for j in FIGHT)+'</div>'
_ms="".join('<section id="m-%s" style="scroll-margin-top:120px"><h2>%s <small style="font-weight:400">(%s)</small></h2>%s<p><a href="/jobs/%s/" style="color:var(--sky)">%s 직업 정보 · 스킬 ›</a></p></section>'%(j["slug"],j["name"],j["weapon"],_mast(j["slug"],True).replace('<h2 id="mastery">직업 숙련(JP) 8종</h2><p>직업 레벨이 오를 때 받는 숙련 포인트(JP)로 찍어요. 단계마다 필요한 JP와 오르는 능력치예요.</p>',''),j["slug"],j["name"]) for j in FIGHT)
MB=TCSS+'''<p>전투 직업 7종의 <b>직업 숙련 8종</b>을 모두 모았어요. 직업 레벨이 오르면 숙련 포인트(JP)가 생기고, 숙련마다 1~3단계로 찍어요.</p>
<div class="cta-box" style="margin:12px 0"><b>⚠️ 전직부터 하세요</b><p>어빌리티 15에서 전직 버튼을 누르지 않으면 JP가 쌓이지 않아요. 전직 조건은 <a href="/ability/" style="color:var(--sky)">어빌리티 · 전직</a>에서 보세요.</p></div>
<p><b>직업 바로 가기</b></p>'''+_mb+_ms+'''<div class="note2">출시 버전(v1.1.9) 기준이에요. 패치로 수치가 바뀌면 <a href="/contact/" style="color:var(--sky)">제보</a>해 주세요.</div>'''+SHARE
simple("/mastery/","일랜시아 모바일 직업 숙련(JP) 총정리: 무도가·투사·검객·자객·궁사·검사·악사 숙련 추천 순서 | 일랜시아노트","일랜시아 모바일 전투 직업 7종의 직업 숙련 8종 전체. 단계별 필요 JP와 오르는 능력치, 사냥·보스·파티별 숙련 추천 순서.","직업 숙련(JP) 총정리","7개 직업 숙련 56종, 단계별 JP와 추천 순서.",MB)
