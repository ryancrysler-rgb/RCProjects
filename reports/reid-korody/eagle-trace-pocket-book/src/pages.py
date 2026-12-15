import json, html, re, sys
sys.argv = ['x']; exec(open('book.py').read().split("if __name__ == '__main__':")[0])
FP = {'40–74': 9, '75–100': 28, '101–120': 15, '121–140': 17, '141–160': 22, '161–180': 28, '181–200': 18, '201–220': 10, '220+': 31}
LADT = [(39,'under 40'),(74,'40–74'),(100,'75–100'),(120,'101–120'),(140,'121–140'),(160,'141–160'),(180,'161–180'),(200,'181–200'),(220,'201–220'),(9999,'220+')]
bname = lambda y: next(b for t, b in LADT if y <= t)
KIND = {'water': 'Water', 'bunker': 'Bunker', 'course edge': 'OB'}
SIDE = {'L': 'left', 'R': 'right', 'C': 'across'}
def zs(z): return '%s %s %d–%d' % (KIND[z['kind']], SIDE[z['side']], z['reach'], z['carry'])
def club_of(t): return (t or '').split(' ')[0]
def flirt(blk):
    f = blk.get('flirt') or []
    return ('<div class="fl">✕ inside 15 of the %s</div>' % E(', '.join(zs(z) for z in f))) if f else ''
CHANGE = {}; ERR = {12}
for n in range(1, 19):
    h = H[str(n)]; his = club_of(h['his']['txt']); cf = h['cf']['club']
    if his in ('—',) or his != cf or (h['par'] == 5 and ('go' in h['cf']['txt']) != ('go' in h['his']['txt'])): CHANGE[n] = True
TALK = {
 1: 'Driver to 108 (86%) instead of 3W to 140 (69%). Driver stops 34 short of the left water (324).',
 2: 'Same club. Driver carries the water across 91–99 and stops 34 short of the left water at 355.',
 3: 'Card 190, flat. His shots: 7i 174, 6i 187, 5i 193. The 7i is 16 short of the card; 5i or 6i is the yardage.',
 4: 'The right fairway bunkers start at 260 (his note: 270 to the first trap). His 5W (250) stops 10 short; the rule wants 15. 4i (223) lays back 37 and carries the water by 85.',
 5: 'By the published par-5 test the go leads: Driver leaves 228, his 2W reaches, a miss finishes around the green. His 3-shot to 100 is the lay-up (115, 86%). The go % is his 220+ band: 2 of 4, a reading.',
 6: 'Same club and leave. Driver (carry 290) clears the right bunker (253–263) by 27; his note says 265 carry.',
 7: 'Card 200, plays 2 down. 4-iron (201) carries the water (177) by 24. He left this hole blank.',
 8: 'Driver (290) runs to the left water at 303; 2W stops 28 short. From 267 the go passes the published test on a 2-of-4 reading; his 3-shot (5W, lay to 100) is the lay-up, 110 at 86%.',
 9: 'Same club. No hazard in play off the tee.',
 10: 'Same plan: go. Driver (carry 290) clears the right fairway bunkers to 260 by 30.',
 11: 'Card 213, flat. His 5i goes 193; the 4-iron (201) is the closest club. 31% greens from 201–220 (a small band).',
 12: 'OB right starts 291: Driver runs to the edge. 2W (275) stops 16 short and leaves 113 (86%) instead of 188 (58%). His 5i also stays clean.',
 13: 'Same club and leave. Driver carries the water across 74–214.',
 14: 'Fairway bunkers both sides: left 224–244, right 270–286. His 4i (220) stops 4 short of the left one; Driver carries the right one by 4. The rule wants 15: 5-iron off the tee lays back 31.',
 15: 'His line: go inside 235. Driver leaves 253, so his own line lays up; the published par-5 test says go (2-of-4 reading). Driver carries the left bunker 225–273 by 17.',
 16: 'Same club. Driver stops 74 short of the right water at 379 (card yards).',
 17: 'Card 181, plays 2 down. The water across ends at 166: 6-iron (187) carries it by 21; a 7-iron (174) only by 8.',
 18: 'Same club. Greenside bunker right.'}
def page(n):
    h = H[str(n)]; u, w, hh = hole_img(str(n)); par, yds = h['par'], h['yards']
    tags = ''
    if n in ERR: tags += '<span class="tg e">OUR ERROR</span>'
    if n in CHANGE: tags += '<span class="tg c">POSSIBLE CHANGE</span>'
    pl = h['playsLike']; plt = ('plays %d' % (yds + pl)) if abs(pl) >= 2 else 'plays flat'
    def blk(k, lab):
        b = h[k]; g = b.get('gir'); gtxt = '%d%%' % g if g is not None else ''
        extra = ''
        if k == 'his' and b.get('note'): extra += '<div class="nt">his note: %s</div>' % E(b['note'])
        if b.get('was'): extra += '<div class="fl">we printed %s · corrected</div>' % E(b['was'])
        if k == 'sent' and par != 3: extra += '<div class="nt">Driver planned at 265</div>' if 'Dr' in b['txt'] else ''
        if k == 'cf' and b.get('alt'):
            a = re.sub(r'^lay up to (\d+) \((\d+)%\)', r'lay up to \1 (\2%)', b['alt'])
            a = a.replace('Driver', 'Dr').replace('go from', 'go').replace(' — his call', '').replace(' — flirts, coach call', ', inside 15: coach call')
            extra += '<div class="nt">or %s</div>' % E(a)
        extra += flirt(b)
        return '<div class="pb %s"><div class="lb">%s</div><div class="pl"><b>%s</b><i>%s</i></div>%s</div>' % (k, lab, E(b['txt']), gtxt, extra)
    hz = [z for z in h['hazards'] if z['carry'] >= 30]
    hzt = ''.join('<li>%s</li>' % E(zs(z)) for z in hz) or '<li>none in play</li>'
    lv = h['cf'].get('lay') if 'lay' in h['cf']['txt'] else (h['cf'].get('goLeave') if 'go' in h['cf']['txt'] else h['cf'].get('leave'))
    if par == 3: lv = yds
    bn = bname(lv); fp = FP.get(bn)
    num = '<b>%s</b>: %d%% greens (his ladder)%s' % (bn, h['cf']['gir'], (' · first putt %d ft (median)' % fp) if fp else '')
    if par == 5 and 'go' in h['cf']['txt'] and h['cf'].get('lay'): num += '<br><b>lay-up %d</b>: %d%% greens' % (h['cf']['lay'], {(100):100}.get(0, 86) if 101 <= h['cf']['lay'] <= 120 else 100)
    el = h['elevFt']; elt = 'Green %+.0f ft vs %s · %s' % (el, 'the tee' if par == 3 else 'the landing', plt)
    return '''<section class="pg hole"><header><div class="hn">%d</div><div class="hm"><div class="kick">EAGLE TRACE · BLACKS</div>
<div class="ht">Par %d · %d yd</div><div class="tags">%s</div></div></header>
<div class="body"><div class="ph"><img src="%s" style="width:%.0fpx;height:%.0fpx"></div><div class="tx">
%s%s%s
<div class="why">%s</div>
<div class="sh">FROM THE TEE (yd)</div><ul class="hz">%s</ul>
<div class="sh">HIS NUMBERS</div><div class="nm">%s</div>
<div class="sh">ELEVATION</div><div class="nm">%s</div>
</div></div>
<footer>H his plan · S we sent · C course-first landing. Lime = yd to the green; yellow = bunker from the tee. Aerial USDA NAIP 2023 · map © OpenStreetMap contributors · USGS 3DEP.</footer></section>''' % (
        n, par, yds, tags, u, w, hh, blk('his', 'HIS PLAN'), blk('sent', 'WE SENT'), blk('cf', 'COURSE-FIRST'), E(TALK[n]), hzt, num, E(elt))
rows = []; gs = {'his': 0, 'sent': 0, 'cf': 0}
for n in range(1, 19):
    h = H[str(n)]
    for k in gs: gs[k] += h[k]['gir'] or 0
    cls = 'err' if n in ERR else ('chg' if n in CHANGE else '')
    st = E(h['sent']['txt']) + (' <b class="x">✕</b>' if n in ERR else '')
    fl = lambda k: ' <b class="x">•</b>' if h[k].get('flirt') else ''
    rows.append('<tr class="%s"><td class="n">%d</td><td>%d</td><td>%s%s</td><td class="s">%s%s</td><td class="nw">%s</td><td class="g">%d%%</td></tr>' % (
        cls, n, h['par'], E(h['his']['txt']), fl('his'), st, fl('sent'), E(h['cf']['txt']), h['cf']['gir']))
CSS = open('book.css').read()
cover = '''<section class="pg"><header class="cv"><div class="kick">RC GREENLIGHT · POCKET BOOK · DRAFT</div><h1>Eagle Trace</h1>
<div class="sub">Reid Korody · Blacks 7,035 · measured from every source</div></header>
<table class="sum"><tr><th>#</th><th>P</th><th>HIS PLAN</th><th>WE SENT</th><th>COURSE-FIRST</th><th>GIR</th></tr>%s</table>
<div class="key"><span><i style="background:#FBE3DF;border:1px solid #A3271B"></i>our error</span><span><i style="background:#F1F9E0;border:1px solid #7BA82A"></i>possible change</span><span><b class="x">•</b> inside 15 of a hazard</span></div>
<div class="tot">Greens each plan expects (his bands): his %s · sent %s · course-first %s</div>
<footer>Tee club → leave (yd); lay = par-5 lay-up, go = go for the green in two. GIR = his greens from that leave (13 sent rounds). WE SENT = the sent plan with the hole-12 correction. Course-first carries Dr 290 · 2W 275 · 5W 260 (test carries). Not sent.</footer></section>''' % (
    ''.join(rows), round(gs['his'] / 100), round(gs['sent'] / 100), round(gs['cf'] / 100))
fix = open('fix.html').read()
out = '<!doctype html><html><head><meta charset="utf-8"><title>Eagle Trace pocket book</title><style>%s</style></head><body>%s%s%s</body></html>' % (
    CSS, cover, ''.join(page(n) for n in range(1, 19)), fix)
open('book/eagle-trace-pocket-book.html', 'w').write(out); print('ok', {k: v / 100 for k, v in gs.items()}, sorted(CHANGE))
