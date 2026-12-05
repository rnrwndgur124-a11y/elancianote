# -*- coding: utf-8 -*-
import glob,json,random,os
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageEnhance
R="/home/claude/elancia/img/";OUT=R+"home/";os.makedirs(OUT,exist_ok=True)
IT=sorted(glob.glob(R+"items/*.webp"))
FB="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
def F(n):return ImageFont.truetype(FB,n,index=1)
W,H=800,500
def bg(path,blur=0,dark=0.55,pos=0.5):
    im=Image.open(R+path).convert("RGB");s=max(W/im.width,H/im.height);im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(im.width-W)//2;y=int((im.height-H)*pos);im=im.crop((x,y,x+W,y+H))
    if blur:im=im.filter(ImageFilter.GaussianBlur(blur))
    im=ImageEnhance.Brightness(im).enhance(1-dark*0.5)
    g=Image.new("L",(1,H));[g.putpixel((0,j),int(255*min(1,max(0,(j/H-0.35)/0.65))**1.2*0.92)) for j in range(H)]
    im.paste(Image.new("RGB",(W,H),(10,14,28)),(0,0),g.resize((W,H)));return im.convert("RGBA")
def spr(im,path,h,xy,glow=(255,210,110),nearest=True,shadow=True):
    s=Image.open(R+path).convert("RGBA") if isinstance(path,str) else path
    k=h/s.height;s=s.resize((max(1,int(s.width*k)),int(h)),Image.NEAREST if nearest else Image.LANCZOS)
    if s.split()[3].getextrema()[0]>200:
        r=max(14,s.width//10);m=Image.new("L",s.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,s.width-1,s.height-1),radius=r,fill=255);s.putalpha(m)
        bd=Image.new("RGBA",(s.width+10,s.height+10),(0,0,0,0));ImageDraw.Draw(bd).rounded_rectangle((0,0,s.width+9,s.height+9),radius=r+4,fill=(230,185,90,255));bd.alpha_composite(s,(5,5));s=bd
    if glow:
        a=s.split()[3].filter(ImageFilter.GaussianBlur(14));gl=Image.new("RGBA",s.size,glow+(0,));gl.putalpha(a.point(lambda v:min(255,v*1.6)))
        pad=Image.new("RGBA",(s.width+60,s.height+60));pad.paste(gl,(30,30),gl);pad=pad.filter(ImageFilter.GaussianBlur(10));im.alpha_composite(pad,(int(xy[0])-30,int(xy[1])-30))
    if shadow:
        sh=Image.new("RGBA",s.size,(0,0,0,0));sh.putalpha(s.split()[3].point(lambda v:v*0.55));sh=sh.filter(ImageFilter.GaussianBlur(6));im.alpha_composite(sh,(int(xy[0])+6,int(xy[1])+10))
    im.alpha_composite(s,(int(xy[0]),int(xy[1])));return s.size
def icon(im,idx,size,xy,frame=True):
    s=Image.open(IT[idx]).convert("RGBA").resize((size,size),Image.NEAREST)
    if frame:
        m=Image.new("L",(size,size),0);ImageDraw.Draw(m).rounded_rectangle((0,0,size-1,size-1),radius=size//6,fill=255)
        b=Image.new("RGBA",(size+8,size+8),(0,0,0,0));ImageDraw.Draw(b).rounded_rectangle((0,0,size+7,size+7),radius=size//6+3,fill=(230,185,90,255))
        sh=Image.new("RGBA",(size+30,size+30));ImageDraw.Draw(sh).rounded_rectangle((15,19,size+15,size+23),radius=size//6,fill=(0,0,0,150));sh=sh.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(sh,(xy[0]-15,xy[1]-15))
        im.alpha_composite(b,(xy[0]-4,xy[1]-4));s2=Image.new("RGBA",(size,size));s2.paste(s,(0,0),m);s=s2
    im.alpha_composite(s,xy)
def txt(d,xy,t,size,fill=(255,255,255),stroke=6,sc=(12,16,32),anchor="la"):
    d.text(xy,t,font=F(size),fill=fill,stroke_width=stroke,stroke_fill=sc,anchor=anchor)
def chip(d,xy,t,size=30,bgc=(224,65,47),fg=(255,255,255)):
    f=F(size);b=d.textbbox((0,0),t,font=f);w=b[2]-b[0]+size;h=int(size*1.55)
    d.rounded_rectangle((xy[0],xy[1],xy[0]+w,xy[1]+h),radius=h//2,fill=bgc);d.text((xy[0]+size//2,xy[1]+h//2),t,font=f,fill=fg,anchor="lm");return w
def title(im,t,sub):
    d=ImageDraw.Draw(im);sz=88 if len(t)<=7 else 78;txt(d,(32,H-178),t,sz,stroke=7);d.text((36,H-70),sub,font=F(42),fill=(255,214,120),stroke_width=5,stroke_fill=(12,16,32))
def save(im,n):im.convert("RGB").save(OUT+n+".webp",quality=86);print(n)
def avatar(ids):
    A=Image.open(R+"avatar/L_base.webp").convert("RGBA")
    for k in ["shoe","bot","top","face","hat"]:
        if ids.get(k):
            p=R+"avatar/L_%s.webp"%ids[k]
            if os.path.exists(p):L=Image.open(p).convert("RGBA");A.alpha_composite(L,(0,0)) if L.size==A.size else None
    return A
# 1 coupon
im=bg("gallery/fishing.webp",blur=6,dark=0.9);d=ImageDraw.Draw(im)
spr(im,"reward/bubble.webp",250,(470,40),glow=(255,120,190),nearest=False);spr(im,"reward/flower.webp",150,(250,70),nearest=False,glow=(140,255,140));spr(im,"reward/bait.webp",120,(80,90),nearest=False,glow=(140,220,255))
chip(d,(36,30),"사전예약 보상 4종");title(im,"쿠폰 · 보상","새 쿠폰 · 출석 보상");save(im,"coupon")
# 2 guide
im=bg("gallery/classic.webp",dark=0.6,pos=0.3);d=ImageDraw.Draw(im)
spr(im,"portrait/monk.webp",300,(500,20),nearest=False);chip(d,(36,30),"처음이라면 여기부터",bgc=(31,138,76))
title(im,"초보 가이드","첫날 할 일 순서대로");save(im,"guide")
# 3 recommend/tier
im=bg("content/party.webp",blur=3,dark=0.9);d=ImageDraw.Draw(im)
for i,(j,t) in enumerate([("archer","S"),("bard","S"),("monk","S"),("swordsman","A")]):
    x=30+i*190;spr(im,"portrait/%s.webp"%j,230,(x,40),nearest=False,glow=None)
    c={"S":(224,65,47),"A":(180,122,18)}[t];d.ellipse((x+128,38,x+188,98),fill=c,outline=(255,255,255),width=4);d.text((x+158,68),t,font=F(40),fill="white",anchor="mm")
title(im,"직업 추천 · 티어","무소과금 1티어는?");save(im,"recommend")
# 4 mastery
im=bg("gallery/jobs.webp",blur=4,dark=1.0);d=ImageDraw.Draw(im)
spr(im,"portrait/archer.webp",310,(470,10),nearest=False)
for i,(a,b) in enumerate([("JP 1","+3"),("JP 3","+7"),("JP 6","+10")]):
    y=40+i*82;d.rounded_rectangle((40,y,330,y+66),radius=16,fill=(20,26,48),outline=(230,185,90),width=3);d.text((62,y+33),a,font=F(32),fill=(255,214,120),anchor="lm");d.text((312,y+33),"공격력 "+b,font=F(30),fill="white",anchor="rm")
title(im,"직업 숙련 (JP)","7직업 추천 순서");save(im,"mastery")
# 5 quests
im=bg("content/quest.webp",dark=0.7,pos=0.4);d=ImageDraw.Draw(im)
txt(d,(610,190),"?",260,fill=(255,214,120),stroke=12,anchor="mm");chip(d,(36,30),"정답 장소까지",bgc=(31,138,76))
txt(d,(40,110),"22개",64,fill="white");title(im,"히든 퀘스트 정답","장소 · 수수께끼 답");save(im,"quests")
# 6 boss
im=bg("content/field-boss.webp",dark=0.75,pos=0.2);d=ImageDraw.Draw(im)
for i,(n,t) in enumerate([("고렘 대장","6시간"),("오크 대장","매일 16:00"),("리모하즈","토 21:00")]):
    y=40+i*78;d.rounded_rectangle((420,y,770,y+64),radius=14,fill=(14,18,36,235),outline=(224,65,47),width=3);d.text((442,y+32),n,font=F(28),fill="white",anchor="lm");d.text((752,y+32),t,font=F(26),fill=(255,214,120),anchor="rm")
chip(d,(36,30),"다음 출현 자동 계산");title(im,"보스 7종 시간표","다음 출현 자동");save(im,"boss")
# 7 growth
im=bg("events/map_town.webp",dark=0.7,pos=0.45);d=ImageDraw.Draw(im)
d.rounded_rectangle((40,40,470,150),radius=20,fill=(255,250,238),outline=(230,185,90),width=4);d.text((64,72),"내 전투력",font=F(26),fill=(90,80,60),anchor="lm");d.text((64,118),"1,200",font=F(44),fill=(30,40,30),anchor="lm");d.text((450,118),"→ 키큰숲",font=F(34),fill=(31,138,76),anchor="rm")
txt(d,(560,95),"25곳",70,fill=(255,214,120));title(im,"사냥터 · 육성","내 전투력 맞춤");save(im,"growth")
# 8 avatar
im=bg("events/loading.webp",blur=8,dark=1.0);d=ImageDraw.Draw(im)
AJ=json.load(open("/home/claude/elancia/avatar_items.json"))
random.seed(7);combos=[{"hat":"hat009","top":"top004","bot":"bot001","shoe":"shoe002"},{"hat":"hat008","top":"top020","bot":"bot030","shoe":"shoe000"},{"hat":"hat012","top":"top060","bot":"bot080","shoe":"shoe010"}]
for i,c in enumerate(combos):
    a=avatar(c);bb=a.getbbox();a=a.crop(bb);spr(im,a,300,(70+i*250,20),glow=(255,230,170))
chip(d,(560,30),"같이 입혀보기",bgc=(180,122,18));title(im,"코디 입혀보기","의상 380종 착용");save(im,"avatar")
# 9 shop
im=bg("events/title.webp",blur=5,dark=1.0,pos=0.3);d=ImageDraw.Draw(im)
spr(im,"reward/starter.webp",130,(330,60),nearest=False);[icon(im,k,96,(60+i*120,200)) for i,k in enumerate([122,123,124])]
txt(d,(780,210),"1,200회",56,fill=(255,214,120),anchor="ra");title(im,"상점 · 소환 계산기","다이아 → 원 환산");save(im,"shop")
# 10 events
im=bg("events/loading.webp",dark=0.55,pos=0.25);d=ImageDraw.Draw(im)
chip(d,(36,30),"D-day 자동 표시");title(im,"출시 이벤트","출석 28일 · 패스");save(im,"events")
# 11 collect
im=bg("gallery/fishing.webp",dark=0.8,pos=0.5);d=ImageDraw.Draw(im)
for i,k in enumerate([12,87,63,104,93,127,57]):icon(im,k,92,(40+i*108,60))
title(im,"수집 플래너","능력치 합계 자동");save(im,"collect")
# 12 craft
im=bg("gallery/gear.webp",blur=6,dark=1.0);d=ImageDraw.Draw(im)
spr(im,Image.open(IT[62]).convert("RGBA"),300,(470,10),glow=(200,140,255))
for i,k in enumerate([112,119,116,121]):icon(im,k,84,(40+i*100,70))
title(im,"제작 재료표","82종 원재료 계산");save(im,"craft")

# 13 fishing
im=bg("gallery/fishing.webp",dark=0.5,pos=0.5);d=ImageDraw.Draw(im)
for i,k in enumerate([12,87,63]):icon(im,k,110,(470+i*105,60+i*30))
chip(d,(36,30),"낚시터 7곳 · 미끼 200개",bgc=(31,138,76));title(im,"낚시 공략","낚싯대 받기 → 자연인");save(im,"fishing")
# 14 map
im=bg("events/map_town.webp",dark=0.6,pos=0.35);d=ImageDraw.Draw(im)
for i,(n,t) in enumerate([("사냥터 순서","초반 → 후반"),("순간이동","비용 한눈에"),("상인 위치","마을별 정리")]):
    y=40+i*78;d.rounded_rectangle((420,y,770,y+64),radius=14,fill=(14,18,36,235),outline=(230,185,90),width=3);d.text((442,y+32),n,font=F(28),fill="white",anchor="lm");d.text((752,y+32),t,font=F(24),fill=(255,214,120),anchor="rm")
chip(d,(36,30),"로랜시아 지도",bgc=(31,138,76));title(im,"지도 · 사냥터 위치","순간이동 · 상인");save(im,"map")

# 15 mainquest
im=bg("content/quest.webp",dark=0.6,pos=0.4);d=ImageDraw.Draw(im)
for i,(n,t) in enumerate([("33 · 44번","스킬 상자"),("38번","방어구 상자"),("42 · 46번","무기 상자")]):
    y=40+i*78;d.rounded_rectangle((420,y,770,y+64),radius=14,fill=(14,18,36,235),outline=(230,185,90),width=3);d.text((442,y+32),n,font=F(28),fill="white",anchor="lm");d.text((752,y+32),t,font=F(26),fill=(255,214,120),anchor="rm")
chip(d,(36,30),"받으면 체크",bgc=(31,138,76));title(im,"메인 퀘스트 보상","선택 상자 · 길드 창설");save(im,"mainquest")
# 16 review
im=bg("gallery/lorencia.webp",dark=0.7,pos=0.4);d=ImageDraw.Draw(im)
for i,(n,t,c) in enumerate([("좋은 점","추억 · AI 모드",(31,138,76)),("아쉬운 점","과금 · PC",(224,65,47)),("구글 평점","4.4",(200,150,62))]):
    y=40+i*78;d.rounded_rectangle((420,y,770,y+64),radius=14,fill=(14,18,36,235),outline=c,width=4);d.text((442,y+32),n,font=F(28),fill="white",anchor="lm");d.text((752,y+32),t,font=F(26),fill=(255,214,120),anchor="rm")
chip(d,(36,30),"첫 주 반응 정리");title(im,"평가 · 후기","할 만한가? 한 번에");save(im,"review")
# og 1200x630
for n in ["coupon","guide","recommend","mastery","quests","boss","growth","avatar","shop","events","collect","craft","fishing","map","mainquest","review"]:
    im=Image.open(OUT+n+".webp").convert("RGB").resize((1200,750),Image.LANCZOS).crop((0,60,1200,690))
    os.makedirs(R+"og",exist_ok=True);im.save(R+"og/"+n+".jpg",quality=85)
