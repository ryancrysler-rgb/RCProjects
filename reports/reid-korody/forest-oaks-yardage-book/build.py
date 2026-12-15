"""Forest Oaks CC yardage book (3.5 x 7 in pages) with Reid Korody's Gate City R1 shots overlaid.
Geometry: OpenStreetMap (ODbL, (c) OpenStreetMap contributors), pulled by Overpass into osm.json.
Shots: his shot CSV (travel per shot, no GPS) placed on the hole line by recorded distance.
Usage: python3 -I build.py osm.json shots.csv out.html"""
import json, math, sys, csv, html

osm_path, shots_path, out_path = sys.argv[1:4]
osm = json.load(open(osm_path))['elements']
YD = 0.9144
LAT0, LON0 = 35.988, -79.71
def xy(p):
    return ((p['lon'] - LON0) * math.cos(math.radians(LAT0)) * 111320 / YD,
            (p['lat'] - LAT0) * 110574 / YD)

def rings(e):
    """Outer rings of a way or multipolygon relation, in yards."""
    if e['type'] == 'way':
        return [[xy(p) for p in e['geometry']]]
    out = []
    for m in e.get('members', []):
        if m.get('role', 'outer') in ('outer', '') and m.get('geometry'):
            out.append([xy(p) for p in m['geometry']])
    return out

KIND = {'fairway': 'fw', 'green': 'gr', 'bunker': 'bk', 'tee': 'te', 'water_hazard': 'wa',
        'lateral_water_hazard': 'wa', 'rough': 'ro'}
feats = []
holes = {}
for e in osm:
    t = e.get('tags', {})
    g = t.get('golf')
    if g == 'hole':
        holes[int(t['ref'])] = {'par': int(t['par']), 'line': [xy(p) for p in e['geometry']]}
        continue
    k = KIND.get(g) or ('wa' if t.get('natural') == 'water' else None)
    if k:
        for r in rings(e):
            feats.append((k, r))

# ---- line helpers ---------------------------------------------------------------------------------
def seglen(a, b): return math.hypot(b[0] - a[0], b[1] - a[1])
def line_len(L): return sum(seglen(L[i], L[i + 1]) for i in range(len(L) - 1))
def point_at(L, d):
    """Point d yards along polyline L (extends past either end on the end segments)."""
    if d <= 0:
        a, b = L[0], L[1]; s = seglen(a, b); return (a[0] + (b[0] - a[0]) * d / s, a[1] + (b[1] - a[1]) * d / s)
    for i in range(len(L) - 1):
        s = seglen(L[i], L[i + 1])
        if d <= s or i == len(L) - 2:
            a, b = L[i], L[i + 1]; return (a[0] + (b[0] - a[0]) * d / s, a[1] + (b[1] - a[1]) * d / s)
        d -= s
def project(L, p):
    """(distance along L, signed offset; + = right of the line looking toward the green)."""
    best, run = None, 0.0
    for i in range(len(L) - 1):
        a, b = L[i], L[i + 1]; s = seglen(a, b)
        ux, uy = (b[0] - a[0]) / s, (b[1] - a[1]) / s
        tt = (p[0] - a[0]) * ux + (p[1] - a[1]) * uy
        tc = max(0, min(s, tt))
        if i == 0 and tt < 0: tc = tt
        if i == len(L) - 2 and tt > s: tc = tt
        q = (a[0] + ux * tc, a[1] + uy * tc)
        off = (p[0] - a[0]) * uy - (p[1] - a[1]) * ux   # cross: + = right
        dist = math.hypot(p[0] - q[0], p[1] - q[1])
        if best is None or dist < best[0]:
            best = (dist, run + tc, math.copysign(dist, off))
        run += s
    return best[1], best[2]

def poly_area(r):
    return abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2

# ---- shots ---------------------------------------------------------------------------------------
shots = {}
for r in csv.DictReader(open(shots_path)):
    shots.setdefault(int(r['Hole']), []).append(r)

def yd(s):
    v, u = s.split()[0], s.split()[1] if len(s.split()) > 1 else 'yds'
    return float(v) / 3 if u.startswith('ft') else float(v)

LIE_COL = {'Fairway': '#34B873', 'Green': '#B4EA32', 'In The Hole': '#B4EA32', 'Fringe': '#97E9BB',
           'Rough': '#E0A23C', 'Recovery': '#D8503E', 'Bunker': '#C7AF80', 'Water': '#3A82C2'}
CLUB = {'Driver': 'Dr', '2 Wood': '2W', '3 Wood': '3W', '5 Wood': '5W', 'Pitching Wedge': 'PW', 'Lob Wedge': 'LW',
        'Sand Wedge': 'SW', 'Gap Wedge': 'GW', 'Putter': 'Putt'}
def club(c):
    if c in CLUB: return CLUB[c]
    if c.endswith(' Iron'): return c.split()[0] + 'i'
    return c

# ---- page per hole -------------------------------------------------------------------------------
W, MAPH = 336, 410
esc = html.escape

def hole_page(n):
    h = holes[n]; L = h['line']; Lm = line_len(L)
    rows = shots[n]; card = int(rows[0]['Distance']); par = int(rows[0]['Par'])
    assert par == h['par'], (n, par, h['par'])
    score = int(rows[0]['Score'])
    t0 = Lm - card                       # the day's tee: card yards back from the green end of the line
    green_end = Lm
    # features on this hole: near the corridor
    near = []
    for k, r in feats:
        ps = [project(L, p) for p in r]
        lo = min(a for a, _ in ps); hi = max(a for a, _ in ps); md = min(abs(o) for _, o in ps)
        if hi < -15 or lo > Lm + 40: continue
        lim = {'fw': 30, 'gr': 25, 'te': 20, 'bk': 45, 'wa': 60, 'ro': 10}[k]
        if md > lim: continue
        if k == 'gr' and md > 8 and not (Lm - 40 < (lo + hi) / 2 < Lm + 40): continue
        near.append((k, r, lo, hi, sorted(ps, key=lambda q: abs(q[1]))[0][1], ps))
    # green: the green polygon the line ends in
    greens = [f for f in near if f[0] == 'gr' and f[2] - 10 < Lm < f[3] + 10]
    g = max(greens, key=lambda f: poly_area(f[1])) if greens else None
    gfront = (g[2] - t0) if g else None; gback = (g[3] - t0) if g else None
    # rotate: tee -> green centre straight up
    a, b = point_at(L, t0), L[-1]
    ang = math.atan2(b[0] - a[0], b[1] - a[1])
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(p):
        x, y = p[0] - a[0], p[1] - a[1]
        return (x * ca - y * sa, x * sa + y * ca)
    # bounds from the line + the green + fairways
    pts = [rot(p) for p in L] + [rot(point_at(L, t0))]
    for k, r, *_ in near:
        if k in ('gr', 'fw'): pts += [rot(p) for p in r]
    minx = min(p[0] for p in pts) - 28; maxx = max(p[0] for p in pts) + 28
    miny = min(p[1] for p in pts) - 18; maxy = max(p[1] for p in pts) + 22
    sc = min((W - 16) / (maxx - minx), (MAPH - 12) / (maxy - miny))
    cx = (minx + maxx) / 2; cy = (miny + maxy) / 2
    def S(p):
        q = rot(p); return (W / 2 + (q[0] - cx) * sc, MAPH / 2 - (q[1] - cy) * sc)
    def path(r):
        return 'M' + ' L'.join('%.1f,%.1f' % S(p) for p in r) + 'Z'
    FILL = {'ro': '#5B8C5A', 'fw': '#5FAE62', 'te': '#7CC47A', 'gr': '#9EE07A', 'bk': '#E9DDBD', 'wa': '#3A82C2'}
    svg = ['<svg width="%d" height="%d" viewBox="0 0 %d %d"><defs><clipPath id="c%d"><rect width="%d" height="%d"/></clipPath></defs>'
           '<g clip-path="url(#c%d)"><rect width="%d" height="%d" fill="#2F5A3B"/>' % (W, MAPH, W, MAPH, n, W, MAPH, n, W, MAPH)]
    order = ['ro', 'wa', 'fw', 'te', 'gr', 'bk']
    for k in order:
        for f in near:
            if f[0] == k:
                svg.append('<path d="%s" fill="%s" stroke="%s" stroke-width=".7"/>' % (path(f[1]), FILL[k], '#24452D' if k != 'wa' else '#2B6699'))
    # dead zone 40-74 yd from the green centre, on the line (non-negotiable 3)
    for d0, d1 in ([(Lm - 74, Lm - 40)] if par > 3 else []):
        p0, p1 = S(point_at(L, d0)), S(point_at(L, d1))
        svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#E8736B" stroke-opacity=".75" stroke-width="9" stroke-linecap="butt"/>' % (*p0, *p1))
    # the hole line
    svg.append('<path d="M%s" fill="none" stroke="#FBF9F3" stroke-opacity=".55" stroke-width="1" stroke-dasharray="3 3"/>' %
               ' L'.join('%.1f,%.1f' % S(p) for p in [point_at(L, t0)] + [p for p in L if project(L, p)[0] > t0]))
    # to-green ticks every 50 yd
    for dg in range(100, card, 50):
        p = S(point_at(L, Lm - dg))
        svg.append('<circle cx="%.1f" cy="%.1f" r="1.6" fill="#FBF9F3"/><text x="%.1f" y="%.1f" class="tk">%d</text>' % (*p, p[0] - 5, p[1] + 3, dg))
    # tee + flag
    tp = S(point_at(L, t0)); fp = S(L[-1])
    svg.append('<rect x="%.1f" y="%.1f" width="7" height="4" fill="#FBF9F3"/>' % (tp[0] - 3.5, tp[1] - 2))
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#0E2018" stroke-width="1.2"/><path d="M%.1f,%.1f l7,2.5 l-7,2.5z" fill="#D8503E"/>' %
               (fp[0], fp[1], fp[0], fp[1] - 12, fp[0], fp[1] - 12))
    # shots
    pos = t0; marks = []; first_putt = None
    for r in rows:
        if r['Category'] == 'PUTT':
            if first_putt is None: first_putt = r
            continue
        d = yd(r['Shot Distance']); end = r['End Lie']
        new = pos + d
        if end in ('Green', 'In The Hole'):
            fpz = next((yd(x['Shot Distance']) for x in rows[rows.index(r) + 1:] if x['Category'] == 'PUTT'), 0)
            new = Lm - fpz if end == 'Green' else Lm
        marks.append((pos, new, r))
        pos = new
    for i, (p0, p1, r) in enumerate(marks):
        A, B = S(point_at(L, p0)), S(point_at(L, p1))
        svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#FBF9F3" stroke-width="1.4"/>' % (*A, *B))
    for i, (p0, p1, r) in enumerate(marks):
        B = S(point_at(L, p1)); col = LIE_COL.get(r['End Lie'], '#FBF9F3')
        svg.append('<circle cx="%.1f" cy="%.1f" r="5.2" fill="%s" stroke="#0E2018" stroke-width="1.2"/>'
                   '<text x="%.1f" y="%.1f" class="sn">%d</text>' % (*B, col, B[0], B[1] + 2.6, i + 1))
    svg.append('</g></svg>')

    # hazard table: bunkers + water in play from the day's tee, along the line
    haz = []
    def inside(pt, r):
        x, y, c = pt[0], pt[1], False
        for i in range(len(r)):
            (x1, y1), (x2, y2) = r[i - 1], r[i]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        return c
    samples = [(d, point_at(L, d)) for d in range(int(t0), int(Lm) + 1, 2)]
    for k, r, lo, hi, off, ps in near:
        if k not in ('bk', 'wa'): continue
        if g and k == 'bk' and lo > g[2] - 30: continue          # greenside: listed with the green
        cross = [d for d, p in samples if inside(p, r)]
        rows_h = []
        if cross:
            rows_h.append((min(cross) - t0, max(cross) - t0, 'Across'))
        beside = [(d, o) for d, o in ps if 0 < abs(o) < 35 and not (cross and min(cross) - 10 <= d <= max(cross) + 10)]
        if beside:
            rows_h.append((min(d for d, _ in beside) - t0, max(d for d, _ in beside) - t0,
                           'R' if sum(o for _, o in beside) > 0 else 'L'))
        for a0, a1, side in rows_h:
            if a1 < 60 or a0 > Lm - t0: continue
            haz.append((max(0, round(a0)), round(a1), {'bk': 'Bunker', 'wa': 'Water'}[k], side))
    haz.sort()
    gside = sorted({('R' if f[4] > 0 else 'L') if abs(f[4]) > 4 else 'C' for f in near
                    if f[0] == 'bk' and g and f[2] > g[2] - 15 and f[2] < g[3] + 15})
    # shot list
    lines = []
    for r in rows:
        if r['Category'] == 'PUTT':
            continue
        lines.append('<tr><td>%s</td><td>%s</td><td class="r">%s</td><td><i style="background:%s"></i>%s</td></tr>' % (
            r['Shot ID'], esc(club(r['Club'])), esc(r['Shot Distance'].replace(' yds', '')), LIE_COL.get(r['End Lie'], '#ccc'), esc(r['End Lie'])))
    putts = [r for r in rows if r['Category'] == 'PUTT']
    putt_txt = ('%d putt%s · first from %s' % (len(putts), '' if len(putts) == 1 else 's', putts[0]['Shot Distance'])) if putts else 'Holed off the green'
    to_par = score - par
    sc_name = {-2: 'Eagle', -1: 'Birdie', 0: 'Par', 1: 'Bogey', 2: 'Double'}.get(to_par, '%+d' % to_par)
    hz = ''.join('<tr><td>%s %s</td><td class="r">%s–%s</td></tr>' % (esc(s), esc(nm), a, b) for a, b, nm, s in haz[:4]) or '<tr><td>No bunker or water in play off the tee</td><td></td></tr>'
    gtxt = ('Green %d–%d · %d deep' % (gfront, gback, gback - gfront)) if g else ''
    gtxt += (' · bunkers ' + '/'.join(gside)) if gside else ''
    return '''<section class="pg">
<header><div class="hn">%d</div><div class="hm"><b>PAR %d · %d YD</b><span>Gate City R1 · %s (%d)</span></div></header>
%s
<div class="info">
<div class="k">From the tee · reach–carry (yd)</div><table class="hz">%s</table>
<div class="g">%s</div>
<div class="k">His shots</div><table class="sh">%s</table>
<div class="pt">%s</div>
</div>
<footer>Shots on the hole line by recorded distance · side not recorded · red bar = 40–74 to the pin · Map © OpenStreetMap contributors</footer>
</section>''' % (n, par, card, sc_name, score, ''.join(svg), hz, gtxt, ''.join(lines), esc(putt_txt))

total = sum(int(shots[n][0]['Distance']) for n in range(1, 19))
score = sum(int(shots[n][0]['Score']) for n in range(1, 19))
cover = '''<section class="pg cover"><div class="kick">RC GREENLIGHT · YARDAGE BOOK</div>
<h1>Forest Oaks<br>Country Club</h1><div class="sub">Championship tees · %s yd · par 72</div>
<div class="who"><b>Reid Korody</b><span>Gate City R1 · %d</span></div>
<div class="leg"><div><i style="background:#34B873"></i>Fairway</div><div><i style="background:#E0A23C"></i>Rough</div>
<div><i style="background:#D8503E"></i>Recovery</div><div><i style="background:#97E9BB"></i>Fringe</div><div><i style="background:#B4EA32"></i>Green</div></div>
<p>Each numbered dot is where a shot finished. His file records how far each shot went, not where, so every shot sits on the hole line: a miss left or right shows only in its colour. Reach–carry is measured along the hole line from the day's tee.</p>
<p class="mute">Course map © OpenStreetMap contributors, ODbL.</p>
<div class="tag">Every number ends with a choice</div></section>''' % ('{:,}'.format(total), score)

CSS = '''@import url("https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Hanken+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap");
@page{size:3.5in 7in;margin:0}
html,body{margin:0;padding:0;background:#FBF9F3;color:#33433B;font-family:"Hanken Grotesk",system-ui,sans-serif}
.pg{width:336px;height:672px;overflow:hidden;position:relative;page-break-after:always;background:#FBF9F3}
header{height:46px;background:#0E2018;color:#FBF9F3;display:flex;align-items:center;gap:10px;padding:0 12px;border-bottom:3px solid #B4EA32}
.hn{font:800 30px/1 Archivo;color:#B4EA32;font-style:italic;min-width:34px}
.hm b{display:block;font:700 13px/1.1 Archivo;letter-spacing:.04em}.hm span{font:500 10.5px/1.3 "JetBrains Mono";color:#C5F2D7}
svg{display:block}
.tk{font:700 7.5px "JetBrains Mono";fill:#FBF9F3;text-anchor:end}
.sn{font:700 7px "JetBrains Mono";fill:#0E2018;text-anchor:middle}
.info{padding:5px 12px 0}
.k{font:700 8px "JetBrains Mono";letter-spacing:.12em;text-transform:uppercase;color:#1E7048;margin-top:3px}
table{width:100%;border-collapse:collapse;font-size:10px;color:#22332B}
td{padding:1px 0}.r{text-align:right;font-family:"JetBrains Mono";font-size:9.5px}
.sh td:first-child{width:12px;color:#5F6E64;font-family:"JetBrains Mono";font-size:9px}
.sh td:nth-child(2){width:46px;font-weight:600}.sh td:nth-child(3){width:36px;padding-right:8px}
i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:5px;vertical-align:-1px;border:1px solid #0E2018}
.g{font:500 9.5px "JetBrains Mono";color:#5F6E64;margin-top:2px}
.pt{font-size:10px;color:#22332B;margin-top:1px}
footer{position:absolute;bottom:0;left:0;right:0;padding:4px 12px;font-size:7px;line-height:1.25;color:#5F6E64;border-top:1px dashed #C7AF80;background:#FBF9F3}
.cover{background:#0E2018;color:#FBF9F3;padding:34px 22px;box-sizing:border-box}
.cover .kick{font:700 9px "JetBrains Mono";letter-spacing:.16em;color:#B4EA32}
.cover h1{font:800 italic 36px/.95 Archivo;margin:14px 0 8px;letter-spacing:-.02em}
.cover .sub{font:500 11px "JetBrains Mono";color:#C5F2D7}
.cover .who{margin:26px 0 18px;padding:10px 0;border-top:1px solid #1E7048;border-bottom:1px solid #1E7048}
.cover .who b{display:block;font:700 17px Archivo}.cover .who span{font:500 11px "JetBrains Mono";color:#C5F2D7}
.cover .leg{display:grid;grid-template-columns:1fr 1fr;gap:5px;font-size:11px;margin-bottom:16px}
.cover p{font-size:11px;line-height:1.45;color:#E3F8EC}.cover .mute{color:#97E9BB;font-size:9.5px}
.cover .tag{position:absolute;bottom:26px;left:22px;font:700 italic 12px Archivo;color:#B4EA32}
'''
doc = '<!doctype html><html><head><meta charset="utf-8"><title>Forest Oaks yardage book</title><style>%s</style></head><body>%s%s</body></html>' % (
    CSS, cover, ''.join(hole_page(n) for n in range(1, 19)))
open(out_path, 'w').write(doc)
print('ok', total, score)
