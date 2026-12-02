# -*- coding: utf-8 -*-
_MSL={"mudoga":"monk","tusa":"fighter","geomgaek":"swordmaster","jagaek":"assassin","gungsa":"archer","geomsa":"swordsman","aksa":"bard"}
MS={}
for _ln in open("/home/claude/elancia/_src/mastery.txt",encoding="utf-8").read().strip().split("\n"):
    _k,_v=_ln.split("::");_d={}
    for _e in _v.split(";"):
        _n,_jp,_st=_e.split("|");_d.setdefault(_n,[]).append((int(_jp),_st))
    MS[_MSL[_k]]=list(_d.items())
MSREC={"monk":("연속 타격 → 권격 단련 → 쌍격 → 빠른 공방","단단한 육체 · 내공 회복으로 버티기 보강","몰이 사냥은 일반 공격력과 추가타가 체감이 커요."),
"fighter":("창날 연마 → 무리 돌파 → 묵직한 찌르기 → 간격 유지","보스: 거수 공략 · 관통 훈련","사냥은 일반 몬스터 공격력, 보스는 보스 공격력으로 나눠 찍어요."),
"swordmaster":("칼날 단련 → 절기 연마 → 깊은 베기 → 극의","보스: 거수 일격을 일찍","스킬 한 방이 강한 직업이라 스킬 공격력 계열 효율이 좋아요."),
"assassin":("급소 포착 → 급소 파괴 → 예리한 단검 → 쌍격","PvP: 대인 급습 · 그림자 발놀림","치명타 확률을 먼저 올리고 치명 피해를 따라 올려요."),
"archer":("활시위 단련 → 사냥꾼의 화살 → 연속 사격 → 이중 시위","보스: 거수 추적","AI 모드 사냥은 일반 몬스터 공격력이 가장 효율이 좋아요."),
"swordsman":("수비 검술 → 든든한 전열 → 거수 방어 → 치유 친화","공격: 검술 기본","탱커라 보스에게 받는 피해를 줄이는 쪽이 우선이에요."),
"bard":("치유 선율 → 풍부한 마나 → 고른 호흡 → 안정된 연주","솔로: 공격 선율","파티 힐러는 치유량, 혼자 다닐 땐 공격 선율을 먼저 찍어요.")}
def _mast(slug,full=False):
    L=MS.get(slug)
    if not L:return ""
    r=MSREC.get(slug)
    cards="".join('<div class="box" style="margin:8px 0"><b style="font-size:1.05em">%s</b><div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px">%s</div></div>'%(n,"".join('<span class="tag" style="white-space:nowrap">%d단계 · JP %d → <b>%s</b></span>'%(i+1,jp,st) for i,(jp,st) in enumerate(s))) for n,s in L)
    rec=('<div class="note2" style="margin:10px 0"><b>⭐ 추천 순서</b>: %s<br><b>상황별</b>: %s<br><small>%s</small></div>'%r) if r else ""
    return '<h2 id="mastery">직업 숙련(JP) 8종</h2><p>직업 레벨이 오를 때 받는 숙련 포인트(JP)로 찍어요. 단계마다 필요한 JP와 오르는 능력치예요.</p>'+rec+cards+('' if full else '<p><a href="/mastery/" style="color:var(--sky)">7개 직업 숙련 한 번에 비교 ›</a></p>')
