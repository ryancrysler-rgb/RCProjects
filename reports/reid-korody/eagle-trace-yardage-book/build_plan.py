"""Eagle Trace yardage book (3.5 x 7 in) with Reid Korody's sent game plan overlaid.
Geometry: OpenStreetMap (ODbL). Eagle Trace in OSM = the 18 hole lines + water only (no greens/fairways/bunkers/tees).
Plan: plan.json = report 07c74a11 report_data.plan (the sent Eagle Trace plan).
Usage: python3 -I build_plan.py osm-et.json plan.json ../yb/build.py out.html"""
import sys, json, math, html
osm_path, plan_path, helpers, out_path = sys.argv[1:5]
src = open(helpers).read().split('# ---- shots')[0]
els = json.load(open(osm_path))['elements']
BOX = (26.2440, 26.2580, -80.2945, -80.2810)        # Eagle Trace Golf Club (its OSM course outline)
def cen(e):
    g = e.get('geometry') or [p for m in e.get('members', []) for p in (m.get('geometry') or [])]
    return (sum(p['lat'] for p in g) / len(g), sum(p['lon'] for p in g) / len(g)) if g else (0, 0)
keep = []
for e in els:
    la, lo = cen(e)
    if e.get('tags', {}).get('golf') == 'hole' and not (BOX[0] < la < BOX[1] and BOX[2] < lo < BOX[3]):
        continue                                          # holes of the neighbouring courses
    keep.append(e)
json.dump({'elements': keep}, open('/tmp/claude-0/s/393309832847/scratchpad/ybet/_et.json', 'w'))
src = src.replace("LAT0, LON0 = 35.988, -79.71", "LAT0, LON0 = 26.251, -80.288")
sys.argv = ['x', '/tmp/claude-0/s/393309832847/scratchpad/ybet/_et.json', 'unused', out_path]
exec(src)

P = json.load(open(plan_path))
plan = {h['n']: h for h in P['holes'] + P['holesIn']}
bands = P['girBands']
W, MAPH = 336, 400
esc = html.escape
def band_of(y):
    for b in bands:
        if b['lo'] <= y <= b['hi']: return b
def num(v):
    try: return int(v)
    except (TypeError, ValueError): return None

def page(n):
    h = holes[n]; L = h['line']; Lm = line_len(L); p = plan[n]
    card, par = p['yards'], p['par']
    t0 = Lm - card
    near = []
    for k, r in feats:
        if k != 'wa': continue
        ps = [project(L, q) for q in r]
        lo = min(a for a, _ in ps); hi = max(a for a, _ in ps); md = min(abs(o) for _, o in ps)
        if hi < -15 or lo > Lm + 40 or md > 60: continue
        near.append((k, r, lo, hi, ps))
    a, b = point_at(L, t0), L[-1]
    ang = math.atan2(b[0] - a[0], b[1] - a[1]); ca, sa = math.cos(ang), math.sin(ang)
    def rot(q):
        x, y = q[0] - a[0], q[1] - a[1]; return (x * ca - y * sa, x * sa + y * ca)
    pts = [rot(q) for q in L] + [rot(point_at(L, t0))]
    minx = min(q[0] for q in pts) - 45; maxx = max(q[0] for q in pts) + 45
    miny = min(q[1] for q in pts) - 20; maxy = max(q[1] for q in pts) + 28
    sc = min((W - 16) / (maxx - minx), (MAPH - 12) / (maxy - miny))
    cx = (minx + maxx) / 2; cy = (miny + maxy) / 2
    def S(q):
        r = rot(q); return (W / 2 + (r[0] - cx) * sc, MAPH / 2 - (r[1] - cy) * sc)
    svg = ['<svg width="%d" height="%d"><defs><clipPath id="c%d"><rect width="%d" height="%d"/></clipPath></defs><g clip-path="url(#c%d)">'
           '<rect width="%d" height="%d" fill="#2F5A3B"/>' % (W, MAPH, n, W, MAPH, n, W, MAPH)]
    for k, r, *_ in near:
        svg.append('<path d="M%sZ" fill="#3A82C2" stroke="#2B6699" stroke-width=".7"/>' % ' L'.join('%.1f,%.1f' % S(q) for q in r))
    # the corridor: a soft 30-yd-wide band along the hole line (NOT a mapped fairway)
    line_pts = [point_at(L, t0)] + [q for q in L if project(L, q)[0] > t0]
    svg.append('<path d="M%s" fill="none" stroke="#4E8A55" stroke-opacity=".55" stroke-width="%.1f" stroke-linecap="round" stroke-linejoin="round"/>'
               % (' L'.join('%.1f,%.1f' % S(q) for q in line_pts), 30 * sc))
    gc = S(L[-1]); svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#9EE07A" fill-opacity=".55"/>' % (gc[0], gc[1], 15 * sc))
    if par > 3:
        p0, p1 = S(point_at(L, Lm - 74)), S(point_at(L, Lm - 40))
        svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#E8736B" stroke-opacity=".8" stroke-width="9"/>' % (*p0, *p1))
    svg.append('<path d="M%s" fill="none" stroke="#FBF9F3" stroke-opacity=".55" stroke-width="1" stroke-dasharray="3 3"/>' % ' L'.join('%.1f,%.1f' % S(q) for q in line_pts))
    for dg in range(100, card, 50):
        q = S(point_at(L, Lm - dg))
        svg.append('<circle cx="%.1f" cy="%.1f" r="1.6" fill="#FBF9F3"/><text x="%.1f" y="%.1f" class="tk">%d</text>' % (*q, q[0] - 5, q[1] + 3, dg))
    tp = S(point_at(L, t0))
    svg.append('<rect x="%.1f" y="%.1f" width="7" height="4" fill="#FBF9F3"/>' % (tp[0] - 3.5, tp[1] - 2))
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#0E2018" stroke-width="1.2"/><path d="M%.1f,%.1f l7,2.5 l-7,2.5z" fill="#D8503E"/>' % (gc[0], gc[1], gc[0], gc[1] - 12, gc[0], gc[1] - 12))
    # the plan: stops along the line, in yards to the green
    stops = []                              # (yards left, label)
    p5 = p.get('par5')
    if par == 3:
        stops = [(0, p['tee'])]
    elif p5 and p.get('glMode') == 'Layup':
        stops.append((p5['layLeave'], 'Lay up'))
        stops.append((0, ''))
    else:
        lv = num(p['leave'])
        stops = [(lv, p['tee']), (0, '')]
    prev = t0
    for i, (left, lab) in enumerate(stops):
        d = Lm - left; A, B = S(point_at(L, prev)), S(point_at(L, d))
        svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#B4EA32" stroke-width="2"/>' % (*A, *B))
        prev = d
    for left, lab in stops:
        if left == 0: continue
        B = S(point_at(L, Lm - left))
        svg.append('<circle cx="%.1f" cy="%.1f" r="6" fill="#B4EA32" stroke="#0E2018" stroke-width="1.3"/>'
                   '<text x="%.1f" y="%.1f" class="lv">%d</text>' % (*B, B[0] + 10, B[1] + 4, left))
    svg.append('</g></svg>')
    # water from the day's tee
    haz = []
    samples = [(d, point_at(L, d)) for d in range(int(t0), int(Lm) + 1, 2)]
    def inside(pt, r):
        x, y, c = pt[0], pt[1], False
        for i in range(len(r)):
            (x1, y1), (x2, y2) = r[i - 1], r[i]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        return c
    for k, r, lo, hi, ps in near:
        hit = {'Across': [], 'L': [], 'R': []}
        for d, q in samples:
            q2 = point_at(L, d + 2); ux, uy = q2[0] - q[0], q2[1] - q[1]; m = math.hypot(ux, uy); ux, uy = ux / m, uy / m
            if inside(q, r): hit['Across'].append(d); continue
            for o in range(6, 36, 3):
                if inside((q[0] + uy * o, q[1] - ux * o), r): hit['R'].append(d); break
                if inside((q[0] - uy * o, q[1] + ux * o), r): hit['L'].append(d); break
        for side, ds in hit.items():
            if not ds: continue
            run = [ds[0]]
            for d in ds[1:] + [None]:
                if d is not None and d - run[-1] <= 6: run.append(d); continue
                if (run[-1] - run[0] >= 4 or side == 'Across') and run[-1] - t0 >= 40:
                    haz.append((max(0, round(run[0] - t0)), min(card, round(run[-1] - t0)), side))
                if d is not None: run = [d]
    haz.sort()
    hz = ''.join('<tr><td>%s Water</td><td class="r">%d–%d</td></tr>' % (s, a0, a1) for a0, a1, s in haz[:4]) or '<tr><td>No mapped water in play</td><td></td></tr>'
    # the plan in words
    rows = []
    if par == 3:
        rows.append(('Tee', '%s · %s%% greens from %s' % (p['tee'], p['gir'], band_of(card)['band'])))
        if p.get('note'): rows.append(('Aim', p['note'].replace('par 3 · ', '')))
    elif p5:
        go = p['glMode'] == 'Go'
        ty = num(p.get('teeYds'))
        rows.append(('Tee', p['tee']))
        if go:
            rows.append(('Go', '%d to the green · %d%% greens' % (p5['goLeave'], p5['goGir'])))
            rows.append(('Or lay up', 'to %d · %d%% greens' % (p5['layLeave'], p5['layGir'])))
        else:
            rows.append(('Lay up', 'to %d · %d%% greens' % (p5['layLeave'], p5['layGir'])))
        rows.append(('Why', p5['why']))
    else:
        lv = num(p['leave']); ty = num(p.get('teeYds'))
        rows.append(('Tee', '%s → leave %d' % (p['tee'], lv)))
        rows.append(('Greens', '%s%% from %s' % (p['gir'], band_of(lv)['band'])))
        if p.get('alt'):
            al = p['alt']; rows.append(('Option', '%s → leave %s · %s%% greens' % (al['tee'], al['leave'], al['gir'])))
    pr = ''.join('<tr><th>%s</th><td>%s</td></tr>' % (esc(k), esc(v)) for k, v in rows)
    return '''<section class="pg"><header><div class="hn">%d</div><div class="hm"><b>PAR %d · %d YD</b><span>Game plan · %s</span></div></header>%s
<div class="info"><div class="k">The plan</div><table class="pl">%s</table>
<div class="k">Water from the tee · reach–carry (yd)</div><table class="hz">%s</table></div>
<footer>Lime = the plan; numbers = yards to the green · red bar = 40–74 · light band = hole line, not a mapped fairway (OSM maps only the hole lines + water here) · Map © OpenStreetMap contributors</footer></section>''' % (
        n, par, card, 'Go' if p.get('glMode') == 'Go' else ('Lay up' if p.get('glMode') == 'Layup' else ('Green' if par == 3 else 'Leave %s' % p['leave'])),
        ''.join(svg), pr, hz)

ladder = ''.join('<tr><td>%s</td><td class="r">%s</td></tr>' % (b['band'], ('%d%%' % b['gir']) if b['gir'] is not None else '—') for b in bands)
cover = '''<section class="pg cover"><div class="kick">RC GREENLIGHT · YARDAGE BOOK</div>
<h1>Eagle<br>Trace</h1><div class="sub">%s yd · par 72 · plays to %s</div>
<div class="who"><b>Reid Korody</b><span>Game plan</span></div>
<div class="k2">Greens by leave (his rounds)</div><table class="lad">%s</table>
<p>The lime line is the plan: where each tee shot leaves him and, on the par 5s, the go or the lay-up. Every number on a hole is yards to the green.</p>
<p class="mute">Course map © OpenStreetMap contributors, ODbL. At Eagle Trace OpenStreetMap has the hole lines and water only: greens, fairways and bunkers are not mapped.</p>
<div class="tag">Every number ends with a choice</div></section>''' % ('{:,}'.format(sum(plan[n]['yards'] for n in plan)), P['playsTo'], ladder)

CSS = open(helpers).read().split("CSS = '''")[1].split("'''")[0] + '''
.lv{font:700 9px "JetBrains Mono";fill:#FBF9F3;paint-order:stroke;stroke:#0E2018;stroke-width:2.5px}
.pl th{text-align:left;font:700 8.5px "JetBrains Mono";color:#1E7048;width:58px;vertical-align:top;padding:1.5px 0;text-transform:uppercase}
.pl td{font-size:10.5px;line-height:1.3;padding:1.5px 0}
.cover .k2{font:700 8px "JetBrains Mono";letter-spacing:.12em;color:#B4EA32;text-transform:uppercase;margin-bottom:3px}
.lad{color:#E3F8EC;font-size:10px;margin-bottom:12px}.lad td{padding:.5px 0;border-bottom:1px solid #163024}
.cover .who{margin:18px 0 12px}
'''
doc = '<!doctype html><html><head><meta charset="utf-8"><title>Eagle Trace yardage book</title><style>%s</style></head><body>%s%s</body></html>' % (
    CSS, cover, ''.join(page(n) for n in range(1, 19)))
open(out_path, 'w').write(doc)
print('ok', sorted(holes))
