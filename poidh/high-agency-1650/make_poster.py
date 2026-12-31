#!/usr/bin/env python3
"""Generate the High Agency Quest Map poster (SVG, 1800x2400 = 18x24in @100dpi vector)."""
import math, html

W,H=1800,2400
S=[]
def add(x): S.append(x)
def esc(t): return html.escape(t)
FONT="'Arial Rounded MT Bold','Helvetica Rounded',system-ui,'Segoe UI',Arial,sans-serif"

add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="1800" height="2400" role="img" aria-label="The High Agency Quest Map poster">')
add('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#ffe9b8"/><stop offset=".45" stop-color="#cdeffd"/><stop offset="1" stop-color="#e8f7d9"/>
</linearGradient>
<linearGradient id="hillA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ed491"/><stop offset="1" stop-color="#3da35d"/></linearGradient>
<linearGradient id="hillB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8e063"/><stop offset="1" stop-color="#56ab2f"/></linearGradient>
<linearGradient id="roof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8a5c"/><stop offset="1" stop-color="#e4572e"/></linearGradient>
<linearGradient id="pathg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#f6d186"/><stop offset="1" stop-color="#fff3c4"/></linearGradient>
<pattern id="kawung" width="72" height="72" patternUnits="userSpaceOnUse">
 <rect width="72" height="72" fill="#123c5e"/>
 <g fill="none" stroke="#f2c14e" stroke-width="3" opacity=".85">
  <circle cx="36" cy="8" r="20"/><circle cx="36" cy="64" r="20"/><circle cx="8" cy="36" r="20"/><circle cx="64" cy="36" r="20"/>
 </g><circle cx="36" cy="36" r="5" fill="#ff8a5c"/>
</pattern>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#123c5e" flood-opacity=".25"/></filter>
</defs>''')

# background + batik border
add(f'<rect width="{W}" height="{H}" fill="url(#kawung)"/>')
add(f'<rect x="46" y="46" width="{W-92}" height="{H-92}" rx="36" fill="url(#sky)"/>')
add(f'<rect x="46" y="46" width="{W-92}" height="{H-92}" rx="36" fill="none" stroke="#f2c14e" stroke-width="6"/>')

# sun + rays
cx,cy=250,300
for i in range(12):
    a=math.radians(i*30)
    add(f'<line x1="{cx+105*math.cos(a):.0f}" y1="{cy+105*math.sin(a):.0f}" x2="{cx+150*math.cos(a):.0f}" y2="{cy+150*math.sin(a):.0f}" stroke="#f2c14e" stroke-width="14" stroke-linecap="round"/>')
add(f'<circle cx="{cx}" cy="{cy}" r="92" fill="#ffd93d" stroke="#f2a541" stroke-width="8"/>')
add(f'<circle cx="{cx-30}" cy="{cy-12}" r="10" fill="#7a4a12"/><circle cx="{cx+30}" cy="{cy-12}" r="10" fill="#7a4a12"/>')
add(f'<path d="M{cx-38} {cy+28} Q{cx} {cy+62} {cx+38} {cy+28}" fill="none" stroke="#7a4a12" stroke-width="9" stroke-linecap="round"/>')
add(f'<circle cx="{cx-58}" cy="{cy+24}" r="14" fill="#ffb3a0" opacity=".8"/><circle cx="{cx+58}" cy="{cy+24}" r="14" fill="#ffb3a0" opacity=".8"/>')

def cloud(x,y,s=1,op=.95):
    add(f'<g fill="#ffffff" opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{95*s}" ry="{42*s}"/><ellipse cx="{x-70*s}" cy="{y+14*s}" rx="{62*s}" ry="{32*s}"/><ellipse cx="{x+72*s}" cy="{y+14*s}" rx="{66*s}" ry="{34*s}"/></g>')
cloud(1430,270,1.05); cloud(620,215,.7,.85); cloud(1620,560,.62,.8); cloud(190,640,.6,.75)

def bird(x,y,s=1):
    add(f'<path d="M{x-34*s} {y} Q{x-12*s} {y-24*s} {x} {y} Q{x+12*s} {y-24*s} {x+34*s} {y}" fill="none" stroke="#205375" stroke-width="{6*s}" stroke-linecap="round"/>')
bird(430,430,.8); bird(1370,450,.8)

# rainbow behind castle
for r,c in [(430,'#ff6b6b'),(390,'#ffa94d'),(350,'#ffd93d'),(310,'#6bcb77'),(270,'#4d96ff')]:
    add(f'<path d="M{900-r} 620 A{r} {r} 0 0 1 {900+r} 620" fill="none" stroke="{c}" stroke-width="38" opacity=".55"/>')

# distant mountains + hills
add('<path d="M46 900 L330 560 L520 820 L760 540 L1010 860 L1260 580 L1500 840 L1754 620 L1754 2354 L46 2354 Z" fill="#9fd8c9" opacity=".65"/>')
add('<path d="M46 1250 Q450 980 900 1180 T1754 1120 L1754 2354 L46 2354 Z" fill="url(#hillB)" opacity=".8"/>')
add('<path d="M46 1750 Q500 1480 950 1700 T1754 1620 L1754 2354 L46 2354 Z" fill="url(#hillA)" opacity=".9"/>')

def pine(x,y,s=1,c='#1e7a46'):
    add(f'<g><rect x="{x-9*s}" y="{y}" width="{18*s}" height="{46*s}" rx="6" fill="#7a4a21"/>'
        f'<path d="M{x} {y-150*s} L{x+62*s} {y-30*s} L{x+34*s} {y-30*s} L{x+78*s} {y+18*s} L{x-78*s} {y+18*s} L{x-34*s} {y-30*s} L{x-62*s} {y-30*s} Z" fill="{c}"/></g>')
for x,y,s in [(150,1080,1),(250,1180,.75),(1640,1020,1),(1550,1140,.7),(140,1560,.85),(1660,1520,.9),(180,2050,.7),(1630,2030,.8),(1520,760,.6),(270,820,.6)]:
    pine(x,y,s)

def flower(x,y,c):
    for i in range(5):
        a=math.radians(i*72-90)
        add(f'<circle cx="{x+13*math.cos(a):.0f}" cy="{y+13*math.sin(a):.0f}" r="11" fill="{c}"/>')
    add(f'<circle cx="{x}" cy="{y}" r="8" fill="#ffd93d"/>')
for x,y,c in [(300,1420,'#ff8fab'),(1500,1380,'#c77dff'),(420,1980,'#ff8fab'),(1420,1920,'#ff9770'),(240,1760,'#ffffff'),(1580,1740,'#ffffff'),(560,1120,'#ff8fab'),(1260,1080,'#c77dff')]:
    flower(x,y,c)

# winding golden path (behind cards)
add('<path d="M900 2260 C520 2140 1280 2020 900 1900 C520 1780 1280 1660 900 1540 C520 1420 1280 1300 900 1180 C520 1060 1280 940 900 820 C700 760 800 690 900 640" fill="none" stroke="#b9792e" stroke-width="86" stroke-linecap="round" opacity=".45"/>')
add('<path d="M900 2260 C520 2140 1280 2020 900 1900 C520 1780 1280 1660 900 1540 C520 1420 1280 1300 900 1180 C520 1060 1280 940 900 820 C700 760 800 690 900 640" fill="none" stroke="url(#pathg)" stroke-width="68" stroke-linecap="round"/>')
add('<path d="M900 2260 C520 2140 1280 2020 900 1900 C520 1780 1280 1660 900 1540 C520 1420 1280 1300 900 1180 C520 1060 1280 940 900 820 C700 760 800 690 900 640" fill="none" stroke="#fff8dc" stroke-width="10" stroke-dasharray="2 44" stroke-linecap="round"/>')

# title
add(f'<text x="900" y="168" text-anchor="middle" font-family="{FONT}" font-size="96" font-weight="900" fill="#123c5e" letter-spacing="1">THE HIGH AGENCY</text>')
add(f'<text x="900" y="268" text-anchor="middle" font-family="{FONT}" font-size="96" font-weight="900" fill="#e4572e" letter-spacing="4">QUEST MAP</text>')
add(f'<g filter="url(#soft)"><rect x="330" y="292" width="1140" height="64" rx="32" fill="#ffffff" opacity=".92"/>'
    f'<text x="900" y="336" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="800" fill="#205375">Six little moves from the Stuck Swamp to Do-It Castle</text></g>')

# castle
add('<g transform="translate(0,38)" filter="url(#soft)">')
add('<rect x="690" y="500" width="420" height="190" rx="18" fill="#fff4d6" stroke="#d9a441" stroke-width="6"/>')
for x in (640,1080):
    add(f'<rect x="{x}" y="430" width="120" height="260" rx="16" fill="#ffe9b8" stroke="#d9a441" stroke-width="6"/>')
    add(f'<path d="M{x-22} 440 L{x+60} 330 L{x+142} 440 Z" fill="url(#roof)"/>')
    add(f'<rect x="{x+38}" y="486" width="44" height="62" rx="22" fill="#205375"/>')
add('<rect x="830" y="420" width="140" height="270" rx="16" fill="#fff8e1" stroke="#d9a441" stroke-width="6"/>')
add('<path d="M806 432 L900 306 L994 432 Z" fill="url(#roof)"/>')
add('<path d="M852 690 L852 596 Q900 552 948 596 L948 690 Z" fill="#7a4a21"/>')
add('<circle cx="900" cy="500" r="34" fill="#ffd93d" stroke="#d9a441" stroke-width="6"/>')
add(f'<text x="900" y="516" text-anchor="middle" font-family="{FONT}" font-size="40" font-weight="900" fill="#7a4a12">★</text>')
add('</g>')
add(f'<g transform="translate(0,38)" filter="url(#soft)"><rect x="596" y="700" width="608" height="86" rx="43" fill="#123c5e"/>'
    f'<text x="900" y="740" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="900" fill="#ffd93d">🏰 DO-IT CASTLE</text>'
    f'<text x="900" y="776" text-anchor="middle" font-family="{FONT}" font-size="32" font-weight="700" fill="#ffffff">“I can make things happen.”</text></g>')

# ---- icons ----
def icon(n,cx,cy):
    g=[]
    if n==1: # paper wall with crack + poke
        g.append(f'<rect x="{cx-58}" y="{cy-52}" width="116" height="104" rx="8" fill="#ffffff" stroke="#c9b8a3" stroke-width="5"/>')
        for yy in (-18,16):
            g.append(f'<line x1="{cx-58}" y1="{cy+yy}" x2="{cx+58}" y2="{cy+yy}" stroke="#e3d5c0" stroke-width="5"/>')
        g.append(f'<path d="M{cx-8} {cy-52} L{cx+14} {cy-16} L{cx-16} {cy+14} L{cx+10} {cy+52}" fill="none" stroke="#e4572e" stroke-width="7" stroke-linejoin="round"/>')
        g.append(f'<text x="{cx+52}" y="{cy-58}" font-size="44">👉</text>')
    elif n==2: # stepping stones + footprints
        for dx,dy,r in [(-52,38,34),(0,8,38),(54,-30,42)]:
            g.append(f'<ellipse cx="{cx+dx}" cy="{cy+dy}" rx="{r}" ry="{r*0.55:.0f}" fill="#a7c4bc" stroke="#5f8d84" stroke-width="5"/>')
        g.append(f'<text x="{cx-24}" y="{cy-38}" font-size="46">👣</text>')
    elif n==3: # mountain + flag
        g.append(f'<path d="M{cx-70} {cy+52} L{cx-6} {cy-58} L{cx+34} {cy-6} L{cx+52} {cy-34} L{cx+76} {cy+52} Z" fill="#6a8eae"/>')
        g.append(f'<path d="M{cx-28} {cy-22} L{cx-6} {cy-58} L{cx+16} {cy-22} L{cx+2} {cy-32} L{cx-8} {cy-18} L{cx-18} {cy-30} Z" fill="#ffffff"/>')
        g.append(f'<line x1="{cx-6}" y1="{cy-58}" x2="{cx-6}" y2="{cy-96}" stroke="#7a4a21" stroke-width="6"/><path d="M{cx-6} {cy-96} L{cx+38} {cy-84} L{cx-6} {cy-70} Z" fill="#e63946"/>')
    elif n==4: # magnifier over clue footprint
        g.append(f'<text x="{cx-58}" y="{cy+38}" font-size="72">🐾</text>')
        g.append(f'<circle cx="{cx+16}" cy="{cy-12}" r="46" fill="#bfe8ff" fill-opacity=".55" stroke="#205375" stroke-width="10"/>')
        g.append(f'<line x1="{cx+50}" y1="{cy+22}" x2="{cx+82}" y2="{cy+58}" stroke="#7a4a21" stroke-width="16" stroke-linecap="round"/>')
    elif n==5: # blocks tower
        cols=['#ff6b6b','#ffd93d','#4d96ff','#6bcb77']
        pos=[(-56,18),(2,18),(-27,-38),(30,-38),(2,-92)]
        for (dx,dy),c in zip(pos,cols+['#c77dff']):
            g.append(f'<rect x="{cx+dx}" y="{cy+dy}" width="52" height="52" rx="9" fill="{c}" stroke="#ffffff" stroke-width="4"/>')
        g.append(f'<text x="{cx+2}" y="{cy-66}" text-anchor="middle" font-size="34">★</text>')
    else: # helping hand / rope
        g.append(f'<text x="{cx-66}" y="{cy+44}" font-size="96">🤝</text>')
        g.append(f'<path d="M{cx-70} {cy-64} Q{cx} {cy-96} {cx+70} {cy-64}" fill="none" stroke="#f2c14e" stroke-width="8" stroke-dasharray="4 14" stroke-linecap="round"/>')
    return ''.join(g)

STOPS=[
 (6,"Ask for help, then keep going","Asking is a power move.","#2a9d8f"),
 (5,"Grown-ups are figuring it out too","Nobody has it all solved. You can build things too!","#7b5ea7"),
 (4,"Oops = clues","Every mistake teaches you something.","#e4572e"),
 (3,"Hard isn't impossible","Ask: what would need to change?","#4361ee"),
 (2,"Try one tiny step NOW!","Small moves beat big waiting.","#f2a541"),
 (1,"What's REALLY stopping me?","Some walls are just paper. Poke them.","#e63946"),
]
# hidden batik suns to spot (small gold suns on hills)
for x,y in [(330,980),(1470,940),(300,1660),(1500,1600),(380,2160),(1440,2140)]:
    add(f'<g opacity=".9"><circle cx="{x}" cy="{y}" r="17" fill="#ffd93d" stroke="#f2a541" stroke-width="4"/>'
        + ''.join(f'<line x1="{x+24*math.cos(math.radians(i*45)):.0f}" y1="{y+24*math.sin(math.radians(i*45)):.0f}" x2="{x+34*math.cos(math.radians(i*45)):.0f}" y2="{y+34*math.sin(math.radians(i*45)):.0f}" stroke="#f2a541" stroke-width="5" stroke-linecap="round"/>' for i in range(8)) + '</g>')

y=842
for idx,(n,title,sub,color) in enumerate(STOPS):
    x = 120 if idx%2==0 else 500
    w=1180; h=196
    add(f'<g filter="url(#soft)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="42" fill="#fffdf4" stroke="{color}" stroke-width="7"/></g>')
    add(f'<circle cx="{x+92}" cy="{y+98}" r="62" fill="{color}"/>')
    add(f'<text x="{x+92}" y="{y+122}" text-anchor="middle" font-family="{FONT}" font-size="72" font-weight="900" fill="#ffffff">{n}</text>')
    add(f'<circle cx="{x+238}" cy="{y+98}" r="80" fill="#eaf6ff" stroke="{color}" stroke-width="5"/>')
    add(icon(n,x+238,y+98))
    # wrap subtitle if long
    tfs = 47 if len(title)<=27 else (41 if len(title)<=33 else 38)
    add(f'<text x="{x+348}" y="{y+84}" font-family="{FONT}" font-size="{tfs}" font-weight="900" fill="#17324a">{esc(title)}</text>')
    if len(sub)>38:
        words=sub.split(); mid=len(words)//2
        add(f'<text x="{x+348}" y="{y+136}" font-family="{FONT}" font-size="35" font-weight="700" fill="#4a6472">{esc(" ".join(words[:mid]))}</text>')
        add(f'<text x="{x+348}" y="{y+178}" font-family="{FONT}" font-size="35" font-weight="700" fill="#4a6472">{esc(" ".join(words[mid:]))}</text>')
    else:
        add(f'<text x="{x+348}" y="{y+146}" font-family="{FONT}" font-size="36" font-weight="700" fill="#4a6472">{esc(sub)}</text>')
    y+=226

# swamp strip
sy=2212
add(f'<path d="M46 {sy+142} L46 {sy+24} Q300 {sy-22} 620 {sy+12} Q950 {sy-26} 1280 {sy+10} Q1560 {sy-20} 1754 {sy+22} L1754 {sy+142} Z" fill="#14524a"/>')
add(f'<text x="120" y="{sy+66}" font-family="{FONT}" font-size="42" font-weight="900" fill="#b8f1cc">🐸 STUCK SWAMP</text>')
add(f'<text x="120" y="{sy+108}" font-family="{FONT}" font-size="29" font-weight="700" fill="#e6fff0">Watch out for these signs:</text>')
sign_rows=[["“Someone else will fix it”","“I can't”"],["“I'll wait until someone says yes”","“That's just how it is”"]]
for r,row in enumerate(sign_rows):
    sx=600
    for sgn in row:
        wdt=max(240,len(sgn)*16)
        yy=sy+18+r*62
        add(f'<g><rect x="{sx}" y="{yy}" width="{wdt}" height="50" rx="12" fill="#8a5a2b" stroke="#5d3c17" stroke-width="4"/>'
            f'<text x="{sx+wdt/2}" y="{yy+34}" text-anchor="middle" font-family="{FONT}" font-size="27" font-weight="800" fill="#fff3d6">{esc(sgn)}</text></g>')
        sx+=wdt+24
# reeds
for x in (62,1708):
    add(f'<path d="M{x} 2354 Q{x-14} 2280 {x-26} 2246 M{x+16} 2354 Q{x+22} 2286 {x+38} 2256" fill="none" stroke="#2f9e6e" stroke-width="8" stroke-linecap="round"/>')

add('</svg>')
svg='\n'.join(S)
open('poster.svg','w').write(svg)
print('poster.svg bytes',len(svg))
