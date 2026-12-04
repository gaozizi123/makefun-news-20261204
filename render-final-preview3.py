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
dr.rectangle([IX0,20,IX1,115],fill=NAVY)
dr.rectangle([IX0,20,IX1,22],fill=YELLOW)
dr.text((IX0+14,32),"The World Today",font=F(MAST,54),fill=(255,255,255))
dr.text((IX0+16,92),"ALL THE DAY'S NEWS IN ONE IMAGE",font=F(SANS_B,11.5),fill=YELLOW)
for i,(txt,fnt,col) in enumerate([("FRIDAY",F(SANS_B,18),(255,255,255)),("4 DECEMBER 2026",F(SANS_B,18),(255,255,255)),("38 stories · 8 regions · No. 338",F(SANS,12),YELLOW)]):
    w=dr.textlength(txt,font=fnt); dr.text((IX1-14-w,38+i*22),txt,font=fnt,fill=col)
dr.rectangle([IX0,112,IX1,115],fill=YELLOW)

# heroes
HEROES=[
 ("Huang admits Nvidia chips smuggled","At his first public Senate hearing, Huang conceded computers with Nvidia chips are being smuggled to China. Senators from both parties accused him of lying about chip controls.","hero-nvidia.png","WASHINGTON"),
 ("Russian strike hits Kyiv mall, kills 4","A strike collapsed a Kyiv mall's glass roof and damaged the opera house, officials say, on a third day of attacks. Ukraine says at least four were killed.","hero-kyiv.png","KYIV"),
 ("Strongest El Niño to peak Dec–Jan","The WMO says the strongest El Niño on record will peak in Dec–Jan and may run through March 2027, warning of floods, drought and heat.","hero-elnino.png","GENEVA"),
]
HY,HH=122,182; HW=(IX1-IX0-20)//3
HERO_SRC=["Reuters · AFP · BBC","Reuters · AP · BBC","Reuters · BBC · AP"]
for i,(head,intro,fn,place) in enumerate(HEROES):
    x=IX0+i*(HW+10)
    dr.rectangle([x,HY,x+HW,HY+HH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_image(os.path.join(OLD_SC,fn),HW-4,88),(x+2,HY+2))
    dr.rectangle([x+2,HY+90,x+HW-2,HY+93],fill=ACC)
    cy=HY+97; dr.text((x+8,cy),place,font=F(SANS_B,10),fill=ACC); cy+=14
    for line in wrap(head,F(SERIF_B,16),HW-16)[:2]:
        dr.text((x+8,cy),line,font=F(SERIF_B,16),fill=INK); cy+=19
    for line in wrap(intro,F(SANS,10),HW-16)[:4]:
        dr.text((x+8,cy),line,font=F(SANS,10),fill=GREY); cy+=12
    dr.text((x+8,HY+HH-13),HERO_SRC[i],font=F(SANS,8),fill=GREY)

# 8 region leads: 4 cols x 2 rows, image top (aspect ~2.6:1, wide but not a strip)
LEADS=[
 ("NORTH AMERICA","Big Tech warns: upgrade encryption","A coalition of OpenAI, Anthropic, Google, Microsoft and Apple, with the NSA, urges urgent post-quantum encryption migration as AI advances, Reuters says. Crypto fell below $2tn; Bitcoin dropped 12% to a two-year low.","scene-encryption.png"),
 ("EUROPE","Norway ousts Nobel Peace chair","Labour declines a second term for chair Jørgen Watne Frydnes, a first in 125 years, eight days before the Dec 10 ceremony for Navi Pillay. Trump says the ouster shows the prize is politically controlled.","scene-nobel.png"),
 ("MIDDLE EAST","Gaza floods drown boy, swamp tents","Samir al-Najjar, 5, drowned in a rainwater pool north of Khan Younis, officials say. Floods swamped 22,500 tents and 4,900+ families; the UN chief urged Israel to lift aid obstacles.","scene-gaza-flood.png"),
 ("EAST ASIA","China drafts robot 'kill switch'","MIIT's draft standard would make humanoid robots remind users they are machines, get consent for intimate contact, offer one-click off for emotional mode and not induce dependence. Consultation runs to Dec 9, Xinhua says.","scene-robot.png"),
 ("SOUTH ASIA","India clears delimitation, quota","Parliament passed the three-bill package; Rajya Sabha voted 177–65. The Lok Sabha ceiling rises 550 to 850, a third of seats are reserved for women, state shares are frozen to 2051, and half of states must ratify.","scene-india.png"),
 ("AFRICA","Ethiopia to make Abiy president","Lawmakers approved constitutional changes replacing the parliamentary system with an executive presidency, including land and language reforms. Abiy Ahmed is to be sworn in on 9 April 2027 for a six-year term.","scene-ethiopia.png"),
 ("SOUTH AMERICA","González returns to Venezuela","Recognised by the US and EU as the 2024 election winner, González flew Madrid to Caracas after more than two years in Spain, AP says. He said he hopes to restore democratic institutions.","scene-gonzalez.png"),
 ("OCEANIA","NZ talks stall, recounts begin","The 65–65 deadlock holds as National waits on Hamilton East and Wairarapa recounts that began on Friday; Luxon has 'gone to ground', sources say. A poll found 48% back a second election.","scene-nzrecount.png"),
]
CY0=HY+HH+10; CW=(IX1-IX0-30)//4; CH=196; GAP=8
LEAD_SRC=["Reuters · BBC · AP","BBC · Al Jazeera · Reuters","Al Jazeera · Xinhua","BBC · Xinhua","The Hindu · AP","Reuters · BBC","AP · Reuters","RNZ"]
for idx,(region,head,intro,fn) in enumerate(LEADS):
    col,row=idx%4,idx//4; x=IX0+col*(CW+10); y=CY0+row*(CH+GAP)
    dr.rectangle([x,y,x+CW,y+CH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_image(os.path.join(OLD_SC,fn),CW-4,102),(x+2,y+2))
    tw=dr.textlength(region,font=F(SANS_B,8.5))+12
    dr.rectangle([x+2,y+2,x+2+tw,y+16],fill=NAVY)
    dr.text((x+8,y+4),region,font=F(SANS_B,8.5),fill=(255,255,255))
    dr.rectangle([x+2,y+104,x+CW-2,y+106],fill=ACC)
    cy=y+111
    for line in wrap(head,F(SERIF_B,13.5),CW-14)[:2]:
        dr.text((x+7,cy),line,font=F(SERIF_B,13.5),fill=INK); cy+=16
    for line in wrap(intro,F(SANS,9),CW-14)[:5]:
        dr.text((x+7,cy),line,font=F(SANS,9),fill=GREY); cy+=11
    dr.text((x+7,y+CH-12),LEAD_SRC[idx],font=F(SANS,7.5),fill=GREY)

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
col_w=(IX1-IX0-20)//3
list_end=BY+28
for ci,col in enumerate(COLS):
    x=IX0+ci*(col_w+10); cy=BY+28
    for head,sub in col:
        if sub is None:
            dr.text((x,cy),head,font=F(SANS_B,9.5),fill=ACC); cy+=12
        else:
            dr.rectangle([x,cy+3,x+5,cy+8],fill=ACC)
            dr.text((x+9,cy),head,font=F(SERIF_B,10),fill=INK)
            w2=dr.textlength(head,font=F(SERIF_B,10))
            dr.text((x+13+w2,cy+1),"— "+sub,font=F(SANS,8.5),fill=GREY)
            cy+=12
    list_end=max(list_end,cy)

# Also Today strip fills remaining space, unified navy/yellow
AY=list_end+4
dr.rectangle([IX0,AY,IX1,AY+40],fill=NAVY)
dr.text((IX0+10,AY+2),"ALSO TODAY",font=F(SANS_B,12),fill=YELLOW)
ALSO=["Kenya becomes oil producer","Fort Hood execution set Sat","Gukesh vows chess comeback","Haaland milestone for City","Eisenkot coalition talks","Mercosur summit in Montevideo"]
for i,line in enumerate(ALSO):
    cx=IX0+10+(i%3)*320; cy=AY+19+(i//3)*10
    dr.rectangle([cx,cy+3,cx+5,cy+8],fill=YELLOW)
    dr.text((cx+9,cy),line,font=F(SANS,9),fill=(255,255,255))

FY=H-46
dr.rectangle([IX0,FY,IX1,FY+24],fill=NAVY)
t1="EVERY STORY ABOVE HAPPENED ON FRIDAY 4 DECEMBER 2026"
dr.text(((W-dr.textlength(t1,font=F(SANS_B,12)))/2,FY+2),t1,font=F(SANS_B,12),fill=(255,255,255))
t2="Sources: Reuters · AP · AFP · BBC · Bloomberg · Kyodo · Yonhap · Xinhua · The Hindu · Al Jazeera · EFE · RNZ"
dr.text(((W-dr.textlength(t2,font=F(SANS,9)))/2,FY+15),t2,font=F(SANS,9),fill=YELLOW)

out=os.path.join(D,"out","final-preview3.png"); img.save(out,optimize=True)
thumb=img.copy(); thumb.thumbnail((300,300),Image.LANCZOS)
tout=os.path.join(D,"out","final-preview3-thumb300.png"); thumb.save(tout,optimize=True)
print(out,os.path.getsize(out)); print(tout,os.path.getsize(tout))
print("cards end",CY0+2*(CH+GAP),"bottom header",BY,"footer",FY)
