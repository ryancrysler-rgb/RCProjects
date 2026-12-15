import json, csv, html
E = html.escape
et = json.load(open('et-plan.json'))['holes']; fo = json.load(open('fo-plan.json'))['holes']
sent = {h['n']: h for h in json.load(open('../ybet/plan.json'))['holes'] + json.load(open('../ybet/plan.json'))['holesIn']}
his = {1:'3W (260) → 140',2:'Dr → 140',3:'7i',4:'5W (250) → 125',5:'3W (265) → 100, three shots',6:'Dr → 75',7:'—',8:'5W → 100, three shots',
       9:'Dr → 165',10:'Dr, go in two',11:'5i',12:'5i (200) → 160',13:'Dr (290) → 160',14:'4i (220) → 155',15:'Dr → 80 (his plan: par 4)',16:'Dr (290) → 120',17:'—',18:'Dr → 175'}
def sent_txt(h):
    if h['par'] == 3: return h['tee']
    if h.get('glMode') == 'Go': return '%s → go from %s' % (h['tee'], h['leave'])
    if h.get('glMode') == 'Layup': return '%s → lay up to %s' % (h['tee'], h['leave'])
    return '%s → %s' % (h['tee'], h['leave'])
rows = list(csv.DictReader(open('../golfkit/reid-gatecity-r1.csv')))
played = {}
for r in rows:
    if r['Shot ID'] == '1': played[int(r['Hole'])] = '%s %s → %s' % (r['Club'].replace('Driver','Dr').replace(' Wood','W').replace(' Iron','i'), r['Shot Distance'].replace(' yds',''), r['End Lie'])
score = {int(r['Hole']): int(r['Score']) - int(r['Par']) for r in rows}
def cell(h):
    s = '<b>%s</b> <span class="g">%s%%</span>' % (E(h['play']), h['gir'])
    if h.get('alt'): s += '<div class="a">or %s</div>' % E(h['alt'])
    s += '<div class="w">%s</div>' % E(' · '.join(h['why']))
    if h.get('flag'): s += '<div class="f">%s</div>' % E(h['flag'])
    return s
t1 = ''.join('<tr><td class="n">%d</td><td>%d · %d</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
    h['n'], h['par'], h['yards'], E(his[h['n']]), E(sent_txt(sent[h['n']])), cell(h)) for h in et)
t2 = ''.join('<tr><td class="n">%d</td><td>%d · %d</td><td>%s <span class="g">%s</span></td><td>%s</td></tr>' % (
    h['n'], h['par'], h['yards'], E(played[h['n']]), {-1:'birdie',0:'par',1:'bogey',2:'double'}.get(score[h['n']], score[h['n']]), cell(h)) for h in fo)
doc = '''<!doctype html><html><head><meta charset="utf-8"><title>Course-first plan prototype</title><style>
@import url("https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Hanken+Grotesk:wght@400;600;700&family=JetBrains+Mono:wght@500;700&display=swap");
@page{size:11in 8.5in;margin:.35in}html,body{background:#FBF9F3;color:#22332B;font:10px/1.35 "Hanken Grotesk",sans-serif;margin:0}
h1{font:800 italic 22px Archivo;color:#0E2018;margin:0 0 2px}h2{font:800 14px Archivo;color:#0E2018;margin:14px 0 4px;page-break-before:always}h2.first{page-break-before:auto}
.k{font:700 8.5px "JetBrains Mono";letter-spacing:.12em;color:#1E7048;text-transform:uppercase}
p{margin:3px 0;max-width:10in}table{border-collapse:collapse;width:100%;margin-top:6px}
th{background:#0E2018;color:#CDF36A;font:700 8px "JetBrains Mono";text-transform:uppercase;letter-spacing:.08em;text-align:left;padding:4px}
td{border-bottom:1px solid #E9E2D1;padding:3px 4px;vertical-align:top}td.n{font:800 13px Archivo;color:#1E7048;width:22px}
b{font-weight:700}.g{font:700 9px "JetBrains Mono";color:#1E7048}.a{color:#5F6E64}.w{font-size:8.6px;color:#5F6E64}.f{font-size:8.6px;color:#A3352C;font-weight:700}
</style></head><body>
<div class="k">RC Greenlight · prototype · not sent</div><h1>Reid Korody — the course-first game plan</h1>
<p>The course is measured by us from OpenStreetMap (© OpenStreetMap contributors, ODbL). <b>His carries (given for this test): Driver 290, 2W 275, 5W 260.</b> Totals are the median of 14 of his shot files (Driver 288, 2W 270, 5W 230, 4i 223), or the carry where the carry is longer (Driver 290, 2W 275, 5W 260). The 3W is not in his shots, so it is his plan's 260 (265 on Eagle Trace 5). Greens % by leave = his 13-round ladder.</p>
<p><b>The house rules decide, in order:</b> a tee club that leaves 40–74 is out (non-negotiable 3) · carry by 15 or lay back by 15 (non-negotiable 4): the ball must finish 15+ short of a hazard on the line or within 20 yd of it, or carry 15+ past it (his carry; a club with no carry on file uses its total, marked) · a lay-back club must find more fairways than his driver, 69% (non-negotiable 1) · then the best greens band, the shorter leave on a tie · par 5s run the published go test (par5-go.js).</p>
<p><b>Limits:</b> Eagle Trace is mapped with hole lines and water only (no bunkers). The par-5 go rests on his 220+ band, 2 of 4 (a reading).</p>
<h2 class="first">Eagle Trace — his plan · the plan we sent · the builder from the course</h2>
<table><tr><th>#</th><th>Par · yd</th><th>His plan</th><th>Sent 13 Dec</th><th>Course-first</th></tr>@@T1@@</table>
<h2>Forest Oaks — what he played (Gate City R1) · the builder from the course</h2>
<table><tr><th>#</th><th>Par · yd</th><th>He played (tee shot)</th><th>Course-first</th></tr>@@T2@@</table>
</body></html>'''.replace('@@T1@@', t1).replace('@@T2@@', t2)
open('compare.html', 'w').write(doc)
