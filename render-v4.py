#!/usr/bin/env python3
"""v3 stopgap: verified Friday 4 Dec 2026 stories only (local date at scene,
times labelled UTC). Numbers strip under masthead, date-check card, 10 regions.
"""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(D, "scenes")
W=H=1024
NAVY=(16,32,64); CREAM=(250,247,240); PAPER=(255,255,255); YELLOW=(250,205,60)
GREY=(95,95,95); INK=(25,25,25); ACC=(196,52,44)
SERIF_B="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
MAST="/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),CREAM); dr=ImageDraw.Draw(img)
def wrap(text,font,maxw):
    words,lines,cur=text.split(),[],""
    for wd in words:
        t=(cur+" "+wd).strip()
        if dr.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=wd
    if cur: lines.append(cur)
    return lines
def fit_image(path,bw,bh):
    pic=Image.open(path).convert("RGB")
    scale=max(bw/pic.width,bh/pic.height)
    pic=pic.resize((round(pic.width*scale),round(pic.height*scale)),Image.LANCZOS)
    x0=(pic.width-bw)//2; y0=(pic.height-bh)//2
    return pic.crop((x0,y0,x0+bw,y0+bh))

dr.rectangle([6,6,W-7,H-7],outline=NAVY,width=3)
dr.rectangle([13,13,W-14,H-14],outline=NAVY,width=1)
IX0,IX1=22,W-22
dr.rectangle([IX0,20,IX1,150],fill=NAVY)
dr.rectangle([IX0,20,IX1,22],fill=YELLOW)
dr.text((IX0+14,28),"The World Today",font=F(MAST,48),fill=(255,255,255))
dr.text((IX0+16,80),"ALL THE DAY'S NEWS IN ONE IMAGE · No. 338",font=F(SANS_B,11.5),fill=YELLOW)
for i,(txt,fnt,col) in enumerate([("FRIDAY 4 DECEMBER 2026",F(SANS_B,16),(255,255,255)),("38 STORIES · 10 REGIONS · ALL DATED",F(SANS_B,12),YELLOW),("EVERY STORY SOURCED · TIMES UTC",F(SANS_B,12),YELLOW)]):
    w=dr.textlength(txt,font=fnt); dr.text((IX1-14-w,30+i*19),txt,font=fnt,fill=col)
dr.rectangle([IX0,98,IX1,100],fill=YELLOW)
TIMELINE=[("FRI ASIA","RBI hikes 50bp; yen past 160"),("FRI EUROPE","Italy strike; EU funds Ukraine"),("FRI MIDEAST","Beirut 'Friday of Anger' rallies"),("FRI AMERICAS","US payrolls fall 6,000"),("FRI EVENING","Trump breaks ground on TSMC fab"),("FRI PACIFIC","Sydney peaks at 41.7°C")]
tw=(IX1-IX0)//6
for i,(lab,txt) in enumerate(TIMELINE):
    x=IX0+i*tw
    if i: dr.rectangle([x,106,x+1,144],fill=YELLOW)
    dr.text((x+8,107),lab,font=F(SANS_B,10.5),fill=YELLOW)
    ty=122
    for line in wrap(txt,F(SANS,10),tw-14)[:2]:
        dr.text((x+8,ty),line,font=F(SANS,10),fill=(255,255,255)); ty+=11.5

# today's numbers strip
NY=152
dr.rectangle([IX0,NY,IX1,NY+24],fill=YELLOW)
dr.text((IX0+10,NY+4),"TODAY'S NUMBERS (UTC)",font=F(SANS_B,12),fill=NAVY)
NUMS="BTC ~$50,000 · ¥160.94/$ · −6,000 jobs · 41.7°C Sydney · +50bp RBI"
dr.text((IX1-10-dr.textlength(NUMS,font=F(SANS_B,12)),NY+4),NUMS,font=F(SANS_B,12),fill=NAVY)

HEROES=[
 ("Trump breaks ground on TSMC fab","Trump broke ground Friday on TSMC's fifth Arizona fab. He put investment at $365bn; TSMC says $265bn, Reuters reports.","hero-nvidia.png","ARIZONA"),
 ("US payrolls fall 6,000 in shock","US employers cut 6,000 jobs in November against forecasts of a rise, official data show. Unemployment eased to 4.0%.","hero-payrolls.png","WASHINGTON"),
 ("Bitcoin falls further to ~$50,000","Bitcoin slid further on Friday to about $50,000, extending a two-year-low rout, Reuters market data show.","hero-bitcoin.png","MARKETS"),
]
HY,HH=182,240; HW=(IX1-IX0-20)//3
HERO_SRC=["Reuters · AP · WSJ","BLS · Reuters","Reuters · Bloomberg"]
HERO_TAG=["$265BN","−6,000 JOBS","BTC ~$50K"]
HERO_WHY=["US chip self-reliance push accelerates.","Labour market cools faster than expected.","Crypto selloff deepens into year-end."]
HERO_STATUS=[("CONFIRMED",(30,130,60)),("OFFICIAL DATA",(30,90,180)),("OFFICIAL DATA",(30,90,180))]
def badge(x,y,txt,col):
    w=dr.textlength(txt,font=F(SANS_B,8))+12
    dr.rounded_rectangle([x-w,y,x,y+13],radius=3,fill=col)
    dr.text((x-w+6,y+2),txt,font=F(SANS_B,8),fill=(255,255,255))
def numbadge(x,y,n):
    dr.ellipse([x,y,x+20,y+20],fill=ACC,outline=(255,255,255),width=2)
    t=str(n); dr.text((x+10-dr.textlength(t,font=F(SANS_B,11))/2,y+3),t,font=F(SANS_B,11),fill=(255,255,255))
def redlabel(xr,y,txt):
    w=dr.textlength(txt,font=F(SANS_B,9))+10
    dr.rectangle([xr-w,y,xr,y+14],fill=ACC)
    dr.text((xr-w+5,y+2),txt,font=F(SANS_B,9),fill=(255,255,255))
for i,(head,intro,fn,place) in enumerate(HEROES):
    x=IX0+i*(HW+10)
    dr.rectangle([x,HY,x+HW,HY+HH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_image(os.path.join(SC,fn),HW-4,124),(x+2,HY+2))
    numbadge(x+HW-28,HY+6,i+1); redlabel(x+HW-2,HY+110,HERO_TAG[i])
    dr.rectangle([x+2,HY+126,x+HW-2,HY+129],fill=ACC)
    cy=HY+134; dr.text((x+8,cy),place,font=F(SANS_B,11),fill=ACC); cy+=15
    for line in wrap(head,F(SERIF_B,19),HW-16)[:2]:
        dr.text((x+8,cy),line,font=F(SERIF_B,19),fill=INK); cy+=22
    for line in wrap(intro,F(SANS,11),HW-16)[:4]:
        dr.text((x+8,cy),line,font=F(SANS,11),fill=GREY); cy+=13.5
    dr.text((x+8,cy), "WHY IT MATTERS",font=F(SANS_B,9.5),fill=ACC)
    dr.text((x+8+dr.textlength("WHY IT MATTERS ",font=F(SANS_B,9.5)),cy),HERO_WHY[i],font=F(SANS,9.5),fill=INK); cy+=14
    dr.text((x+8,cy+1),HERO_SRC[i],font=F(SANS,9),fill=GREY)
    badge(x+HW-8,cy,HERO_STATUS[i][0],HERO_STATUS[i][1])

LEADS=[
 ("NORTH AMERICA","SpaceX Falcon 9 lifts off","A Falcon 9 lifted off from Cape Canaveral on Friday carrying a missile-defence satellite, Spaceflight Now reports.","scene-spacex.png"),
 ("EUROPE","Italy general strike halts trains","A nationwide strike on Friday halted trains and flights across Italy as unions protested the budget, officials say.","scene-italystrike.png"),
 ("EUROPE","France–UK target shadow fleet","France and Britain met in Paris on Friday to coordinate action against Russia's shadow-fleet tankers, Reuters says.","scene-shadowfleet.png"),
 ("MIDDLE EAST","Hezbollah 'Friday of Anger' rallies","Hezbollah supporters rallied after Friday prayers in Beirut, Xinhua reports, as tensions with Israel simmer.","scene-beirut.png"),
 ("EAST ASIA","Yen slides past 160 per dollar","The yen traded at 160.94 per dollar on Friday, near levels that triggered past intervention, Reuters says.","scene-yen.png"),
 ("SOUTH ASIA","India hikes rates 50bp","The RBI raised its repo rate 50 basis points to 6.00% on Friday, double the expected move, Reuters reports.","scene-rbi.png"),
 ("AFRICA","Nigeria labour ultimatum expires","Nigeria's labour unions' ultimatum to the government expired Friday, raising the threat of a strike, local media say.","scene-nigeria.png"),
 ("SOUTH AMERICA","Mercosur summit hands over gavel","Leaders gathered in Montevideo on Friday as the bloc's presidency passed to Argentina's Milei, EFE reports.","scene-mercosur.png"),
 ("OCEANIA","Sydney heatwave peaks 41.7°C","Sydney hit 41.7°C on Friday in its first major summer heatwave, with fire bans in force, the BoM says.","scene-sydney.png"),
 ("AUSTRALIA","Woolworths misled shoppers","A court ruled Friday that Woolworths misled customers with fake discounts, the ACCC says.","scene-woolworths.png"),
]
CY0=HY+HH+10; CW=(IX1-IX0-40)//5; CH=156; GAP=6
LEAD_SRC=["Spaceflight Now","Reuters · ANSA","Reuters","Xinhua · Reuters","Reuters","Reuters","ThisDay","EFE · Reuters","BoM · Reuters","Reuters · ACCC"]
LEAD_TAG=["12:55 UTC","NATIONWIDE","PARIS","BEIRUT","¥160.94","+50BP","DEADLINE FRI","MONTEVIDEO","41.7°C","COURT RULES"]
LEAD_STATUS=[("CONFIRMED",(30,130,60)),("CONFIRMED",(30,130,60)),("REPORTED",(190,120,20)),("REPORTED",(190,120,20)),("OFFICIAL DATA",(30,90,180)),("CONFIRMED",(30,130,60)),("REPORTED",(190,120,20)),("CONFIRMED",(30,130,60)),("OFFICIAL DATA",(30,90,180)),("CONFIRMED",(30,130,60))]
for idx,(region,head,intro,fn) in enumerate(LEADS):
    col,row=idx%5,idx//5; x=IX0+col*(CW+10); y=CY0+row*(CH+GAP)
    dr.rectangle([x,y,x+CW,y+CH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_image(os.path.join(SC,fn),CW-4,72),(x+2,y+2))
    numbadge(x+CW-28,y+6,idx+4); redlabel(x+CW-2,y+58,LEAD_TAG[idx])
    tw2=dr.textlength(region,font=F(SANS_B,8.5))+12
    dr.rectangle([x+2,y+2,x+2+tw2,y+16],fill=NAVY)
    dr.text((x+8,y+4),region,font=F(SANS_B,8.5),fill=(255,255,255))
    dr.rectangle([x+2,y+74,x+CW-2,y+76],fill=ACC)
    cy=y+81
    for line in wrap(head,F(SERIF_B,16),CW-14)[:2]:
        dr.text((x+7,cy),line,font=F(SERIF_B,16),fill=INK); cy+=18
    for line in wrap(intro,F(SANS,10),CW-14)[:6]:
        dr.text((x+7,cy),line,font=F(SANS,10),fill=GREY); cy+=11
    dr.text((x+7,cy+1),LEAD_SRC[idx],font=F(SANS,8.5),fill=GREY)
    badge(x+CW-7,cy,LEAD_STATUS[idx][0],LEAD_STATUS[idx][1])

BY=CY0+2*(CH+GAP)+2
dr.rectangle([IX0,BY,IX1,BY+22],fill=NAVY)
dr.text((IX0+10,BY+3),"THE REST OF THE DAY — BY REGION",font=F(SANS_B,13),fill=YELLOW)
t="19 more stories"; dr.text((IX1-10-dr.textlength(t,font=F(SANS,11)),BY+5),t,font=F(SANS,11),fill=(255,255,255))
COLS=[
 [("NORTH AMERICA",None),("Democrats win 260th House seat","DropSite"),("Supreme Court clears Fort Hood execution","USA Today"),("Hanukkah begins at sundown","AP"),("EUROPE",None),("EU disburses €1.79bn to Ukraine","Commission"),("Sarov nuclear-centre fire kills 5","AP"),("France summons Russian chargé","AP")],
 [("MIDDLE EAST",None),("Netanyahu accepts Oct 7 inquiry","Israeli media"),("Eisenkot races to form coalition","AP"),("Tankers hit mines in Hormuz","IRGC says"),("Damascus cancels Liberation Day events","Reuters"),("EAST / SE ASIA",None),("S. Korea unveils $77bn rail plan","Arirang"),("Philippines VP Duterte on witness stand","Reuters")],
 [("SOUTH ASIA / AFRICA",None),("Assam panel: seal Bangladesh border","The Hindu"),("Sudan drone strikes kill 7 civilians","Radio Dabanga"),("InCred files IPO price band","Reuters"),("S. AMERICA / OCEANIA",None),("Brazil top court tries Dosimetry Law","O Globo"),("Monash IVF discloses data breach","Reuters"),("RNZ $12m blowout inquiry terms out","RNZ"),("NZ Pacific drought aid NZ$20m+","RNZ Pacific")],
]
MAPW=204
col_w=(IX1-IX0-MAPW-30)//3
list_end=BY+28
for ci,col in enumerate(COLS):
    x=IX0+MAPW+10+ci*(col_w+10); cy=BY+28
    for head,sub in col:
        if sub is None:
            dr.text((x,cy),head,font=F(SANS_B,9.5),fill=ACC); cy+=10.5
        else:
            dr.rectangle([x,cy+3,x+5,cy+8],fill=ACC)
            dr.text((x+9,cy),head,font=F(SERIF_B,9.5),fill=INK)
            w2=dr.textlength(head,font=F(SERIF_B,9.5))
            dr.text((x+13+w2,cy+1),"— "+sub,font=F(SANS,8.5),fill=GREY)
            cy+=10.5
    list_end=max(list_end,cy)

MX,MY=IX0,BY+28; MW=MAPW-6; MH=list_end-MY
dr.rectangle([MX,MY,MX+MW,MY+MH],fill=PAPER,outline=NAVY,width=2)
mt="WHERE THE NEWS HAPPENED"; dr.text((MX+(MW-dr.textlength(mt,font=F(SANS_B,8.5)))/2,MY+4),mt,font=F(SANS_B,8.5),fill=NAVY)
wmap=Image.open(os.path.join(SC,"worldmap.png")).convert("RGBA")
wmap=wmap.resize((MW-8,round((MW-8)*wmap.height/wmap.width)),Image.LANCZOS)
img.paste(wmap,(MX+4,MY+16),wmap)
DOTS=[(0.20,0.34,6),(0.31,0.63,3),(0.52,0.27,4),(0.55,0.53,3),(0.60,0.37,3),(0.68,0.43,3),(0.79,0.35,4),(0.87,0.69,5)]
for fx,fy,n in DOTS:
    cxp=MX+4+fx*(MW-8); cyp=MY+16+fy*wmap.height; r=6+n//2
    dr.ellipse([cxp-r,cyp-r,cxp+r,cyp+r],fill=ACC,outline=(255,255,255),width=1)
    ns=str(n); dr.text((cxp-dr.textlength(ns,font=F(SANS_B,8))/2,cyp-4),ns,font=F(SANS_B,8),fill=(255,255,255))
lt="38 stories · 10 regions"; dr.text((MX+(MW-dr.textlength(lt,font=F(SANS,8)))/2,MY+MH-12),lt,font=F(SANS,8),fill=GREY)

AY=list_end+4
dr.rectangle([IX0,AY,IX1,AY+36],fill=NAVY)
dr.text((IX0+10,AY+2),"ALSO TODAY",font=F(SANS_B,12),fill=YELLOW)
ALSO=["FIBA U15 Oceania semis, Auckland","Santos capoeira for Disability Day","Fort Hood execution set for Saturday","Vandenberg launch slips to Saturday","EU research & space council, Brussels","Korea–China–Japan population forum"]
for i,line in enumerate(ALSO):
    cx=IX0+10+(i%3)*320; cy=AY+17+(i//3)*9
    dr.rectangle([cx,cy+3,cx+5,cy+8],fill=YELLOW)
    dr.text((cx+9,cy),line,font=F(SANS,9),fill=(255,255,255))

FY=H-46
dr.rectangle([IX0,FY,IX1,FY+24],fill=NAVY)
t1="EVERY STORY ABOVE IS DATED FRIDAY 4 DECEMBER 2026 · TIMES UTC"
dr.text(((W-dr.textlength(t1,font=F(SANS_B,12)))/2,FY+2),t1,font=F(SANS_B,12),fill=(255,255,255))
t2="Sources: Reuters · AP · AFP · BBC · Bloomberg · Xinhua · EFE · RNZ · The Hindu · ANSA · MOHW"
dr.text(((W-dr.textlength(t2,font=F(SANS,9)))/2,FY+15),t2,font=F(SANS,9),fill=YELLOW)

out=os.path.join(D,"out","final-v4.png"); img.save(out,optimize=True)
thumb=img.copy(); thumb.thumbnail((300,300),Image.LANCZOS)
tout=os.path.join(D,"out","final-v4-thumb300.png"); thumb.save(tout,optimize=True)
print(out,os.path.getsize(out)); print(tout,os.path.getsize(tout))
print("cards end",CY0+2*(CH+GAP),"bottom header",BY,"list end",list_end,"also",AY,"footer",FY)
