#!/usr/bin/env python3
import base64, pathlib
here=pathlib.Path(__file__).parent
png=(here/'preview.png').read_bytes()
b64=base64.b64encode(png).decode()
(here/'screenshot.svg').write_text(
 f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1200" width="900" height="1200">'
 f'<image width="900" height="1200" href="data:image/png;base64,{b64}"/></svg>')

og='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
<rect width="1200" height="630" fill="#123c5e"/>
<rect x="28" y="28" width="1144" height="574" rx="28" fill="#fff7dd"/>
<circle cx="180" cy="170" r="72" fill="#ffd93d" stroke="#f2a541" stroke-width="8"/>
<circle cx="154" cy="156" r="9" fill="#7a4a12"/><circle cx="206" cy="156" r="9" fill="#7a4a12"/>
<path d="M146 192 Q180 222 214 192" fill="none" stroke="#7a4a12" stroke-width="8" stroke-linecap="round"/>
<g font-family="Arial,sans-serif" font-weight="900">
<text x="300" y="150" font-size="72" fill="#123c5e">THE HIGH AGENCY</text>
<text x="300" y="238" font-size="84" fill="#e4572e">QUEST MAP</text>
<text x="120" y="360" font-size="40" fill="#205375">A batik-bordered quest poster for kids —</text>
<text x="120" y="420" font-size="40" fill="#205375">free 18×24 in print PDF, 300 DPI PNG &amp; SVG</text>
<text x="120" y="540" font-size="38" fill="#e63946">Made for poidh bounty base/1650</text>
</g>
<g><rect x="930" y="380" width="150" height="130" rx="12" fill="#fff4d6" stroke="#d9a441" stroke-width="5"/>
<path d="M912 392 L1005 306 L1098 392 Z" fill="#e4572e"/>
<path d="M972 510 L972 452 Q1005 424 1038 452 L1038 510 Z" fill="#7a4a21"/></g>
</svg>'''
(here/'og.svg').write_text(og)
print('screenshot.svg + og.svg written')
