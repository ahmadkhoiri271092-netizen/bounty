from PIL import Image, ImageDraw, ImageFont
import math, random
random.seed(1649)
W,H=1600,960
img=Image.new('RGB',(W,H),(255,246,222))
d=ImageDraw.Draw(img,'RGBA')
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(s,b=True): return ImageFont.truetype(FB if b else FR,s)
INK=(24,43,44); TEAL=(13,84,84); GREEN=(92,184,92); DGREEN=(38,120,64); LGREEN=(190,240,170)
CREAM=(255,246,222); YEL=(255,196,64); RED=(230,80,80); BLUE=(80,160,230); BROWN=(120,74,40)

def rr(box,r,fill=None,outline=None,width=1):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def text(xy,s,size,fill=INK,anchor='mm',b=True):
    d.text(xy,s,font=font(size,b),fill=fill,anchor=anchor)
def bubble(cx,cy,w,h,lines,size=34,tail=None):
    rr([cx-w//2,cy-h//2,cx+w//2,cy+h//2],28,fill=(255,255,255),outline=INK,width=5)
    if tail:
        d.polygon([(cx-18,cy+h//2-4),(cx+22,cy+h//2-4),tail],fill=(255,255,255),outline=INK)
        d.line([cx-18,cy+h//2-6,cx+22,cy+h//2-6],fill=(255,255,255),width=8)
    n=len(lines)
    for i,ln in enumerate(lines):
        text((cx,cy+(i-(n-1)/2)*(size+8)),ln,size)

def moth(cx,cy,s=1.0,mood='happy',hat=False,coat=False,arms='up'):
    # wings behind
    for side in (-1,1):
        wx=cx+side*95*s; wy=cy-10*s
        d.ellipse([wx-85*s,wy-95*s,wx+85*s,wy+95*s],fill=LGREEN,outline=DGREEN,width=max(2,int(5*s)))
        d.ellipse([wx-40*s,wy-45*s,wx+40*s,wy+45*s],fill=(215,250,195),outline=DGREEN,width=max(2,int(3*s)))
        # wing spots
        d.ellipse([wx-12*s,wy-60*s,wx+12*s,wy-36*s],fill=YEL)
    # arms
    aw=max(3,int(9*s))
    if arms=='up':
        d.line([cx-38*s,cy+10*s,cx-105*s,cy-75*s],fill=DGREEN,width=aw)
        d.line([cx+38*s,cy+10*s,cx+105*s,cy-75*s],fill=DGREEN,width=aw)
        for x,y in [(cx-105*s,cy-75*s),(cx+105*s,cy-75*s)]:
            d.ellipse([x-13*s,y-13*s,x+13*s,y+13*s],fill=GREEN,outline=DGREEN,width=3)
    else:
        d.line([cx-38*s,cy+20*s,cx-90*s,cy+70*s],fill=DGREEN,width=aw)
        d.line([cx+38*s,cy+20*s,cx+88*s,cy+55*s],fill=DGREEN,width=aw)
    # legs/feet
    for side in (-1,1):
        d.line([cx+side*25*s,cy+105*s,cx+side*45*s,cy+150*s],fill=DGREEN,width=aw)
        d.ellipse([cx+side*45*s-22*s,cy+142*s,cx+side*45*s+22*s,cy+162*s],fill=INK)
    # body
    body_fill=YEL if coat else GREEN
    d.ellipse([cx-58*s,cy-70*s,cx+58*s,cy+115*s],fill=body_fill,outline=DGREEN,width=max(2,int(5*s)))
    if coat:
        d.line([cx,cy-20*s,cx,cy+110*s],fill=BROWN,width=max(2,int(4*s)))
        for yy in (10,45,80):
            d.ellipse([cx-7*s,cy+yy*s,cx+7*s,cy+(yy+14)*s],fill=INK)
    else:
        for yy in (30,62,94):
            d.arc([cx-42*s,cy+(yy-28)*s,cx+42*s,cy+(yy+28)*s],15,165,fill=DGREEN,width=max(2,int(4*s)))
    # head
    d.ellipse([cx-62*s,cy-155*s,cx+62*s,cy-35*s],fill=GREEN,outline=DGREEN,width=max(2,int(5*s)))
    # antennae
    for side in (-1,1):
        pts=[]
        for t in range(21):
            u=t/20
            pts.append((cx+side*(25+70*u)*s, cy-(145+75*math.sin(u*math.pi/2))*s))
        d.line(pts,fill=DGREEN,width=max(2,int(6*s)))
        ex,ey=pts[-1]
        d.ellipse([ex-14*s,ey-14*s,ex+14*s,ey+14*s],fill=YEL,outline=DGREEN,width=3)
    # eyes
    for side in (-1,1):
        ex=cx+side*28*s; ey=cy-100*s
        d.ellipse([ex-17*s,ey-20*s,ex+17*s,ey+20*s],fill=(255,255,255),outline=INK,width=3)
        py=ey-4*s if mood=='happy' else ey+7*s
        d.ellipse([ex-7*s,py-7*s,ex+7*s,py+7*s],fill=INK)
    # cheeks
    for side in (-1,1):
        d.ellipse([cx+side*48*s-13*s,cy-78*s,cx+side*48*s+13*s,cy-58*s],fill=(255,170,150))
    # mouth
    if mood=='happy':
        d.arc([cx-24*s,cy-88*s,cx+24*s,cy-45*s],10,170,fill=INK,width=max(2,int(6*s)))
    else:
        d.arc([cx-20*s,cy-78*s,cx+20*s,cy-38*s],200,340,fill=INK,width=max(2,int(6*s)))
    if hat:
        d.polygon([(cx-38*s,cy-140*s),(cx+38*s,cy-140*s),(cx+6*s,cy-225*s)],fill=RED,outline=INK)
        for i,yy in enumerate((-165,-190)):
            d.line([cx-(30-i*9)*s,cy+yy*s,cx+(30-i*9)*s,cy+yy*s],fill=YEL,width=max(2,int(8*s)))
        d.ellipse([cx-6*s,cy-240*s,cx+18*s,cy-216*s],fill=YEL,outline=INK,width=3)

def suitcase(x,y,w=150,h=105,label=True):
    rr([x,y,x+w,y+h],16,fill=(170,95,55),outline=INK,width=5)
    d.line([x,y+h//2,x+w,y+h//2],fill=INK,width=4)
    rr([x+w//2-38,y-28,x+w//2+38,y+6],12,outline=INK,width=7)
    if label:
        rr([x+18,y+16,x+w-18,y+48],8,fill=(255,255,255),outline=INK,width=3)
        text((x+w//2,y+32),'FRAGILE: WINGS',15,fill=RED)

# panels
for x0 in (30,815):
    rr([x0,30,x0+755,930],24,fill=(255,251,238),outline=INK,width=7)
# panel 1 bg: night desk
d.rectangle([42,42,773,918],fill=(27,52,66))
d.rectangle([42,700,773,918],fill=(94,62,38))  # desk
d.line([42,700,773,700],fill=INK,width=6)
# lamp
d.polygon([(120,180),(235,180),(205,285),(150,285)],fill=YEL,outline=INK)
d.line([177,285,177,690],fill=INK,width=12)
d.ellipse([105,675,250,715],fill=INK)
d.polygon([(150,285),(205,285),(430,700),(60,700)],fill=(255,220,120,70))
# monitor
rr([400,150,745,500],18,fill=(18,24,32),outline=INK,width=6)
rr([420,172,725,452],10,fill=(240,248,255),outline=TEAL,width=4)
text((592,238),'UPLOAD TO CLOUD',27,fill=TEAL)
rr([455,268,690,322],14,fill=(210,230,220),outline=TEAL,width=4)
rr([459,272,686,318],11,fill=GREEN)
text((572,295),'100%',40,fill=(255,255,255))
# cloud icon on monitor
for (cx,cy,r) in [(530,392,34),(572,378,44),(615,392,34)]:
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(200,230,255),outline=BLUE,width=4)
d.rectangle([496,392,650,428],fill=(200,230,255))
d.line([496,428,650,428],fill=BLUE,width=4)
text((572,405),'✓ DONE',30,fill=TEAL)
d.rectangle([545,500,600,610],fill=INK)
rr([470,610,675,645],10,fill=INK)
# keyboard hint
rr([430,735,720,800],12,fill=(45,55,65),outline=INK,width=4)
for r in range(2):
    for c in range(8):
        rr([450+c*33,748+r*26,475+c*33,766+r*26],4,fill=(120,140,155))
# confetti
cols=[RED,YEL,BLUE,GREEN,(255,140,200)]
for _ in range(70):
    x=random.randint(60,760); y=random.randint(60,660); c=random.choice(cols)
    if random.random()<0.5:
        d.ellipse([x-6,y-6,x+6,y+6],fill=c)
    else:
        d.line([x,y,x+random.randint(-16,16),y+random.randint(8,20)],fill=c,width=5)
moth(255,520,1.05,mood='happy',hat=True,arms='up')
suitcase(60,790,190,110)
bubble(262,138,440,112,['100%! I LIVE IN','THE CLOUD NOW!'],38,tail=(280,300))


# panel 2 bg: morning kitchen-desk
d.rectangle([827,42,1558,918],fill=(205,235,250))
d.rectangle([827,720,1558,918],fill=(150,105,65))
d.line([827,720,1558,720],fill=INK,width=6)
# sun window hint
rr([1330,80,1510,280],14,fill=(255,250,210),outline=INK,width=5)
d.ellipse([1400,115,1470,185],fill=YEL,outline=INK,width=4)
d.line([1420,80,1420,280],fill=INK,width=4)
# mug
rr([1010,560,1380,880],36,fill=RED,outline=INK,width=7)
d.arc([1340,620,1500,800],-75,75,fill=INK,width=22)
d.ellipse([1010,530,1380,610],fill=(90,50,25),outline=INK,width=6)
text((1195,735),'CLOUD',52,fill=(255,255,255))
text((1195,792),'STORAGE',40,fill=(255,255,255))
# steam cloud big
for (cx,cy,r) in [(1030,470,85),(1140,410,115),(1265,455,95),(1195,500,105),(1085,515,80),(1300,515,75)]:
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(255,255,255),outline=(150,185,205),width=5)

# rain from cloud
for x in range(985,1360,42):
    for yy in (575,610):
        if 1010 < x < 1380 and yy>600: continue
        d.line([x,yy,x-12,yy+26],fill=BLUE,width=6)
# Wick on cloud, drenched, raincoat, bottle-cap umbrella
moth(1160,330,0.92,mood='sad',coat=True,arms='down')
# umbrella: bottle cap
d.pieslice([1060,65,1380,285],180,360,fill=BLUE,outline=INK,width=6)
for x in range(1095,1360,38):
    d.line([x,175,x,145],fill=(255,255,255),width=5)
d.line([1220,175,1220,320],fill=INK,width=8)
d.arc([1165,300,1220,355],0,180,fill=INK,width=8)
# drips on Wick
for (x,y) in [(1090,250),(1235,265),(1160,205),(1120,430),(1210,445)]:
    d.line([x,y,x-8,y+24],fill=BLUE,width=6)
suitcase(845,790,190,110)
bubble(1038,138,380,104,['…the cloud','has weather.'],36,tail=(1120,215))
# small puddle
d.ellipse([880,895,1080,925],fill=(140,200,240),outline=BLUE,width=4)


img.save('/home/hatch/workspace/poidh/entries/wick-cloud-1649/comic.png')
print('saved', img.size)
