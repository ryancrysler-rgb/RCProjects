"""One-page pocket card (3.5 x 7): Reid's Las Colinas plan from the Elite Gameplan Generator (lc-plan.json from plan.js)."""
import json, html, re
E = html.escape
P = json.load(open('lc-plan.json')); H = P['holes']
ab = lambda c: {'Driver': 'Dr', '2W': '2W', '3W': '3W', '5W': '5W'}.get(c, re.sub(r'(\d) Iron', r'\1i', c))
def row(h):
    if h['par'] == 3:
        m = re.match(r'(.+?) \((\d+)\)', h['play']); return ab(m.group(1)) + ' ' + m.group(2), 'green', h['gir'], ''
    c = ab(h['tee']['club'])
    if 'go from' in h['play']: lv = 'go %d' % h['goLeave']
    elif 'lay up' in h['play']: lv = 'lay %d' % h['lay']
    else: lv = str(h['tee']['leave'])
    alt = h.get('alt') or ''
    alt = re.sub(r' — his call', '', alt).replace('lay up to', 'lay').replace('go from', 'go')
    alt = re.sub(r'^(\S+) Iron', lambda m: m.group(1) + 'i', alt).replace('Driver', 'Dr').replace(' → ', '→')
    return c, lv, h['gir'], alt
rows = []; gs = 0
for h in H:
    c, lv, g, alt = row(h); gs += g or 0
    rows.append('<tr><td class="n">%d</td><td>%d</td><td class="y">%d</td><td class="c">%s</td><td class="l">%s</td><td class="g">%s%%</td><td class="o">%s</td></tr>' % (h['n'], h['par'], h['yards'], E(c), E(lv), g, E(alt)))
out = '''<!doctype html><html><head><meta charset="utf-8"><title>Las Colinas pocket card</title><style>
@import url("https://fonts.googleapis.com/css2?family=Archivo:ital,wght@1,800&family=Hanken+Grotesk:wght@400;600;700&family=JetBrains+Mono:wght@500;700&display=swap");
@page{size:3.5in 7in;margin:0}html,body{margin:0;background:#FBF9F3;color:#22332B;font-family:"Hanken Grotesk",sans-serif}
.pg{width:336px;height:672px;overflow:hidden;position:relative}
header{background:#0E2018;color:#FBF9F3;padding:9px 12px 8px;border-bottom:3px solid #B4EA32}
.kick{font:700 7.5px "JetBrains Mono";letter-spacing:.14em;color:#B4EA32}
h1{font:800 italic 20px/1 Archivo;margin:3px 0 2px}.sub{font:500 8.6px "JetBrains Mono";color:#C5F2D7}
table{width:100%;border-collapse:collapse;margin-top:3px}
th{font:700 7px "JetBrains Mono";color:#1E7048;text-align:left;padding:2px 3px;letter-spacing:.08em}
td{font-size:10.5px;padding:2.4px 3px;border-bottom:1px solid #EFE9DA;white-space:nowrap}
td.n{font:800 italic 11px Archivo;color:#1E7048;width:16px}td.y{font:500 9px "JetBrains Mono";color:#5F6E64}td.c{font-weight:700}
td.l{font:700 10.5px "JetBrains Mono"}td.g{font:700 9.5px "JetBrains Mono";color:#1E7048}td.o{font-size:8.5px;color:#5F6E64}
tr:nth-child(10) td{border-top:2px solid #1E7048}
.box{margin:6px 10px 0;padding:6px 8px;background:#0E2018;color:#E3F8EC;font-size:9px;line-height:1.35}
.box b{color:#CDF36A}.tot{margin-top:5px;padding-top:5px;border-top:1px dashed #1E7048;font:700 9.3px 'JetBrains Mono'}
footer{position:absolute;bottom:0;left:0;right:0;padding:4px 10px;font-size:6.8px;line-height:1.25;color:#5F6E64;border-top:1px dashed #C7AF80}
</style></head><body><section class="pg">
<header><div class="kick">RC GREENLIGHT · POCKET CARD · PROTOTYPE</div><h1>Mission Inn · Las Colinas</h1>
<div class="sub">Reid Korody · par 72 · 6,959 yd on the map</div></header>
<table><tr><th>#</th><th>P</th><th>YDS</th><th>TEE</th><th>LEAVE</th><th>GIR</th><th>OPTION</th></tr>@@ROWS@@</table>
<div class="box"><b>The plan.</b> No tee shot or lay-up leaves 40–74; every carry clears its water by 15. <b>Par 5s:</b> go on 5, 12, 18 (each clears the go test); <b>13 lays up to 110</b> (86%), the go is his call. <b>Lay-backs:</b> 2W on 4 (Driver brings the left bunker in), 5W on 16. <b>2 and 11</b>: 4i from his 201–220 band, 31% greens; miss to the open side, away from the water right.<div class="tot">Greens the plan expects: <b>@@GN@@</b></div></div>
<footer>Elite Gameplan Generator prototype: OSM map (© OpenStreetMap contributors) + his club data on file (Dr 290 · 3W 260 · 5W 260) + the 2027 House Rules. Yards = the mapped line, about the back tee. Not sent to the player.</footer>
</section></body></html>'''.replace('@@ROWS@@', ''.join(rows)).replace('@@GN@@', 'about %d of 18' % round(gs / 100))
open('Reid Korody - Las Colinas - Pocket card.html', 'w').write(out); print('greens', gs / 100)
