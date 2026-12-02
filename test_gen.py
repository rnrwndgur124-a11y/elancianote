# -*- coding: utf-8 -*-
import json as _jt
_J={j["slug"]:j for j in FIGHT}
Q=[("파티에서 나는 주로…",[("맨 앞에서 맞으면서 버틴다",{"swordsman":3,"fighter":1}),("뒤에서 동료를 살린다",{"bard":3}),("적을 가장 빨리 녹인다",{"assassin":2,"swordmaster":2,"monk":1}),("멀리서 안전하게 때린다",{"archer":3})]),
("좋아하는 손맛은?",[("빠른 연타 다다다",{"monk":3,"assassin":1}),("한 방 크게 쾅",{"swordmaster":3}),("묶고 끌고 다니기",{"fighter":3}),("뿅뿅 원거리 사격",{"archer":2,"bard":1})]),
("보스 앞에서 나는…",[("기절시키고 일대일로 끝장",{"swordmaster":3}),("뒤로 돌아가 급소 노리기",{"assassin":3}),("방패 들고 어그로",{"swordsman":3}),("버프 걸고 회복 담당",{"bard":3})]),
("사냥 스타일",[("몹 잔뜩 모아서 한 번에",{"monk":3,"fighter":1}),("한 마리씩 깔끔하게",{"swordmaster":2,"assassin":1}),("안 죽고 오래 버티며",{"swordsman":2,"bard":1}),("맞을 일 없이 편하게",{"archer":3})]),
("조작은 어느 정도?",[("어려워도 컨트롤 자신 있음",{"assassin":2,"monk":2}),("적당히",{"swordmaster":1,"fighter":2}),("편한 게 최고",{"archer":2,"swordsman":2}),("남 도와주는 게 재밌음",{"bard":3})]),
("솔직히 일랜시아에서 제일 하고 싶은 건?",[("PVP·공성전에서 이기기",{"assassin":2,"fighter":2,"swordmaster":1}),("파티 던전 클리어",{"swordsman":1,"bard":2,"monk":1}),("보스 막타 치기",{"swordmaster":2,"archer":1}),("낚시·채광 같은 생활",{"LIFE":4})])]
TB='''<style>.jt{max-width:560px;margin:0 auto}.jtq{background:#fffdf5;border:2px solid var(--line);border-radius:16px;padding:16px}.jtp{height:8px;border-radius:4px;background:#eee;margin-bottom:12px;overflow:hidden}.jtp i{display:block;height:100%;background:#d9a520;transition:width .3s}.jtq h2{font-size:21px;margin:4px 0 14px}.jto{display:block;width:100%;text-align:left;font-size:17px;padding:15px;margin:8px 0;border:2px solid var(--line);border-radius:14px;background:#fff;cursor:pointer}.jto:active{background:#fff4d0;border-color:#d9a520}.jtr{text-align:center}.jtr img{width:150px;image-rendering:pixelated;border-radius:16px;background:#1a1c33}.jtr h2{font-size:26px;margin:10px 0 4px}.jtr .sub{color:#6e6450}.jtb{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:14px 0}.jtb a,.jtb button{font-size:16px;font-weight:700;padding:12px 16px;border-radius:12px;border:0;background:#2a6fc0;color:#fff;text-decoration:none;cursor:pointer}.jtb .w{background:#fff;color:#2a2418;border:1px solid var(--line)}.jt2{font-size:15px;margin-top:6px}</style>
<div class="jt"><div class="jtq" id="jtq"></div></div>
<script>(function(){var Q=@Q@,J=@J@,sc={},i=0,el=document.getElementById("jtq");
function show(){if(i>=Q.length)return res();var q=Q[i];el.innerHTML='<div class="jtp"><i style="width:'+(i/Q.length*100)+'%"></i></div><small>'+(i+1)+' / '+Q.length+'</small><h2>'+q[0]+'</h2>'+q[1].map(function(o,k){return'<button type="button" class="jto" data-k="'+k+'">'+o[0]+'</button>'}).join("")}
el.onclick=function(e){var b=e.target.closest(".jto");if(b){var w=Q[i][1][+b.dataset.k][1];for(var k in w)sc[k]=(sc[k]||0)+w[k];i++;show()}var r=e.target.closest("#jtre");if(r){sc={};i=0;try{history.replaceState(null,"","#")}catch(x){}show()}};
function res(s){var best=s;if(!best){var a=Object.keys(sc).sort(function(x,y){return sc[y]-sc[x]});best=a[0];var sec=a[1]}
if(best=="LIFE")return life();var j=J[best];try{history.replaceState(null,"","#"+best);localStorage.setItem("el_jt",best)}catch(x){}
el.innerHTML='<div class="jtr"><small>나에게 맞는 직업은</small><br><img src="/img/portrait/'+best+'.webp" alt=""><h2>'+j.n+'</h2><div class="sub">'+j.r+' · '+j.w+'</div><p style="font-size:17px">'+j.o+'</p><div class="note2" style="text-align:left">'+j.g.map(function(x){return"✔ "+x}).join("<br>")+'</div>'+(sec&&J[sec]?'<p class="jt2">2순위: <a href="/jobs/'+sec+'/" style="color:var(--sky)">'+J[sec].n+'</a></p>':'')+'<div class="jtb"><a href="/jobs/'+best+'/">'+j.n+' 자세히 보기</a><a href="/ability/">전직 조건</a><button type="button" id="jtsh">📤 결과 공유</button><button type="button" class="w" id="jtre">다시 하기</button></div></div>';
document.getElementById("jtsh").onclick=function(){var u=location.origin+"/test/#"+best,t="일랜시아 모바일 나에게 맞는 직업은 "+j.n+"!";if(navigator.share)navigator.share({title:t,text:t,url:u}).catch(function(){});else window.elCopy&&window.elCopy(t+" "+u)}}
function life(){el.innerHTML='<div class="jtr"><small>나에게 맞는 직업은</small><br><img src="/img/class/angler.webp" alt=""><h2>생활 장인</h2><p style="font-size:17px">싸움보다 낚시·채광·제작이 더 즐거운 타입! 자연인·광부·세공사로 갈리드를 벌어 보세요.</p><div class="jtb"><a href="/jobs/angler/">자연인</a><a href="/jobs/miner/">광부</a><a href="/lifecraft/">생활 제작</a><button type="button" class="w" id="jtre">다시 하기</button></div></div>'}
var h=location.hash.slice(1);if(J[h])res(h);else show()})();</script>'''
TB=TB.replace("@Q@",_jt.dumps([[q,[[a,w] for a,w in o]] for q,o in Q],ensure_ascii=False)).replace("@J@",_jt.dumps({k:{"n":v["name"],"r":v["role"],"w":v["weapon"],"o":v["one"],"g":v["good"]} for k,v in _J.items()},ensure_ascii=False))
simple("/test/","일랜시아 모바일 직업 테스트: 6문제로 나에게 맞는 직업 찾기 | 일랜시아노트","일랜시아 모바일 어떤 직업을 할까? 질문 6개에 답하면 무도가·투사·검객·자객·궁사·검사·악사 중 나에게 맞는 직업을 추천해 줘요. 결과 공유 가능.","🎯 나에게 맞는 직업 테스트","질문 6개면 끝! 결과를 친구에게 공유해 보세요.",TB)

# ---------- 오늘의 퀴즈 + 출석 도장 ----------
QZ=[("무도가로 전직하려면 격투 어빌리티가 몇 이상이어야 할까?",["5","10","15","20"],2),
("첫 서버 '엘-1' 캐릭터 사전 생성은 몇 분 만에 마감됐을까?",["3분","30분","1시간","하루"],0),
("동문 들판으로 순간이동하는 비용은?",["100 갈리드","350 갈리드","850 갈리드","2,500 갈리드"],1),
("'숨겨진 바다' 낚시터 입장 조건은?",["낚시 2","낚시 5","낚시 10","낚시 20"],3),
("가공 주괴 1개를 만들려면 주괴가 몇 개 필요할까?",["5","7","10","20"],2),
("별의 영혼 재료는?",["별가루 10","생명의 결정 10","주괴 10","천 10"],0),
("출시 이벤트 '일일 출석 체크'는 며칠짜리일까?",["7일","14일","21일","28일"],3),
("물안개 외딴섬 순간이동 비용은?",["1,150","1,700","2,250","2,500"],3),
("탈것 수집은 모두 몇 개일까?",["22","56","85","120"],2),
("의상실 '하의' 외형은 몇 종일까?",["71","142","170","23"],2),
("의상실 '모자' 외형은 몇 종일까?",["15","23","71","142"],2),
("일랜시아 모바일 개발·서비스 회사는?",["넥슨","게임듀오","넷마블","엔씨"],1),
("정식 출시 시각은?",["오전 9시","오전 10시","오전 11시","정오"],2),
("에필로리아 '눈보라 빙호' 낚시 조건은?",["낚시 3","낚시 10","낚시 20","낚시 25"],3),
("상급 비급류를 만들 때 들어가는 일반 비급 개수는?",["5","7","10","3"],1),
("궁사가 쓰는 무기는?",["하프","활","창","단검"],1),
("악사가 쓰는 무기는?",["하프","글러브","도","창"],0),
("투사가 쓰는 무기는?",["단검","검","양손 창","활"],2),
("사전예약 참가자는 약 몇 명?",["10만","20만","30만","100만"],2),
("고렘 대장이 나오는 곳은?",["왕의 영토","고렘 봉인 구역","비룡의 둥지","북동 고원"],1),
("지배자 리모하즈가 나오는 곳은?",["비룡의 둥지","유익인 대장섬","페페 대장의 영토","왕의 영토"],0),
("낚시 수집 '황금잉어 수집 I'에 필요한 마리 수는?",["1","3","5","10"],0),
("수집품 수집은 모두 몇 개일까?",["85","120","167","453"],1),
("채집물 수집 각 단계 필요 개수 순서는?",["1→2→3→4→5","3→5→12→30→50","5→10→20→40→80","10→20→30→40→50"],1)]
QB='''<style>.qz{max-width:560px;margin:0 auto}.qzc{background:#fffdf5;border:2px solid var(--line);border-radius:16px;padding:16px}.qzh{display:flex;justify-content:space-between;font-weight:700;margin-bottom:6px}.qzc h2{font-size:20px;margin:6px 0 12px}.qzo{display:block;width:100%;text-align:left;font-size:17px;padding:14px;margin:8px 0;border:2px solid var(--line);border-radius:14px;background:#fff;cursor:pointer}.qzo.ok{background:#e6f6e6;border-color:#2f8a3a}.qzo.ng{background:#fde8e6;border-color:#c0392b}.qzr{text-align:center}.qzr .big{font-size:40px;font-weight:800;color:#a5780f}.stp{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin:12px 0}.stp div{aspect-ratio:1;border-radius:50%;border:2px dashed #d9c38a;display:flex;align-items:center;justify-content:center;font-size:12px;color:#8a7e63}.stp div.on{border:2px solid #d9a520;background:#fff4d0;font-size:20px}.qzb{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:12px}.qzb button,.qzb a{font-size:16px;font-weight:700;padding:12px 16px;border-radius:12px;border:0;background:#2a6fc0;color:#fff;text-decoration:none;cursor:pointer}</style>
<p>매일 <b>새 문제 5개</b>가 나와요. 풀면 <b>출석 도장</b>이 찍히고, 이어서 풀면 <b>연속 기록</b>이 올라가요. 결과는 🟩🟥로 공유할 수 있어요.</p>
<div class="qz"><div class="qzc" id="qz"></div></div>
<script>(function(){var A=@QZ@,K="el_quiz",d=new Date(),day=d.getFullYear()+"-"+(d.getMonth()+1)+"-"+d.getDate(),st;try{st=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){st={}}st.days=st.days||{};
var seed=0;for(var c=0;c<day.length;c++)seed=(seed*31+day.charCodeAt(c))%100000;var idx=A.map(function(_,i){return i});for(var i=idx.length-1;i>0;i--){seed=(seed*9301+49297)%233280;var j=Math.floor(seed/233280*(i+1));var t=idx[i];idx[i]=idx[j];idx[j]=t}idx=idx.slice(0,5);
var el=document.getElementById("qz"),n=0,res=[];function sv(){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
function streak(){var s=0,x=new Date();for(;;){var k=x.getFullYear()+"-"+(x.getMonth()+1)+"-"+x.getDate();if(st.days[k]!=null){s++;x.setDate(x.getDate()-1)}else break}return s}
function stamps(){var h="",x=new Date();x.setDate(x.getDate()-6);for(var i=0;i<7;i++){var k=x.getFullYear()+"-"+(x.getMonth()+1)+"-"+x.getDate();h+='<div class="'+(st.days[k]!=null?"on":"")+'">'+(st.days[k]!=null?"🐾":(x.getMonth()+1)+"/"+x.getDate())+'</div>';x.setDate(x.getDate()+1)}return'<div class="stp">'+h+'</div>'}
function q(){if(n>=5)return end();var a=A[idx[n]];el.innerHTML='<div class="qzh"><span>오늘의 퀴즈 '+(n+1)+' / 5</span><span>🔥 연속 '+streak()+'일</span></div><h2>'+a[0]+'</h2>'+a[1].map(function(o,k){return'<button type="button" class="qzo" data-k="'+k+'">'+o+'</button>'}).join("")}
el.onclick=function(e){var b=e.target.closest(".qzo");if(!b||el.dataset.lock)return;var a=A[idx[n]],k=+b.dataset.k;el.dataset.lock=1;res.push(k==a[2]);b.classList.add(k==a[2]?"ok":"ng");if(k!=a[2])el.querySelectorAll(".qzo")[a[2]].classList.add("ok");setTimeout(function(){delete el.dataset.lock;n++;q()},900)};
function end(sc){if(sc==null){sc=res.filter(Boolean).length;st.days[day]=sc;st.last=res.map(function(r){return r?1:0}).join("");sv()}var em=(st.last||"").split("").map(function(r){return r=="1"?"🟩":"🟥"}).join("");
el.innerHTML='<div class="qzr"><div>오늘 점수</div><div class="big">'+sc+' / 5</div><div style="font-size:24px">'+em+'</div><p>🔥 연속 <b>'+streak()+'일</b> · 내일 새 문제가 나와요</p>'+stamps()+'<div class="qzb"><button type="button" id="qzs">📤 결과 공유</button><a href="/test/">🎯 직업 테스트</a></div></div>';
document.getElementById("qzs").onclick=function(){var t="일랜시아 오늘의 퀴즈 "+sc+"/5 "+em+" 🔥"+streak()+"일 연속",u=location.origin+"/quiz/";if(navigator.share)navigator.share({title:t,text:t,url:u}).catch(function(){});else window.elCopy&&window.elCopy(t+" "+u)}}
if(st.days[day]!=null)end(st.days[day]);else q()})();</script>'''.replace("@QZ@",_jt.dumps(QZ,ensure_ascii=False))
simple("/quiz/","일랜시아 모바일 오늘의 퀴즈: 매일 5문제·출석 도장·연속 기록 | 일랜시아노트","일랜시아 모바일 오늘의 퀴즈. 매일 바뀌는 5문제를 풀고 출석 도장과 연속 기록을 쌓아요. 결과를 🟩🟥로 공유.","🧠 오늘의 퀴즈","매일 5문제 · 출석 도장 · 연속 기록",QB)
