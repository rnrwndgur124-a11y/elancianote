# -*- coding: utf-8 -*-
# exec()로 gen.py 안에서 실행. /craft/ 무기 제작 재료표 + 계산기
import json as _j2
exec(open("/home/claude/elancia/mat_data.py").read())
path = "/craft/"; pages.append(path)
G = {"일반":"#6b6b6b","고급":"#2f8a3a","희귀":"#2a6fc0","영웅":"#8a3fc0"}
# (이름, 등급, 무기공격력, 명중, 공격력, 방어관통, 재료dict, 갈리드, 제작레벨, 숙련EXP, 대성공 시, 획득처)
CR = {
 "주먹 (양손 글러브 · 스미스)": [
  ("레더글러브","일반",3,1,None,None,{"가죽":10},2500,None,18,"","몬스터 드롭, 제작"),
  ("티스레더글러브","일반",5,1,None,None,{"가죽":20},3500,None,28,"","몬스터 드롭, 제작"),
  ("트리레더글러브","고급",8,3,None,None,{"고급 가죽":5,"가공 주괴":5},12000,None,35,"","몬스터 드롭, 제작, 상점, 업적, 길드 던전"),
  ("티아레더글러브","고급",9,3,None,None,{"고급 가죽":6,"가공 주괴":6},20000,None,53,"세드레더글러브","몬스터 드롭, 제작, 길드 던전"),
  ("세드레더글러브","희귀",14,5,6,None,{"고급 가죽":24,"가공 주괴":8,"단조 비급":3},150000,10,None,"","몬스터 드롭, 제작, 길드 던전"),
  ("오스레더글러브","희귀",17,5,6,None,{"고급 가죽":50,"가공 주괴":30,"단조 비급":5,"공명의 악보":5},375000,10,None,"데브레더글러브","제작, 길드 던전, 보스"),
  ("데브레더글러브","영웅",21,8,11,1,{"고급 가죽":100,"가공 주괴":50,"상급 단조 비급":4,"상급 공명의 악보":3,"고대 무기 파편":1},1500000,30,None,"","길드 던전, 제작, 보스")],
 "단검 (한손 대거 · 스미스)": [
  ("대거","일반",2,1,None,None,{"주괴":5,"천":5},2500,None,18,"","몬스터 드롭, 제작"),
  ("티스대거","일반",3,1,None,None,{"주괴":10,"천":10},3500,None,28,"","몬스터 드롭, 제작"),
  ("트리대거","고급",5,3,None,None,{"가공 주괴":5,"비단":5},12000,None,35,"","몬스터 드롭, 제작, 상점, 업적, 길드 던전"),
  ("티아대거","고급",6,3,None,None,{"가공 주괴":6,"비단":6},20000,None,53,"세드대거","몬스터 드롭, 제작, 길드 던전"),
  ("세드대거","희귀",9,5,4,None,{"가공 주괴":24,"비단":8,"기교의 비급":3},150000,10,None,"","몬스터 드롭, 제작, 길드 던전"),
  ("오스대거","희귀",11,5,4,None,{"가공 주괴":50,"비단":30,"기교의 비급":5,"수호의 도안":5},375000,10,None,"데브대거","제작, 길드 던전, 보스"),
  ("데브대거","영웅",14,8,7,1,{"가공 주괴":100,"비단":50,"상급 기교의 비급":4,"상급 수호의 도안":3,"고대 무기 파편":1},1500000,30,None,"","길드 던전, 제작, 보스")],
 "검 (한손 롱소드 · 스미스)": [
  ("롱소드","일반",2,1,None,None,{"주괴":5,"가죽":5},2500,None,18,"","몬스터 드롭, 제작"),
  ("티스롱소드","일반",3,1,None,None,{"주괴":10,"가죽":10},3500,None,28,"","몬스터 드롭, 제작"),
  ("트리롱소드","고급",5,3,None,None,{"가공 주괴":5,"고급 가죽":5},12000,None,35,"","몬스터 드롭, 제작, 상점, 업적, 길드 던전"),
  ("티아롱소드","고급",6,3,None,None,{"가공 주괴":6,"고급 가죽":6},20000,None,53,"세드롱소드","몬스터 드롭, 제작, 길드 던전"),
  ("오스롱소드","희귀",11,5,4,None,{"가공 주괴":50,"고급 가죽":30,"단조 비급":5,"기교의 비급":5},375000,10,None,"데브롱소드","제작, 길드 던전, 보스"),
  ("데브롱소드","영웅",14,8,7,1,{"가공 주괴":100,"고급 가죽":50,"상급 단조 비급":4,"상급 기교의 비급":3,"고대 무기 파편":1},1500000,30,None,"","길드 던전, 제작, 보스")],
 "도 (양손도 · 스미스)": [
  ("고태도","일반",3,1,None,None,{"주괴":5,"가죽":5},2500,None,18,"","제작, 몬스터 드롭"),
  ("티스고태도","일반",5,1,None,None,{"주괴":10,"가죽":10},3500,None,28,"","제작, 몬스터 드롭"),
  ("티아고태도","고급",9,3,None,None,{"가공 주괴":6,"고급 가죽":6},20000,None,53,"세드고태도","제작, 몬스터 드롭, 길드 던전"),
  ("세드고태도","희귀",14,5,6,None,{"가공 주괴":24,"고급 가죽":8,"단조 비급":3},150000,10,None,"","제작, 몬스터 드롭, 길드 던전"),
  ("오스고태도","희귀",17,5,6,None,{"가공 주괴":50,"고급 가죽":30,"단조 비급":5,"수호의 도안":5},375000,10,None,"데브고태도","제작, 길드 던전, 보스"),
  ("데브고태도","영웅",21,8,11,1,{"가공 주괴":100,"고급 가죽":50,"상급 단조 비급":4,"상급 수호의 도안":3,"고대 무기 파편":1},1500000,30,None,"","제작, 길드 던전, 보스")],
 "창 (양손 롱스피어 · 목공)": [
  ("롱스피어","일반",3,1,None,None,{"주괴":5,"목재":5},2500,None,4,"","제작, 몬스터 드롭"),
  ("티스롱스피어","일반",5,1,None,None,{"주괴":10,"목재":10},3500,None,5,"","제작, 몬스터 드롭"),
  ("트리롱스피어","고급",8,3,None,None,{"가공 주괴":5,"가공목":5},12000,None,7,"","제작, 몬스터 드롭, 상점, 업적, 길드 던전"),
  ("티아롱스피어","고급",9,3,None,None,{"가공 주괴":6,"가공목":6},20000,None,10,"세드롱스피어","제작, 몬스터 드롭, 길드 던전"),
  ("세드롱스피어","희귀",14,5,6,None,{"가공 주괴":24,"가공목":8,"단조 비급":3},150000,None,14,"","제작, 몬스터 드롭, 길드 던전"),
  ("오스롱스피어","희귀",17,5,6,None,{"가공 주괴":50,"가공목":30,"단조 비급":5,"공명의 악보":5},375000,None,18,"데브롱스피어","제작, 길드 던전, 보스"),
  ("데브롱스피어","영웅",21,8,11,1,{"가공 주괴":100,"가공목":50,"상급 단조 비급":4,"상급 공명의 악보":3,"고대 무기 파편":1},1500000,None,21,"","제작, 길드 던전, 보스")],
 "하프 (양손 하프 · 스미스)": [
  ("우든하프","일반",2,1,None,None,{"주괴":5,"천":5},2500,None,18,"","몬스터 드롭, 제작"),
  ("티스우든하프","일반",3,1,None,None,{"주괴":10,"천":10},3500,None,28,"","몬스터 드롭, 제작"),
  ("트리우든하프","고급",5,3,None,None,{"가공 주괴":5,"비단":5},12000,None,35,"","몬스터 드롭, 제작, 상점, 업적, 길드 던전"),
  ("티아우든하프","고급",6,3,None,None,{"가공 주괴":6,"비단":6},20000,None,53,"세드우든하프","몬스터 드롭, 제작, 길드 던전"),
  ("세드우든하프","희귀",9,5,4,None,{"가공목":24,"가공 주괴":8,"공명의 악보":3},150000,10,None,"","몬스터 드롭, 제작, 길드 던전"),
  ("오스우든하프","희귀",11,5,4,None,{"가공목":50,"가공 주괴":30,"공명의 악보":5,"수호의 도안":5},375000,10,None,"데브우든하프","제작, 길드 던전, 보스"),
  ("데브우든하프","영웅",14,8,7,1,{"가공목":100,"가공 주괴":50,"상급 공명의 악보":4,"상급 수호의 도안":3,"고대 무기 파편":1},1500000,30,None,"","길드 던전, 제작, 보스")],
 "활 (양손 활 · 목공)": [
  ("우든보우","일반",2,1,None,None,{"목재":10},2500,None,4,"","몬스터 드롭, 제작"),
  ("티스우든보우","일반",3,1,None,None,{"목재":20},3500,None,5,"","몬스터 드롭, 제작"),
  ("트리우든보우","고급",5,3,None,None,{"가공목":8,"비단":2},12000,None,7,"","몬스터 드롭, 제작, 상점, 업적, 길드 던전"),
  ("티아우든보우","고급",6,3,None,None,{"가공목":10,"비단":2},20000,None,10,"세드우든보우","몬스터 드롭, 제작, 길드 던전"),
  ("세드우든보우","희귀",9,5,4,None,{"가공목":24,"비단":8,"기교의 비급":3},150000,None,14,"","몬스터 드롭, 제작, 길드 던전"),
  ("오스우든보우","희귀",11,5,4,None,{"가공목":50,"비단":30,"공명의 악보":5,"기교의 비급":5},375000,None,18,"데브우든보우","제작, 길드 던전, 보스"),
  ("데브우든보우","영웅",14,8,7,1,{"비단":50,"상급 기교의 비급":3},1500000,None,21,"","길드 던전, 제작, 보스")]}
PARTIAL={"데브우든보우"}
import json as _ji
ICONS=_ji.load(open("/home/claude/elancia/item_icons.json"))
GB={"일반":"#8a8a8a","고급":"#2f8a3a","희귀":"#2a6fc0","영웅":"#8a3fc0"}
def NM(n,g):
    ic=ICONS.get(n)
    im=('<img class="ii" src="%s" alt="%s 아이콘" width="44" height="44" loading="lazy" style="border-color:%s">'%(ic,n,GB[g])) if ic else '<span class="ii ph"></span>'
    return '<div class="nm">%s<div><b style="color:%s">%s</b><span class="gd" style="background:%s">%s</span></div></div>'%(im,G[g],n,GB[g],g)

def CARD(n,g,stats,mats,gold,cond,great,src="",partial=False):
    ic=ICONS.get(n)
    im=('<img class="ii" src="%s" alt="%s" width="52" height="52" loading="lazy" style="border-color:%s">'%(ic,n,GB[g])) if ic else '<span class="ii ph"></span>'
    sts="".join('<span>%s</span>'%x for x in stats.split(" · ")) if stats and stats!="확인 중" else '<span class="q">능력치 확인 중</span>'
    ms="".join('<span>%s <b>×%s</b></span>'%(k,format(v,",")) for k,v in mats.items())+('<span class="q">나머지 확인 중</span>' if partial else "")
    s='<div class="icd" style="--gc:%s"><div class="ih">%s<div><b>%s</b><span class="gd" style="background:%s">%s</span></div></div>'%(GB[g],im,n,GB[g],g)
    s+='<div class="is">%s</div><div class="im">%s</div>'%(sts,ms)
    s+='<div class="ib"><span class="gold">%s</span>%s</div>'%(("💰 "+format(gold,",")+" 갈리드") if gold else "갈리드 확인 중", ('<span class="cond">%s</span>'%cond) if cond else "")
    if great: s+='<div class="ig">✨ 대성공 시 <b>%s</b></div>'%great
    if src: s+='<div class="isrc">획득: %s</div>'%src
    return s+'</div>'
def f(n): return "-" if n is None else format(n, ",")
def st(r):
    p=[]
    for k,v in (("무기공격력",r[2]),("명중",r[3]),("공격력",r[4]),("방어관통",r[5])):
        if v: p.append("%s %d"%(k,v))
    return " · ".join(p) or "확인 중"
secs=""; flat={}
for cat, rows in CR.items():
    secs += '<h3 id="w%d" style="margin:22px 0 8px;scroll-margin-top:70px">%s <span style="font-size:13px;color:var(--dim);font-weight:600">%d종</span></h3>' % (list(CR).index(cat), cat, len(rows))
    secs += '<div class="icg">'+"".join(CARD(r[0],r[1],st(r),r[6],r[7]," · ".join(x for x in [("숙련 Lv.%d"%r[8]) if r[8] else "",("숙련 EXP +%d"%r[9]) if r[9] else ""] if x),r[10],r[11],r[0] in PARTIAL) for r in rows)+'</div>'
    for r in rows:
        if r[7] is not None: flat[r[0]]={"m":r[6],"g":r[7],"lv":r[8],"i":ICONS.get(r[0],"")}

ARMS={"모자": [("허름한 터번","일반","최대체력 20 · 회피 1",{"천":5},800,None,18,""),
  ("지저분한 터번","일반","최대체력 30 · 회피 1",{"천":10},1000,None,28,""),
  ("고급 터번","고급","최대체력 50 · 회피 2",{"비단":8,"고급 가죽":2},3000,None,35,""),
  ("장인의 터번","고급","최대체력 60 · 회피 3",{"비단":16,"고급 가죽":4},4000,None,53,"깃털 투구(군청)"),
  ("깃털 투구(군청)","희귀","최대체력 80 · 회피 4 · 명중 1",{"가공 주괴":30,"비단":10,"수호의 도안":3},30000,10,None,""),
  ("깃털 투구(연청)","희귀","최대체력 90 · 회피 4 · 명중 2",{"가공 주괴":50,"비단":30,"기교의 비급":4,"수호의 도안":3},60000,10,None,"깃털 투구(자월)"),
  ("깃털 투구(자월)","영웅","최대체력 130 · 회피 5 · 명중 3 · 방어력 1",{"가공 주괴":100,"비단":50,"상급 기교의 비급":1,"상급 수호의 도안":1,"고대 방어구 파편":1},250000,30,None,"")],
 "상의": [("허름한 튜닉","일반","최대체력 20 · 회피 1",{"천":5},800,None,18,""),
  ("지저분한 튜닉","일반","최대체력 30 · 회피 1",{"천":10},1000,None,28,""),
  ("고급 튜닉","고급","최대체력 60 · 회피 3",{"비단":5,"고급 가죽":5},3000,None,35,""),
  ("장인의 튜닉","고급","최대체력 70 · 회피 3",{"비단":10,"고급 가죽":10},4000,None,53,"가니쉬(군청)"),
  ("가니쉬(군청)","희귀","최대체력 80 · 회피 4 · 방어관통 1",{"고급 가죽":30,"비단":10,"수호의 도안":3},30000,10,None,""),
  ("가니쉬(연청)","희귀","최대체력 90 · 회피 4 · 방어관통 2",{"고급 가죽":50,"비단":30,"단조 비급":4,"기교의 비급":3},60000,10,None,"가니쉬(자월)"),
  ("가니쉬(자월)","영웅","최대체력 130 · 회피 5 · 방어관통 3 · 상태이상저항 1",{"고급 가죽":100,"비단":50,"상급 단조 비급":1,"상급 기교의 비급":1,"고대 방어구 파편":1},250000,30,None,"")],
 "하의": [("허름한 반바지","일반","최대체력 20 · 회피 1",{"천":5},800,None,18,""),
  ("지저분한 반바지","일반","최대체력 30 · 회피 1",{"천":10},1000,None,28,""),
  ("고급 반바지","고급","최대체력 60 · 회피 3",{"비단":5,"고급 가죽":5},3000,None,35,""),
  ("장인의 반바지","고급","최대체력 70 · 회피 3",{"비단":10,"고급 가죽":10},4000,None,53,"밀단 칠부바지(군청)"),
  ("밀단 칠부바지(군청)","희귀","최대체력 80 · 회피 4 · 방어력 1",{"비단":30,"고급 가죽":10,"수호의 도안":3},30000,10,None,""),
  ("밀단 칠부바지(연청)","희귀","최대체력 90 · 회피 4 · 방어력 2",{"비단":50,"고급 가죽":30,"단조 비급":4,"수호의 도안":3},60000,10,None,"밀단 칠부바지(자월)"),
  ("밀단 칠부바지(자월)","영웅","최대체력 130 · 회피 5 · 방어력 3 · 상태이상적중 1",{"비단":100,"고급 가죽":50,"상급 단조 비급":1,"상급 수호의 도안":1,"고대 방어구 파편":1},250000,30,None,"")],
 "신발": [("허름한 레더슈즈","일반","최대체력 20 · 명중 1",{"가죽":5},800,None,18,""),
  ("지저분한 레더슈즈","일반","최대체력 30 · 명중 1",{"가죽":10},1000,None,28,""),
  ("고급 레더슈즈","고급","최대체력 60 · 명중 3",{"고급 가죽":8,"비단":2},3000,None,35,""),
  ("장인의 레더슈즈","고급","최대체력 70 · 명중 3",{"고급 가죽":18,"비단":4},4000,None,53,"밤슈즈(군청)"),
  ("밤슈즈(군청)","희귀","최대체력 80 · 명중 4 · 회피 1",{"고급 가죽":30,"가공 주괴":10,"수호의 도안":3},30000,10,None,""),
  ("밤슈즈(연청)","희귀","최대체력 90 · 명중 4 · 회피 2",{"고급 가죽":50,"가공 주괴":30,"공명의 악보":4,"기교의 비급":3},60000,10,None,"밤슈즈(자월)"),
  ("밤슈즈(자월)","영웅","최대체력 130 · 명중 5 · 회피 3 · <b>이동속도 1.0</b>",{"고급 가죽":100,"가공 주괴":50,"상급 공명의 악보":1,"상급 기교의 비급":1,"고대 방어구 파편":1},250000,30,None,"")],
 "방패 (목공)": [("우든 실드","일반","최대체력 20 · 방어력 1",{"목재":5,"주괴":1},800,None,4,""),
  ("오크의 실드","일반","최대체력 30 · 방어력 1",{"목재":10,"주괴":5},1000,None,5,""),
  ("아이언 실드","고급","최대체력 60 · 방어력 3",{"가공목":8,"가공 주괴":2},3000,None,7,""),
  ("비늘 방패","고급","최대체력 70 · 방어력 3",{"가공목":20,"가공 주괴":4},4000,None,10,"고블린의 실드"),
  ("고블린의 실드","희귀","최대체력 80 · 방어력 4 · 극대화저항 1",{"가공목":30,"가공 주괴":10,"수호의 도안":3},30000,None,14,""),
  ("해골의 실드","희귀","최대체력 90 · 방어력 4 · 극대화저항 2",{"가공목":50,"가공 주괴":30,"공명의 악보":4,"수호의 도안":3},60000,None,18,"비스컬의 실드"),
  ("비스컬의 실드","영웅","최대체력 130 · 방어력 5 · 명중 3 · 치명피해저항 1",{"가공목":100,"가공 주괴":50,"상급 공명의 악보":1,"상급 수호의 도안":1,"고대 방어구 파편":1},250000,None,21,"")]}
ARMH='<h2 id="armor">방어구 제작 (모자·상의·하의·신발·방패)</h2><p>모자·상의·하의·신발은 <b>재단</b>, 방패는 <b>목공</b> 숙련으로 만들어요. 다섯 부위 모두 등급 구조가 같아요: 일반 2종 → 고급 2종 → 희귀 2종(재단 Lv.10) → 영웅 1종(재단 Lv.30). 방패(목공)는 레벨 제한이 없어요. 고급 두 번째 장비를 만들다 대성공하면 희귀가, 희귀 두 번째를 만들다 대성공하면 영웅이 나와요.</p>'
ARMH+='<div class="note2"><b>부위별 특징:</b> 모자는 <b>명중</b>, 상의는 <b>방어관통</b>, 하의는 <b>방어력</b>, 신발은 <b>명중·회피</b>, 방패는 <b>극대화저항</b>이 희귀부터 붙어요. 영웅 신발 밤슈즈(자월)에는 유일하게 <b>이동속도 1.0</b>이 있어요. 영웅 방어구 5부위를 다 맞추려면 갈리드 125만, 고대 방어구 파편 5개가 들어요.</div>'
for part,rows in ARMS.items():
    ARMH+='<h3 id="a%d" style="margin:22px 0 8px;scroll-margin-top:70px">%s <span style="font-size:13px;color:var(--dim);font-weight:600">%d종</span></h3>'%(list(ARMS).index(part),part,len(rows))+'<div class="icg">'+"".join(CARD(a[0],a[1],a[2],a[3],a[4]," · ".join(x for x in [((("목공" if "목공" in part else "재단")+" Lv.%d")%a[5]) if a[5] else "",("숙련 EXP +%d"%a[6]) if a[6] else ""] if x),a[7]) for a in rows)+'</div>'
    for a in rows: flat[a[0]]={"m":a[3],"g":a[4],"lv":a[5],"i":ICONS.get(a[0],"")}

MATH='<h2 id="mat">제작 재료 사전 (중간 재료 만드는 법)</h2><p>무기·방어구에 들어가는 중간 재료도 직접 만들 수 있어요. 전부 <b>귀속</b>이라 거래는 안 돼요. 위 계산기의 <b>원재료로 풀면</b>이 이 표를 따라 끝까지 계산해 줘요.</p><div class="icg">'+"".join(CARD(k,v[4],"",v[0],v[1],(("%s Lv.%d"%(v[2],v[3])) if v[3] else (v[2]+" Lv.0" if v[2] else "")),("%s 2개"%k) if v[4]=="고급" else "",{"지식의 결정":"몬스터 드롭, 업적, 보스, 제작 (10번 실패하면 성공 보장)","별의 영혼":"제작, 분해, 일일 의뢰, 보스, 상점, 퀘스트, 파티·길드 던전","별의 정수":"제작, 분해, 보스 · 별자리 재료"}.get(k,"제작, 길드 던전, 분해, 업적, 보스" if v[4]=="고급" else "제작, 보스")) for k,v in MATREC.items()).replace('<span class="q">능력치 확인 중</span>','').replace('갈리드 확인 중','갈리드 없음')+'</div>'+'<div class="note2"><b>팁:</b> 영웅 장비 하나에 상급 비급류 1개 = 일반 비급 7개 + 별의 영혼 + 갈리드 10만이에요. 병목은 <b>고대 파편</b>(보스·길드 던전)과 <b>갈리드</b>예요.</div>'
NW=sum(len(v) for v in CR.values()); NA=sum(len(v) for v in ARMS.values())
CHIPCSS='<style>.rawb{margin-top:10px;padding:10px 12px;border:1px dashed #d29b2e;border-radius:10px;background:#fff8e6}.rawb>div{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 4px}.rw{display:inline-flex;align-items:center;gap:4px;background:#fff;border:1px solid var(--line);border-radius:8px;padding:3px 8px;font-size:14px}.rw img{width:22px;height:22px;image-rendering:pixelated}.rw b{color:#8a5a00}.rawb small{color:var(--dim)}.chipnav{max-width:100%;overflow:hidden}.chipnav>div{max-width:100%;overscroll-behavior-x:contain}.icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}.icd{border:1px solid var(--line);border-left:4px solid var(--gc);border-radius:12px;background:var(--card);padding:12px 13px;display:flex;flex-direction:column;gap:8px}.ih{display:flex;align-items:center;gap:11px}.ih b{display:block;font-size:16.5px;line-height:1.25;color:var(--ink)}.icd .ii{width:52px;height:52px}.is,.im{display:flex;flex-wrap:wrap;gap:5px}.is span{font-size:13px;font-weight:700;background:#eef3e4;color:#2f4a28;border-radius:6px;padding:3px 8px}.im span{font-size:13px;background:#f4ecd6;border:1px solid #e3d5ae;color:#5b4a1e;border-radius:6px;padding:2px 8px}.im b{color:#8a5a00}.is .q,.im .q{background:#eee;color:#888;border:0;font-weight:500}.ib{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px;font-size:13.5px}.ib .gold{font-weight:800;color:#8a5a00}.ib .cond{color:var(--dim);font-weight:600}.ig{font-size:13.5px;background:linear-gradient(90deg,#f6ecff,#fff);border:1px solid #dcc6f3;border-radius:8px;padding:5px 9px;color:#5b2a8a}.isrc{font-size:12.5px;color:var(--dim)}.nm{display:flex;align-items:center;gap:10px;min-width:150px}.nm b{display:block;font-size:15px;line-height:1.3}.ii{flex:0 0 auto;width:44px;height:44px;border-radius:8px;border:2px solid;background:#0f1530;image-rendering:pixelated}.ii.ph{display:inline-block;border-color:var(--line);background:#ddd3b6}.gd{display:inline-block;margin-top:3px;font-size:11px;font-weight:700;color:#fff;border-radius:4px;padding:0 6px}.cicon{display:flex;align-items:center;gap:12px;margin:10px 0 0}.cicon img{width:64px;height:64px;border-radius:10px;border:2px solid #d29b2e;background:#0f1530;image-rendering:pixelated}.chipnav{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0 8px;margin:0 0 6px;border-bottom:1px solid var(--line)}.chipnav b{flex:0 0 auto;align-self:center;white-space:nowrap;font-size:12px;color:var(--dim);margin-right:2px}.chipnav div{display:flex;gap:6px;overflow-x:auto;padding-bottom:4px;-webkit-overflow-scrolling:touch}.chipnav a{flex:0 0 auto;display:inline-flex;align-items:center;white-space:nowrap;line-height:1.2;border:1px solid var(--line);background:var(--card);border-radius:99px;padding:7px 13px;font-size:14px;font-weight:700;color:var(--ink);text-decoration:none}.chipnav a.w{border-color:#d29b2e}.chipnav a:hover{background:#f4e3b8}.kpi{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:0 0 14px}.kpi div{border:1px solid var(--line);background:var(--card);border-radius:12px;padding:10px 12px}.kpi b{display:block;font-size:22px;color:var(--goldtx)}.kpi span{font-size:13px;color:var(--dim)}@media(max-width:600px){.kpi{grid-template-columns:repeat(2,minmax(0,1fr))}}</style>'
CHIPS=CHIPCSS+'<div class="kpi"><div><b>%d종</b><span>무기 레시피</span></div><div><b>%d종</b><span>방어구 레시피</span></div><div><b>%d</b><span>무기 계열</span></div><div><b>5</b><span>방어구 부위</span></div></div>'%(NW,NA,len(CR))
CHIPS+='<nav class="chipnav" aria-label="제작 분류 바로가기"><div><b>무기</b>'+"".join('<a class="w" href="#w%d"><img src="%s" alt="" width="22" height="22" style="margin-right:5px;border-radius:4px;background:#0f1530;image-rendering:pixelated">%s</a>'%(i,ICONS.get(CR[k][-1][0],ICONS.get(CR[k][-2][0],"")),k.split(" (")[0]) for i,k in enumerate(CR))+'<b style="margin-left:8px">방어구</b>'+"".join('<a href="#a%d"><img src="%s" alt="" width="22" height="22" style="margin-right:5px;border-radius:4px;background:#0f1530;image-rendering:pixelated">%s</a>'%(i,ICONS.get(ARMS[k][-1][0],""),k.split(" (")[0]) for i,k in enumerate(ARMS))+'<a href="#calc">🧮 계산기</a><a href="#mat">재료 사전</a></div></nav>'
opts="".join('<option>%s</option>'%k for k in flat)
CALC=('<div class="gcalc"><label for="cw">장비 고르기</label><select id="cw" style="font-size:16px;padding:8px;border:1px solid var(--line);border-radius:8px;background:#fffdf5;max-width:100%">'+opts+'</select>'
 ' <label for="cn" style="display:inline;margin-left:8px">개수</label> <input type="number" id="cn" min="1" value="1" inputmode="numeric" style="width:80px">'
 '<div class="gout" id="cout"></div></div>'
 '<script>(function(){var D='+_j2.dumps(flat,ensure_ascii=False)+',R='+_j2.dumps(MATJS,ensure_ascii=False)+',IC='+_j2.dumps({k:ICONS[k] for k in ICONS if k in ("주괴","천","가죽","목재","별가루","생명의 결정","별의 영혼") or k in MATREC},ensure_ascii=False)+',w=document.getElementById("cw"),n=document.getElementById("cn"),o=document.getElementById("cout");'
 'function F(x){return x.toLocaleString("ko-KR")}function d(){var r=D[w.value],c=Math.max(1,parseInt(n.value)||1),s=[];for(var k in r.m)s.push(k+" <b>"+F(r.m[k]*c)+"</b>");'
 'o.innerHTML=(r.i?"<div class=\\"cicon\\"><img src=\\""+r.i+"\\" alt=\\"\\"><b style=\\"font-size:18px\\">"+w.value+" × "+c+"</b></div>":"")+"필요 재료: "+s.join(", ")+"<br>갈리드 <b>"+F(r.g*c)+"</b>"+(r.lv?"<br>제작 숙련 <b>Lv."+r.lv+"</b> 이상 필요":"")+raw(r,c)}'
 'function ex(name,q,acc){var x=R[name];if(!x){acc[name]=(acc[name]||0)+q;return}acc.__g=(acc.__g||0)+x.g*q;for(var k in x.m)ex(k,x.m[k]*q,acc)}'
 'function raw(r,c){var acc={__g:r.g*c},has=0;for(var k in r.m){if(R[k])has=1;ex(k,r.m[k]*c,acc)}if(!has)return"";var s=[],g=acc.__g;delete acc.__g;'
 'for(var k in acc)s.push("<span class=\\"rw\\">"+(IC[k]?"<img src=\\""+IC[k]+"\\" alt=\\"\\">":"")+k+" <b>"+F(acc[k])+"</b></span>");'
 'return"<div class=\\"rawb\\"><b>🧮 원재료로 풀면</b> (중간 재료까지 직접 만들 때)<div>"+s.join("")+"<span class=\\"rw\\">💰 갈리드 <b>"+F(g)+"</b></span></div><small>대성공(2개)이 나오면 더 적게 들어요.</small></div>"}w.onchange=d;n.oninput=d;d()})();</script>')
qs=[("일랜시아 모바일 무기 제작은 어디서 하나요?","메뉴의 제작에서 무기·방어구·스킬북·요리를 만들 수 있어요. 검·도 같은 쇠 무기는 스미스, 활은 목공 숙련으로 만들어요."),
    ("대성공은 뭔가요?","제작할 때 확률로 한 등급 위 무기가 나오는 거예요. 예를 들어 티아고태도를 만들다 대성공하면 세드고태도, 오스고태도는 데브고태도가 나와요."),
    ("데브 무기 만들려면 뭐가 필요한가요?","데브 무기(글러브·대거·롱소드·고태도)는 영웅 등급이라 제작 숙련 Lv.30, 갈리드 150만, 가공 주괴 100, 고급 가죽 50, 상급 비급·도안·악보 중 두 가지, 고대 무기 파편 1개가 필요해요."),
    ("무기 등급 순서는?","이름 앞말로 알 수 있어요. (없음)·티스 = 일반, 트리·티아 = 고급, 세드·오스 = 희귀, 데브 = 영웅이에요."),
    ("활은 제작 레벨 제한이 없나요?","출시일 화면 기준 목공으로 만드는 활·창에는 레벨 제한 표시가 없었어요. 데브롱스피어(영웅)도 목공 레벨 조건 없이 재료만 있으면 돼요. 스미스 무기(글러브·대거·검·도)의 희귀 등급은 스미스 Lv.10, 영웅 등급은 Lv.30이 필요해요.")]

_RV={}
for _cat,_its in CR.items():
    for _it in _its:
        for _m,_q in _it[6].items(): _RV.setdefault(_m,[]).append((_it[0],_q,_it[1]))
for _cat,_its in ARMS.items():
    for _it in _its:
        for _m,_q in _it[3].items(): _RV.setdefault(_m,[]).append((_it[0],_q,_it[1]))
for _k,_v in MATREC.items():
    for _m,_q in _v[0].items(): _RV.setdefault(_m,[]).append((_k,_q,_v[4]))
_GC={"일반":"#8a8a8a","고급":"#2f8a3a","희귀":"#2a6fc0","영웅":"#8a3fc0"}
REV='<style>.rvb{font-size:16px;font-weight:700;border-radius:12px;border:1px solid var(--line);background:#fff;cursor:pointer}</style><h2 id="rev">재료로 찾기</h2><p>가진 재료를 누르면 <b>그 재료가 들어가는 장비·중간 재료</b>를 전부 보여 줘요.</p><div class="cst" id="rvb" style="display:flex;flex-wrap:wrap;gap:6px">'+"".join('<button type="button" class="rvb" data-m="%s" style="margin:0;padding:10px 12px">%s <small>%d</small></button>'%(m,m,len(v)) for m,v in sorted(_RV.items(),key=lambda x:-len(x[1])))+'</div><div id="rvo" class="note2" style="margin-top:10px">재료를 눌러 보세요.</div><script>(function(){var R='+_j2.dumps({m:[[a,b,_GC.get(c,"#555")] for a,b,c in v] for m,v in _RV.items()},ensure_ascii=False)+';document.getElementById("rvb").onclick=function(e){var b=e.target.closest("[data-m]");if(!b)return;var m=b.getAttribute("data-m");document.getElementById("rvo").innerHTML="<b>"+m+"</b> 이(가) 들어가는 것 "+R[m].length+"개<ul style=\\"margin:8px 0 0;padding-left:18px;line-height:1.9\\">"+R[m].map(function(x){return"<li><b style=\\"color:"+x[2]+"\\">"+x[0]+"</b> — "+x[1].toLocaleString("ko-KR")+"개</li>"}).join("")+"</ul>"}})();</script>'
body=(GCSS+CHIPS+
 REV+'<h2 id="calc">제작 재료 계산기</h2><p>무기·방어구 %d종 중 하나와 개수를 고르면'%(NW+NA)+' 재료와 갈리드 총량을 바로 계산해요.</p>'+CALC+
 '<h2 id="grade">이름으로 등급 읽는 법</h2>'+gtbl(["앞말","등급","예시"],[["(없음) · 티스","일반","고태도, 티스우든보우"],["트리 · 티아",'<b style="color:#2f8a3a">고급</b>',"트리롱소드, 티아고태도"],["세드 · 오스",'<b style="color:#2a6fc0">희귀</b>',"세드우든보우, 오스롱소드"],["데브",'<b style="color:#8a3fc0">영웅</b>',"데브고태도, 데브롱소드"]])+
 '<div class="note2"><b>대성공 팁:</b> 티아 → 세드, 오스 → 데브처럼 <b>대성공하면 한 등급 위</b>가 나와요. 재료가 비슷하다면 대성공 대상이 있는 무기를 만드는 게 이득이에요.</div>'
 '<h2 id="list">무기별 재료표</h2><p>출시일 제작 화면에서 확인한 값이에요. 비어 있는 칸은 화면이 아직 없어 확인 중이에요. 숙련 EXP는 제작 숙련 Lv.0 기준 한 번 만들 때 오르는 양이에요.</p>'+secs+
 ARMH+MATH+'<div class="shot"><img src="/img/events/craft_os.webp" alt="일랜시아 모바일 오스롱소드 제작 재료 화면" loading="lazy"></div>'
 '<div class="shot"><img src="/img/events/craft_bow.webp" alt="오스우든보우 제작 재료 화면" loading="lazy"></div>'
 '<p>어떤 무기가 어느 직업용인지는 <a href="/ability/" style="color:var(--sky)">어빌리티·전직</a>, 생활 직업은 <a href="/jobs/blacksmith/" style="color:var(--sky)">대장장이</a> · <a href="/jobs/carpenter/" style="color:var(--sky)">목공사</a>에서 볼 수 있어요.</p>'+COPY+
 '<h2>자주 묻는 질문</h2>'+faq_html(qs)+SHARE)
write(path, head("일랜시아 모바일 제작 재료표: 무기·방어구 레시피 82종 + 계산기 | 일랜시아노트",
 "일랜시아 모바일 무기 제작 재료 총정리. 글러브·대거·롱소드·고태도·롱스피어·우든보우·우든하프 등급별 능력치, 필요 재료와 갈리드, 스미스·목공 레벨 조건, 대성공 시 나오는 장비, 터번·튜닉·반바지·깃털 투구·가니쉬·밀단 칠부바지·레더슈즈 방어구 24종, 재료 얻는 곳, 개수만 넣으면 되는 재료 계산기.",
 path,[faq_ld(qs)],"/img/events/craft_os.webp")
 + phero(path,"제작 재료표 (무기·방어구)","주먹·단검·검·도·활·하프·창 무기 7계열과 방어구 5부위의 등급별 재료와 능력치, 대성공 결과를 정리하고 재료 계산기를 붙였어요.")
 + '<div class="wrap art" id="main"><main>'+body+'</main>'+SIDE+'</div>'+FOOT)
