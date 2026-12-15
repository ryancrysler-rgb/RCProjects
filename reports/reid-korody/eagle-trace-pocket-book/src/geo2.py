"""Eagle Trace, every source: OSM hole lines + water (ODbL), bunkers traced from USDA NAIP 2023 (public domain),
the course edge = OSM golf_course boundary (houses beyond it: out of bounds), elevation = USGS 3DEP 1 m (public domain).
Per hole along the line from the day's tee (card yards back from the green end):
  hazards in play: bunker / water / course edge inside the line ('C') or within 20 yd of it ('L'/'R'), as reach–carry ranges;
  elevation every 10 yd (feet)."""
import sys, json, math, numpy as np
src = open('/tmp/claude-0/s/393309832847/scratchpad/yb/build.py').read().split('# ---- shots')[0]
src = src.replace("LAT0, LON0 = 35.988, -79.71", "LAT0, LON0 = 26.251, -80.288")
s_, n_, w_, e_ = 26.2440, 26.2580, -80.2945, -80.2810
els = json.load(open('et-all.json'))['elements']
def cen(x):
    g = x.get('geometry') or []; return (sum(p['lat'] for p in g) / len(g), sum(p['lon'] for p in g) / len(g)) if g else (0, 0)
els = [x for x in els if not (x.get('tags', {}).get('golf') == 'hole' and not (s_ < cen(x)[0] < n_ and w_ < cen(x)[1] < e_))]
json.dump({'elements': els}, open('_els.json', 'w'))
sys.argv = ['x', '_els.json', '-', '-']; exec(src)
card = json.load(open('/tmp/claude-0/s/393309832847/scratchpad/proto/card-et.json'))
edge = [xy(p) for p in json.load(open('course-edge.json'))['geometry']]
dem = np.load('dem.npy'); DW, DE, DS, DN = -80.2950, -80.2805, 26.2435, 26.2585
def ll(p): return (LAT0 + p[1] * YD / 110574, LON0 + p[0] * YD / (math.cos(math.radians(LAT0)) * 111320))
def elev_ft(p):
    la, lo = ll(p); r = (DN - la) / (DN - DS) * (dem.shape[0] - 1); c = (lo - DW) / (DE - DW) * (dem.shape[1] - 1)
    r0, c0 = int(r), int(c); fr, fc = r - r0, c - c0
    v = dem[r0, c0] * (1 - fr) * (1 - fc) + dem[r0 + 1, c0] * fr * (1 - fc) + dem[r0, c0 + 1] * (1 - fr) * fc + dem[r0 + 1, c0 + 1] * fr * fc
    return float(v) / 0.3048
def inside(pt, r):
    x, y, c = pt[0], pt[1], False
    for i in range(len(r)):
        (x1, y1), (x2, y2) = r[i - 1], r[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
WATER = [r for k, r in feats if k == 'wa']
def wet(p): return any(inside(p, r) for r in WATER)
res = {'holes': {}, 'sources': {'osm': 'hole lines, water, course edge: OpenStreetMap, pulled 2026-12-15 (ODbL)',
       'naip': 'bunkers traced from USDA NAIP aerial, 13 Feb 2023 (public domain)', 'dem': 'USGS 3DEP 1 m elevation (public domain)'}}
for n in range(1, 19):
    par, yards = card[str(n)]
    L = holes[n]['line']; Lm = line_len(L); t0 = Lm - yards
    samples = [(d, point_at(L, d)) for d in range(int(t0), int(Lm) + 1, 2)]
    hz = []
    def runs(ds, kind, side):
        if not ds: return
        run = [ds[0]]
        for d in ds[1:] + [None]:
            if d is not None and d - run[-1] <= 6: run.append(d); continue
            a0, a1 = round(run[0] - t0), round(run[-1] - t0)
            if a1 >= 30: hz.append({'kind': kind, 'side': side, 'reach': max(0, a0), 'carry': min(yards + 10, a1)})
            if d is not None: run = [d]
    for k, r in feats + [('ob', edge)]:
        if k not in ('bk', 'wa', 'ob'): continue
        if k != 'ob':
            ps = [project(L, q) for q in r]
            if max(a for a, _ in ps) < t0 or min(a for a, _ in ps) > Lm + 20 or min(abs(o) for _, o in ps) > 45: continue
        hit = {'C': [], 'L': [], 'R': []}
        for d, q in samples:
            q2 = point_at(L, d + 2); ux, uy = q2[0] - q[0], q2[1] - q[1]; m = math.hypot(ux, uy); ux, uy = ux / m, uy / m
            isin = inside(q, r)
            if (isin if k != 'ob' else (not isin and not wet(q))): hit['C'].append(d); continue
            for o in range(4, 21, 2):
                rp, lp = (q[0] + uy * o, q[1] - ux * o), (q[0] - uy * o, q[1] + ux * o)
                if k == 'ob':
                    if not inside(rp, r) and not wet(rp): hit['R'].append(d); break
                    if not inside(lp, r) and not wet(lp): hit['L'].append(d); break
                else:
                    if inside(rp, r): hit['R'].append(d); break
                    if inside(lp, r): hit['L'].append(d); break
        for side, ds in hit.items(): runs(ds, {'bk': 'bunker', 'wa': 'water', 'ob': 'course edge'}[k], side)
    # merge overlapping same kind+side
    hz.sort(key=lambda h: (h['kind'], h['side'], h['reach'])); mg = []
    for h in hz:
        if mg and mg[-1]['kind'] == h['kind'] and mg[-1]['side'] == h['side'] and h['reach'] <= mg[-1]['carry'] + 4:
            mg[-1]['carry'] = max(mg[-1]['carry'], h['carry'])
        else: mg.append(dict(h))
    mg.sort(key=lambda h: h['reach'])
    prof = [(dd, round(elev_ft(point_at(L, t0 + dd)), 1)) for dd in range(0, yards + 1, 10)] + [(yards, round(elev_ft(point_at(L, Lm)), 1))]
    res['holes'][n] = {'par': par, 'yards': yards, 'mappedYards': round(Lm), 'hazards': mg, 'elev': prof,
                       'tee': ll(point_at(L, t0)), 'green': ll(point_at(L, Lm)), 'line': [ll(p) for p in L]}
json.dump(res, open('et2.json', 'w'), indent=1)
for n, h in res['holes'].items():
    print(n, h['par'], h['yards'], 'tee %.1f green %.1f ft' % (h['elev'][0][1], h['elev'][-1][1]), [(z['kind'][:2], z['side'], z['reach'], z['carry']) for z in h['hazards']])
