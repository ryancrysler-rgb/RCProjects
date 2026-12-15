"""18 pocket cards (3.5 x 7 in), one per hole: the course-first plan on the map.
Usage: python3 -I cards.py <osm.json> <plan-out.json from plan.js> <course.json from geo.py> <lat0> <lon0> <box|-> <course name> <tees line> <out.html>"""
import sys, json, math, html
osm_path, plan_path, course_path, lat0, lon0, box, cname, tees, out_path = sys.argv[1:10]
src = open('/tmp/claude-0/s/393309832847/scratchpad/yb/build.py').read()
helpers = src.split('# ---- shots')[0].replace("LAT0, LON0 = 35.988, -79.71", "LAT0, LON0 = %s, %s" % (lat0, lon0))
CSS = src.split("CSS = '''")[1].split("'''")[0]
els = json.load(open(osm_path))['elements']
if box != '-':
    s_, n_, w_, e_ = map(float, box.split(','))
    def cen(x):
        g = x.get('geometry') or []
        return (sum(p['lat'] for p in g) / len(g), sum(p['lon'] for p in g) / len(g)) if g else (0, 0)
    els = [x for x in els if not (x.get('tags', {}).get('golf') == 'hole' and not (s_ < cen(x)[0] < n_ and w_ < cen(x)[1] < e_))]
tmp = out_path + '.osm.json'; json.dump({'elements': els}, open(tmp, 'w'))
OUT = out_path; sys.argv = ['x', tmp, '-', '-']; exec(helpers); out_path = OUT
plan = {h['n']: h for h in json.load(open(plan_path))['holes']}
course = json.load(open(course_path))['holes']
esc = html.escape
W, MAPH = 336, 392
FILL = {'ro': '#5B8C5A', 'fw': '#5FAE62', 'te': '#7CC47A', 'gr': '#9EE07A', 'bk': '#E9DDBD', 'wa': '#3A82C2'}
has = {k for k, _ in feats}
full = {'fw', 'gr', 'bk'} <= has

def stops_of(h):
    """the plan as stops, in yards to the green: [(left, label)] ending at 0"""
    if h['par'] == 3: return [(0, '')]
    if h['par'] == 4: return [(h['tee']['leave'], ''), (0, '')]
    goes = h['play'].find('go from') >= 0
    tee_left = h['yards'] - h['tee']['T']
    return [(tee_left, ''), (0, '')] if goes else [(tee_left, ''), (h['lay'] or 110, ''), (0, '')]

def card(n):
    h = plan[n]; L = holes[n]['line']; Lm = line_len(L); yards = h['yards']; t0 = Lm - yards
    near = []
    for k, r in feats:
        ps = [project(L, q) for q in r]
        lo = min(a for a, _ in ps); hi = max(a for a, _ in ps); md = min(abs(o) for _, o in ps)
        if hi < t0 - 15 or lo > Lm + 40: continue
        if md > {'fw': 30, 'gr': 25, 'te': 20, 'bk': 45, 'wa': 60, 'ro': 10}[k]: continue
        near.append((k, r))
    a, b = point_at(L, t0), L[-1]
    ang = math.atan2(b[0] - a[0], b[1] - a[1]); ca, sa = math.cos(ang), math.sin(ang)
    def rot(q):
        x, y = q[0] - a[0], q[1] - a[1]; return (x * ca - y * sa, x * sa + y * ca)
    pts = [rot(q) for q in L] + [rot(a)] + [rot(q) for k, r in near if k in ('gr', 'fw') for q in r]
    minx = min(q[0] for q in pts) - 40; maxx = max(q[0] for q in pts) + 40
    miny = min(q[1] for q in pts) - 16; maxy = max(q[1] for q in pts) + 22
    sc = min((W - 16) / (maxx - minx), (MAPH - 10) / (maxy - miny)); cx = (minx + maxx) / 2; cy = (miny + maxy) / 2
    def S(q):
        r = rot(q); return (W / 2 + (r[0] - cx) * sc, MAPH / 2 - (r[1] - cy) * sc)
    P = lambda d: S(point_at(L, d))
    svg = ['<svg width="%d" height="%d"><defs><clipPath id="c%d"><rect width="%d" height="%d"/></clipPath></defs><g clip-path="url(#c%d)"><rect width="%d" height="%d" fill="#2F5A3B"/>' % (W, MAPH, n, W, MAPH, n, W, MAPH)]
    line_pts = [a] + [q for q in L if project(L, q)[0] > t0]
    if not full:
        svg.append('<path d="M%s" fill="none" stroke="#4E8A55" stroke-opacity=".55" stroke-width="%.1f" stroke-linecap="round" stroke-linejoin="round"/>' % (' L'.join('%.1f,%.1f' % S(q) for q in line_pts), 30 * sc))
        g = S(L[-1]); svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#9EE07A" fill-opacity=".55"/>' % (g[0], g[1], 15 * sc))
    for k in ['ro', 'wa', 'fw', 'te', 'gr', 'bk']:
        for kk, r in near:
            if kk == k:
                svg.append('<path d="M%sZ" fill="%s" stroke="%s" stroke-width=".7"/>' % (' L'.join('%.1f,%.1f' % S(q) for q in r), FILL[k], '#2B6699' if k == 'wa' else '#24452D'))
    if h['par'] > 3:
        p0, p1 = P(Lm - 74), P(Lm - 40)
        svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#E8736B" stroke-opacity=".8" stroke-width="8"/>' % (*p0, *p1))
    svg.append('<path d="M%s" fill="none" stroke="#FBF9F3" stroke-opacity=".5" stroke-width="1" stroke-dasharray="3 3"/>' % ' L'.join('%.1f,%.1f' % S(q) for q in line_pts))
    for dg in range(100, yards, 50):
        q = P(Lm - dg); svg.append('<circle cx="%.1f" cy="%.1f" r="1.5" fill="#FBF9F3"/><text x="%.1f" y="%.1f" class="tk">%d</text>' % (*q, q[0] - 5, q[1] + 3, dg))
    tp = S(a); fp = S(L[-1])
    svg.append('<rect x="%.1f" y="%.1f" width="7" height="4" fill="#FBF9F3"/>' % (tp[0] - 3.5, tp[1] - 2))
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#0E2018" stroke-width="1.2"/><path d="M%.1f,%.1f l7,2.5 l-7,2.5z" fill="#D8503E"/>' % (fp[0], fp[1], fp[0], fp[1] - 12, fp[0], fp[1] - 12))
    prev = t0
    st = stops_of(h)
    for left, _ in st:
        A, B = P(prev), P(Lm - left); prev = Lm - left
        svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#B4EA32" stroke-width="2.2"/>' % (*A, *B))
    for left, _ in st:
        if not left: continue
        B = P(Lm - left)
        svg.append('<circle cx="%.1f" cy="%.1f" r="6" fill="#B4EA32" stroke="#0E2018" stroke-width="1.3"/><text x="%.1f" y="%.1f" class="lv">%d</text>' % (*B, B[0] + 10, B[1] + 4, left))
    svg.append('</g></svg>')
    # the words
    hz = course[str(n)]['hazards']
    def zs(z): return '%s %s %d–%d' % ({'C': 'Across', 'L': 'L', 'R': 'R'}[z['side']], z['kind'], z['reach'], z['carry'])
    import re; play = re.sub(r' \(\d+%\)', '', h['play'])
    reasons = ''.join('<li>%s</li>' % esc(w) for w in h['why'][:3])
    flag = '<div class="fl">%s</div>' % esc(h['flag']) if h.get('flag') else ''
    alt = '<div class="alt">or %s</div>' % esc(h['alt']) if h.get('alt') else ''
    hzr = ' · '.join(esc(zs(z)) for z in hz[:4]) or 'none mapped'
    return '''<section class="pg"><header><div class="hn">%d</div><div class="hm"><b>PAR %d · %d YD</b><span>%s</span></div></header>%s
<div class="info"><div class="k">The play</div><div class="play">%s <span class="pc">%s%%</span></div>%s
<div class="k">Why</div><ul class="why">%s</ul>%s
<div class="k">In play from the tee (yd)</div><div class="hzl">%s</div></div>
<footer>Course-first plan · prototype · lime = the plan, numbers = yards to the green · red bar = 40–74 · Map © OpenStreetMap contributors</footer></section>''' % (
        n, h['par'], yards, esc(cname), ''.join(svg), esc(play), h['gir'], alt, reasons, flag, hzr)

cover = '''<section class="pg cover"><div class="kick">RC GREENLIGHT · POCKET CARDS · PROTOTYPE</div>
<h1>%s</h1><div class="sub">%s</div>
<div class="who"><b>Reid Korody</b><span>Course-first game plan</span></div>
<p>The course decides with the house rules and his own numbers: never leave 40–74; carry by 15 or lay back by 15 (his carries: Driver 290, 2W 275, 5W 260); a lay-back club must find more fairways than his driver (69%%); then his best greens band. Par 5s run the published go test.</p>
<p class="mute">%sMap © OpenStreetMap contributors, ODbL. Not sent to the player.</p>
<div class="tag">Every number ends with a choice</div></section>''' % (esc(cname).replace(' ', '<br>', 1), esc(tees), '' if full else 'Only hole lines and water are mapped here: no bunkers. ')
CSS += '''
.lv{font:700 9px "JetBrains Mono";fill:#FBF9F3;paint-order:stroke;stroke:#0E2018;stroke-width:2.5px}
.play{font:800 17px/1.15 Archivo;color:#0E2018;margin:1px 0 1px}.pc{font:700 12px "JetBrains Mono";color:#1E7048}
.alt{font-size:10.5px;color:#5F6E64;margin-bottom:2px}
.why{margin:1px 0 2px;padding-left:13px;font-size:9.6px;line-height:1.3;color:#22332B}.why li{margin:1px 0}
.fl{font-size:9.5px;font-weight:700;color:#A3352C;margin:1px 0 2px}
.hzl{font:500 9px/1.35 "JetBrains Mono";color:#5F6E64}
'''
doc = '<!doctype html><html><head><meta charset="utf-8"><title>%s pocket cards</title><style>%s</style></head><body>%s%s</body></html>' % (esc(cname), CSS, cover, ''.join(card(n) for n in range(1, 19)))
open(out_path, 'w').write(doc); print('ok', out_path)
