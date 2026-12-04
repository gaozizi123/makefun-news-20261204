#!/usr/bin/env python3
"""Prototype v2: hybrid layout, 4-col region lead cards (sane image aspect),
redesigned masthead + unified double-rule frame/borders.
Placeholder images = yesterday's scenes, size test only.
"""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
OLD_SC = os.path.join(D, "scenes")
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

# unified frame
dr.rectangle([6,6,W-7,H-7],outline=NAVY,width=3)
dr.rectangle([13,13,W-14,H-14],outline=NAVY,width=1)
IX0,IX1=22,W-22
# masthead: deep-blue theme band, white title, yellow subtitle/date accent
dr.rectangle([IX0,20,IX1,150],fill=NAVY)
dr.rectangle([IX0,20,IX1,22],fill=YELLOW)
dr.text((IX0+14,28),"The World Today",font=F(MAST,48),fill=(255,255,255))
dr.text((IX0+16,80),"ALL THE DAY'S NEWS IN ONE IMAGE · No. 338",font=F(SANS_B,11.5),fill=YELLOW)
for i,(txt,fnt,col) in enumerate([("FRIDAY 4 DECEMBER 2026",F(SANS_B,16),(255,255,255)),("38 STORIES · 8 REGIONS · ALL DATED",F(SANS_B,12),YELLOW),("EVERY STORY SOURCED · TIMES UTC",F(SANS_B,12),YELLOW)]):
    w=dr.textlength(txt,font=fnt); dr.text((IX1-14-w,30+i*19),txt,font=fnt,fill=col)
dr.rectangle([IX0,98,IX1,100],fill=YELLOW)
# timeline strip: six of the day's stories by time of day (our own selection and wording)
TIMELINE=[("THU NIGHT","Huang admits Nvidia chips smuggled"),("DAWN FRI","Japan bear attacks injure five"),("FRI MORNING","Gaza floods swamp 22,500 tents"),("FRIDAY","Kyiv strike collapses mall roof, kills 4"),("FRI EVENING","NZ recounts begin, 65-65 deadlock"),("SAT","Fort Hood execution set")]
tw=(IX1-IX0)//6
for i,(lab,txt) in enumerate(TIMELINE):
    x=IX0+i*tw
    if i: dr.rectangle([x,106,x+1,144],fill=YELLOW)
    dr.text((x+8,107),lab,font=F(SANS_B,10.5),fill=YELLOW)
    ty=122
    for line in wrap(txt,F(SANS,10),tw-14)[:2]:
        dr.text((x+8,ty),line,font=F(SANS,10),fill=(255,255,255)); ty+=11.5

# heroes
HEROES=[
 ("Huang admits Nvidia chips smuggled","At his first public Senate hearing, Huang conceded Nvidia-chip computers are smuggled to China. Senators accused him of lying on chip controls.","hero-nvidia.png","WASHINGTON"),
 ("Russian strike hits Kyiv mall, kills 4","A strike collapsed a Kyiv mall's glass roof and damaged the opera house, officials say, on a third day of attacks. Ukraine says at least four were killed.","hero-kyiv.png","KYIV"),
 ("Strongest El Niño to peak Dec–Jan","The WMO says the strongest El Niño on record peaks in Dec–Jan and may run through March 2027, warning of floods, drought and heat.","hero-elnino.png","GENEVA"),
]
HY,HH=156,240; HW=(IX1-IX0-20)//3
HERO_SRC=["Reuters · AFP · BBC","Reuters · AP · BBC","Reuters · BBC · AP"]
HERO_TAG=["CHIPS TO CHINA","4 KILLED","PEAK DEC-JAN"]
HERO_WHY=["US chip controls face a credibility test.","Third day of attacks on the capital.","Flood, drought and heat risks into 2027."]
HERO_STATUS=[("REPORTED",(190,120,20)),("REPORTED",(190,120,20)),("OFFICIAL DATA",(30,90,180))]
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
    img.paste(fit_image(os.path.join(OLD_SC,fn),HW-4,124),(x+2,HY+2))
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

# 8 region leads: 4 cols x 2 rows, image top (aspect ~2.6:1, wide but not a strip)
LEADS=[
 ("NORTH AMERICA","Big Tech: upgrade encryption","Big Tech and the NSA urge urgent post-quantum encryption migration, Reuters says. Bitcoin fell 12%.","scene-encryption.png"),
 ("EUROPE","Norway ousts Nobel Peace chair","Labour declines a second term for chair Jørgen Watne Frydnes, a first in 125 years. Trump calls the prize political.","scene-nobel.png"),
 ("MIDDLE EAST","Gaza floods drown boy","Samir al-Najjar, 5, drowned in a rainwater pool, officials say. Floods swamped 22,500 tents.","scene-gaza-flood.png"),
 ("EAST ASIA","China drafts robot 'kill switch'","MIIT's draft would make humanoid robots offer one-click off for emotional mode. Consultation to Dec 9, Xinhua says.","scene-robot.png"),
 ("SOUTH ASIA","India clears delimitation, quota","Rajya Sabha voted 177–65. Lok Sabha ceiling rises 550 to 850; a third of seats reserved for women.","scene-india.png"),
 ("AFRICA","Ethiopia to make Abiy president","Lawmakers approved an executive presidency, including land and language reforms. Abiy to be sworn in 9 April 2027.","scene-ethiopia.png"),
 ("SOUTH AMERICA","González returns to Venezuela","Recognised by the US and EU as 2024 winner, González flew Madrid to Caracas after 2+ years in Spain, AP says.","scene-gonzalez.png"),
 ("OCEANIA","NZ talks stall, recounts begin","65–65 deadlock holds as Hamilton East and Wairarapa recounts begin. Poll: 48% back a second election.","scene-nzrecount.png"),
]
CY0=HY+HH+10; CW=(IX1-IX0-30)//4; CH=156; GAP=6
LEAD_SRC=["Reuters · BBC · AP","BBC · Al Jazeera · Reuters","Al Jazeera · Xinhua","BBC · Xinhua","The Hindu · AP","Reuters · BBC","AP · Reuters","RNZ"]
LEAD_TAG=["BTC -12%","FIRST IN 125 YRS","22,500 TENTS","KILL SWITCH","550-850 SEATS","6-YEAR TERM","2+ YRS EXILE","65-65"]
LEAD_STATUS=[("REPORTED",(190,120,20)),("REPORTED",(190,120,20)),("REPORTED",(190,120,20)),("OFFICIAL DATA",(30,90,180)),("CONFIRMED",(30,130,60)),("CONFIRMED",(30,130,60)),("REPORTED",(190,120,20)),("REPORTED",(190,120,20))]
for idx,(region,head,intro,fn) in enumerate(LEADS):
    col,row=idx%4,idx//4; x=IX0+col*(CW+10); y=CY0+row*(CH+GAP)
    dr.rectangle([x,y,x+CW,y+CH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_image(os.path.join(OLD_SC,fn),CW-4,72),(x+2,y+2))
    numbadge(x+CW-28,y+6,idx+4); redlabel(x+CW-2,y+58,LEAD_TAG[idx])
    tw=dr.textlength(region,font=F(SANS_B,8.5))+12
    dr.rectangle([x+2,y+2,x+2+tw,y+16],fill=NAVY)
    dr.text((x+8,y+4),region,font=F(SANS_B,8.5),fill=(255,255,255))
    dr.rectangle([x+2,y+74,x+CW-2,y+76],fill=ACC)
    cy=y+81
    for line in wrap(head,F(SERIF_B,16),CW-14)[:2]:
        dr.text((x+7,cy),line,font=F(SERIF_B,16),fill=INK); cy+=18
    for line in wrap(intro,F(SANS,10),CW-14)[:6]:
        dr.text((x+7,cy),line,font=F(SANS,10),fill=GREY); cy+=11
    dr.text((x+7,cy+1),LEAD_SRC[idx],font=F(SANS,8.5),fill=GREY)
    badge(x+CW-7,cy,LEAD_STATUS[idx][0],LEAD_STATUS[idx][1])

# bottom list, single line per story
BY=CY0+2*(CH+GAP)+2
dr.rectangle([IX0,BY,IX1,BY+22],fill=NAVY)
dr.text((IX0+10,BY+3),"THE REST OF THE DAY — BY REGION",font=F(SANS_B,13),fill=YELLOW)
t="27 more stories"; dr.text((IX1-10-dr.textlength(t,font=F(SANS,11)),BY+5),t,font=F(SANS,11),fill=(255,255,255))
COLS=[
 [("NORTH AMERICA",None),("US oil reserve lowest in 40+ yrs","270.5m bbl"),("Billionaires top 3,000, near $20tn","AP"),("Canada concedes climate miss","Carney"),("FBI probes Texas mosque arson","Al Jazeera"),("Millions skip essentials for care","survey"),("EUROPE",None),("Le Pen: no room for Ukraine aid","Reuters"),("Britain bans smart glasses, Parl.","Reuters"),("UK arrests two over Iran intel","BBC"),("Russia fumes over fake call","BBC")],
 [("MIDDLE EAST",None),("500 intl troops to Gaza in 60 days","cmdr says"),("Houthis claim strike on Saudi camp","Houthi says"),("Tanker hits mine in Hormuz","IRGC says"),("EAST ASIA",None),("Japan bear attacks injure 5","Xinhua"),("Chinese AI finds 63 encryption flaws","Reuters"),("Manila fire injures 5, displaces 100s","Al Jazeera"),("Yen near 160, intervention risk","Reuters"),("Seoul home prices fall, 95-wk first","Reuters")],
 [("SOUTH ASIA",None),("Nepal declares 3,915 flood dead","BBC"),("Hasina return may slip to Dec 31","aide says"),("ADB $350m education, Bangladesh","reports"),("AFRICA",None),("New Ebola vaccine tested in DRC","6,000+ dead"),("Senegal boat tragedy, 100+ dead","BBC"),("S. Africa probes 122 bodies","BBC/AP"),("S. AMERICA / OCEANIA",None),("Brazil GDP shrinks 0.4% in Q3","IBGE"),("Bolivia ex-army chief guilty","BBC"),("RNZ $12m blowout inquiry","RNZ"),("Australia beat England, T20","BBC")],
]
MAPW=204
col_w=(IX1-IX0-MAPW-30)//3
list_end=BY+28
for ci,col in enumerate(COLS):
    x=IX0+MAPW+10+ci*(col_w+10); cy=BY+28
    for head,sub in col:
        if sub is None:
            dr.text((x,cy),head,font=F(SANS_B,9.5),fill=ACC); cy+=11
        else:
            dr.rectangle([x,cy+3,x+5,cy+8],fill=ACC)
            dr.text((x+9,cy),head,font=F(SERIF_B,9.5),fill=INK)
            w2=dr.textlength(head,font=F(SERIF_B,9.5))
            dr.text((x+13+w2,cy+1),"— "+sub,font=F(SANS,8.5),fill=GREY)
            cy+=11
    list_end=max(list_end,cy)


# world map box (bottom-left): story counts by region, public-domain blank map (Wikimedia, Vardion)
MX,MY=IX0,BY+28; MW=MAPW-6; MH=list_end-MY
dr.rectangle([MX,MY,MX+MW,MY+MH],fill=PAPER,outline=NAVY,width=2)
mt="WHERE THE NEWS HAPPENED"; dr.text((MX+(MW-dr.textlength(mt,font=F(SANS_B,8.5)))/2,MY+4),mt,font=F(SANS_B,8.5),fill=NAVY)
wmap=Image.open(os.path.join(OLD_SC,"worldmap.png")).convert("RGBA")
wmap=wmap.resize((MW-8,round((MW-8)*wmap.height/wmap.width)),Image.LANCZOS)
img.paste(wmap,(MX+4,MY+16),wmap)
DOTS=[(0.20,0.34,7),(0.31,0.63,3),(0.52,0.27,6),(0.55,0.53,4),(0.60,0.37,4),(0.68,0.43,4),(0.79,0.35,6),(0.87,0.69,4)]
for fx,fy,n in DOTS:
    cxp=MX+4+fx*(MW-8); cyp=MY+16+fy*wmap.height; r=6+n//2
    dr.ellipse([cxp-r,cyp-r,cxp+r,cyp+r],fill=ACC,outline=(255,255,255),width=1)
    ns=str(n); dr.text((cxp-dr.textlength(ns,font=F(SANS_B,8))/2,cyp-4),ns,font=F(SANS_B,8),fill=(255,255,255))
lt="38 stories · 8 regions"; dr.text((MX+(MW-dr.textlength(lt,font=F(SANS,8)))/2,MY+MH-12),lt,font=F(SANS,8),fill=GREY)

# Also Today strip fills remaining space, unified navy/yellow
AY=list_end+4
dr.rectangle([IX0,AY,IX1,AY+36],fill=NAVY)
dr.text((IX0+10,AY+2),"ALSO TODAY",font=F(SANS_B,12),fill=YELLOW)
ALSO=["Kenya becomes oil producer","Fort Hood execution set Sat","Gukesh vows chess comeback","Haaland milestone for City","Eisenkot coalition talks","Mercosur summit in Montevideo"]
for i,line in enumerate(ALSO):
    cx=IX0+10+(i%3)*320; cy=AY+17+(i//3)*9
    dr.rectangle([cx,cy+3,cx+5,cy+8],fill=YELLOW)
    dr.text((cx+9,cy),line,font=F(SANS,9),fill=(255,255,255))

FY=H-46
dr.rectangle([IX0,FY,IX1,FY+24],fill=NAVY)
t1="EVERY STORY ABOVE HAPPENED ON FRIDAY 4 DECEMBER 2026"
dr.text(((W-dr.textlength(t1,font=F(SANS_B,12)))/2,FY+2),t1,font=F(SANS_B,12),fill=(255,255,255))
t2="Sources: Reuters · AP · AFP · BBC · Bloomberg · Kyodo · Yonhap · Xinhua · The Hindu · Al Jazeera · EFE · RNZ"
dr.text(((W-dr.textlength(t2,font=F(SANS,9)))/2,FY+15),t2,font=F(SANS,9),fill=YELLOW)

out=os.path.join(D,"out","final-v2-final2.png"); img.save(out,optimize=True)
thumb=img.copy(); thumb.thumbnail((300,300),Image.LANCZOS)
tout=os.path.join(D,"out","final-v2-final2-thumb300.png"); thumb.save(tout,optimize=True)
print(out,os.path.getsize(out)); print(tout,os.path.getsize(tout))
print("cards end",CY0+2*(CH+GAP),"bottom header",BY,"footer",FY)
