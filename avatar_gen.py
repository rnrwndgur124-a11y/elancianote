# -*- coding: utf-8 -*-
import json as _ja
_AV=_ja.load(open("/home/claude/elancia/avatar_items.json"))
_SL=[("hat","모자"),("face","얼굴장식"),("top","상의"),("bot","하의"),("shoe","신발")]
_DATA=_ja.dumps({k:_AV[k] for k,_ in _SL},ensure_ascii=False)
AVB=TCSS+'''<style>
.av2{display:grid;grid-template-columns:minmax(260px,330px) 1fr;gap:16px;align-items:start}
@media(max-width:720px){.av2{grid-template-columns:1fr}}
.avL{position:sticky;top:60px;z-index:3;background:#fffdf5;border:1px solid var(--line);border-radius:16px;padding:10px}
@media(max-width:720px){.avL{position:sticky;top:98px;padding:6px}.avStage{height:184px}.avStage img{transform:scale(.75)}.avS{grid-template-columns:70px 1fr 70px}.slot{padding:2px;margin:0 0 4px;font-size:11.5px}.slot img{width:40px;height:30px}.avNm{margin:4px 0 2px;font-size:14px}.avR{margin-top:3px;gap:4px}.avR button{font-size:13px;padding:6px 8px}.avb{scroll-margin-top:460px}}
.avS{display:grid;grid-template-columns:76px 1fr 76px;gap:6px;align-items:center}
.avStage{position:relative;height:244px;border-radius:12px;overflow:hidden}
.avStage.n{background:linear-gradient(#0b0d22,#262a55)}.avStage.d{background:linear-gradient(#bfe3ff,#e9f6d8)}.avStage.t{background:url(/img/events/map_town.webp) center/cover}.avStage.x{background:#fff;border:1px dashed var(--line)}
.avStage img{position:absolute;left:50%;top:0;width:154px;margin-left:-77px;image-rendering:pixelated;transform:scale(1.0);transform-origin:top center}
.slot{display:block;width:100%;border:2px solid var(--line);border-radius:12px;background:#fff;padding:3px 2px;margin:0 0 5px;cursor:pointer;font-size:12.5px;line-height:1.25;text-align:center}
.slot.on{border-color:#d9a520;background:#fff4d0}
.slot img{width:48px;height:40px;object-fit:contain;image-rendering:pixelated;background:#1a1c33;border-radius:8px;display:block;margin:2px auto}
.slot b{display:block;font-size:13px}.slot span{display:block;color:#6e6450;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.avNm{text-align:center;font-weight:700;margin:8px 0 4px;font-size:15px;min-height:20px}
.avR{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin-top:6px}.avR button{font-size:14px;padding:9px 11px;border-radius:10px;border:1px solid var(--line);background:#fff;cursor:pointer}.avR button.on{background:#2a2418;color:#fff}
.avH{display:flex;align-items:center;gap:8px;margin:0 0 8px}.avH h2{margin:0;font-size:20px}.avH small{color:#6e6450}
.avq{width:100%;font-size:16px;padding:10px;border:1px solid var(--line);border-radius:10px;margin-bottom:8px;box-sizing:border-box}
.avg{display:grid;grid-template-columns:repeat(auto-fill,minmax(84px,1fr));gap:8px}
.avb{border:2px solid var(--line);border-radius:12px;background:#fff;padding:6px 3px;cursor:pointer;font-size:12.5px;line-height:1.3}
.avb img{width:56px;height:46px;object-fit:contain;image-rendering:pixelated;display:block;margin:0 auto 4px;background:#1a1c33;border-radius:8px}
.avb.on{border-color:#d9a520;background:#fff4d0;font-weight:700}
</style>
<p>게임 의상실처럼 <b>왼쪽 칸(모자·얼굴장식·상의·신발)을 누르면 그 목록이 나와요.</b> 고른 옷은 <b>전부 같이 입혀져서</b> 조합을 바로 볼 수 있어요.</p>
<div class="av2"><div class="avL">
<div class="avS"><div><button class="slot on" data-sl="hat"><b>모자</b><img alt=""><span>기본</span></button><button class="slot" data-sl="face"><b>얼굴장식</b><img alt=""><span>기본</span></button></div>
<div class="avStage n" id="stg"><img src="/img/avatar/L_base.webp" alt="캐릭터"><img data-l="shoe" alt=""><img data-l="bot" alt=""><img data-l="top" alt=""><img data-l="face" alt=""><img data-l="hat" alt=""></div>
<div><button class="slot" data-sl="top"><b>상의</b><img alt=""><span>기본</span></button><button class="slot" data-sl="bot"><b>하의</b><img alt=""><span>기본</span></button><button class="slot" data-sl="shoe"><b>신발</b><img alt=""><span>기본</span></button></div></div>
<div class="avNm" id="avt">기본 차림</div>
<div class="avR" id="avbg"><button type="button" data-b="n" class="on">밤</button><button type="button" data-b="d">낮</button><button type="button" data-b="t">마을</button><button type="button" data-b="x">없음</button></div>
<div class="avR"><button type="button" id="avrnd">🎲 랜덤</button><button type="button" id="avclr">↺ 전체 기본값</button><button type="button" id="avsave">🖼 저장</button><button type="button" id="avs">🔗 공유</button></div></div>
<div><div class="avH"><h2 id="avtt">모자</h2><small id="avtc"></small></div><input class="avq" id="avq" placeholder="이름·색으로 찾기 (예: 빨강, 한복, 고양이)"><div class="avg" id="avg"></div></div></div>
<div class="note2"><b>안내:</b> 게임 의상실 화면을 잘라 만든 미리보기예요(모자 69 · 얼굴장식 9 · 상의 133 · 하의 151 · 신발 23). 등장식은 화면을 모으는 대로 추가해요. 등록 보너스는 <a href="/wardrobe/" style="color:var(--sky)">의상실</a>에서 볼 수 있어요.</div>
<script>(function(){var D=@DATA@,NM={hat:"모자",face:"얼굴장식",top:"상의",bot:"하의",shoe:"신발"},cur={hat:"",face:"",top:"",bot:"",shoe:""},sl="hat",bg="n",idx={};
Object.keys(D).forEach(function(k){D[k].forEach(function(x){idx[x[1]]=x[0]})});
function q(s){return document.querySelector(s)}
function draw(){var g=q("#avg"),f=q("#avq").value.trim();q("#avtt").textContent=NM[sl];q("#avtc").textContent=D[sl].length+"종";
var h='<button type="button" class="avb'+(cur[sl]?'':' on')+'" data-s=""><span style="display:block;height:46px;line-height:46px;font-size:22px">✕</span>기본</button>';
D[sl].forEach(function(x){if(f&&x[0].indexOf(f)<0)return;h+='<button type="button" class="avb'+(cur[sl]==x[1]?' on':'')+'" data-s="'+x[1]+'"><img loading="lazy" src="/img/avatar/'+x[1]+'_i.webp" alt="">'+x[0]+'</button>'});g.innerHTML=h;
document.querySelectorAll(".slot").forEach(function(b){b.classList.toggle("on",b.dataset.sl==sl)})}
function wear(){["hat","face","top","bot","shoe"].forEach(function(k){var im=q('#stg img[data-l="'+k+'"]'),s=cur[k];if(s){im.src="/img/avatar/L_"+s+".webp";im.style.display=""}else im.style.display="none";
var b=q('.slot[data-sl="'+k+'"]');b.querySelector("img").style.visibility=s?"visible":"hidden";if(s)b.querySelector("img").src="/img/avatar/"+s+"_i.webp";b.querySelector("span").textContent=s?idx[s]:"기본"});
var t=["hat","face","top","bot","shoe"].filter(function(k){return cur[k]}).map(function(k){return idx[cur[k]]});q("#avt").textContent=t.length?t.join(" + "):"기본 차림";
try{history.replaceState(null,"","#"+[cur.hat,cur.face,cur.top,cur.bot,cur.shoe,bg].join("-"))}catch(e){}}
document.querySelectorAll(".slot").forEach(function(b){b.onclick=function(){sl=b.dataset.sl;q("#avq").value="";draw();if(window.innerWidth<720)q("#avtt").scrollIntoView({behavior:"smooth",block:"start"})}});
q("#avg").onclick=function(e){var b=e.target.closest(".avb");if(!b)return;cur[sl]=b.dataset.s;wear();draw()};
q("#avq").oninput=draw;
q("#avbg").onclick=function(e){var b=e.target.closest("[data-b]");if(!b)return;bg=b.dataset.b;q("#stg").className="avStage "+bg;document.querySelectorAll("#avbg button").forEach(function(x){x.classList.toggle("on",x===b)});wear()};
q("#avrnd").onclick=function(){["hat","top","bot","shoe"].forEach(function(k){var a=D[k];cur[k]=a[Math.floor(Math.random()*a.length)][1]});cur.face=Math.random()<.3?D.face[Math.floor(Math.random()*D.face.length)][1]:"";wear();draw()};
q("#avclr").onclick=function(){cur={hat:"",face:"",top:"",bot:"",shoe:""};wear();draw()};
q("#avsave").onclick=function(){var c=document.createElement("canvas"),S=3;c.width=154*S;c.height=244*S+40;var x=c.getContext("2d");x.imageSmoothingEnabled=false;
var G={n:["#0b0d22","#262a55"],d:["#bfe3ff","#e9f6d8"],t:["#3b3a2c","#6b6a4c"],x:["#ffffff","#ffffff"]}[bg],gr=x.createLinearGradient(0,0,0,c.height);gr.addColorStop(0,G[0]);gr.addColorStop(1,G[1]);x.fillStyle=gr;x.fillRect(0,0,c.width,c.height);
document.querySelectorAll("#stg img").forEach(function(im){if(im.style.display!="none"&&im.complete&&im.naturalWidth)x.drawImage(im,0,0,154*S,244*S)});
x.fillStyle=bg=="x"||bg=="d"?"#2a2418":"#f5e6b0";x.font="bold 16px sans-serif";x.textAlign="center";x.fillText("elancianote.com 코디",c.width/2,c.height-14);
var a=document.createElement("a");a.download="elancia-coordi.png";a.href=c.toDataURL("image/png");document.body.appendChild(a);a.click();a.remove()};
q("#avs").onclick=function(){var u=location.href;if(navigator.share)navigator.share({title:"일랜시아 모바일 코디",url:u}).catch(function(){});else window.elCopy&&window.elCopy(u)};
var h=location.hash.slice(1).split("-");if(h.length>=5){cur={hat:h[0]||"",face:h[1]||"",top:h[2]||"",bot:h[3]||"",shoe:h[4]||""};if(h[5]){bg=h[5];q("#stg").className="avStage "+bg}}
wear();draw()})();</script>'''.replace("@DATA@",_DATA)+SHARE
simple("/avatar/","일랜시아 모바일 코디 시뮬레이터: 모자·상의·하의·신발 같이 입혀보기 | 일랜시아노트","일랜시아 모바일 의상실 외형을 캐릭터에 같이 입혀 보는 코디 시뮬레이터. 모자 69·상의 133·하의 151·신발 23·얼굴장식 9종을 슬롯별로 골라 조합하고 이미지 저장·공유.","코디 시뮬레이터 (같이 입혀보기)","게임 의상실처럼 칸을 누르고 골라 입히세요.",AVB)
