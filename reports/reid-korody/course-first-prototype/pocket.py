import json, html, re
E = html.escape
cf = {h['n']: h for h in json.load(open('et-plan.json'))['holes']}
P = json.load(open('../ybet/plan.json')); sent = {h['n']: h for h in P['holes'] + P['holesIn']}
ab = lambda c: {'Driver': 'Dr', '6 Iron': '6i', '4 Iron': '4i', '5 Iron': '5i'}.get(c, c)
def new(h):
    if h['par'] == 3:
        m = re.match(r'(.+?) \(', h['play']); return ab(m.group(1)), 'green', h['gir']
    club = ab(h['tee']['club'])
    if 'go from' in h['play']: return club, 'go %d' % h['goLeave'], h['gir']
    if 'lay up' in h['play']: return club, 'lay %d' % h['lay'], h['gir']
    return club, str(h['tee']['leave']), h['gir']
def old(h):
    if h['par'] == 3: return ab(h['tee']), 'green', h['gir']
    if h.get('glMode') == 'Go': return h['tee'], 'go %s' % h['leave'], h['gir']
    if h.get('glMode') == 'Layup': return h['tee'], 'lay %s' % h['leave'], h['gir']
    return h['tee'], h['leave'], h['gir']
rows = []; changed = 0; gsum_new = gsum_old = 0
for n in range(1, 19):
    a, b = new(cf[n]), old(sent[n]); ch = (a[0].lower(), a[1]) != (b[0].lower(), b[1]); changed += ch
    gsum_new += a[2] or 0; gsum_old += b[2] or 0
    rows.append('<tr class="%s"><td class="n">%d</td><td>%d</td><td class="c">%s</td><td class="l">%s</td><td class="g">%s%%</td><td class="o">%s</td></tr>' % (
        'ch' if ch else '', n, cf[n]['par'], E(a[0]), E(a[1]), a[2], E('was %s %s' % (b[0], b[1])) if ch else ''))
html_ = '''<!doctype html><html><head><meta charset="utf-8"><title>Eagle Trace pocket card</title><style>
@import url("https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Hanken+Grotesk:wght@400;600;700&family=JetBrains+Mono:wght@500;700&display=swap");
@page{size:3.5in 7in;margin:0}html,body{margin:0;background:#FBF9F3;color:#22332B;font-family:"Hanken Grotesk",sans-serif}
.pg{width:336px;height:672px;overflow:hidden;position:relative}
header{background:#0E2018;color:#FBF9F3;padding:9px 12px 8px;border-bottom:3px solid #B4EA32}
.kick{font:700 7.5px "JetBrains Mono";letter-spacing:.14em;color:#B4EA32}
h1{font:800 italic 21px/1 Archivo;margin:3px 0 2px}.sub{font:500 9px "JetBrains Mono";color:#C5F2D7}
table{width:100%;border-collapse:collapse;margin-top:3px}
th{font:700 7px "JetBrains Mono";color:#1E7048;text-align:left;padding:2px 3px;letter-spacing:.08em}
td{font-size:10.5px;padding:2.2px 3px;border-bottom:1px solid #EFE9DA;white-space:nowrap}
td.n{font:800 11px Archivo;color:#1E7048;width:16px}td.c{font-weight:700}td.l{font:700 10.5px "JetBrains Mono"}
td.g{font:700 9.5px "JetBrains Mono";color:#1E7048}td.o{font-size:8.5px;color:#8A5A12}
tr.ch td{background:#F1F9E0}tr.ch td.n{color:#0E2018}
.box{margin:6px 10px 0;padding:6px 8px;background:#0E2018;color:#E3F8EC;font-size:9.2px;line-height:1.35}
.box b{color:#CDF36A}.tot{margin-top:5px;padding-top:5px;border-top:1px dashed #1E7048;font:700 9.5px 'JetBrains Mono'}
footer{position:absolute;bottom:0;left:0;right:0;padding:4px 10px;font-size:6.8px;line-height:1.25;color:#5F6E64;border-top:1px dashed #C7AF80}
</style></head><body><section class="pg">
<header><div class="kick">RC GREENLIGHT · POCKET CARD · DRAFT</div><h1>Eagle Trace</h1>
<div class="sub">Reid Korody · Blacks 7,035 · par 72 · @@CH@@ holes changed</div></header>
<table><tr><th>#</th><th>P</th><th>TEE</th><th>LEAVE</th><th>GIR</th><th>VS SENT</th></tr>@@ROWS@@</table>
<div class="box"><b>What changed.</b> With his 290 carry, Driver is the play on every par 4: no tee shot leaves 40–74 and each carries the water in play by 15, so every leave is 25 yd shorter (290 vs the 265 we planned). <b>H12</b> is Driver → 98, not 5i → 123. <b>H8 and H15</b> become goes (2W → 267 · Dr → 253): the go % is his 220+ band, 2 of 4, a reading. Par 3 clubs come from his approach distances.<div class="tot">Greens the plan expects: <b>@@GN@@</b> · the sent plan: @@GO@@</div></div>
<footer>Course-first draft: OSM course (© OpenStreetMap contributors) + his shots + the house rules. Carries for testing: Dr 290 · 2W 275 · 5W 260. Eagle Trace map has water only, no bunkers. Not sent.</footer>
</section></body></html>'''.replace('@@CH@@', str(changed)).replace('@@ROWS@@', ''.join(rows)).replace('@@GN@@', 'about %d of 18' % round(gsum_new / 100)).replace('@@GO@@', 'about %d' % round(gsum_old / 100))
open('pocket-et.html', 'w').write(html_); print('changed', changed)
