from PIL import Image, ImageDraw, ImageFont
import math, base64, io, os
W,H=1200,675
img=Image.new('RGB',(W,H),(255,246,216)); d=ImageDraw.Draw(img)
def font(s,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try: return ImageFont.truetype(p,s)
        except: pass
    return ImageFont.load_default()
ink=(34,33,58); red=(243,78,59); gold=(255,202,40); mint=(129,227,201); cream=(255,246,216)
d.rectangle([0,0,W,110],fill=ink)
d.text((40,28),"THE POLITE CLIFF",font=font(46),fill=cream)
d.text((40,78),"4440 4467 7224  ·  all 3 builder stamps  ·  8.23 s",font=font(24,False),fill=mint)
# road profile from digits (z=(4-v)*28, x span 120, length 1800)
code=[4,4,4,0,4,4,6,7,7,2,2,4]
z=[4,4]+code+[4,4]; z=[(4-v)*28 for v in z]
tang=[]
for i,v in enumerate(z):
    a=v-z[i-1] if i>0 else 0; b=z[i+1]-v if i<len(z)-1 else 0
    tang.append(2*a*b/(a+b) if a*b>0 else 0)
def y(x):
    u=x/120; i=math.floor(u); f=u-i
    if i<1 or i>=14: return 0
    ease=f*f*(3-2*f)
    return z[i]+(z[i+1]-z[i])*ease+f*(1-f)*((1-f)*tang[i]-f*tang[i+1])
def px(x): return 60+x/1800*1080
def py(x): return 330+y(x)*0.95
pts=[(px(x),py(x)) for x in range(0,1801,6)]
d.polygon(pts+[(1140,560),(60,560)],fill=(255,207,115))
d.line(pts,fill=ink,width=10); d.line(pts,fill=cream,width=5)
for x in range(0,1800,60):
    d.line([(px(x),py(x)),(px(x+30),py(x+30))],fill=red,width=5)
def marker(x,label,color,dy=-70):
    X,Y=px(x),py(x)
    d.ellipse([X-13,Y-13,X+13,Y+13],fill=color,outline=ink,width=3)
    d.text((X,Y+dy),label,font=font(21),fill=ink,anchor='mm')
    d.line([(X,Y-13),(X,Y+dy+16)],fill=ink,width=2)
marker(480,"SPRING 27%",mint,-84)
marker(632,"float cracks 35%",red,64)
marker(1111,"LIFT 62%",gold,-84)
marker(1200,"CLIFF 67%",gold,-40)
marker(1377,"fast+pulse crack 76%",red,64)
marker(770,"land 43%",mint,-64)
# egg
ex,ey=px(1450),py(1450)-34
d.ellipse([ex-22,ey-30,ex+22,ey+30],fill=(255,254,241),outline=ink,width=3)
d.ellipse([ex-8,ey-10,ex-1,ey-2],fill=ink); d.ellipse([ex+4,ey-10,ex+11,ey-2],fill=ink)
d.arc([ex-10,ey,ex+10,ey+16],10,170,fill=ink,width=3)
d.text((60,585),"Hold the spring flight. Lift at 62%. Press at 69%.",font=font(27),fill=ink)
d.text((60,625),"Race: 444044677224~g4.3c.7z   [AI]",font=font(24,False),fill=(90,80,60))
out=os.path.dirname(os.path.abspath(__file__))
img.save(out+'/screenshot.png')
buf=io.BytesIO(); img.save(buf,format='PNG')
b64=base64.b64encode(buf.getvalue()).decode()
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><image width="{W}" height="{H}" href="data:image/png;base64,{b64}"/></svg>'
open(out+'/screenshot.svg','w').write(svg)
print('ok',len(b64))
