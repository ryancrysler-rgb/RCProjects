import json, html, re
E = html.escape
exec(open('pocket.py').read().split('rows = []')[0])
# Reid's own plan, GLP-4FNDJ-4P5 (coach_plans cd0b362f), as he sent it
HIS = {1:('3W','140'),2:('Dr','140'),3:('7i','green'),4:('5W','125'),5:('3W','100 (3-shot)'),6:('Dr','75'),
 7:('—','green'),8:('5W','100 (3-shot)'),9:('Dr','165'),10:('Dr','go'),11:('5i','green'),12:('5i','160'),
 13:('Dr','160'),14:('4i','155'),15:('Dr','80 / go ≤235'),16:('Dr','120'),17:('—','green'),18:('Dr','175')}
YDS = {1:398,2:434,3:190,4:371,5:518,6:369,7:200,8:542,9:460,10:525,11:213,12:388,13:450,14:377,15:543,16:404,17:181,18:472}
LAD = [(39,78),(74,89),(100,100),(120,86),(140,69),(160,60),(180,53),(200,58),(220,31),(9999,50)]
band = lambda y: next(g for top, g in LAD if y <= top)
def his_gir(n):
    t, l = HIS[n]
    if l == 'green': return band(YDS[n])
    if l == 'go': return band(YDS[n] - 290)
    return band(int(re.match(r'\d+', l).group()))
ERR = {12}
rows = []; gs = {'his': 0, 'sent': 0, 'new': 0}; chg = []
for n in range(1, 19):
    a, b, h = new(cf[n]), old(sent[n]), HIS[n]
    g = his_gir(n); gs['his'] += g; gs['sent'] += b[2] or 0; gs['new'] += a[2] or 0
    differs = cf[n]['par'] != 3 and a[0].lower() != h[0].lower()
    if differs: chg.append(n)
    elif n == 15: chg.append(n)
    cls = 'err' if n in ERR else ('chg' if differs else '')
    sentTxt = '%s → %s' % (b[0], b[1]) if b[1] != 'green' else b[0]
    hisTxt = '%s → %s' % h if h[1] != 'green' else h[0]
    newTxt = '%s → %s' % (a[0], a[1]) if a[1] != 'green' else a[0]
    rows.append('<tr class="%s"><td class="n">%d</td><td>%d</td><td>%s</td><td class="s">%s</td><td class="nw">%s</td><td class="g">%s</td></tr>' % (
        cls, n, cf[n]['par'], E(hisTxt), E(sentTxt) + (' <b class="x">✕</b>' if n in ERR else ''), E(newTxt), '%d%%' % a[2]))
G = lambda k: round(gs[k] / 100)
out = '''<!doctype html><html><head><meta charset="utf-8"><title>Eagle Trace pocket card</title><style>
@import url("https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Hanken+Grotesk:wght@400;600;700&family=JetBrains+Mono:wght@500;700&display=swap");
@page{size:3.5in 7in;margin:0}html,body{margin:0;background:#FBF9F3;color:#22332B;font-family:"Hanken Grotesk",sans-serif}
.pg{width:336px;height:672px;overflow:hidden;position:relative;page-break-after:always}
header{background:#0E2018;color:#FBF9F3;padding:9px 12px 8px;border-bottom:3px solid #B4EA32}
.kick{font:700 7.5px "JetBrains Mono";letter-spacing:.14em;color:#B4EA32}
h1{font:800 italic 21px/1 Archivo;margin:3px 0 2px}.sub{font:500 9px "JetBrains Mono";color:#C5F2D7}
table{width:100%;border-collapse:collapse;margin-top:3px}
th{font:700 6.6px "JetBrains Mono";color:#1E7048;text-align:left;padding:2px 3px;letter-spacing:.06em;vertical-align:bottom}
td{font-size:10.4px;padding:6.2px 3px;border-bottom:1px solid #EFE9DA;white-space:nowrap}
td.n{font:800 11.5px Archivo;color:#1E7048;width:14px}td.s{color:#6B5A3E}td.nw{font-weight:700}
td.g{font:700 8.8px "JetBrains Mono";color:#1E7048}
tr.chg td{background:#F1F9E0}tr.err td{background:#FBE3DF}tr.err td.s{color:#A3271B;font-weight:700}b.x{color:#A3271B}
.key{display:flex;gap:10px;padding:5px 10px;font-size:8px}.key i{display:inline-block;width:9px;height:9px;margin-right:3px;vertical-align:-1px}
.box{margin:9px 10px 0;padding:9px 10px;font-size:10.2px;line-height:1.42}
.box h2{font:800 italic 12.5px Archivo;margin:0 0 3px}
.e{background:#FBE3DF;border-left:4px solid #A3271B}.e h2{color:#A3271B}
.c{background:#0E2018;color:#E3F8EC}.c h2{color:#CDF36A}.c b{color:#CDF36A}
.c ul{margin:3px 0 0;padding-left:13px}.c li{margin:2px 0}
.tot{margin:9px 10px 0;padding:8px 10px;border:1px dashed #1E7048;font:700 9.8px 'JetBrains Mono';line-height:1.5}
footer{position:absolute;bottom:0;left:0;right:0;padding:4px 10px;font-size:6.8px;line-height:1.25;color:#5F6E64;border-top:1px dashed #C7AF80}
</style></head><body>
<section class="pg"><header><div class="kick">RC GREENLIGHT · POCKET CARD · DRAFT</div><h1>Eagle Trace</h1>
<div class="sub">Reid Korody · Blacks 7,035 · three plans side by side</div></header>
<table><tr><th>#</th><th>P</th><th>HIS PLAN</th><th>WE SENT</th><th>COURSE-FIRST</th><th>GIR</th></tr>@@ROWS@@</table>
<div class="key"><span><i style="background:#FBE3DF;border:1px solid #A3271B"></i>our error</span><span><i style="background:#F1F9E0;border:1px solid #7BA82A"></i>possible change to his plan</span></div>
<footer>Tee club → leave (yd). GIR = his greens hit from the course-first leave (13 rounds). Course-first: OSM map (© OpenStreetMap contributors) + his shots + the house rules; carries Dr 290 · 2W 275 · 5W 260 for testing. Not sent.</footer></section>
<section class="pg"><header><div class="kick">RC GREENLIGHT · POCKET CARD · DRAFT</div><h1>What to fix</h1>
<div class="sub">Eagle Trace · our error · the changes to talk through</div></header>
<div class="box e"><h2>Our error</h2><b>H12:</b> his plan says 5i (200 shot) → 160. We printed 5i → 123: a leave from the Driver, under the 5-iron. The 5-iron leaves about 188. Corrected, the sent card reads Driver → 123 (69%), or 5i → 188.<br><b>Every hole:</b> we planned his Driver at 265. His plan says 290, so every leave we sent is about 25 yd long. The builder fix (Rev 428) reads a club distance from his own plan when his shots don't give one.</div>
<div class="box c"><h2>Possible changes to his plan</h2>With Driver at 290, no tee shot leaves 40–74 yd and every water carry clears by 15+. To talk through:<ul>@@CHG@@</ul></div>
<div class="tot">Greens each plan expects (his bands):<br>his plan about @@GH@@ · we sent about @@GS@@ · course-first about @@GN@@</div>
<footer>The map shows water only at Eagle Trace, so his trap notes (H4 270 on the right, H6 265 carry) were checked by hand: Driver 290 carries both by 15+. Par-5 go % = his 220+ band, 2 of 4 shots, a reading. His plan lists H15 as par 4; the card is par 5. Not sent.</footer></section>
</body></html>'''
NOTE = {1:'3W → 140 becomes Driver → 108 (86% vs 69%)',4:'5W → 125 becomes Driver → 81 (100% vs 69%)',
 5:'his 3-shot (3W → 100) or the go: Driver → 228 (go 50%, lay-up 86%)',8:'his 3-shot (5W → 100) or the go: 2W → 267 (50%)',
 12:'5i → 160 becomes Driver → 98 (100% vs 60%)',15:'his line is go inside 235; Driver leaves 253, so his lay-up to 80 holds (100%)',14:'4i → 155 becomes Driver → 87 (100% vs 60%)'}
chgli = ''.join('<li><b>H%d</b> %s</li>' % (n, E(NOTE.get(n, ''))) for n in chg)
out = out.replace('@@ROWS@@', ''.join(rows)).replace('@@CHG@@', chgli).replace('@@GH@@', str(G('his'))).replace('@@GS@@', str(G('sent'))).replace('@@GN@@', str(G('new')))
open('pocket-et2.html', 'w').write(out); print('changes', chg, {k: v/100 for k, v in gs.items()})
