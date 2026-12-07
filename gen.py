# -*- coding: utf-8 -*-
"""일랜시아노트 하위 페이지 생성기. python3 gen.py 로 실행."""
import os, json, html

SITE = "https://elancianote.com"
import datetime as _dt
_NOW=_dt.datetime.now(_dt.timezone.utc).replace(tzinfo=None)+_dt.timedelta(hours=9)
TODAY = _NOW.strftime("%Y-%m-%d")
UPDSTAMP = _NOW.strftime("%Y.%m.%d %H:%M")
E = html.escape

# ---------- 공통 데이터 ----------
FIGHT = [
  dict(slug="monk", name="무도가", role="근거리 딜러", weapon="양손 글러브", range="근거리",
       tags=["근거리","글러브","빠른 연타","광역 공격"],
       one="쉴 새 없는 주먹 연타로 몰아치는 근거리 딜러예요.",
       style="양손 글러브로 빠르게 연타하고 자주 움직이며 싸워요. 연속 공격과 광역 공격으로 여러 적을 한꺼번에 몰아붙이는 데 강해요.",
       party="몹이 많이 모이는 구간에서 광역 딜을 맡아요. 앞에서 싸우는 만큼 검사나 악사가 함께 있으면 훨씬 안정적이에요.",
       good=["빠른 손맛과 시원한 사냥을 좋아한다면","여러 마리를 한 번에 잡는 사냥이 좋다면","직접 움직이며 싸우는 컨트롤이 즐겁다면"],
       care=["적에게 붙어 싸우는 근거리라 맞는 일도 많아요","광역 위주라 강한 보스 한 마리에는 검객보다 덜 날카로울 수 있어요"]),
  dict(slug="fighter", name="투사", role="근·중거리 제어", weapon="양손 창", range="근접·중거리",
       tags=["근접·중거리","양손 창","속박","심판의 창"],
       one="긴 창으로 적을 묶고 압박하는 전장의 지배자예요.",
       style="사거리가 긴 양손 창으로 적을 속박하고 거리를 조절하며 싸워요. 필살기 '심판의 창'으로 한 번에 큰 피해를 줘요.",
       party="적을 묶어 두는 제어 역할이 강해요. 위험한 몹을 붙잡아 두면 궁사나 자객이 편하게 딜을 넣을 수 있어요.",
       good=["적을 마음대로 묶어 두는 플레이가 좋다면","근거리와 중거리를 오가며 싸우고 싶다면","필살기 한 방의 쾌감을 좋아한다면"],
       care=["속박 타이밍을 잘 써야 진가가 나와요","순수 딜만 보면 무도가·검객보다 덜 화려할 수 있어요"]),
  dict(slug="swordmaster", name="검객", role="단일 대상 딜러", weapon="양손도", range="근접",
       tags=["근접·단일 전투","양손도","기절","강력한 일격"],
       one="양손도 한 방으로 승부를 가르는 1대1의 강자예요.",
       style="양손도로 적을 기절시키고 강력한 일격을 꽂아요. 한 대상을 빠르게 쓰러뜨리는 단일 전투에서 가장 빛나요.",
       party="보스나 강한 적 하나를 집중해서 녹이는 역할이에요. 보스 던전에서 특히 존재감이 커요.",
       good=["혼자서도 강하게 사냥하고 싶다면","보스를 직접 잡는 역할이 좋다면","묵직한 한 방을 좋아한다면"],
       care=["여러 마리가 몰려오면 광역 직업보다 느릴 수 있어요","근접이라 위험한 패턴을 잘 피해야 해요"]),
  dict(slug="assassin", name="자객", role="암살형 딜러", weapon="단검", range="근접",
       tags=["근접·암살","단검","은신","치명타","중독·침묵"],
       one="은신으로 다가가 치명타 한 방을 노리는 그림자 사냥꾼이에요.",
       style="은신으로 몰래 접근해 단검 치명타를 노려요. 중독과 침묵으로 적을 흔들어 놓고 싸움을 유리하게 끌고 가요.",
       party="적의 스킬을 침묵시키고 중독 피해를 쌓는 방해 역할도 할 수 있어요. 위험한 적을 먼저 정리하는 데 좋아요.",
       good=["은신과 기습 플레이가 좋다면","치명타가 터지는 손맛을 좋아한다면","상태이상으로 상대를 괴롭히는 걸 즐긴다면"],
       care=["치명타·은신 운영을 익혀야 해서 처음엔 어려울 수 있어요","몸이 약한 편이라 들키면 위험해요"]),
  dict(slug="archer", name="궁사", role="원거리 딜러", weapon="활", range="원거리",
       tags=["원거리","활","속박","출혈 지속 피해"],
       one="멀리서 정확하게 화살을 꽂는 원거리 사냥꾼이에요.",
       style="먼 거리에서 활로 공격하고, 속박으로 적의 발을 묶은 뒤 출혈 지속 피해로 천천히 소모시켜요.",
       party="안전한 뒤쪽에서 꾸준히 딜을 넣어요. 앞에서 검사가 버텨 주면 손실 없이 사냥 속도를 올릴 수 있어요.",
       good=["맞지 않고 안전하게 싸우고 싶다면","거리 조절하며 싸우는 플레이가 좋다면","초보라 부담 없이 시작하고 싶다면"],
       care=["가까이 붙으면 약해질 수 있어요","지속 피해 위주라 한 방 딜은 검객보다 약할 수 있어요"]),
  dict(slug="swordsman", name="검사", role="탱커", weapon="한손검", range="근접",
       tags=["근접·탱커","한손검","보호막","아군 보호"],
       one="동료 앞에 서서 파티를 지키는 든든한 방패예요.",
       style="한손검과 높은 방어력으로 최전선을 지켜요. 보호막과 아군 보호 스킬로 파티가 쓰러지지 않게 버텨 줘요.",
       party="파티 던전과 길드 던전의 핵심 탱커예요. 탱커는 늘 부족하기 때문에 파티 구하기가 가장 쉬운 직업이 될 가능성이 커요.",
       good=["파티에서 꼭 필요한 사람이 되고 싶다면","잘 죽지 않는 안정적인 플레이가 좋다면","동료를 지키는 역할이 즐겁다면"],
       care=["혼자 사냥할 때는 딜러보다 속도가 느릴 수 있어요","적의 공격을 받아내는 위치라 판단이 중요해요"]),
  dict(slug="bard", name="악사", role="힐러·서포터", weapon="하프", range="중거리",
       tags=["지원","하프","회복","파티 강화"],
       one="하프 연주로 동료를 치유하고 강하게 만드는 서포터예요.",
       style="하프로 아군을 회복시키고 파티 전체를 강화해요. 중거리에서 공격도 할 수 있어서 혼자일 때도 손 놓고 있지 않아요.",
       party="파티의 생존을 책임지는 힐러예요. 검사와 함께라면 어려운 던전도 안정적으로 돌 수 있어요.",
       good=["동료를 살리는 힐러가 좋다면","파티 플레이를 많이 할 생각이라면","전투보다 지원 역할이 편하다면"],
       care=["혼자 사냥 속도는 딜러보다 느릴 수 있어요","파티 상황을 계속 살펴야 해요"]),
]
LIFE = [
  dict(slug="angler", name="자연인", role="낚시", weapon="낚싯대", tags=["생활 직업","낚싯대","다양한 물고기","요리 재료"],
       one="물가에서 느긋하게 낚시하는 생활 직업이에요.",
       style="찌에 입질이 오면 낚아채서 크고 작은 물고기를 잡아요. 잡은 물고기는 요리 재료로 쓰여요.",
       link="사전예약 보상에 미끼 100개가 들어 있어서, 출시 첫날부터 바로 시작하기 좋아요."),
  dict(slug="miner", name="광부", role="채광", weapon="곡괭이", tags=["생활 직업","곡괭이","구리·철·금 광맥"],
       one="곡괭이 하나로 광산의 보물을 캐는 생활 직업이에요.",
       style="구리·철·금 광맥을 캐서 원석과 경험치를 얻어요. 깊은 층으로 내려갈수록 귀한 금광맥이 기다려요.",
       link="캐낸 원석은 세공사가 보석으로 다듬는 재료가 돼요."),
  dict(slug="stylist", name="미용사", role="미용", weapon="미용 도구", tags=["생활 직업","헤어스타일 변신"],
       one="모험가의 머리 모양을 바꿔 주는 생활 직업이에요.",
       style="다른 모험가의 헤어스타일을 바꿔 줘요. 꾸미기를 좋아하는 모험가에게 꼭 필요한 직업이에요.",
       link="원작 일랜시아에서도 미용은 모험가들 사이에서 인기 있는 생활 콘텐츠였어요."),
  dict(slug="blacksmith", name="대장장이", role="제작", weapon="망치", tags=["생활 직업","스미스","무기 제작"],
       one="불꽃 속에서 무기를 만들어 내는 생활 직업이에요.",
       style="쇠를 두드려 모험가에게 필요한 무기를 만들어요.",
       link="전투 직업을 키우는 모험가라면 무기를 직접 만드는 재미도 함께 느낄 수 있어요."),
  dict(slug="tailor", name="재단사", role="제작", weapon="물레·베틀", tags=["생활 직업","재단","방어구 제작"],
       one="한 땀 한 땀 옷을 완성하는 생활 직업이에요.",
       style="실을 잣고 옷을 지어 모험가의 차림을 바꿔 줘요. 방어구 제작도 이 직업의 몫이에요.",
       link="꾸미기와 방어구를 함께 챙기고 싶다면 좋은 선택이에요."),
  dict(slug="carpenter", name="목공사", role="가공", weapon="톱", tags=["생활 직업","목공","가공목"],
       one="나무에 숨결을 불어넣는 생활 직업이에요.",
       style="목재를 가공목으로 다듬고 여러 가지 목재 가공품을 만들어요.",
       link="다른 제작 직업에 쓰이는 재료를 만들어 낼 수 있어요."),
  dict(slug="jeweler", name="세공사", role="가공", weapon="세공 도구", tags=["생활 직업","원석 제련","세공"],
       one="반짝임을 다듬는 섬세한 손의 생활 직업이에요.",
       style="원석 속에 숨은 보석을 찾아 다듬고, 반지와 목걸이 같은 장신구를 만들어요.",
       link="광부가 캐낸 원석을 보석으로 바꾸기 때문에 광부와 함께 키우면 좋아요."),
  dict(slug="alchemist", name="연금술사", role="제작", weapon="마법진", tags=["생활 직업","포션 제작","연금술"],
       one="마법진에서 기적을 피워 내는 생활 직업이에요.",
       style="재료를 섞어 포션을 빚고, 더 큰 포션으로 키워 내요.",
       link="사냥에 필요한 포션을 직접 만들 수 있어서 전투 직업과 함께 키우기 좋아요."),
]

NAV = [("/quests/","히든 퀘스트"),("/coupon/","쿠폰·보상"),("/mastery/","직업 숙련"),("/growth/","사냥터·육성"),("/guide/","초보 가이드"),("/map/","사냥터 지도"),("/mainquest/","메인 퀘스트 보상"),("/avatar/","코디"),("/recommend/","직업 추천"),("/jobs/","직업 도감"),("/events/","이벤트"),("/boss/","보스 시간표"),("/collect/","수집"),("/items/","아이템 도감"),("/review/","평가·후기"),("/faq/","FAQ")]

PAGE_CSS_BASE = """
.crumb{font-size:13px;color:var(--dim);margin:0 0 10px}.crumb a{color:var(--sub)}.crumb a:hover{color:var(--ink)}
.phero{border-bottom:1px solid var(--line);background:linear-gradient(180deg,#121519,var(--bg))}
.phero .wrap{padding-top:36px;padding-bottom:30px}
.phero h1{font-size:clamp(28px,3.6vw,40px);font-weight:800;margin:0 0 10px}
.phero p.sub{color:var(--sub);font-size:16.5px;margin:0;max-width:42em}
.art{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:32px;padding-top:28px;padding-bottom:64px;align-items:start}
.art main h2{font-size:21px;font-weight:800;margin:30px 0 12px}
.art main h2:first-child{margin-top:0}
.art main p{color:#d3d8e0;margin:0 0 12px}
.art main ul{margin:0 0 12px;padding-left:20px;color:#d3d8e0}
.art main li{margin:4px 0}
.jobhead{display:grid;grid-template-columns:220px minmax(0,1fr);gap:22px;align-items:start;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin-bottom:8px}
.jobhead img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:10px;background:#0f1216}
.jobhead dl{display:grid;grid-template-columns:5.5em minmax(0,1fr);gap:8px 12px;margin:0;font-size:15px}
.jobhead dt{color:var(--dim)}.jobhead dd{margin:0;font-weight:600}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.shot{border-radius:12px;overflow:hidden;border:1px solid var(--line);margin:6px 0 14px}
.shot img{width:100%;max-height:420px;object-fit:cover}
.note2{font-size:13.5px;color:var(--dim);background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:16px 0}
.mini-dex{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px}
.mini-dex a{display:block;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden;text-align:center;font-size:13px;font-weight:600;padding-bottom:6px}
.mini-dex a:hover{border-color:var(--gold2)}
.mini-dex a.on{border-color:var(--gold)}
.mini-dex img{width:100%;aspect-ratio:1/1;object-fit:cover;margin-bottom:5px}
.side2{position:sticky;top:76px;display:grid;gap:14px}
.cta-box{background:linear-gradient(135deg,rgb(217 177 95/.16),rgb(217 177 95/.04));border:1px solid rgb(217 177 95/.35);border-radius:14px;padding:16px}
.cta-box b{display:block;font-size:16px;margin-bottom:4px}.cta-box p{margin:0 0 12px;font-size:13.5px;color:var(--sub)}
.pnav{display:flex;justify-content:space-between;gap:10px;margin-top:28px;flex-wrap:wrap}
.pnav a{flex:1;min-width:180px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;font-size:14px}
.pnav a span{display:block;font-size:12px;color:var(--dim)}
.pnav a:hover{border-color:var(--line2)}
.grid2c{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.box{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.box b{display:block;margin-bottom:4px}.box p{margin:0;font-size:14px;color:var(--sub)}
.navlinks a.cur{color:var(--ink);background:var(--card)}.dbar{background:linear-gradient(90deg,rgb(217 177 95/.14),rgb(217 177 95/.04));border-bottom:1px solid rgb(217 177 95/.25);font-size:13.5px}.dbar .wrap{display:flex;align-items:center;gap:10px;min-height:38px;flex-wrap:wrap}.dbar b{color:var(--gold)}.dbar a{color:var(--ink);text-decoration:underline;text-underline-offset:3px}.dbar .sp{margin-left:auto;color:var(--dim);font-size:12.5px}.share{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:22px 0 6px;padding:14px 16px;background:var(--card);border:1px solid var(--line);border-radius:12px}.share span{font-size:13.5px;color:var(--sub);margin-right:auto}.share button{font:inherit;font-size:13.5px;padding:7px 12px;border-radius:9px;border:1px solid var(--line2);background:var(--bg2);color:var(--ink);cursor:pointer}.share button:hover{border-color:var(--gold2)}.upd{font-size:12.5px;color:var(--dim);margin:6px 0 0}.bnav{display:none}@media(max-width:860px){.bnav{display:grid;grid-template-columns:repeat(5,1fr);position:fixed;left:0;right:0;bottom:0;z-index:60;background:rgb(14 16 19/.96);backdrop-filter:blur(8px);border-top:1px solid var(--line);padding:6px 4px calc(6px + env(safe-area-inset-bottom))}.bnav a{display:flex;flex-direction:column;align-items:center;gap:2px;font-size:11px;color:var(--sub);padding:4px 0}.bnav a svg{width:21px;height:21px}.bnav a.on{color:var(--gold)}body{padding-bottom:64px}}.toast{position:fixed;left:50%;bottom:84px;transform:translateX(-50%);background:var(--ink);color:#111;padding:9px 16px;border-radius:999px;font-size:14px;font-weight:600;opacity:0;transition:opacity .2s;z-index:80;pointer-events:none}.toast.on{opacity:1}
@media(max-width:860px){.hd{flex-wrap:wrap;height:auto;padding-top:10px;padding-bottom:6px;gap:8px 16px}.hd .navlinks,.hd .nav{display:flex!important;order:3;flex-basis:100%;margin:0 -8px}.hd .nav a{padding:6px 10px;font-size:14px;flex:none}}@media(max-width:1000px){.art{grid-template-columns:minmax(0,1fr)}.side2{position:static}}
@media(max-width:600px){.jobhead{grid-template-columns:minmax(0,1fr)}.jobhead img{max-width:260px}.grid2c{grid-template-columns:minmax(0,1fr)}}
"""

PAGE_CSS = PAGE_CSS_BASE + open("/home/claude/elancia/assets/theme.css").read()

OGIMG={"/coupon/":"coupon","/guide/":"guide","/recommend/":"recommend","/mastery/":"mastery","/quests/":"quests","/boss/":"boss","/growth/":"growth","/avatar/":"avatar","/shop/":"shop","/events/":"events","/collect/":"collect","/craft/":"craft","/fishing/":"fishing","/mainquest/":"mainquest","/review/":"review"}
def head(title, desc, path, extra_ld=None, img="/img/hero.jpg"):
    if path in OGIMG and img=="/img/hero.jpg": img="/img/og/%s.jpg"%OGIMG[path]
    url = SITE + path
    lds = []
    crumbs = [("홈", "/")]
    parts = [p for p in path.strip("/").split("/") if p]
    if parts:
        acc = ""
        for i, p in enumerate(parts):
            acc += "/" + p
            crumbs.append((CRUMB_NAMES.get(acc + "/", title.split(" | ")[0]), acc + "/"))
    lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(crumbs)]})
    if extra_ld: lds.extend(extra_ld)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WN48W48Z"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-adsense-account" content="ca-pub-7676256918707971">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7676256918707971" crossorigin="anonymous"></script>
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#22361d">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="일랜시아노트">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/galmuri@2.39.3/dist/galmuri.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/site.css">
<style>{PAGE_CSS}</style>
{ld}
</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
<header>
  <div class="wrap hd">
    <a class="brand" href="/" aria-label="일랜시아노트 홈">
      <svg viewBox="0 0 26 26" aria-hidden="true"><path d="M13 1 25 13 13 25 1 13Z" fill="#d9b15f"/><path d="M13 6 20 13 13 20 6 13Z" fill="#0e1013"/><path d="M13 9.5 16.5 13 13 16.5 9.5 13Z" fill="#d9b15f"/></svg>
      <span><b>일랜시아노트</b><small>ELANCIA NOTE</small></span>
    </a>
    <nav class="nav navlinks" aria-label="주요 메뉴">{''.join(f'<a href="{u}"{" class=cur" if path.startswith(u) else ""}>{n}</a>' for u,n in NAV)}</nav>
    <a class="hdcta" href="https://play.gameduo.net/el" target="_blank" rel="noopener">게임 받기</a>
  </div>
</header>
<div class="dbar"><div class="wrap"><b>🎁 쿠폰</b><span><a href="/coupon/"><strong>ELOPEN1201</strong></a> 힐링포션 200개 · 12/15까지 · 게임 허브 '코드 교환'</span><span class="sp">최종 업데이트 """+UPDSTAMP+"""</span></div></div>
"""

CRUMB_NAMES = {"/events/":"출시 이벤트","/shop/":"상점·소환","/wardrobe/":"의상실","/ability/":"어빌리티·전직","/craft/":"제작 재료표","/skillbook/":"스킬북","/lifecraft/":"생활 제작","/items/":"아이템 도감","/collect/":"수집 플래너","/boss/":"보스 타이머","/trade/":"거래 계산기","/backup/":"백업·복원","/about/":"사이트 소개","/privacy/":"개인정보처리방침","/terms/":"이용약관","/contact/":"문의하기","/replay/":"일랜시아 시리즈","/glossary/":"용어 사전","/precreate/":"캐릭터 사전 생성","/launch/":"출시 당일 정리","/jobs/":"직업 도감","/recommend/":"직업 추천","/release/":"출시일","/coupon/":"쿠폰·보상","/guide/":"초보 가이드","/compare/":"원작 비교","/video/":"공략 영상","/faq/":"자주 묻는 질문","/fishing/":"낚시 공략","/growth/":"육성 공략","/quests/":"히든 퀘스트","/mastery/":"직업 숙련","/map/":"사냥터 지도","/streamers/":"방송인·서버","/avatar/":"코디 입혀보기","/test/":"직업 테스트","/quiz/":"오늘의 퀴즈","/monsters/":"몬스터 코인","/mainquest/":"메인 퀘스트 보상","/review/":"평가·후기"}
for j in FIGHT + LIFE: CRUMB_NAMES[f"/jobs/{j['slug']}/"] = j["name"]

def crumb_html(path):
    parts = [p for p in path.strip("/").split("/") if p]
    out = ['<a href="/">홈</a>']; acc = ""
    for p in parts:
        acc += "/" + p
        out.append(f'<a href="{acc}/">{E(CRUMB_NAMES.get(acc+"/", p))}</a>')
    return '<nav class="crumb" aria-label="현재 위치">' + " › ".join(out) + "</nav>"

PIMG = {"/events/":"/img/events/title.webp","/shop/":"/img/events/shop.webp","/wardrobe/":"/img/events/wardrobe.webp","/ability/":"/img/events/job_monk.webp",
 "/craft/":"/img/events/craft_os.webp","/skillbook/":"/img/events/bn_skillbook.webp","/lifecraft/":"/img/events/craft_jewel.webp","/items/":"/img/events/craft_bow.webp","/collect/":"/img/events/collect.webp","/coupon/":"/img/reward/starter.webp","/launch/":"/img/events/loading.webp",
 "/release/":"/img/gallery/lorencia.webp","/precreate/":"/img/gallery/lorencia.webp","/guide/":"/img/gallery/fishing.webp","/jobs/":"/img/gallery/jobs.webp",
 "/recommend/":"/img/content/party.webp","/compare/":"/img/gallery/classic.webp","/replay/":"/img/gallery/classic.webp","/video/":"/img/gallery/boss.webp",
 "/faq/":"/img/gallery/lorencia.webp","/glossary/":"/img/content/quest.webp"}
def phero(path, h1, sub):
    im = PIMG.get(path)
    if not im and path.startswith("/jobs/") and path != "/jobs/":
        im = "/img/class/%s.webp" % path.strip("/").split("/")[-1]
    st = f' style="--pimg:url({im})"' if im else ""
    cls = "phero hasimg" if im else "phero"
    return f'<section class="{cls}"{st}><div class="wrap">{crumb_html(path)}<h1>{h1}</h1><p class="sub">{sub}</p></div></section>'

SIDE = """<aside class="side2">
  <div class="cta-box"><b>12월 1일 정식 출시!</b><p>처음이라면 <a href="/ability/" style="color:var(--sky)">전직 방법</a>과 <a href="/events/" style="color:var(--sky)">출석·패스 이벤트</a>부터 챙기세요.</p><a class="btn pri sm" href="https://play.gameduo.net/el" target="_blank" rel="noopener">게임 다운로드 ↗</a></div>
  <div class="panel"><div class="ph"><h3>바로가기</h3></div><div class="pb links">
    <a href="/test/"><b>🎯 나에게 맞는 직업 테스트</b><span>›</span></a>
    <a href="/quiz/"><b>🧠 오늘의 퀴즈 · 출석 도장</b><span>›</span></a>
    <a href="/guide/"><b>🔥 첫날 초보 가이드</b><span>›</span></a>
    <a href="/growth/"><b>🔥 레벨업 · 육성 공략</b><span>›</span></a>
    <a href="/quests/"><b>🔥 히든 퀘스트 정답</b><span>›</span></a>
    <a href="/mastery/"><b>🔥 직업 숙련(JP) 7종</b><span>›</span></a>
    <a href="/fishing/"><b>🎣 낚시 공략</b><span>›</span></a>
    <a href="/recommend/"><b>🔥 나에게 맞는 직업</b><span>›</span></a>
    <a href="/jobs/"><b>🔥 직업 도감 15종</b><span>›</span></a>
    <a href="/coupon/"><b>쿠폰 · 사전예약 보상</b><span>›</span></a>
    <a href="/map/"><b>사냥터 순서 · 지도</b><span>›</span></a>
    <a href="/monsters/"><b>몬스터 도감 · 코인 수집</b><span>›</span></a>
    <a href="/streamers/"><b>방송인 서버 정리</b><span>›</span></a>
    <a href="/avatar/"><b>👗 코디 시뮬레이터 (입혀보기)</b><span>›</span></a>
    <a href="/events/"><b>출시 이벤트 총정리</b><span>›</span></a>
    <a href="/ability/"><b>어빌리티 · 전직 조건</b><span>›</span></a>
    <a href="/items/"><b>아이템 도감 (검색)</b><span>›</span></a>
    <a href="/collect/"><b>수집 플래너 · 효과 합계</b><span>›</span></a>
    <a href="/craft/#rev"><b>제작 재료표 · 재료로 찾기</b><span>›</span></a>
    <a href="/boss/"><b>보스 타이머</b><span>›</span></a>
    <a href="/trade/"><b>거래 계산기 (수수료)</b><span>›</span></a>
    <a href="/backup/"><b>내 기록 백업 · 복원</b><span>›</span></a>
    <a href="/skillbook/"><b>스킬북 · 남은 재료 계산</b><span>›</span></a>
    <a href="/lifecraft/"><b>보석 · 포션 · 요리 제작</b><span>›</span></a>
    <a href="/shop/"><b>상점 · 소환 계산기</b><span>›</span></a>
    <a href="/wardrobe/"><b>의상실 보너스 · 기록</b><span>›</span></a>
    <a href="/glossary/"><b>용어 사전</b><span>›</span></a>
    <a href="/replay/"><b>일랜시아 시리즈 · 리플레이</b><span>›</span></a>
    <a href="/#tools"><b>생활 직업 계산기 · 숙제</b><span>›</span></a>
  </div></div>
</aside>"""

FOOT = """<footer>
  <div class="wrap">
    <div><h4>일랜시아노트 · 일랜시아 모바일 비공식 가이드</h4>
      <p style="margin:0">비공식 팬 사이트로 넥슨코리아, 게임듀오와 관련이 없어요. 게임 이름·이미지의 권리는 각 권리자에게 있으며 요청 시 즉시 삭제합니다. 게임 이미지 © NEXON Korea Corp. &amp; GAMEDUO Inc.</p></div>
    <div><h4>바로가기</h4><ul>""" + "".join(f'<li><a href="{u}">{n}</a></li>' for u,n in NAV) + """</ul></div>
    <div><h4>정보</h4><ul><li><a href="/about/">사이트 소개</a></li><li><a href="/privacy/">개인정보처리방침</a></li><li><a href="/terms/">이용약관</a></li><li><a href="/contact/">문의하기</a></li></ul></div>
  </div>
</footer>
<nav class="bnav" aria-label="빠른 메뉴"><a href="/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11 12 4l9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></svg>홈</a><a href="/jobs/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>직업</a><a href="/coupon/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="9" width="18" height="12" rx="1"/><path d="M3 13h18M12 9v12M12 9C9 9 7 4 10 4s2 5 2 5 0-5 2-5 1 5-2 5"/></svg>쿠폰</a><a href="/guide/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h11l3 3v13H5z"/><path d="M9 11h6M9 15h6"/></svg>가이드</a><a href="/launch/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>출시</a></nav>
<div class="toast" id="toast"></div>
<script>
(function(){
var T=new Date("2026-12-01T11:00:00+09:00"),n=new Date(),d=Math.ceil((T-n)/864e5),dd=document.getElementById("dd"),dt=document.getElementById("ddt");
if(dd){if(n>=T){dd.textContent="출시";dt.textContent="일랜시아 모바일 정식 서비스 중";}else if(d<=1&&T.toDateString()===new Date(n.getTime()).toDateString()){dd.textContent="D-DAY";}else{dd.textContent="D-"+d;}}
function toast(m){var t=document.getElementById("toast");if(!t)return;t.textContent=m;t.classList.add("on");setTimeout(function(){t.classList.remove("on")},1600);}
document.querySelectorAll(".tbl table").forEach(function(t){var h=[].map.call(t.querySelectorAll("thead th"),function(x){return x.textContent.trim()});if(h.length<3)return;t.classList.add("stk");t.querySelectorAll("tbody tr").forEach(function(r){[].forEach.call(r.children,function(c,i){c.setAttribute("data-l",h[i]||"")})})});
window.elCopy=function(s){(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(function(){toast("복사했어요")},function(){prompt("아래 내용을 복사하세요",s)});};
document.querySelectorAll("[data-share]").forEach(function(b){b.addEventListener("click",function(){var u=location.href.split("#")[0],ti=document.title;if(b.dataset.share==="native"&&navigator.share){navigator.share({title:ti,url:u}).catch(function(){});}else{elCopy(u);}});});
var p=location.pathname;document.querySelectorAll(".bnav a").forEach(function(a){var h=a.getAttribute("href");if(h==="/"?p==="/":p.indexOf(h)===0)a.classList.add("on");});
})();
</script>
</body>
</html>
"""

def faq_ld(qas):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qas]}

def faq_html(qas):
    return '<div class="faq">' + "".join(f'<details{" open" if i==0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i,(q,a) in enumerate(qas)) + '</div>'

def write(path, content):
    d = "." + path
    os.makedirs(d, exist_ok=True)
    open(d + "index.html", "w").write(content)

def img_for(j, kind):
    if kind == "fight": return f"/img/portrait/{j['slug']}.webp", f"/img/class/{j['slug']}.webp"
    return f"/img/class/{j['slug']}.webp", None

def mini_dex(cur=None):
    a = []
    for j in FIGHT: a.append(f'<a href="/jobs/{j["slug"]}/"{" class=on" if cur==j["slug"] else ""}><img src="/img/portrait/{j["slug"]}.webp" alt="" loading="lazy">{j["name"]}</a>')
    for j in LIFE: a.append(f'<a href="/jobs/{j["slug"]}/"{" class=on" if cur==j["slug"] else ""}><img src="/img/class/{j["slug"]}.webp" alt="" loading="lazy">{j["name"]}</a>')
    return '<div class="mini-dex">' + "".join(a) + '</div>'

import re as _re0
_sbsrc=open("/home/claude/elancia/sb_gen.py").read()
_SBD=eval(_sbsrc[_sbsrc.index("SB = {")+5:_sbsrc.index("\n}\n",_sbsrc.index("SB = {"))+2])
_KR={"monk":"무도가","fighter":"투사","swordmaster":"검객","assassin":"자객","archer":"궁사","swordsman":"검사","bard":"악사"}
_WA={"monk":"w0","assassin":"w1","swordsman":"w2","swordmaster":"w3","fighter":"w4","bard":"w5","archer":"w6"}
_GC={"일반":"#8a8a8a","고급":"#2f8a3a","희귀":"#2a6fc0","영웅":"#8a3fc0"}
def _skills(slug):
    L=_SBD.get(_KR.get(slug),[])
    if not L: return ""
    rows="".join('<tr><td><b style="color:%s">%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>'%(_GC.get(g,"#555"),n,g,(a or "확인 중"),(b or "확인 중")) for n,g,a,b in L)
    return '<h2 id="skills">%s 스킬 (스킬북 %d종)</h2><p>게임 스킬북 화면에서 확인한 값이에요. 스킬북을 II · III 단계로 올리면 효과가 커져요. 필요한 재료는 <a href="/skillbook/" style="color:var(--sky)">스킬북 계산기</a>에서 바로 계산돼요.</p><div class="tbl"><table><thead><tr><th>스킬</th><th>등급</th><th>II 효과</th><th>III 효과</th></tr></thead><tbody>%s</tbody></table></div>'%(_KR[slug],len(L),rows)
_LIFE={"angler":[("/map/#fish","낚시터 7곳 입장 조건"),("/collect/","낚시 수집 167개 (물고기별 효과)"),("/lifecraft/","요리 재료로 쓰는 물고기")],"miner":[("/lifecraft/","원석 → 보석 세공 재료"),("/craft/#calc","주괴 → 무기 재료 계산기"),("/map/","광부의 능선 위치")],"blacksmith":[("/craft/","무기 제작 재료표 82종"),("/craft/#rev","재료로 찾기"),("/craft/#calc","원재료 계산기")],"tailor":[("/craft/#a0","방어구(모자·상의·하의·신발) 재료"),("/craft/#mat","비단·고급 가죽 만드는 법"),("/wardrobe/","의상실 보너스")],"carpenter":[("/craft/#w4","창 · 활 · 방패 재료"),("/craft/#mat","가공목 만드는 법"),("/craft/#calc","원재료 계산기")],"jeweler":[("/lifecraft/","보석 세공 12종 (테스시온~다니온)"),("/lifecraft/","보석 계산기")],"alchemist":[("/lifecraft/","마나 포션 1~6ml"),("/lifecraft/","별의 영혼 · 별의 정수")],"stylist":[("/avatar/","코디 시뮬레이터 (모자·상의·하의·신발)"),("/wardrobe/","의상실 등록 보너스")]}
_LIFEX={"miner":'<h2 id="mine">광산 · 채광 한눈에 (12/5 정리)</h2><div class="tbl"><table><thead><tr><th>궁금한 것</th><th>정리</th></tr></thead><tbody>'
 '<tr><td><b>시작하는 법</b></td><td>발굴 어빌리티가 1이 되면 <b>\'광부의 자격\'</b> 퀘스트로 곡괭이(미너스의 픽액스)를 받아요. 사전예약 보상의 초반 성장 도움 세트로도 바로 시작할 수 있어요.</td></tr>'
 '<tr><td><b>어디서 캐나</b></td><td>로랜시아 <b>광부의 능선</b> 근처 동굴. 메뉴 이동 목록에는 낚시터만 있으니 직접 걸어가야 해요. 자동 채광이 되지만 <b>PvP 가능 구역</b>이라 주변을 살피세요 → <a href="/map/" style="color:var(--sky)">지도</a></td></tr>'
 '<tr><td><b>시간제 광산 2곳</b></td><td><b>로랜시아 광산</b>(채광 전용) · <b>에필로리아 광산</b>(상위 채광). 기본 이용 시간 7시간, <b>매주 월요일 05:00</b>에 초기화 → <a href="/growth/#timed" style="color:var(--sky)">시간제 던전 전체</a></td></tr>'
 '<tr><td><b>시간 더 쓰려면</b></td><td><b>광산 이용권</b>: 마일리지 교환소 500 마일리지 · 주 6회까지 → <a href="/shop/" style="color:var(--sky)">마일리지 교환소</a>. 출석 이벤트 보상에도 들어 있어요 → <a href="/events/" style="color:var(--sky)">이벤트</a></td></tr>'
 '<tr><td><b>무엇이 나오나</b></td><td>구리 · 철 · 금 광맥에서 원석과 발굴 경험치. <b>깊은 층일수록 금광맥</b>이 많아요(공식 소개).</td></tr>'
 '<tr><td><b>광산 안 몬스터</b></td><td>로랜시아 광산 지하에는 좀비 · 이상한 좀비가 나와요 → <a href="/monsters/" style="color:var(--sky)">몬스터 도감</a></td></tr>'
 '<tr><td><b>캔 걸 어디에</b></td><td>원석은 세공사가 보석으로 다듬어요(원석은 길드 던전·퀘스트에서도 나와요) → <a href="/lifecraft/" style="color:var(--sky)">보석 세공 12종</a></td></tr>'
 '</tbody></table></div><div class="note2">⏰ 월요일 05:00에 광산 시간이 다시 차니, 일요일까지 남은 시간을 다 쓰는 게 이득이에요.</div>'}
_LIFEQ={"miner":[("일랜시아 모바일 광산은 언제 초기화되나요?","로랜시아 광산과 에필로리아 광산 모두 매주 월요일 05:00에 초기화되고, 기본 이용 시간은 7시간이에요. 더 쓰려면 광산 이용권(마일리지 500, 주 6회)을 써요."),("광산(채광)은 어디서 하나요?","로랜시아 광부의 능선 근처 동굴에서 해요. 발굴 어빌리티 1이 되면 '광부의 자격' 퀘스트로 곡괭이를 받아요. PvP 가능 구역이라 주의하세요.")]}
def _life(slug):
    L=_LIFE.get(slug)
    if not L: return ""
    return '<h2 id="tools">이 직업에 바로 쓰는 정보</h2><div class="grid2c">'+"".join('<a class="box" href="%s" style="text-decoration:none"><b>%s ›</b></a>'%(u,t) for u,t in L)+'</div>'
exec(open("/home/claude/elancia/mastery_data.py",encoding="utf-8").read())
pages = ["/"]

# ---------- 직업 상세 ----------
allj = [(j,"fight") for j in FIGHT] + [(j,"life") for j in LIFE]
for idx,(j,kind) in enumerate(allj):
    path = f"/jobs/{j['slug']}/"; pages.append(path)
    pic, play = img_for(j, kind)
    n = j["name"]
    if kind == "fight":
        title = f"일랜시아 모바일 {n} 정보·추천 | {j['role']} | 일랜시아노트"
        desc = f"일랜시아 모바일 {n}: {j['weapon']}을 쓰는 {j['role']}. 플레이 스타일, 파티 역할, 이런 분께 추천, 주의할 점 정리."
        qas = [(f"일랜시아 모바일 {n}은 어떤 직업인가요?", j["one"] + " " + j["style"]),
               (f"{n}은 어떤 분께 추천하나요?", " / ".join(j["good"])),
               (f"{n}은 파티에서 어떤 역할인가요?", j["party"])]
        body = f"""
<div class="jobhead"><img src="{pic}" alt="일랜시아 모바일 {n}"><div>
<dl><dt>역할</dt><dd>{j['role']}</dd><dt>무기</dt><dd>{j['weapon']}</dd><dt>사거리</dt><dd>{j['range']}</dd><dt>구분</dt><dd>전투 직업</dd></dl>
<div class="tags">{''.join(f'<span class="tag">{E(t)}</span>' for t in j['tags'])}</div>
<p style="margin:14px 0 0;color:var(--ink);font-weight:600">{E(j['one'])}</p></div></div>
<h2>플레이 스타일</h2><p>{E(j['style'])}</p>
<div class="shot"><img src="{play}" alt="{n} 플레이 화면" loading="lazy"></div>
<h2>파티에서의 역할</h2><p>{E(j['party'])}</p>
<h2>이런 분께 추천해요</h2><ul>{''.join(f'<li>{E(g)}</li>' for g in j['good'])}</ul>
<h2>알아두면 좋은 점</h2><ul>{''.join(f'<li>{E(c)}</li>' for c in j['care'])}</ul>
{_skills(j['slug'])}
{_mast(j['slug'])}
<h2 id="grow">육성 순서</h2><ol><li><b>전직</b>: 무기 어빌리티를 올려 직업을 바꿔요 → <a href="/ability/" style="color:var(--sky)">전직 조건 보기</a></li><li><b>무기</b>: 같은 계열 무기를 제작해 등급을 올려요 → <a href="/craft/#{_WA.get(j['slug'],'w0')}" style="color:var(--sky)">{j['weapon']} 제작 재료</a></li><li><b>스킬북</b>: 위 스킬을 II → III로 올려요 → <a href="/skillbook/" style="color:var(--sky)">남은 재료 계산</a></li><li><b>수집</b>: 쓰지 않는 장비·물고기·탈것으로 능력치를 영구로 올려요 → <a href="/collect/" style="color:var(--sky)">수집 플래너</a></li></ol>
<div class="note2">맞는 직업인지 헷갈리면 <a href="/test/" style="color:var(--sky)">🎯 직업 테스트</a>로 확인해 보세요.</div>
<h2>자주 묻는 질문</h2>{faq_html(qas)}"""
    else:
        title = f"일랜시아 모바일 {n} 생활 직업 정보 | {j['role']} | 일랜시아노트"
        desc = f"일랜시아 모바일 생활 직업 {n}: {j['one']} 하는 일, 연계되는 직업, 시작 팁 정리."
        qas = [(f"일랜시아 모바일 {n}은 무엇을 하나요?", j["one"] + " " + j["style"]),
               (f"{n}과 함께 키우면 좋은 직업은?", j["link"])] + _LIFEQ.get(j["slug"],[])
        if j["slug"]=="miner":
            title = "일랜시아 모바일 광산·채광 총정리: 광부 시작법·시간제 광산 초기화·광산 이용권 | 일랜시아노트"
            desc = "일랜시아 모바일 광산 정리. 광부의 자격 퀘스트로 곡괭이 받기, 광부의 능선 채광(PvP 주의), 로랜시아·에필로리아 광산 매주 월 05:00 초기화, 광산 이용권, 원석 쓰는 곳."
        body = f"""
<div class="jobhead"><img src="{pic}" alt="일랜시아 모바일 {n}"><div>
<dl><dt>분류</dt><dd>생활 직업 · {j['role']}</dd><dt>도구</dt><dd>{j['weapon']}</dd></dl>
<div class="tags">{''.join(f'<span class="tag">{E(t)}</span>' for t in j['tags'])}</div>
<p style="margin:14px 0 0;color:var(--ink);font-weight:600">{E(j['one'])}</p></div></div>
<h2>하는 일</h2><p>{E(j['style'])}</p>
<h2>연계와 시작 팁</h2><p>{E(j['link'])}</p>
<p>목표 숙련도까지 며칠이 걸릴지는 <a href="/#calc" style="color:var(--sky)">생활 직업 목표 계산기</a>로 미리 계산해 보세요.</p>
{_LIFEX.get(j['slug'],'')}
{_life(j['slug'])}
<h2>자주 묻는 질문</h2>{faq_html(qas)}"""
    prev = allj[idx-1][0]; nxt = allj[(idx+1) % len(allj)][0]
    html_ = head(title, desc, path, [faq_ld(qas)], pic) + phero(path, f"일랜시아 모바일 {n}", E(j["one"])) + f"""
<div class="wrap art" id="main"><main>{body}
<h2>다른 직업 보기</h2>{mini_dex(j['slug'])}
<div class="pnav"><a href="/jobs/{prev['slug']}/"><span>‹ 이전 직업</span>{prev['name']}</a><a href="/jobs/{nxt['slug']}/" style="text-align:right"><span>다음 직업 ›</span>{nxt['name']}</a></div>
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT
    write(path, html_)

# ---------- 직업 도감 ----------
path="/jobs/"; pages.append(path)
cards = "".join(f'<article class="job"><a href="/jobs/{j["slug"]}/"><div class="im"><img src="/img/portrait/{j["slug"]}.webp" alt="{j["name"]}" loading="lazy"><span class="tag">{j["range"]}</span></div><div class="tx"><b>{j["name"]}</b><span>{E(j["one"])}</span></div></a></article>' for j in FIGHT)
cards2 = "".join(f'<article class="job"><a href="/jobs/{j["slug"]}/"><div class="im"><img src="/img/class/{j["slug"]}.webp" alt="{j["name"]}" loading="lazy"><span class="tag">{j["role"]}</span></div><div class="tx"><b>{j["name"]}</b><span>{E(j["one"])}</span></div></a></article>' for j in LIFE)
qas=[("일랜시아 모바일 직업은 몇 개인가요?","전투 직업 7종(무도가, 투사, 검객, 자객, 궁사, 검사, 악사)과 생활 직업 8종(자연인, 광부, 미용사, 대장장이, 재단사, 목공사, 세공사, 연금술사)으로 모두 15종이에요."),("전투 직업과 생활 직업은 어떻게 다른가요?","전투 직업은 사냥과 던전에서 싸우는 역할이고, 생활 직업은 낚시·채광·제작처럼 재료를 모으고 물건을 만드는 역할이에요.")]
write(path, head("일랜시아 모바일 직업 도감: 전투 7종·생활 8종 총정리 | 일랜시아노트","일랜시아 모바일 직업 15종 총정리. 무도가, 투사, 검객, 자객, 궁사, 검사, 악사와 생활 직업 8종의 역할, 무기, 특징을 한눈에.",path,[faq_ld(qas)]) + phero(path,"일랜시아 모바일 직업 도감","전투 직업 7종과 생활 직업 8종을 한눈에. 카드를 누르면 직업별 상세 정보로 이동해요.") + f"""
<div class="wrap art" id="main"><main>
<h2>전투 직업 7종</h2><div class="dex">{cards}</div>
<h2>생활 직업 8종</h2><div class="dex">{cards2}</div>
<div class="note2">어떤 직업을 고를지 고민된다면 <a href="/recommend/" style="color:var(--sky)">직업 추천</a>에서 원하는 플레이에 맞는 직업을 찾아보세요.</div>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)

# ---------- 직업 추천 ----------
path="/recommend/"; pages.append(path)
rows=[("혼자서 강하게","swordmaster","기절과 강한 일격, 1대1에서 가장 강한 직업"),("파티의 방패","swordsman","높은 방어력과 보호막으로 동료를 지키는 탱커"),("힐러 · 서포터","bard","하프로 회복하고 파티 전체를 강화"),("멀리서 안전하게","archer","원거리 활 공격, 속박과 출혈로 소모전"),("빠르고 시원하게","monk","빠른 연타와 광역 공격으로 몰아치는 사냥"),("한 방 치명타","assassin","은신으로 접근해 단검 치명타, 중독·침묵"),("적을 묶어 두기","fighter","긴 사거리 창으로 속박, 필살기 '심판의 창'")]
byslug={j["slug"]:j for j in FIGHT}
tbl="".join(f'<tr><td>{a}</td><td><a class="pick" href="/jobs/{s}/">{byslug[s]["name"]}</a></td><td>{r}</td></tr>' for a,s,r in rows)
qas=[("일랜시아 모바일 초보에게 추천하는 직업은?","맞지 않고 안전하게 싸울 수 있는 궁사, 그리고 잘 죽지 않는 검사가 처음 시작하기에 부담이 적어요."),("일랜시아 모바일 솔로 플레이 추천 직업은?","단일 대상에 강한 검객이나 광역 사냥이 빠른 무도가가 혼자 사냥하기 좋아요."),("파티에서 인기 있는 직업은?","탱커인 검사와 힐러인 악사는 파티 던전·길드 던전에서 늘 필요해서 파티 구하기가 쉬워요.")]
write(path, head("일랜시아 모바일 직업 추천: 초보·솔로·파티별 추천 직업 | 일랜시아노트","일랜시아 모바일 어떤 직업을 할까? 초보, 솔로, 파티, 힐러, 원거리 등 원하는 플레이별 추천 직업과 이유, 파티 조합까지.",path,[faq_ld(qas)]) + phero(path,"일랜시아 모바일 직업 추천","원하는 플레이 방식에 맞춰 골라 드려요. 공식 소개의 역할을 기준으로 정리했어요.") + f"""
<div class="wrap art" id="main"><main>
<h2>플레이별 추천</h2><div class="tbl"><table><thead><tr><th>이런 분께</th><th>추천</th><th>이유</th></tr></thead><tbody>{tbl}<tr><td>싸움보다 생활</td><td><a class="pick" href="/jobs/angler/">자연인</a> · <a class="pick" href="/jobs/miner/">광부</a></td><td>낚시와 채광으로 재료를 모아 요리·제작으로 연결</td></tr></tbody></table></div>
<h2>처음이라면</h2>
<div class="grid2c"><div class="box"><b><a href="/jobs/archer/">궁사</a></b><p>멀리서 싸워서 맞을 일이 적어요. 조작이 익숙하지 않아도 부담이 적어요.</p></div><div class="box"><b><a href="/jobs/swordsman/">검사</a></b><p>방어력이 높고 보호막이 있어 잘 죽지 않아요. 파티에서도 늘 환영받아요.</p></div></div>
<h2>파티 조합 예시</h2>
<p>파티 던전은 난이도 1~10단계로 보스의 기믹을 풀어야 하고, 길드 던전은 5단계로 방을 하나씩 비우며 나아가요. 기본은 <b>버티는 사람 + 살리는 사람 + 때리는 사람</b>이에요.</p>
<div class="grid2c"><div class="box"><b>안정형</b><p><a href="/jobs/swordsman/">검사</a> + <a href="/jobs/bard/">악사</a> + <a href="/jobs/archer/">궁사</a> + <a href="/jobs/swordmaster/">검객</a></p></div><div class="box"><b>속도형</b><p><a href="/jobs/swordsman/">검사</a> + <a href="/jobs/bard/">악사</a> + <a href="/jobs/monk/">무도가</a> + <a href="/jobs/fighter/">투사</a></p></div></div>
<div class="note2">직업별 실제 스킬은 각 직업 페이지의 스킬 표에서 볼 수 있어요. 나에게 맞는 직업은 <a href="/test/" style="color:var(--sky)">직업 테스트</a>로 찾아보세요.</div>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
<h2>직업 바로가기</h2>{mini_dex()}
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)

# ---------- 출시일 ----------
path="/release/"; pages.append(path)
qas=[("일랜시아 모바일 출시일은 언제인가요?","2026년 12월 1일 오전 11시에 정식 출시해요."),("사전 다운로드는 언제부터인가요?","11월 27일 0시부터 사전 다운로드와 캐릭터 사전 생성이 열렸어요. 사전 생성은 모바일에서만 할 수 있어요."),("어떤 기기에서 할 수 있나요?","안드로이드, iOS, PC 런처를 지원해요."),("누가 만들었나요?","넥슨의 클래식 IP 개방 프로젝트 '넥슨 리플레이'로 게임듀오가 개발·서비스해요.")]
write(path, head("일랜시아 모바일 출시일·오픈 시간: 12월 1일 오전 11시 정식 출시 | 일랜시아노트","일랜시아 모바일 오픈 시간은 2026년 12월 1일 오전 11시(정식 출시 완료). 사전예약, 사전 다운로드, 캐릭터 사전 생성 일정과 지원 기기 정리.",path,[faq_ld(qas)]) + phero(path,"일랜시아 모바일 출시일","2026년 12월 1일(화) 오전 11시 정식 출시. 11월 27일부터 사전 다운로드와 캐릭터 사전 생성이 열려요.") + f"""
<div class="wrap art" id="main"><main>
<h2>일정 한눈에</h2>
<div class="tbl"><table><thead><tr><th>날짜</th><th>내용</th></tr></thead><tbody>
<tr><td>2026년 5월</td><td>넥슨 클래식 IP 개방 프로젝트 '넥슨 리플레이' 공개</td></tr>
<tr><td>10월 22일</td><td>사전예약 시작 (공식 홈페이지 · 구글 플레이 · 앱스토어)</td></tr>
<tr><td>11월 27일 0시</td><td>사전 다운로드 · 캐릭터 사전 생성 (모바일 전용, 닉네임 선착순) · 사전예약 30만 돌파</td></tr>
<tr><td>11월 27일</td><td>8개 서버 7시간 24분 만에 마감, 신규 서버 슈브-1~4 추가</td></tr>
<tr><td>11월 30일</td><td>앱스토어 무료 게임 1위</td></tr>
<tr><td>12월 1일 11:00</td><td>정식 출시 (안드로이드 · iOS · PC 런처)</td></tr>
<tr><td>12월 3일</td><td>업데이트: 파티 던전 개편 · 반복 업적 추가 · 버그 수정</td></tr>
<tr><td>12월 8일</td><td>신규 서버 <b>크투가</b> 오픈 (구글 플레이 공식 안내)</td></tr>
</tbody></table></div>
<h2>지원 기기</h2><p>안드로이드와 iOS에 더해 PC 런처도 지원해요. 휴대폰과 PC를 오가며 할 수 있어요.</p>
<h2>출시 전에 할 일</h2><ul><li>사전예약 확인과 미니게임 '로랜시아 살펴보기'</li><li>11월 27일 사전 다운로드, 캐릭터 이름 선점</li><li><a href="/recommend/" style="color:var(--sky)">직업 추천</a>으로 시작할 직업 정하기</li></ul>
<p>자세한 순서는 <a href="/guide/" style="color:var(--sky)">초보 가이드</a>에 정리했어요.</p>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)

# ---------- 쿠폰·보상 ----------
path="/coupon/"; pages.append(path)
qas=[("게임 허브 일일 보상은 뭔가요?","게임듀오 공식 게임 허브(hub.el.gameduo.net)에 로그인하면 14일 동안 매일 무료 보상을 받을 수 있어요. 별의 영혼, 갈리드, 펫·탈것 소환권, 강화 주문서 등이 게임 안 우편으로 와요."),
("일랜시아 모바일 쿠폰이 있나요?","네. 출시 기념 공식 쿠폰 ELOPEN1201 (힐링포션 2ml 200개)이 12월 15일까지예요. 게임 안이 아니라 공식 게임 허브(hub.el.gameduo.net)의 '코드 교환' 메뉴에서 입력하고, 보상은 게임 안 우편으로 와요."),("쿠폰은 어디에 입력하나요?","게임 안 설정이 아니라 공식 게임 허브(hub.el.gameduo.net)에 로그인한 뒤 '코드 교환' 메뉴에 입력해요. 입력 후 게임에 들어가 우편함에서 받으세요."),("사전예약 보상은 무엇인가요?","탈것 '비눗방울', 꽃무늬 의상 세트(소매 상의·반바지), 초반 성장 도움 세트, 미끼 100개예요."),("사전예약을 안 해도 보상을 받나요?","공식 안내에 따르면 출시 후 모든 신규 모험가에게 계정당 1회 우편으로 지급돼요.")]
rw=[("bubble","탈것 '비눗방울'","사전예약 한정 클래식 탈것"),("flower","꽃무늬 의상 세트","꽃무늬 소매 상의 + 꽃무늬 반바지"),("starter","초반 성장 도움 세트","물약과 낚싯대·곡괭이 등 초반 도구"),("bait","미끼 100개","낚시를 바로 시작할 수 있어요")]
rwh="".join(f'<div class="box" style="padding:0;overflow:hidden"><img src="/img/reward/{k}.webp" alt="{n}" style="width:100%;aspect-ratio:16/9;object-fit:cover"><div style="padding:12px 14px"><b>{n}</b><p>{d}</p></div></div>' for k,n,d in rw)
write(path, head("일랜시아 모바일 쿠폰·게임 허브 일일 보상·사전예약 보상 총정리 | 일랜시아노트","일랜시아 모바일 쿠폰 코드와 사전예약 보상(비눗방울 탈것, 꽃무늬 의상, 성장 도움 세트, 미끼 100개) 정리. 공식 확인된 쿠폰만 올려요.",path,[faq_ld(qas)]) + phero(path,"일랜시아 모바일 쿠폰 · 사전예약 보상","공식 채널에서 확인된 쿠폰만 올려요. 북마크해 두면 새 쿠폰을 가장 빨리 확인할 수 있어요.") + f"""
<div class="wrap art" id="main"><main>
<h2>쿠폰 코드</h2>
<div class="box" style="margin:10px 0;border:2px solid var(--gold)"><div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><span style="font-size:1.6em;font-weight:900;letter-spacing:1px;font-family:monospace" id="cpn1">ELOPEN1201</span><button type="button" class="btn sm" onclick="navigator.clipboard.writeText('ELOPEN1201');this.textContent='복사됨 ✓'" style="padding:8px 14px;border-radius:9px;font-weight:800">복사</button><span class="tag" style="background:#e0412f;color:#fff" id="cpdd">12/15까지</span><label style="display:flex;gap:6px;align-items:center;font-weight:800;margin-left:auto"><input type="checkbox" id="cpgot" style="width:22px;height:22px">받았어요</label></div>
<p style="margin:8px 0 0">🎁 <strong>힐링포션(2ml) 200개</strong> · 모든 이용자 · 계정당 1회<br>📍 입력하는 곳: <a href="https://hub.el.gameduo.net" target="_blank" rel="noopener" style="color:var(--sky)"><strong>공식 게임 허브</strong></a> → <strong>코드 교환</strong> (게임 안이 아니에요) → 게임 우편함에서 받기<br><small>출시 하루 만에 애플 앱스토어 매출 2위 기념 쿠폰 · 게임듀오 보도자료 기준</small></p></div>
<script>(function(){{var e=document.getElementById("cpdd"),d=Math.ceil((new Date("2026-12-15T23:59:59+09:00")-new Date())/864e5);if(e)e.textContent=d>0?"12/15까지 · D-"+d:(d==0?"오늘 마감!":"기간 끝");var c=document.getElementById("cpgot");try{{c.checked=localStorage.getItem("el_cp_ELOPEN1201")=="1"}}catch(x){{}}c.onchange=function(){{try{{localStorage.setItem("el_cp_ELOPEN1201",c.checked?"1":"0")}}catch(x){{}}}}}})();</script>
<h3>쿠폰 넣는 순서 (1분)</h3><ol><li>위 <b>복사</b> 버튼 누르기</li><li><a href="https://hub.el.gameduo.net" target="_blank" rel="noopener" style="color:var(--sky)">게임 허브</a> 접속 → 게임 계정으로 로그인</li><li><b>코드 교환</b> 메뉴 → 붙여넣기 → 서버·캐릭터 고르고 확인</li><li>게임에 들어가 <b>우편함</b>에서 받기</li></ol>
<p>허브에 들어간 김에 <b>14일 출석 보상</b>도 같이 받으세요. 새 쿠폰이 나오면 이 자리에 가장 먼저 올릴게요.</p>
<h2 id="hub">공식 게임 허브 일일 보상 (14일)</h2>
<p>게임듀오 공식 <a href="https://hub.el.gameduo.net/ko" target="_blank" rel="noopener" style="color:var(--sky)">게임 허브</a>에 로그인해서 매일 받는 무료 보상이에요. 받은 보상은 게임 안 우편함으로 와요. 받은 날을 체크해 두면 이 기기에 저장돼요.</p>
<div class="hubprog"><div><i id="hubbar"></i></div><span id="hubtxt">0 / 14일</span></div>
<div class="hubgrid"><label class="hubd" data-d="1"><input type="checkbox"><b>1일차</b><span>별의 영혼 <em>x1</em></span></label><label class="hubd" data-d="2"><input type="checkbox"><b>2일차</b><span>갈리드 <em>x5,000</em></span></label><label class="hubd" data-d="3"><input type="checkbox"><b>3일차</b><span>소박한 펫 소환권 <em>x2</em></span></label><label class="hubd" data-d="4"><input type="checkbox"><b>4일차</b><span>방어구 강화 주문서 <em>x2</em></span></label><label class="hubd" data-d="5"><input type="checkbox"><b>5일차</b><span>소박한 탈것 소환권 <em>x2</em></span></label><label class="hubd" data-d="6"><input type="checkbox"><b>6일차</b><span>무기 강화 주문서 <em>x2</em></span></label><label class="hubd" data-d="7"><input type="checkbox"><b>7일차</b><span>은은한 펫 소환권 <em>x3</em></span></label><label class="hubd" data-d="8"><input type="checkbox"><b>8일차</b><span>갈리드 <em>x5,000</em></span></label><label class="hubd" data-d="9"><input type="checkbox"><b>9일차</b><span>소박한 펫 소환권 <em>x3</em></span></label><label class="hubd" data-d="10"><input type="checkbox"><b>10일차</b><span>오란의 깃 <em>x10</em></span></label><label class="hubd" data-d="11"><input type="checkbox"><b>11일차</b><span>소박한 탈것 소환권 <em>x3</em></span></label><label class="hubd" data-d="12"><input type="checkbox"><b>12일차</b><span>갈리드 <em>x10,000</em></span></label><label class="hubd" data-d="13"><input type="checkbox"><b>13일차</b><span>갑옷 강화 주문서 <em>x2</em></span></label><label class="hubd" data-d="14"><input type="checkbox"><b>14일차</b><span>은은한 탈것 소환권 <em>x3</em></span></label></div>
<p style="margin-top:10px"><a class="btn pri sm" href="https://hub.el.gameduo.net/ko" target="_blank" rel="noopener">오늘 보상 받으러 가기 ↗</a> <button type="button" class="btn sec sm" id="hubreset">체크 초기화</button></p>
<style>.hubgrid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}}.hubd{{display:flex;flex-direction:column;gap:2px;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--card);cursor:pointer;position:relative;box-shadow:0 1px 0 #e9dcb9}}.hubd input{{position:absolute;right:10px;top:10px;width:18px;height:18px}}.hubd b{{font-size:13px;color:var(--goldtx)}}.hubd span{{font-size:14px;font-weight:600;color:var(--ink)}}.hubd em{{font-style:normal;color:var(--jade)}}.hubd.on{{background:#e6f0da;border-color:#b9d29f}}.hubd.on span{{text-decoration:line-through;color:var(--dim)}}.hubprog{{display:flex;align-items:center;gap:10px;margin:6px 0 12px}}.hubprog div{{flex:1;height:10px;background:#efe5cb;border-radius:99px;overflow:hidden;border:1px solid var(--line)}}.hubprog i{{display:block;height:100%;width:0;background:linear-gradient(90deg,#5d8c3e,#8fbf5a);transition:width .3s}}.hubprog span{{font-size:13px;font-weight:700;color:var(--forest2)}}</style>
<script>(function(){{var K="el_hub14",s;try{{s=JSON.parse(localStorage.getItem(K)||"[]")}}catch(e){{s=[]}}var L=document.querySelectorAll(".hubd");function draw(){{var n=0;L.forEach(function(l){{var d=+l.dataset.d,on=s.indexOf(d)>-1;l.classList.toggle("on",on);l.querySelector("input").checked=on;if(on)n++}});document.getElementById("hubbar").style.width=(n/14*100)+"%";document.getElementById("hubtxt").textContent=n+" / 14일"+(n===14?" 완료!":"")}}L.forEach(function(l){{l.querySelector("input").addEventListener("change",function(e){{var d=+l.dataset.d;s=e.target.checked?s.concat(d):s.filter(function(x){{return x!==d}});try{{localStorage.setItem(K,JSON.stringify(s))}}catch(e){{}}draw()}})}});document.getElementById("hubreset").onclick=function(){{s=[];try{{localStorage.removeItem(K)}}catch(e){{}}draw()}};draw()}})();</script>
<h2>슈퍼젬 (유료 재화)</h2><p>게임 허브의 슈퍼젬 상점에서 원화로 살 수 있어요. 공식 상점 기준으로 모든 상품에 <b>5% 보너스</b>가 붙어요.</p>
<div class="tbl"><table><thead><tr><th>가격</th><th>슈퍼젬</th><th>보너스</th></tr></thead><tbody><tr><td>4,500원</td><td>4,500</td><td>+225</td></tr><tr><td>12,000원</td><td>12,000</td><td>+600</td></tr><tr><td>33,000원</td><td>33,000</td><td>+1,650</td></tr><tr><td>55,000원</td><td>55,000</td><td>+2,750</td></tr><tr><td>99,000원</td><td>99,000</td><td>+4,950</td></tr><tr><td>165,000원 ~ 990,000원</td><td>165,000 ~ 990,000</td><td>+5%</td></tr></tbody></table></div>
<div class="note2">12월 1일 공식 게임 허브(hub.el.gameduo.net) 기준이에요. 보상과 가격은 바뀔 수 있어요.</div>
<h2>새 쿠폰 가장 빨리 받는 법</h2><ul><li>이 페이지를 북마크하거나 휴대폰 홈 화면에 추가해 두세요.</li><li>공식 <a href="https://pf.kakao.com/_rxaFxiX/friend" target="_blank" rel="noopener" style="color:var(--sky)">카카오톡 채널</a>을 친구 추가하면 쿠폰 공지를 받을 수 있어요.</li><li>쿠폰이 나오면 코드 옆 <b>복사</b> 버튼으로 바로 복사할 수 있게 올려 드릴게요.</li></ul>
<h2>사전예약 보상</h2><p>사전예약 여부와 관계없이 출시 후 모든 신규 모험가에게 계정당 1회, 게임 안 우편으로 지급돼요.</p>
<div class="grid2c">{rwh}</div>
<h2>보상 활용 팁</h2><ul><li>미끼 100개로 첫날부터 <a href="/jobs/angler/" style="color:var(--sky)">자연인(낚시)</a>을 시작할 수 있어요.</li><li>초반 성장 도움 세트의 도구로 <a href="/jobs/miner/" style="color:var(--sky)">광부</a> 채광도 바로 해 볼 수 있어요.</li></ul>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)

# ---------- 초보 가이드 ----------
path="/guide/"; pages.append(path)
qas=[("일랜시아 모바일 처음에 뭐부터 하나요?","우편함 보상과 쿠폰(ELOPEN1201)부터 받고, 메인 퀘스트를 따라가며 무기 어빌리티 15에서 바로 전직하세요. 그다음 시간제 사냥터 1시간, 잘 때 AI 모드가 기본 루틴이에요."),("전직은 언제 하나요?","무기 어빌리티 15(생활은 5)가 되면 바로 전직 버튼을 누르세요. 안 누르면 경험치가 멈추고 숙련 포인트가 쌓이지 않아요."),("자동 사냥이 되나요?","AI 모드로 게임을 꺼도 최대 24시간 자동 사냥이 이어져요. 물약은 체력 20% 이하 자동 사용으로 두세요."),("하루에 꼭 할 일은?","우편함, 게임 허브 출석, 시간제 사냥터(매일 05:00 초기화), 일일 의뢰(09:00 초기화), 미끼 200개 구매, 필드 보스 시간 확인, 잘 때 AI 모드예요.")]
GS=[("우편함 · 쿠폰 받기","우편함에서 사전예약 보상 4종을 받고, 게임 허브 '코드 교환'에 쿠폰 <strong>ELOPEN1201</strong>(힐링포션 200개, 12/15까지)을 넣으세요.","/coupon/","쿠폰 받는 법"),
("탈것 '비눗방울' 장착","이동이 확 빨라져요. 가방에서 바로 장착하세요.","/collect/","탈것·펫 도감"),
("직업 정하기","혼자 키우면 궁사, 파티에 바로 끼고 싶으면 악사·검사가 무난해요. 모르겠으면 테스트로 3문제 만에 골라요.","/test/","직업 테스트"),
("메인 퀘스트 따라가기","마을·사냥터 위치를 자연스럽게 익혀요. 33·38·42번 등에서 선택 상자가 나오니 받자마자 열어서 끼우세요.","/mainquest/","번호별 보상 상자"),
("어빌리티 15 → 바로 전직","가장 중요해요. 안 누르면 경험치가 멈추고 숙련(JP)이 안 쌓여요.","/ability/","전직 조건"),
("숙련(JP) 찍기","직업 레벨이 오르면 JP가 생겨요. 직업별 추천 순서대로 찍으세요.","/mastery/","직업 숙련 추천"),
("루카의 사냥 시험","초반에 가장 많이 막히는 곳. 버프 물약 + 손 조작으로 깨고, 안 되면 AI 모드로 키운 뒤 다시.","/quests/#luka","깨는 법"),
("시간제 사냥터 1시간","하수도·숲은 매일 05:00 초기화. 일반 필드보다 경험치·재료가 훨씬 많아요.","/growth/#timed","시간제 8곳"),
("잘 때 AI 모드","게임을 꺼도 최대 24시간 사냥. 내 전투력보다 300 낮은 곳에 세워 두세요.","/growth/#hunt","내 전투력 사냥터"),
("낚시 · 수집 시작","낚싯대는 파란 느낌표 퀘스트로 무료. 잡은 물고기와 장비를 수집에 넣으면 능력치가 영구로 올라요.","/fishing/","낚시 공략")]
st="".join(f'<label class="box gstep" style="display:flex;gap:12px;align-items:flex-start;margin:8px 0;cursor:pointer"><input type="checkbox" data-g="g{i}" style="width:24px;height:24px;flex:none;margin-top:2px"><span style="flex:1"><strong style="font-size:1.08em">{i+1}. {a}</strong><br>{b}<br><a href="{u}" style="color:var(--sky);font-weight:700">{l} ›</a></span></label>' for i,(a,b,u,l) in enumerate(GS))
write(path, head("일랜시아 모바일 초보 가이드: 첫날 할 일 10단계·전직·루카 시험·AI 모드 | 일랜시아노트","일랜시아 모바일 처음 시작하는 법 10단계. 우편함·쿠폰 받기, 직업 고르기, 어빌리티 15 전직, 숙련 찍기, 루카의 사냥 시험, 시간제 사냥터, AI 모드, 낚시·수집까지 체크하며 따라 하기.",path,[faq_ld(qas)]) + phero(path,"일랜시아 모바일 초보 가이드","처음이라면 이 10단계만 체크하며 따라 하세요.") + f"""
<div class="wrap art" id="main"><main>
<div class="note2" id="gprog" style="margin:4px 0 10px;font-size:1.05em"></div>
<h2 id="first">첫날 10단계 (체크하며 따라 하기)</h2>{st}
<h2 id="daily">매일 할 일</h2><ul><li><b>05:00</b> 시간제 사냥터 초기화 → 하수도·숲 1시간씩</li><li><b>09:00</b> 일일 의뢰판 초기화 → 하루 3번 수락, 무료 새로고침 2번</li><li>우편함 · 게임 허브 출석 보상</li><li>가토고에게 미끼 200개 사기 → <a href="/fishing/" style="color:var(--sky)">낚시</a></li><li>필드 보스 시간 확인 → <a href="/boss/" style="color:var(--sky)">보스 시간표</a></li><li>길드 출석 · 방랑 상인 찾기 · 파티 던전</li><li>잘 때 AI 모드 켜기</li></ul>
<p>매일 체크는 <a href="/#todo" style="color:var(--sky)">오늘의 숙제</a>에서 할 수 있어요. 날짜가 바뀌면 자동으로 초기화돼요.</p>
<h2 id="mistake">초보가 많이 하는 실수 5가지</h2><ol><li><b>전직 버튼을 안 누름</b> → 어빌리티 15에서 경험치가 멈춰요</li><li><b>딱딱한 감자를 팔아 버림</b> → 방랑 상인 퀘스트가 막혀요</li><li><b>장비를 상점에 팔아 버림</b> → 수집에 넣으면 능력치가 영구로 올라요</li><li><b>너무 높은 사냥터에 AI 모드</b> → 빗나감과 물약만 늘어요. 1~2방에 잡히는 곳으로</li><li><b>쿠폰을 게임 안에서 찾음</b> → 쿠폰은 게임 허브 '코드 교환'에 넣어요</li></ol>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
<script>(function(){{var K="el_guide",S={{}};try{{S=JSON.parse(localStorage.getItem(K)||"{{}}")}}catch(e){{}}var B=document.querySelectorAll("[data-g]");function up(){{var n=0;B.forEach(function(b){{if(b.checked)n++}});var nx=[].find.call(B,function(b){{return!b.checked}});document.getElementById("gprog").innerHTML="✅ 초보 단계 <b>"+n+" / "+B.length+"</b> 완료"+(nx?" · 다음: <strong>"+nx.parentNode.querySelector("strong").textContent+"</strong>":" 🎉 초보 졸업! → <a href=\'/growth/\' style=\'color:var(--sky)\'>육성 공략</a>")}}B.forEach(function(b){{b.checked=!!S[b.dataset.g];b.onchange=function(){{S[b.dataset.g]=b.checked?1:0;try{{localStorage.setItem(K,JSON.stringify(S))}}catch(e){{}}up()}}}});up()}})();</script>
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)

# ---------- 원작 비교 ----------
path="/compare/"; pages.append(path)
qas=[("일랜시아 모바일은 원작과 같나요?","도트 그래픽과 마을, 자유로운 성장은 그대로 가져왔고, 직업별 전용 스킬, 협동 던전, 필드 보스, AI 모드가 새로 들어갔어요."),("원작 일랜시아는 언제 나왔나요?","1999년 넥슨이 서비스를 시작한 초창기 MMORPG이고, 지금도 서비스 중이에요.")]
write(path, head("일랜시아 모바일 vs 원작 일랜시아: 달라진 점 비교 | 일랜시아노트","1999년 원작 PC 일랜시아와 일랜시아 모바일 비교. 그래픽, 직업, 스킬, 생활 콘텐츠, 협동 던전, AI 모드까지 달라진 점 정리.",path,[faq_ld(qas)]) + phero(path,"원작 일랜시아와 무엇이 달라졌나","1999년 PC 원작과 2026년 모바일판을 공개된 정보로 비교했어요.") + f"""
<div class="wrap art" id="main"><main>
<h2>비교표</h2><div class="tbl"><table><thead><tr><th>항목</th><th>원작 (1999, PC)</th><th>일랜시아 모바일</th></tr></thead><tbody>
<tr><td>그래픽</td><td>2D 도트</td><td class="hi">원작 도트 그래픽 유지</td></tr>
<tr><td>마을·사냥터</td><td>로랜시아, 에필로리아 등</td><td class="hi">원작 지역 구현</td></tr>
<tr><td>직업</td><td>전직해도 플레이 차이가 크지 않음</td><td class="hi">전투 7종, 직업별 고유 콘셉트</td></tr>
<tr><td>스킬</td><td>어빌리티 수련 중심</td><td class="hi">스킬북으로 배우는 직업 전용 스킬</td></tr>
<tr><td>생활</td><td>낚시, 채광, 요리, 제작</td><td class="hi">생활 직업 8종</td></tr>
<tr><td>협동</td><td>자유로운 파티 사냥</td><td class="hi">파티 던전(1~10단계), 길드 던전(5단계), 필드 보스 3종</td></tr>
<tr><td>편의</td><td>PC 키보드·마우스</td><td class="hi">AI 모드(최대 24시간 자동 사냥), 절전 모드</td></tr>
<tr><td>개발·운영</td><td>넥슨</td><td class="hi">게임듀오 (넥슨이 원작 리소스 제공)</td></tr>
</tbody></table></div>
<h2>원작 일랜시아는 어떤 게임이었나</h2><p>정해진 성장 경로 없이 원하는 무기를 쓰고 직업을 바꾸며 캐릭터를 키우는 게임이었어요. 낚시, 채광, 요리, 제작 같은 어빌리티로 성장하는 재미가 컸고, 오랫동안 업데이트가 거의 없었는데도 유저들이 떠나지 않은 게임으로 유명해요. 이 이야기는 다큐 영화 「내언니전지현과 나」(2020)로도 알려졌어요.</p>
<h2>모바일판에서 새로 생긴 것</h2><div class="grid2c"><div class="box"><b>직업 전용 스킬</b><p>스킬북으로 배우는 직업별 스킬로 역할이 뚜렷해졌어요.</p></div><div class="box"><b>협동 콘텐츠</b><p>파티 던전, 길드 던전, 필드 보스 3종.</p></div><div class="box"><b>AI 모드</b><p>게임을 꺼도 최대 24시간 자동 사냥.</p></div><div class="box"><b>방랑 상인 · 특별 퀘스트</b><p>매일 바뀌는 상인과 NPC 이야기 퀘스트.</p></div></div>
<div class="shot" style="margin-top:16px"><img src="/img/gallery/classic.webp" alt="일랜시아 모바일 성 앞 광장" loading="lazy"></div>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)

# ---------- 영상 ----------
path="/video/"; pages.append(path)
VIDS=[("tJNo-476jLc","무과금 이틀 후기: 궁사 전직까지","지쿠폰"),("eZHpfqd61Co","뉴비 육성법: 갈리드 버는 법·물약 설정·루카 시험","겜창헬스"),("HDZ-XX0f_Ik","무소과 필수 스킬 세팅·히든 메아리돌·AI 모드","오지조"),("dbv4wztyskU","직업추천 완결판: 7직업 무과금·보스·PK","종겜 오소리"),("jB4nXTsdpZE","공짜로 강해지는 법: 명중·마나회복 맞추기","없는게 없대희"),("X5ZEjTolAnQ","PK 필수 세팅 · 약하면 직업 바꾸기","없는게 없대희"),("ZHEO44V1xY0","의상실 숨겨진 성장: 의상으로 능력치 올리기","사탄맛사탕"),("Oz7zUpVi7Xg","무기 하나만 키우면 손해인 이유","종겜 오소리"),("qrKZx7xFfEA","무도가, 뭘 먼저 올려야 할까","종겜 오소리"),("zDjFBASduf4","전설 날개 얻는 방법 · 미래시 이벤트","사탄맛사탕"),("AbWnxv2HHqg","출시 후 리뷰: 추억 그대로 돌아온 일랜시아 모바일","휘바TV"),("o0nqSSFDvRw","뉴비 필수 가이드: 퀘스트·별자리·낚시·소야·AI 모드·자동 물약까지","겜창헬스"),("OZ-IuVv8BkE","1일차 무과금 전투력 1000 만들기 꿀팁 20가지","오지조"),("Y7a04qw-DMY","루카의 사냥 시험 1·2단계 깨는 법 · 전투력 올리기 · 자동 물약","없는게 없대희"),("c7Nuh6Bjygs","쌀먹 핵심 가이드: 처음부터 손해 안 보는 법","양손에횃불"),("y9YTLIc01Es","직업 추천 TOP7: 무과금·초보자 직업 고르기","사키엘 TV"),("SMY5kMrekx8","국민 직업 궁사 키우는 법","종겜 오소리"),("_ZXmP8WGfIY","[출시 첫날] 초보자 가이드·무소과금 직업 추천·초반 총정리","없는게 없대희"),("_4jU5aGlP4k","자객·검사·궁사·투사 스킬 차이와 무기 교체법","없는게 없대희"),("0y2cdotXekw","오픈 전 필수 가이드: 무기 바꾸기·직업 추천·소야 선점·채광","없는게 없대희"),("N9rmz43lemQ","AI모드 사용법: 일반 자동사냥과 차이, 일정 모드 활용","사탄맛사탕"),("TFNL_OX_bbw","소야 설치 방법과 추천 장소","사탄맛사탕"),("AhVSMzjmcgY","육성법 1시간 완전판","미스카마"),("Z7DKhjIrCaU","첫 직업 뭐가 맞을까?","종겜 오소리"),("N4G8251Rycw","출시 전 총정리, 원작과 다른 점","게임픽 GAMEPICK"),("MfEE0mzAIS0","[NEXON REPLAY] 첫 출시작 일랜시아 모바일 사전예약","공식 영상"),("Ri-xRuk7gts","솔직히 기대 반 걱정 반이라 미리 들어가 봤습니다","소니쇼"),("uMPKh152pRY","일랜시아 모바일 사전예약 시작! 출시일·보상·직업 총정리",""),("0ip7w-buxv4","드디어 일랜시아 모바일이 나옵니다 (출시일&정보 정리)","부부오락관"),("dL_541EJAks","모험가 2차직업 자연인 & 탐색가 달기 (원작)","부부오락관"),("oYjs-fDRbXw","핵과 매크로가 기본이라던 이 게임 해봤습니다 『일랜시아 #1』 (원작)","배돈"),("pMWrgq-AG2Q","세기말게임 일랜시아에서 손사냥으로 만렙 찍기 (원작)",""),("cb4ptTKLxkA","일랜시아 미용 / 지침서 바꾸기 (원작)","딩동"),("rq3zXnZXkpA","공식 창모드 지원을 시작한 일랜시아 근황 (원작)","")]
vh="".join(f'<div class="vc"><a class="vplay" href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener" aria-label="{E(t)} 유튜브에서 보기"><img src="https://i.ytimg.com/vi/{i}/hqdefault.jpg" alt="" loading="lazy"><i></i></a><div class="tx"><b>{E(t)}</b><span>{E(c) if c else "유튜브"}</span></div></div>' for i,t,c in VIDS)
vld={"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":k+1,"url":f"https://www.youtube.com/watch?v={i}","name":t} for k,(i,t,c) in enumerate(VIDS)]}
write(path, head("일랜시아 모바일 공략 영상·방송 모음: 초보 가이드·AI모드·소야 | 일랜시아노트","일랜시아 모바일 출시 당일 공략 영상(초보 가이드, 직업 추천, AI모드 사용법, 소야 설치)과 유튜브·SOOP 실시간 방송 바로가기, 원작 일랜시아 영상까지.",path,[vld]) + phero(path,"일랜시아 공략 영상 모음","모바일판 소식과 미리 플레이, 원작 일랜시아 플레이 영상을 모았어요.") + f"""
<div class="wrap art" id="main"><main>
<h2>지금 방송 중인 일랜시아</h2><p>출시 첫 주에는 방송이 많아요. 아래 버튼을 누르면 지금 켜져 있는 방송만 바로 볼 수 있어요.</p>
<p><a class="btn pri sm" href="https://www.youtube.com/results?search_query=%EC%9D%BC%EB%9E%9C%EC%8B%9C%EC%95%84+%EB%AA%A8%EB%B0%94%EC%9D%BC&sp=EgJAAQ%253D%253D" target="_blank" rel="noopener">유튜브 라이브 보기 ↗</a> <a class="btn sec sm" href="https://www.sooplive.com/search?szKeyword=%EC%9D%BC%EB%9E%9C%EC%8B%9C%EC%95%84" target="_blank" rel="noopener">SOOP 방송 보기 ↗</a></p>
<h2>추천 영상</h2><p>출시 당일 올라온 공략부터 골랐어요. 처음이라면 위에서부터 차례로 보세요. 직업 고민은 <a href="/recommend/" style="color:var(--sky)">직업 추천</a>, 전직 조건은 <a href="/ability/" style="color:var(--sky)">어빌리티·전직</a>에서 바로 확인할 수 있어요.</p><div class="vid">{vh}</div>
<p style="margin-top:14px">메인 페이지의 <a href="/#video" style="color:var(--sky)">공략 영상</a>에서는 사이트 안에서 바로 재생할 수 있어요.</p>
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)

# ---------- FAQ ----------
path="/faq/"; pages.append(path)
qas=[("물약(포션)은 어디서 구하고 자동 사용은 어떻게 켜나요?","쿠폰 ELOPEN1201(힐링 포션 2ml 200개, 12/15까지), 토벌 패스 무료 단계, 사전예약 우편, 히든 퀘스트 보상으로 공짜 물약을 먼저 챙기고, 모자라면 로랜시아 물약 상점에서 사요. 마나 포션은 연금술로 만들 수 있어요. 퀵슬롯에 등록한 물약 아이콘을 아래로 끌어내리면 자동 사용이 켜져요."),("직업복(직복)은 어떻게 얻나요?","변이된 피 400개를 모아 직업복으로 바꿔요. 직업마다 직업복이 따로 있어서 여러 직업 것을 받을 수 있어요. 변이된 피는 매시 정각에 나오는 변이된 오크를 잡아 모아요."),("변이된 오크(변피)는 언제 어디서 나오나요?","매시 정각에 나와요. 55분부터 게임 지도에 나올 자리가 표시되니 미리 가서 기다리세요. 잡으면 직업복 교환 재료인 변이된 피를 줘요."),("생제(생성 제한)가 뭔가요? 언제 풀리나요?","생제는 '생성 제한'의 줄임말로, 사람이 몰린 서버에 새 캐릭터를 더 못 만들게 막아 둔 상태예요. 운영사가 서버 단위로 거는 거라 앱을 다시 깔거나 기기를 바꿔도 풀리지 않아요. 서버 선택 화면에서 제한 표시를 확인하고, 친구와 같이 할 거면 모두 만들 수 있는 서버를 고르세요. 해제·신규 서버 소식은 공식 카카오 채널 공지로 나와요."),("원작처럼 '루트'(직업 순서) 짜야 하나요?","아니요. 원작은 능력치를 올리려고 여러 직업을 순서대로 거치는 루트가 중요했지만, 모바일은 원하는 무기 어빌리티를 15까지 올려 전직하고 능력치는 직업 숙련(JP)으로 키워요. 주력 직업 하나를 먼저 전직한 뒤 다른 직업 숙련을 채우면 돼요. 자세한 순서는 직업 숙련 페이지에 정리해 두었어요."),("일랜시아 모바일 출시일은?","2026년 12월 1일 오전 11시예요. 11월 27일부터 사전 다운로드와 캐릭터 사전 생성을 할 수 있어요."),("일랜시아M과 일랜시아 모바일은 같은 게임인가요?","네. '일랜시아M'이라고 부르는 게임이 게임듀오의 '일랜시아 모바일'이에요."),("캐릭터 사전 생성은 어떻게 하나요?","11월 27일 0시부터 모바일에서 게임을 받아 서버를 고르고 캐릭터를 만들면 돼요. 닉네임은 선착순이에요."),("PC로도 할 수 있나요?","네. 안드로이드, iOS와 함께 PC 런처를 지원해요. 단, 캐릭터 사전 생성은 모바일에서만 돼요."),("사전예약을 안 해도 보상을 받나요?","공식 안내에 따르면 출시 후 모든 신규 모험가에게 계정당 1회 우편으로 지급돼요."),("직업은 몇 개인가요?","전투 직업 7종과 생활 직업 8종, 모두 15종이에요."),("자동 사냥이 되나요?","AI 모드로 게임을 꺼도 최대 24시간 자동 사냥이 이어지고, 절전 모드도 있어요."),("쿠폰은 어디서 확인하나요?","공식 확인된 쿠폰이 나오면 일랜시아노트 쿠폰 페이지에 가장 먼저 올려요."),("초보에게 추천하는 직업은?","안전하게 싸우는 궁사와 잘 죽지 않는 검사를 추천해요."),("원작 PC 일랜시아와 뭐가 다른가요?","도트 그래픽과 마을은 그대로이고, 직업 전용 스킬, 파티·길드 던전, 필드 보스, AI 모드가 새로 들어갔어요."),("누가 개발했나요?","넥슨의 클래식 IP 개방 프로젝트 '넥슨 리플레이'로 게임듀오가 개발·서비스해요."),("경험치(어빌리티)는 막타를 쳐야 오르나요?","네. 모바일판은 몬스터를 마지막으로 잡은 사람에게 어빌리티가 올라요. 근거리 직업은 자동 사냥 탐색 범위를 30m 이하로 줄이면 원거리 직업에게 막타를 덜 뺏겨요."),("마나 포션은 상점에서 안 파나요?","출시 첫날 플레이어들 확인으로는 상점에 없고 제작으로 만들어요. 재료와 만드는 법은 생활 제작 페이지에서 확인하세요."),("미끼는 하루에 몇 개 살 수 있나요?","NPC 가토고에게 일반 미끼를 하루 200개까지 살 수 있어요. 사전예약 보상으로 미끼 100개도 받아요."),("광산(채광)은 어디서 하나요?","메뉴의 이동 목록에는 낚시터만 있어요. 채광은 로랜시아 광부의 능선 근처 동굴에서 하고, 발굴 어빌리티 1이 되면 '광부의 자격' 퀘스트로 미너스의 픽액스를 받아요. 이 구역은 PvP가 가능해요."),("접속 대기열이 너무 길어요.","출시 첫날은 서버마다 대기가 길었어요. 접속한 뒤에는 게임을 끄지 말고 AI 모드로 두는 게 좋아요. 새로 열린 서버가 상대적으로 한산해요."),("마을에 사람이 많아 보이는데 다 사람인가요?","AI 모드로 자동 사냥 중인 캐릭터도 함께 보여요. 실제로 조작 중인 사람은 그보다 적을 수 있어요."),("받은 의상이 안 보여요.","의상은 장착 칸과 보관함을 다시 확인하고, 계속 안 보이면 게임 안 고객센터에 문의하세요. 우편 보상은 받을 수 있는 기간이 지나면 사라지니 빨리 받아 두세요."),("스팀 '일랜시아 리플레이 온라인'과 같은 게임인가요?","아니요. 스팀판은 다른 개발사가 만드는 PC 게임이에요. 2026년 12월 스팀 플레이테스트, 2027년 3월 앞서 해보기를 목표로 하고 있어요. 일랜시아 모바일(게임듀오)과 일정·서버가 따로예요."),("출시 날(12/1) 업데이트로 무엇이 바뀌었나요?","구글 플레이 업데이트 안내 기준으로 파티 던전이 개편되고 반복 업적이 추가됐어요. 일부 버그 수정과 이용 환경 개선도 함께 들어갔어요."),("PC로는 어떻게 하나요?","공식 안내로는 게임듀오 런처로 PC에서 할 수 있어요. 한국 서버 PC 접속 상황은 아래 'PC로 지금 할 수 있나요?'에 정리했어요."),("아이폰·안드로이드 사양은?","안드로이드 7.1 이상, 아이폰 iOS 15.0 이상(아이패드는 iPadOS 15.0 이상)이에요. 앱스토어 다운로드 용량은 약 1.1GB이고, 추가 데이터와 업데이트용 여유 공간을 더 남겨 두세요."),("PC로 지금 할 수 있나요?","공식 안내는 '게임듀오 런처로 PC 플레이 지원'이에요. 다만 12월 5일 기준, 한국 서버 PC 접속을 아직 기다린다는 방송·영상이 많아요. 런처가 열리면 이 페이지에 바로 올릴게요. 그 전까지는 휴대폰으로 하고, 공식 공지와 게임 허브(hub.el.gameduo.net)를 확인하세요."),("퀘스트가 진행이 안 돼요 (예: 누런 땅).","숨은 퀘스트는 자동 이동이 없어서 정확한 지점까지 가야 해요. ① 앞 퀘스트를 끝냈는지 ② 진행 중 퀘스트가 맞는지 확인하고 ③ 해당 지역의 정확한 지점으로 이동해 보세요. 그래도 안 되면 재접속하고, 계속되면 캐릭터·위치·퀘스트 화면을 캡처해 고객센터(service.el@gameduo.net)에 문의하세요.")]
write(path, head("일랜시아 모바일 자주 묻는 질문 FAQ | 일랜시아노트","일랜시아 모바일 출시일, PC 지원, 사전예약 보상, 직업, 자동 사냥, 쿠폰, 원작과 차이 등 자주 묻는 질문 총정리.",path,[faq_ld(qas)]) + phero(path,"일랜시아 모바일 자주 묻는 질문","가장 많이 궁금해하는 질문을 모았어요.") + f"""
<div class="wrap art" id="main"><main>{faq_html(qas)}<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)


# ---------- 사전 생성 ----------
path="/precreate/"; pages.append(path)
qas=[("일랜시아 모바일 캐릭터 사전 생성은 언제부터인가요?","2026년 11월 27일 0시부터 시작했어요. 정식 출시(12월 1일 오전 11시) 전까지 미리 캐릭터를 만들어 둘 수 있어요."),
("PC로도 사전 생성할 수 있나요?","아니요. 사전 생성은 모바일(구글 플레이, 앱스토어)에서만 할 수 있어요. PC 런처는 정식 출시 후에 이용할 수 있어요."),
("닉네임은 어떻게 정해지나요?","선착순이에요. 먼저 만든 사람이 그 이름을 가져가요. 원작에서 쓰던 이름을 다시 쓰고 싶다면 빨리 만드는 게 좋아요."),
("사전 생성한 캐릭터로 바로 플레이할 수 있나요?","캐릭터는 미리 만들어 두고, 서버가 열리는 12월 1일 오전 11시부터 그 캐릭터로 플레이할 수 있어요."),
("서버가 꽉 찼다고 나와요. 어떡하나요?","처음 열린 8개 서버는 7시간 24분 만에 모두 마감됐어요. 게임듀오가 슈브-1부터 슈브-4까지 신규 서버 4개를 추가했고, 12월 8일에는 신규 서버 '크투가'가 새로 열려요. 지금 시작한다면 크투가 서버도 좋은 선택이에요."),
("신규 서버 크투가에서 시작하면 무엇을 주나요?","구글 플레이 공식 안내에 따르면 12월 8일 열리는 크투가 서버에서 새로 시작하는 모든 모험가에게 꽃무늬 의상, 비눗방울 탈것, 낚싯대와 미끼를 줘요. 모두 같은 날 시작하는 서버라 출발선이 같아요."),
("사전예약은 아직 할 수 있나요?","네. 출시 전까지 공식 사전예약 페이지, 구글 플레이, 앱스토어에서 계속 참여할 수 있어요. 사전예약자는 11월 27일 기준 30만 명을 넘었어요.")]
st="".join(f'<li><b>{a}</b><p>{b}</p></li>' for a,b in [
("게임 내려받기","구글 플레이나 앱스토어에서 '일랜시아 모바일'을 검색해 설치해요. 아래 공식 링크로 바로 갈 수 있어요."),
("접속 후 서버 선택","게임을 실행해 로그인하고 서버를 골라요. 친구와 함께할 생각이라면 같은 서버를 미리 맞춰 두세요."),
("캐릭터 만들기","얼굴, 피부색, 머리 모양을 조합해 캐릭터를 꾸며요."),
("닉네임 정하기","닉네임은 선착순이에요. 쓰고 싶은 이름 후보를 2~3개 정해 두면 막혔을 때 바로 다음 이름을 넣을 수 있어요."),
("12월 1일 오전 11시 접속","서버가 열리면 만들어 둔 캐릭터로 바로 시작해요. 우편함에서 사전예약 보상부터 받으세요.")])
write(path, head("일랜시아 모바일 캐릭터 사전 생성·서버 현황 (12/8 신규 서버 크투가 오픈) | 일랜시아노트","일랜시아 모바일 캐릭터 사전 생성이 11월 27일 0시 시작. 모바일 전용, 서버 선택, 닉네임 선착순 선점 방법과 주의할 점, 사전예약 30만 돌파 소식 정리.",path,[faq_ld(qas)]) + phero(path,"일랜시아 모바일 캐릭터 사전 생성","11월 27일 0시부터 진행 중이에요. 모바일에서만 되고, 닉네임은 선착순이에요.") + f"""
<div class="wrap art" id="main"><main><div class="cta-box" style="margin-bottom:14px"><b>✅ 12월 1일 오전 11시 정식 출시 완료</b><p>사전 생성 기간은 끝났어요. 지금은 게임을 받고 서버를 골라 바로 캐릭터를 만들면 돼요. PC는 게임듀오 런처로 접속할 수 있어요. 처음이라면 <a href="/guide/" style="color:var(--sky)">초보 가이드</a> → <a href="/test/" style="color:var(--sky)">직업 테스트</a> 순서로 보세요.</p></div>
<div class="grid2c"><div class="box"><b>시작</b><p>11월 27일(금) 0시</p></div><div class="box"><b>기기</b><p>모바일 전용 (구글 플레이 · 앱스토어)</p></div><div class="box"><b>닉네임</b><p>선착순 선점</p></div><div class="box"><b>정식 출시</b><p>12월 1일(화) 오전 11시</p></div></div>
<h2>사전 생성 순서</h2><ol class="steps">{st}</ol>
<div style="display:flex;gap:8px;flex-wrap:wrap;margin:8px 0 4px"><a class="btn pri sm" href="https://gameduo.sng.link/Ddf1ti/k2o45" target="_blank" rel="noopener">구글 플레이 ↗</a><a class="btn sec sm" href="https://gameduo.sng.link/Ddf1ti/088wt?_smtype=3" target="_blank" rel="noopener">앱스토어 ↗</a></div>
<h2>서버 현황 (11월 30일 공식 발표)</h2><div class="tbl"><table><thead><tr><th>서버</th><th>상태</th></tr></thead><tbody><tr><td>엘-1 (첫 서버)</td><td>시작 3분 만에 캐릭터 1만 개로 마감</td></tr><tr><td>처음 준비한 8개 서버</td><td>7시간 24분 만에 모두 마감</td></tr><tr><td>슈브-1 ~ 슈브-4</td><td>11월 27일 추가된 서버</td></tr><tr><td class="hi">크투가 (신규)</td><td class="hi">12월 8일 오픈 · 모두가 같은 출발선에서 시작 · 시작 선물: 꽃무늬 의상 · 비눗방울 탈것 · 낚싯대와 미끼</td></tr></tbody></table></div><p>마감된 서버에는 새 캐릭터를 만들 수 없어요. 구글 플레이 공식 안내에 따르면 <b>12월 8일 신규 서버 '크투가'</b>가 열려요. 지금 시작하거나 친구와 처음부터 같이 하려면 크투가 서버에서 함께 출발하는 것도 방법이에요.</p><div class="box" style="margin:12px 0"><b>🎁 크투가 서버 시작 선물 (구글 플레이 공식 안내)</b><p>크투가에서 새로 시작하는 모든 모험가에게 <b>꽃무늬 의상</b>, <b>비눗방울 탈것</b>, <b>낚싯대와 미끼</b>를 줘요. 낚싯대를 처음부터 들고 시작하니 첫날부터 <a href="/fishing/" style="color:var(--sky)">낚시</a>로 물고기 수집을 시작할 수 있어요. 처음 할 일은 <a href="/guide/" style="color:var(--sky)">초보 가이드</a>, 받을 수 있는 쿠폰은 <a href="/coupon/" style="color:var(--sky)">쿠폰 페이지</a>에서 확인하세요.</p></div>
<h2>꼭 알아둘 점</h2><ul>
<li>사전 생성은 <b>모바일에서만</b> 돼요. PC 런처는 정식 출시 후에 쓸 수 있어요.</li>
<li>닉네임은 <b>선착순</b>이에요. 게임듀오는 원작에서 쓰던 이름으로 돌아올 수 있게 하려는 취지라고 밝혔어요.</li>
<li>사전예약은 출시 전까지 계속 할 수 있고, 11월 27일 기준 <b>30만 명</b>을 넘었어요.</li>
</ul>
<h2>직업은 언제 정하나요?</h2><p>일랜시아는 쓰는 무기의 어빌리티를 올려 그 무기에 맞는 직업으로 전직하는 방식이에요. 캐릭터를 만들 때 직업을 고르는 게 아니라, 플레이하면서 정해져요. 어떤 직업으로 갈지 미리 생각해 두려면 <a href="/recommend/" style="color:var(--sky)">직업 추천</a>을 보세요.</p>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
<h2>다음으로 볼 것</h2><div class="grid2c"><div class="box"><b><a href="/guide/">출시 첫날 가이드</a></b><p>접속 후 무엇부터 할지 순서대로</p></div><div class="box"><b><a href="/coupon/">쿠폰 · 사전예약 보상</a></b><p>우편으로 받는 보상 정리</p></div></div>
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)

# ---------- 출시 당일 ----------
path="/launch/"; pages.append(path)
qas=[("일랜시아 모바일 몇 시에 열리나요?","2026년 12월 1일(화) 오전 11시에 정식 출시해요."),("출시 당일 접속이 안 되면?","출시 직후엔 접속 대기열이나 긴급 점검이 생길 수 있어요. 공식 카카오톡 채널과 공식 페이지 공지를 확인하세요. 일랜시아노트도 확인되는 대로 이 페이지에 올려요."),("출시 당일 가장 먼저 할 일은?","우편함에서 사전예약 보상(비눗방울 탈것, 꽃무늬 의상 세트, 초반 성장 도움 세트, 미끼 100개)을 받는 거예요.")]
write(path, head("일랜시아 모바일 출시 당일 정리: 오픈 시간·점검·쿠폰 실시간 | 일랜시아노트","일랜시아 모바일 12월 1일 오전 11시 오픈. 출시 당일 서버 상태, 점검, 쿠폰, 이벤트, 공지를 실시간으로 정리하는 페이지.",path,[faq_ld(qas)]) + phero(path,"일랜시아 모바일 출시 당일 정리","12월 1일 오전 11시 오픈. 당일 공지·점검·쿠폰을 확인되는 대로 이 페이지에 올려요.") + f"""
<div class="wrap art" id="main"><main>
<h2>실시간 소식</h2>
<div class="tbl"><table><thead><tr><th>시각</th><th>내용</th></tr></thead><tbody id="live">
<tr><td>11.27 00:00</td><td>사전 다운로드 · <a href="/precreate/" style="color:var(--sky)">캐릭터 사전 생성</a> 시작, 사전예약 30만 돌파</td></tr>
<tr><td>11.27 00:03</td><td>첫 서버 엘-1, 캐릭터 1만 개로 3분 만에 마감</td></tr>
<tr><td>11.27 07:24</td><td>준비한 8개 서버 모두 마감 → 신규 서버 슈브-1~4 추가</td></tr>
<tr><td>11.30</td><td>사전 다운로드만으로 앱스토어 무료 게임 1위. 게임듀오 "출시 전 서버 점검에 집중"</td></tr>
<tr><td>12.01 오전</td><td>공식 <a href="/coupon/#hub" style="color:var(--sky)">게임 허브</a> 오픈: 14일 일일 보상 + 슈퍼젬 상점</td></tr>
<tr><td>12.01 14:40</td><td>수집 플래너(능력치로 찾기·효과 합계) 오픈, 마나 포션 5·6ml 추가 → <a href="/collect/" style="color:var(--sky)">수집 플래너</a></td></tr>
<tr><td>12.01 14:30</td><td>일랜시아 모바일 아이템 도감 오픈 (이름·초성 검색, 분류·등급 필터) → <a href="/items/" style="color:var(--sky)">아이템 도감</a></td></tr>
<tr><td>12.01 14:10</td><td>중간 재료 15종 레시피 + 제작 계산기에 「원재료로 풀면」 추가 (데브롱소드 = 주괴 2,400 · 가죽 1,550 · 갈리드 270만)</td></tr>
<tr><td>12.01 14:00</td><td>생활 제작 페이지: 보석 세공 12종 · 마나 포션 · 요리 버프 5종 + 계산기 → <a href="/lifecraft/" style="color:var(--sky)">생활 제작</a></td></tr>
<tr><td>12.01 13:30</td><td>궁사 12종·악사 8종 스킬북 추가 (7직업 완성) → <a href="/skillbook/" style="color:var(--sky)">스킬북</a></td></tr>
<tr><td>12.01 13:20</td><td>검객·자객 스킬북 48권 추가 → <a href="/skillbook/" style="color:var(--sky)">스킬북</a></td></tr>
<tr><td>12.01 13:00</td><td>출시 2시간 점검: 공식 쿠폰 아직 없음 · 카카오 채널 소식 없음 · 게임 허브 14일 보상·슈퍼젬 변동 없음 · 임시 점검 공지 없음</td></tr>
<tr><td>12.01 13:05</td><td>검사 스킬북 24권 추가, 투사 24권 효과 완성, 폰 화면 표 → 카드</td></tr>
<tr><td>12.01 12:40</td><td>스킬북 제작 총정리: 투사 전체·무도가·공용, 배운 것 체크 → 남은 재료 계산 → <a href="/skillbook/" style="color:var(--sky)">스킬북</a></td></tr>
<tr><td>12.01 12:20</td><td>하프 7종·창 7종 추가로 제작 레시피 82종, 홈 첫 화면에 오늘 업데이트·진행 중 이벤트 D-day</td></tr>
<tr><td>12.01 12:10</td><td>용어 사전에 다이아·마일리지·대성공·의상실·소야 등 16개 추가, 공략 영상에 유튜브·SOOP 실시간 방송 바로가기</td></tr>
<tr><td>12.01 12:00</td><td>방어구 제작 35종(모자·상의·하의·신발·방패)과 제작 재료 사전 추가 → <a href="/craft/#armor" style="color:var(--sky)">제작 재료표</a></td></tr>
<tr><td>12.01 12:00</td><td>접속 대기열 1,000명 이상 (커뮤니티 기준) · 출시 당일 공략 영상 8편 추가 → <a href="/video/" style="color:var(--sky)">공략 영상</a></td></tr>
<tr><td>12.01 11:50</td><td>제작 화면 확인 → <a href="/craft/" style="color:var(--sky)">무기 제작 재료표·계산기</a></td></tr>
<tr><td>12.01 11:40</td><td>게임 안 상점·의상실·직업 화면 확인 → <a href="/shop/" style="color:var(--sky)">상점·소환</a> · <a href="/wardrobe/" style="color:var(--sky)">의상실</a> · <a href="/ability/" style="color:var(--sky)">어빌리티·전직</a></td></tr>
<tr><td>12.01 11:20</td><td>게임 안 이벤트 확인: 출석 28일, 토벌·성장·강화·소환 패스, 장비 정비 주간 → <a href="/events/" style="color:var(--sky)">출시 이벤트 총정리</a></td></tr>
<tr><td>12.01 11:00</td><td><b>정식 출시 · 서비스 시작</b> (안드로이드 · iOS · PC 런처). 출시 기념 이벤트 세부 내용과 쿠폰은 공식 공지가 나오는 대로 올려요. (11:05 기준 공식 쿠폰 발표 없음)</td></tr>
</tbody></table></div>
<div class="note2">공식 공지로 확인된 내용만 올려요. 새로고침하면 최신 내용을 볼 수 있어요.</div>
<h2>오픈 직후 체크리스트</h2><ol class="steps">
<li><b>우편함</b><p>사전예약 보상 4종을 받아요.</p></li>
<li><b>쿠폰</b><p>공식 쿠폰이 나오면 <a href="/coupon/" style="color:var(--sky)">쿠폰 페이지</a>에 가장 먼저 올려요.</p></li>
<li><b>무기 정하기</b><p>쓰는 무기의 어빌리티를 올려야 그 직업으로 전직해요. <a href="/recommend/" style="color:var(--sky)">직업 추천</a> 참고.</p></li>
<li><b>메인 퀘스트 · 의뢰</b><p>메인 퀘스트와 매일 바뀌는 의뢰를 따라가면 성장이 빨라요.</p></li>
<li><b>생활 직업</b><p>미끼 100개로 낚시를 바로 시작할 수 있어요.</p></li>
</ol>
<h2>공식 채널</h2><div class="grid2c">
<div class="box"><b><a href="https://play.gameduo.net/el" target="_blank" rel="noopener">공식 페이지 ↗</a></b><p>공지 · 이벤트</p></div>
<div class="box"><b><a href="https://pf.kakao.com/_rxaFxiX/friend" target="_blank" rel="noopener">카카오톡 채널 ↗</a></b><p>점검 · 쿠폰 알림</p></div></div>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div></main>{SIDE}</div>""" + FOOT)


# ---------- 용어 사전 ----------
path="/glossary/"; pages.append(path)
TERMS=[
("기본","일랜시아 모바일","넥슨이 1999년부터 서비스한 PC 게임 일랜시아를 게임듀오가 모바일로 다시 만든 게임. 일랜시아M이라고도 불러요.","/release/"),
("기본","넥슨 리플레이","넥슨이 옛 게임 IP를 다른 개발사에 열어 주는 프로젝트. 일랜시아 모바일이 그 첫 출시작이에요.","/compare/"),
("기본","사전 생성","정식 출시 전에 서버를 고르고 캐릭터와 닉네임을 미리 만들어 두는 것. 모바일에서만 되고 닉네임은 선착순이에요.","/precreate/"),
("기본","서버","캐릭터가 사는 세계. 첫 서버 엘-1을 포함한 8개 서버가 사전 생성 첫날 마감돼 슈브-1~4 서버가 추가됐고, 12월 8일 신규 서버 크투가가 열려요.","/precreate/"),
("기본","게임 허브","게임듀오 공식 웹 페이지. 로그인하면 14일간 매일 무료 보상을 우편으로 받고, 슈퍼젬도 살 수 있어요.","/coupon/#hub"),
("기본","슈퍼젬","원화로 사는 유료 재화. 공식 상점에서 5% 보너스가 붙어요.","/coupon/#hub"),
("기본","갈리드","일랜시아의 게임 머니예요. 게임 허브 일일 보상으로도 받을 수 있어요.",None),
("기본","모험가","일랜시아에서 플레이어 캐릭터를 부르는 말이에요.",None),
("성장","어빌리티","무기를 쓰거나 낚시·채광 같은 행동을 반복하면 오르는 숙련도. 일랜시아 성장의 핵심이에요.","/guide/"),
("성장","전직","쓰는 무기의 어빌리티를 올려 그 무기에 맞는 직업이 되는 것. 모두 평민으로 시작하고, 조건을 채우면 직업 화면에서 직업변경을 눌러요. 무도가는 격투 15가 필요해요.","/ability/"),
("성장","평민","모든 캐릭터의 첫 직업. 무기를 쓰며 어빌리티를 올려 다른 직업으로 바꿔요.","/ability/"),
("성장","현금","하프를 쓰면 오르는 어빌리티. 돈이 아니라 현악기 현금(絃琴)이고, 악사 전직에 필요해요.","/ability/"),
("성장","스킬북","직업 전용 스킬을 배우는 책. 모바일판에서 새로 생긴 방식이에요.","/jobs/"),
("성장","생활 직업","낚시·채광·제작처럼 싸움 대신 재료를 모으고 물건을 만드는 직업. 모바일판에는 8종이 있어요.","/jobs/"),
("콘텐츠","필드 보스","정해진 사냥터에 나타나는 강한 몬스터. 모바일판에는 3종이 있어요.",None),
("콘텐츠","파티 던전","파티를 꾸려 보스에 도전하는 던전. 난이도는 1~10단계이고 보스 기믹을 풀어야 해요. 클리어 보상은 우편으로 와요.","/recommend/"),
("콘텐츠","길드 던전","길드원과 방을 하나씩 비우며 나아가는 던전. 방을 비워야 다음 문이 열리고, 클리어한 방 수만큼 보상 상자를 받아요. 5단계예요.",None),
("콘텐츠","길드","함께 모여 출석, 길드 연구, 보관함, 길드 상점을 쓰는 모임이에요.",None),
("콘텐츠","특별 퀘스트","NPC의 이야기에서 시작해 숨은 단서와 수수께끼를 풀어 가는 퀘스트. 특별한 보상이 있어요.",None),
("콘텐츠","방랑 상인","매일 파는 물건이 바뀌는 떠돌이 상인이에요.","/guide/"),
("재화","다이아","현금으로 사는 게임 안 유료 재화. 240개 3,300원부터 7,200개 99,000원까지 있고 1개당 13.75원으로 단가가 모두 같아요.","/shop/#dia"),
("재화","마일리지","현금 결제 금액의 5%가 쌓이는 포인트. 교환소에서 던전 이용권, 강화 주문서, 확정 소환권으로 바꿔요.","/shop/#mile"),
("재화","탐험가 월정액","9,900원짜리 28일 이용권. 결제하면 마일리지 495가 함께 쌓여요.","/shop/#pkg"),
("재화","귀속","다른 사람에게 거래할 수 없는 상태. 천·가죽·주괴 같은 제작 재료가 모두 귀속이에요.","/craft/#mat"),
("제작","대성공","제작할 때 확률로 한 등급 위 장비가 나오는 것. 티아 무기를 만들다 대성공하면 세드, 오스는 데브가 나와요.","/craft/"),
("제작","티스·트리·티아·세드·오스·데브","무기 이름 앞에 붙는 등급 표시. 티스는 일반, 트리·티아는 고급, 세드·오스는 희귀, 데브는 영웅이에요.","/craft/#grade"),
("제작","군청·연청·자월","방어구 이름 뒤에 붙는 색. 군청·연청은 희귀, 자월은 영웅 등급이에요.","/craft/#armor"),
("제작","스미스·재단·목공","제작 숙련 이름. 스미스는 글러브·단검·검·도, 재단은 모자·옷·신발, 목공은 활·창·방패를 만들어요.","/craft/"),
("제작","고대 파편","영웅 장비를 만들 때 꼭 들어가는 재료. 무기 파편과 방어구 파편이 있고 보스·길드 던전에서 나와요.","/craft/#mat"),
("수집","의상실","모은 옷과 탈것의 외형을 슬롯별로 등록하는 도감. 등록할수록 치명타·방어력 같은 능력치가 영구로 붙어요.","/wardrobe/"),
("수집","펫·탈것 소환","다이아로 펫과 탈것을 뽑는 것. 1회 100다이아이고, 누적 1,200회에 전설 확정 소환권을 줘요.","/shop/#summon"),
("이벤트","패스","토벌·성장·강화·소환으로 점수를 모아 단계 보상을 받는 출시 이벤트. 무료 줄은 누구나 받아요.","/events/#pass"),
("이벤트","장비 정비 주간","장비를 강화할 때마다 점수가 쌓이는 주간 이벤트. 12월 7일 09:00까지예요.","/events/#maint"),
("편의","소야","마을과 필드에 직접 설치하는 내 자리. 마을에 \'닉네임의 소야\'로 표시되고, 좋은 자리는 먼저 잡는 게 유리해요.","/video/"),
("콘텐츠","공성전","출시 메뉴에 있는 길드 대 길드 콘텐츠예요. 세부 규칙은 확인되는 대로 정리할게요.",None),
("콘텐츠","일일 의뢰","매일 새로 받는 의뢰 목록이에요. 메뉴의 일일의뢰에서 확인해요.",None),
("편의","AI 모드","게임을 꺼도 최대 24시간 동안 자동 사냥이 이어지는 기능이에요. 일반 자동사냥과 따로 있고, 자동전투와 일정 모드를 골라 쓸 수 있어요.","/guide/"),
("편의","절전 모드","게임을 켜 둔 채 화면을 어둡게 해 배터리를 아끼는 기능이에요.","/guide/"),
("지역","로랜시아","일랜시아의 대표 마을. 사전예약 미니게임 '로랜시아 살펴보기'로 미리 둘러볼 수 있어요.",None),
("역할","탱커","앞에서 적의 공격을 받아내며 파티를 지키는 역할. 검사가 맡아요.","/jobs/swordsman/"),
("역할","힐러","동료를 회복시키는 역할. 하프를 쓰는 악사가 맡아요.","/jobs/bard/"),
("역할","광역","한 번에 여러 적을 공격하는 것. 무도가가 강해요.","/jobs/monk/"),
]
cats=[]
for c,_,_,_ in TERMS:
    if c not in cats: cats.append(c)
body=""
for c in cats:
    body+=f'<h2 id="c-{c}">{c}</h2><dl class="gl">'
    for cc,t,d,u in TERMS:
        if cc!=c: continue
        more=f' <a href="{u}" style="color:var(--sky)">더 보기 ›</a>' if u else ''
        body+=f'<dt>{t}</dt><dd>{E(d)}{more}</dd>'
    body+='</dl>'
dld={"@context":"https://schema.org","@type":"DefinedTermSet","name":"일랜시아 모바일 용어 사전","hasDefinedTerm":[{"@type":"DefinedTerm","name":t,"description":d} for _,t,d,_ in TERMS]}
toc=" · ".join(f'<a href="#c-{c}" style="color:var(--sky)">{c}</a>' for c in cats)
write(path, head("일랜시아 모바일 용어 사전: 어빌리티·전직·AI 모드 뜻 정리 | 일랜시아노트","일랜시아 모바일을 처음 하는 분을 위한 용어 사전. 어빌리티, 전직, 스킬북, 생활 직업, 파티 던전, AI 모드, 로랜시아 등 자주 나오는 말의 뜻을 쉽게 정리했어요.",path,[dld]) + phero(path,"일랜시아 모바일 용어 사전","처음 하는 분도 바로 알아듣게, 자주 나오는 말을 쉽게 풀었어요.") + f"""
<style>.gl{{display:grid;grid-template-columns:9em minmax(0,1fr);gap:0;margin:0 0 8px;border:1px solid var(--line);border-radius:12px;overflow:hidden}}.gl dt,.gl dd{{margin:0;padding:12px 14px;border-bottom:1px solid var(--line)}}.gl dt{{font-weight:700;background:var(--card)}}.gl dd{{color:#d3d8e0}}.gl dt:last-of-type,.gl dd:last-of-type{{border-bottom:0}}@media(max-width:600px){{.gl{{grid-template-columns:minmax(0,1fr)}}.gl dt{{border-bottom:0;padding-bottom:4px}}}}</style>
<div class="wrap art" id="main"><main>
<p>분류: {toc}</p>
{body}
<div class="note2">원작 일랜시아와 공식 사전예약 정보를 바탕으로 정리했어요. 출시 후 새로 나오는 용어를 계속 추가할게요.</div>
"""+'<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div>'+"""</main>"""+SIDE+"</div>" + FOOT)


# ---------- 일랜시아 시리즈 / 리플레이 ----------
path="/replay/"; pages.append(path)
qas=[("일랜시아 리플레이 온라인은 무엇인가요?","파플 스튜디오가 스팀으로 준비 중인 무료 2D MMORPG예요. 1999년 일랜시아를 현대적으로 다시 만드는 프로젝트로, 2026년 11월 스팀 상점 페이지를 열었어요."),
("일랜시아 리플레이 온라인은 언제 하나요?","11월 초대 테스트, 12월 비공개 테스트를 거쳐 2027년 2월 11일 스팀 체험판, 3월 앞서 해보기를 목표로 하고 있어요."),
("프로젝트 ER은 무엇인가요?","일랜시아 리마스터로도 알려진 스팀용 일랜시아 리플레이 프로젝트예요. 2026년 6월 2일 한국어·일본어·영어 티저 영상을 공개했고, 글로벌 단일 월드를 목표로 해요."),
("일랜시아 모바일과 리플레이 온라인은 같은 게임인가요?","아니에요. 일랜시아 모바일은 게임듀오가 만든 모바일 게임(12월 1일 출시)이고, 리플레이 온라인은 파플 스튜디오가 스팀으로 준비하는 PC 게임이에요. 개발사도 플랫폼도 다른 별개의 작품이에요."),
("원작 PC 일랜시아는 아직 할 수 있나요?","네. 넥슨이 1999년부터 서비스해 온 원작은 지금도 서비스 중이에요.")]
write(path, head("일랜시아 리플레이 온라인·프로젝트 ER 총정리: 일랜시아 시리즈 한눈에 | 일랜시아노트","일랜시아 리플레이 온라인(스팀, 파플 스튜디오) 테스트·체험판·앞서 해보기 일정, 프로젝트 ER 소식, 일랜시아 모바일과 원작 PC 일랜시아까지 일랜시아 시리즈를 한눈에 비교했어요.",path,[faq_ld(qas)]) + phero(path,"일랜시아 시리즈 한눈에","원작 PC부터 모바일, 스팀으로 준비 중인 리플레이 프로젝트까지. 지금 나와 있거나 준비 중인 일랜시아를 모두 정리했어요.") + f"""
<div class="wrap art" id="main"><main>
<h2>시리즈 비교</h2>
<div class="tbl"><table><thead><tr><th>구분</th><th>개발·서비스</th><th>플랫폼</th><th>상태</th></tr></thead><tbody>
<tr><td><b>일랜시아</b> (원작)</td><td>넥슨</td><td>PC</td><td>1999년 7월 정식 서비스 시작, 지금도 서비스 중</td></tr>
<tr><td><b><a href="/release/" style="color:var(--sky)">일랜시아 모바일</a></b></td><td>게임듀오</td><td>안드로이드 · iOS · PC 런처</td><td class="hi">2026년 12월 1일 오전 11시 출시</td></tr>
<tr><td><b>일랜시아 리플레이 온라인</b></td><td>파플 스튜디오</td><td>스팀 (PC)</td><td>테스트 중 · 2027년 3월 앞서 해보기 목표</td></tr>
<tr><td><b>프로젝트 ER</b></td><td>프로젝트 ER 팀</td><td>스팀 (PC)</td><td>2026년 6월 티저 공개 · 테스트 일정 발표</td></tr>
</tbody></table></div>
<p>일랜시아 모바일과 프로젝트 ER은 넥슨이 옛 게임 IP를 외부 개발자에게 여는 <a href="/glossary/" style="color:var(--sky)">넥슨 리플레이</a>로 만들어지고 있어요. 모바일판이 그 첫 출시작이에요.</p>

<h2>일랜시아 리플레이 온라인 (스팀)</h2>
<p>1999년 일랜시아를 지금 감각에 맞게 다시 만드는 <b>무료 2D MMORPG</b>예요. 원작의 자유로운 성장 방식을 이어받아 전투, 채집, 제작, 거래를 모두 즐길 수 있게 만들고 있어요. 2026년 11월 스팀 상점 페이지를 열었어요.</p>
<div class="grid2c">
<div class="box"><b>요금</b><p>앞서 해보기부터 무료. 유료 재화는 팔지만 유료 확률형 아이템은 팔지 않을 계획이에요.</p></div>
<div class="box"><b>직업 분류</b><p>원작처럼 전투직 · 모험직 · 상인직 세 갈래예요.</p></div>
</div>
<h3 style="margin:18px 0 8px">일정</h3>
<ol class="steps">
<li><b>2026년 11월</b><p>초대 이용자 대상 사용자 테스트</p></li>
<li><b>2026년 12월</b><p>비공개 테스트</p></li>
<li><b>2027년 2월 11일</b><p>스팀 체험판 공개 예정</p></li>
<li><b>2027년 3월 (목표)</b><p>앞서 해보기 시작</p></li>
</ol>
<h3 style="margin:18px 0 8px">열리는 지역</h3>
<div class="tbl"><table><thead><tr><th>단계</th><th>지역</th></tr></thead><tbody>
<tr><td>앞서 해보기</td><td>로랜시아 · 에필로리아</td></tr>
<tr><td>정식 출시</td><td>세르니카 · 크로노시스 추가</td></tr>
<tr><td>이후 (구상 중)</td><td>포프레스네 · 바르칸티아 등</td></tr>
</tbody></table></div>
<p><a class="btn sec sm" href="https://www.youtube.com/watch?v=xlU_6aRiN3E" target="_blank" rel="noopener">공식 영상 유튜브에서 보기 ↗</a></p>

<h2>프로젝트 ER</h2>
<p>'일랜시아 리마스터'로도 알려진 스팀용 리플레이 프로젝트예요. 2008년 이후 업데이트가 멈췄던 일랜시아의 이야기를 다시 이어 가겠다는 취지로, 2026년 6월 2일 공식 유튜브에 한국어 · 일본어 · 영어 티저 영상을 공개했어요.</p>
<ul><li>스팀을 통해 <b>전 세계 하나의 월드</b>로 서비스하는 것을 목표로 해요.</li><li>원작의 도트 감성을 지키면서 새 콘텐츠도 개발하고 있다고 밝혔어요.</li><li>2026년 하반기 스팀 비공개 테스트 일정을 공식 디스코드로 알렸어요.</li></ul>
<div class="note2">리플레이 온라인과 프로젝트 ER이 같은 작품인지는 공식으로 확인되지 않았어요. 확인되면 바로 정리할게요. 모든 일정은 개발사 사정으로 바뀔 수 있어요.</div>

<h2>어떤 걸 해야 할까?</h2>
<div class="grid2c">
<div class="box"><b>지금 바로, 휴대폰으로</b><p><a href="/release/">일랜시아 모바일</a>이 12월 1일 가장 먼저 나와요. 자동 사냥과 PC 런처까지 지원해요.</p></div>
<div class="box"><b>원작 그대로의 감성을 PC로</b><p>스팀의 리플레이 프로젝트는 2027년부터 체험해 볼 수 있어요. 그 전까지는 원작 PC 일랜시아가 있어요.</p></div>
</div>
<h2>자주 묻는 질문</h2>{faq_html(qas)}
""" + '<div class="share"><span>도움이 됐다면 같이 하는 친구에게 공유해 주세요</span><button type="button" data-share="native">공유하기</button><button type="button" data-share="copy">링크 복사</button></div>' + "</main>" + SIDE + "</div>" + FOOT)


# ---------- 정책·문의 페이지 ----------
MAIL="rnrwndgur124@naver.com"
def simple(path,title,desc,h1,sub,body,idx=True):
    pages.append(path)
    write(path, head(title,desc,path) + phero(path,h1,sub) + f'<div class="wrap art" id="main"><main>{body}</main>' + SIDE + '</div>' + FOOT)
simple("/about/","사이트 소개 | 일랜시아노트","일랜시아노트는 일랜시아 모바일 모험가를 위한 비공식 공략·정보 사이트예요. 운영 원칙과 정보 출처를 안내해요.","일랜시아노트 소개","일랜시아 모바일을 즐기는 모험가를 위한 비공식 공략·정보 사이트예요.",f"""
<h2>무엇을 하는 곳인가요</h2><p>일랜시아 모바일의 출시 일정, 쿠폰, 직업 정보, 초보 가이드, 생활 직업 계산기처럼 게임하는 데 바로 쓸 수 있는 정보와 도구를 한곳에 모아요. 회원가입 없이 누구나 무료로 쓸 수 있어요.</p>
<h2>운영 원칙</h2><ul><li><b>확인된 정보만 올려요.</b> 공식 홈페이지, 공식 공지, 보도자료로 확인한 내용만 쓰고, 출처가 불확실한 쿠폰이나 수치는 올리지 않아요.</li><li><b>우리 말로 정리해요.</b> 다른 사이트의 글을 옮기지 않고 직접 정리하고 판단한 내용을 써요.</li><li><b>틀리면 바로 고쳐요.</b> 잘못된 정보를 알려 주시면 확인 후 빠르게 수정해요.</li></ul>
<h2>비공식 팬 사이트 안내</h2><p>일랜시아노트는 넥슨코리아, 게임듀오와 관계가 없는 개인이 운영하는 비공식 팬 사이트예요. 게임 이름, 이미지, 상표의 권리는 각 권리자에게 있어요. 게임 이미지 © NEXON Korea Corp. &amp; GAMEDUO Inc.</p>
<h2>운영자 연락처</h2><p>이메일: <a href="mailto:{MAIL}" style="color:var(--sky)">{MAIL}</a> · 자세한 내용은 <a href="/contact/" style="color:var(--sky)">문의하기</a>를 봐 주세요.</p>
<p class="upd">시행일 2026년 11월 27일</p>""")
simple("/privacy/","개인정보처리방침 | 일랜시아노트","일랜시아노트 개인정보처리방침. 수집하는 정보, 쿠키와 Google 애널리틱스·광고, 기기 저장 데이터, 문의처를 안내해요.","개인정보처리방침","일랜시아노트는 회원가입이 없고, 이름·연락처 같은 개인정보를 직접 수집하지 않아요.",f"""
<h2>1. 수집하는 정보</h2><p>일랜시아노트는 회원가입, 로그인, 결제 기능이 없어 이름·전화번호·주소 같은 개인정보를 직접 수집하지 않아요. 문의 메일을 보내시면 답장을 위해 보내신 이메일 주소와 내용만 받은편지함에 남아요.</p>
<h2>2. 기기에만 저장되는 정보</h2><p>오늘의 숙제 체크, 생활 직업 계산기 입력값 같은 기록은 이용자 브라우저의 저장공간(localStorage)에만 저장돼요. 운영자 서버로 전송되지 않으며, 브라우저 데이터를 지우면 함께 삭제돼요.</p>
<h2>3. 쿠키와 방문 통계</h2><p>사이트 개선을 위해 Google 애널리틱스를 사용해요. Google 애널리틱스는 쿠키를 이용해 방문 수, 본 페이지, 대략적인 지역, 기기 종류 같은 통계를 익명으로 모으며, 개인을 알아볼 수 있는 정보는 수집하지 않아요. Google의 데이터 처리 방식은 <a href="https://policies.google.com/technologies/partner-sites?hl=ko" target="_blank" rel="noopener" style="color:var(--sky)">Google 파트너 사이트 정책</a>에서 볼 수 있어요.</p>
<h2>4. 광고</h2><p>앞으로 Google 애드센스 등 제3자 광고가 표시될 수 있어요. 광고 사업자는 쿠키를 사용해 이용자의 이전 방문 기록을 바탕으로 맞춤 광고를 보여 줄 수 있어요. 맞춤 광고는 <a href="https://adssettings.google.com/" target="_blank" rel="noopener" style="color:var(--sky)">Google 광고 설정</a>에서 끌 수 있고, <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener" style="color:var(--sky)">aboutads.info</a>에서 다른 광고 사업자의 맞춤 광고도 거부할 수 있어요.</p>
<h2>5. 쿠키 거부 방법</h2><p>브라우저 설정에서 쿠키 저장을 거부하거나 삭제할 수 있어요. 쿠키를 거부해도 사이트의 정보는 그대로 볼 수 있어요.</p>
<h2>6. 외부 링크</h2><p>사이트에는 공식 홈페이지, 유튜브, 앱 마켓 등 외부 링크가 있어요. 외부 사이트의 개인정보 처리는 해당 사이트의 방침을 따라요.</p>
<h2>7. 문의처</h2><p>개인정보와 관련한 문의는 <a href="mailto:{MAIL}" style="color:var(--sky)">{MAIL}</a>로 보내 주세요.</p>
<p class="upd">시행일 2026년 11월 27일</p>""")
simple("/terms/","이용약관 | 일랜시아노트","일랜시아노트 이용약관. 정보 이용, 책임의 한계, 저작권과 권리자 요청 처리 방법을 안내해요.","이용약관","일랜시아노트를 이용하기 전에 알아 두실 내용이에요.",f"""
<h2>1. 서비스</h2><p>일랜시아노트는 일랜시아 모바일 관련 정보와 도구를 무료로 제공하는 비공식 팬 사이트예요.</p>
<h2>2. 정보의 정확성</h2><p>공식 자료로 확인한 정보만 올리지만, 게임 업데이트나 공식 발표 변경으로 실제와 달라질 수 있어요. 중요한 내용은 공식 공지를 함께 확인해 주세요. 사이트 정보를 이용해 생긴 손해에 대해 운영자는 책임지지 않아요.</p>
<h2>3. 저작권</h2><p>사이트에서 직접 쓴 글과 정리 자료의 권리는 일랜시아노트에 있어요. 출처를 밝히고 링크하는 것은 환영하지만, 글을 통째로 옮겨 가는 것은 삼가 주세요. 게임 이름, 이미지, 상표의 권리는 넥슨코리아와 게임듀오 등 각 권리자에게 있어요.</p>
<h2>4. 권리자 요청</h2><p>권리자가 이미지나 내용의 삭제·수정을 요청하면 확인 후 즉시 조치해요. <a href="/contact/" style="color:var(--sky)">문의하기</a>로 연락해 주세요.</p>
<h2>5. 약관 변경</h2><p>약관이 바뀌면 이 페이지에 시행일과 함께 알려요.</p>
<p class="upd">시행일 2026년 11월 27일</p>""")
simple("/contact/","문의하기·제보 | 일랜시아노트","일랜시아노트 문의처. 틀린 정보 제보, 새 쿠폰 제보, 저작권·삭제 요청, 제휴 문의를 이메일로 받아요.","문의하기","틀린 정보, 새 쿠폰, 저작권 요청, 제휴 문의 모두 이메일로 받아요.",f"""
<div class="cta-box" style="margin-bottom:8px"><b>이메일</b><p style="font-size:16px;color:var(--ink);margin:4px 0 12px">{MAIL}</p><div style="display:flex;gap:8px;flex-wrap:wrap"><a class="btn pri sm" href="mailto:{MAIL}?subject=%5B%EC%9D%BC%EB%9E%9C%EC%8B%9C%EC%95%84%EB%85%B8%ED%8A%B8%5D%20%EB%AC%B8%EC%9D%98">메일 보내기</a><button type="button" class="btn sec sm" onclick="elCopy('{MAIL}')">주소 복사</button></div></div>
<h2>이런 내용을 받아요</h2><div class="grid2c">
<div class="box"><b>틀린 정보 제보</b><p>어느 페이지의 어떤 내용이 틀렸는지 알려 주시면 확인 후 고쳐요.</p></div>
<div class="box"><b>새 쿠폰·소식 제보</b><p>공식 출처(공지 링크나 캡처)를 함께 보내 주시면 더 빨리 올릴 수 있어요.</p></div>
<div class="box"><b>저작권·삭제 요청</b><p>권리자 요청은 확인 후 즉시 처리해요. 해당 페이지 주소를 적어 주세요.</p></div>
<div class="box"><b>제휴·기타 문의</b><p>유튜브·커뮤니티 협업 등 무엇이든 편하게 보내 주세요.</p></div></div>
<p class="upd" style="margin-top:14px">보통 1~2일 안에 답장해요.</p>""")

exec(open("/home/claude/elancia/events_gen.py").read())
exec(open("/home/claude/elancia/game_gen.py").read())
exec(open("/home/claude/elancia/craft_gen.py").read())
exec(open("/home/claude/elancia/sb_gen.py").read())
exec(open("/home/claude/elancia/life_gen.py").read())
exec(open("/home/claude/elancia/items_gen.py").read())
exec(open("/home/claude/elancia/col_gen.py").read())
exec(open("/home/claude/elancia/tools_gen.py").read())
exec(open("/home/claude/elancia/map_gen.py").read())
exec(open("/home/claude/elancia/avatar_gen.py").read())
exec(open("/home/claude/elancia/test_gen.py").read())
exec(open("/home/claude/elancia/mon_gen.py").read())
exec(open("/home/claude/elancia/growth_gen.py").read())
exec(open("/home/claude/elancia/quest_gen.py").read())
exec(open("/home/claude/elancia/mastery_gen.py").read())
exec(open("/home/claude/elancia/fish_gen.py").read())
exec(open("/home/claude/elancia/mq_gen.py").read())
exec(open("/home/claude/elancia/rv_gen.py").read())

# ---------- 404 ----------
_h=head("페이지를 찾을 수 없어요 | 일랜시아노트","찾는 페이지가 없어요.","/").replace('<head>','<head><meta name="robots" content="noindex">',1)
_b='<div class="wrap art" id="main"><main><p>주소가 바뀌었거나 아직 준비 중인 페이지예요. 아래에서 찾아보세요.</p><div class="qp" style="display:flex;flex-wrap:wrap;gap:8px;margin:14px 0">'+''.join('<a href="%s" style="padding:9px 14px;border-radius:99px;border:1px solid var(--gold);text-decoration:none;font-weight:700">%s</a>'%(u,n) for u,n in NAV)+'</div></main>'+SIDE+'</div>'
open("404.html","w").write(_h+phero("/404/","페이지를 찾을 수 없어요","404 · 주소를 다시 확인해 주세요.")+_b+FOOT)
# ---------- 사이트맵 ----------
def pri(p): return "1.0" if p=="/" else ("0.9" if p.count("/")==2 else "0.7")
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f'  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><changefreq>daily</changefreq><priority>{pri(p)}</priority></url>\n' for p in pages) + '</urlset>\n'
open("sitemap.xml","w").write(sm)
print(len(pages), "pages")
