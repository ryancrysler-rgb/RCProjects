"""Course facts for the planner, measured by us from OpenStreetMap (ODbL).
Per hole, along the hole line from the day's tee (card yards back from the green end):
  hazards in play = bunker/water inside the line ('C') or within 20 yd of it ('L'/'R'), each as a reach–carry range.
Usage: python3 -I geo.py <osm.json> <card.json {"1":[par,yards],...}> <lat0> <lon0> <box s,n,w,e|-> <out.json>"""
import sys, json, math
osm_path, card_path, lat0, lon0, box, out = sys.argv[1:7]
src = open('/tmp/claude-0/s/393309832847/scratchpad/yb/build.py').read().split('# ---- shots')[0]
src = src.replace("LAT0, LON0 = 35.988, -79.71", "LAT0, LON0 = %s, %s" % (lat0, lon0))
els = json.load(open(osm_path))['elements']
if box != '-':
    s, n, w, e = map(float, box.split(','))
    def cen(x):
        g = x.get('geometry') or []
        return (sum(p['lat'] for p in g) / len(g), sum(p['lon'] for p in g) / len(g)) if g else (0, 0)
    els = [x for x in els if not (x.get('tags', {}).get('golf') == 'hole' and not (s < cen(x)[0] < n and w < cen(x)[1] < e))]
tmp = out + '.osm.json'; json.dump({'elements': els}, open(tmp, 'w'))
sys.argv = ['x', tmp, '-', '-']
exec(src)
card = json.load(open(card_path))

def inside(pt, r):
    x, y, c = pt[0], pt[1], False
    for i in range(len(r)):
        (x1, y1), (x2, y2) = r[i - 1], r[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c

res = {'holes': {}}
for n in range(1, 19):
    par, yards = card[str(n)]
    L = holes[n]['line']; Lm = line_len(L); t0 = Lm - yards
    samples = [(d, point_at(L, d)) for d in range(int(t0), int(Lm) + 1, 2)]
    hz = []
    for k, r in feats:
        if k not in ('bk', 'wa'): continue
        ps = [project(L, q) for q in r]
        if max(a for a, _ in ps) < t0 or min(a for a, _ in ps) > Lm + 20 or min(abs(o) for _, o in ps) > 45: continue
        hit = {'C': [], 'L': [], 'R': []}
        for d, q in samples:
            q2 = point_at(L, d + 2); ux, uy = q2[0] - q[0], q2[1] - q[1]; m = math.hypot(ux, uy); ux, uy = ux / m, uy / m
            if inside(q, r): hit['C'].append(d); continue
            for o in range(4, 21, 2):
                if inside((q[0] + uy * o, q[1] - ux * o), r): hit['R'].append(d); break
                if inside((q[0] - uy * o, q[1] + ux * o), r): hit['L'].append(d); break
        for side, ds in hit.items():
            if not ds: continue
            run = [ds[0]]
            for d in ds[1:] + [None]:
                if d is not None and d - run[-1] <= 6: run.append(d); continue
                a0, a1 = round(run[0] - t0), round(run[-1] - t0)
                if a1 >= 30: hz.append({'kind': {'bk': 'bunker', 'wa': 'water'}[k], 'side': side, 'reach': max(0, a0), 'carry': min(yards + 10, a1)})
                if d is not None: run = [d]
    hz.sort(key=lambda h: h['reach'])
    res['holes'][n] = {'par': par, 'yards': yards, 'mappedYards': round(Lm), 'hazards': hz,
                       'mapped': sorted({k for k, _ in feats})}
json.dump(res, open(out, 'w'), indent=1)
print(out, [(n, len(h['hazards'])) for n, h in res['holes'].items()])
