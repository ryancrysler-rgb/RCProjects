"""Elite Gameplan Generator course catalog: every US golf course on OpenStreetMap (ODbL), pulled tile by tile.
Per course: name, centre, holes mapped, status (ready = holes 1–18 each once with a par), and for a ready course the
planner's course file (par, yards = the mapped hole line, hazards in play as reach–carry, measured as geo.py does).
Usage: python3 -I tilepull.py <outdir> [s,w,n,e,step]   (default: the lower 48 in 2° tiles; failed tiles split to 0.5°)"""
import json, math, os, sys, time, urllib.request, urllib.parse, threading, queue
URL = 'https://maps.mail.ru/osm/tools/overpass/api/interpreter'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
YD = 0.9144
def fetch(s, w, n, e):
    bb = '%s,%s,%s,%s' % (s, w, n, e)
    q = ('[out:json][timeout:120];(way["leisure"="golf_course"](%s);relation["leisure"="golf_course"](%s);way["golf"](%s);'
         'relation["golf"](%s);way["natural"="water"](%s););out geom;') % (bb, bb, bb, bb, bb)
    d = urllib.parse.urlencode({'data': q}).encode()
    raw = urllib.request.urlopen(URL, d, timeout=200).read()
    j = json.loads(raw)
    if j.get('remark') and 'error' in j['remark'].lower(): raise RuntimeError(j['remark'][:120])
    return j['elements']

def geoms(e):
    if e['type'] == 'way': return [e.get('geometry') or []]
    return [m['geometry'] for m in e.get('members', []) if m.get('geometry') and m.get('role', 'outer') in ('outer', '')]
def cen(pts): return (sum(p['lat'] for p in pts) / len(pts), sum(p['lon'] for p in pts) / len(pts))
def inside(pt, r):
    x, y, c = pt[0], pt[1], False
    for i in range(len(r)):
        (x1, y1), (x2, y2) = r[i - 1], r[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def seglen(a, b): return math.hypot(b[0] - a[0], b[1] - a[1])
def line_len(L): return sum(seglen(L[i], L[i + 1]) for i in range(len(L) - 1))
def point_at(L, d):
    if d <= 0:
        a, b = L[0], L[1]; s = seglen(a, b); return (a[0] + (b[0] - a[0]) * d / s, a[1] + (b[1] - a[1]) * d / s)
    for i in range(len(L) - 1):
        s = seglen(L[i], L[i + 1])
        if d <= s or i == len(L) - 2:
            a, b = L[i], L[i + 1]; return (a[0] + (b[0] - a[0]) * d / s, a[1] + (b[1] - a[1]) * d / s)
        d -= s
def project(L, p):
    best, run = None, 0.0
    for i in range(len(L) - 1):
        a, b = L[i], L[i + 1]; s = seglen(a, b)
        if s == 0: continue
        ux, uy = (b[0] - a[0]) / s, (b[1] - a[1]) / s
        tt = (p[0] - a[0]) * ux + (p[1] - a[1]) * uy; tc = max(0, min(s, tt))
        if i == 0 and tt < 0: tc = tt
        if i == len(L) - 2 and tt > s: tc = tt
        q = (a[0] + ux * tc, a[1] + uy * tc); off = (p[0] - a[0]) * uy - (p[1] - a[1]) * ux
        dist = math.hypot(p[0] - q[0], p[1] - q[1])
        if best is None or dist < best[0]: best = (dist, run + tc, math.copysign(dist, off))
        run += s
    return best[1], best[2]
def iref(t):
    try: return int(str(t.get('ref', '')).strip())
    except: return None
def ipar(t):
    try: v = int(str(t.get('par', '')).strip()); return v if 3 <= v <= 6 else None
    except: return None

def chains(hs):
    """Courses sharing one outline: follow each routing from hole 1, the next hole the one whose tee is nearest the last
    green (within 450 m). Returns the complete 1–18 loops, each hole used once."""
    by = {}
    for h in hs:
        r = iref(h['tags'])
        if r and 1 <= r <= 18: by.setdefault(r, []).append(h)
    def d(a, b): return ((a['lat'] - b['lat']) * 111000) ** 2 + ((a['lon'] - b['lon']) * 111000 * math.cos(math.radians(a['lat']))) ** 2
    used, loops = set(), []
    for start in by.get(1, []):
        L = [start]; ok = True
        for n in range(2, 19):
            cand = [h for h in by.get(n, []) if id(h) not in used and h not in L]
            if not cand: ok = False; break
            nx = min(cand, key=lambda h: d(L[-1]['geometry'][-1], h['geometry'][0]))
            if d(L[-1]['geometry'][-1], nx['geometry'][0]) > 450 ** 2: ok = False; break
            L.append(nx)
        if ok:
            loops.append(L); used.update(id(h) for h in L)
    return loops

def hazards(L, yards, feats):
    """geo.py's measure, tee = the start of the mapped line (yards = its length)."""
    t0 = 0; Lm = line_len(L); hz = []
    samples = [(d, point_at(L, d)) for d in range(0, int(Lm) + 1, 2)]
    xs = [p[0] for p in L]; ys = [p[1] for p in L]
    for k, r in feats:
        if max(q[0] for q in r) < min(xs) - 60 or min(q[0] for q in r) > max(xs) + 60 or max(q[1] for q in r) < min(ys) - 60 or min(q[1] for q in r) > max(ys) + 60: continue
        ps = [project(L, q) for q in r]
        if max(a for a, _ in ps) < t0 or min(a for a, _ in ps) > Lm + 20 or min(abs(o) for _, o in ps) > 45: continue
        hit = {'C': [], 'L': [], 'R': []}
        for d, q in samples:
            q2 = point_at(L, d + 2); ux, uy = q2[0] - q[0], q2[1] - q[1]; m = math.hypot(ux, uy) or 1; ux, uy = ux / m, uy / m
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
    return hz

def process(els, tile):
    S, W, N, E = tile
    courses = [e for e in els if e.get('tags', {}).get('leisure') == 'golf_course']
    seen = set(); out = []
    rest = [e for e in els if e.get('tags', {}).get('leisure') != 'golf_course']
    holes = [e for e in rest if e['type'] == 'way' and e.get('tags', {}).get('golf') == 'hole' and len(e.get('geometry') or []) >= 2]
    feats_ll = []
    for e in rest:
        t = e.get('tags', {}); g = t.get('golf')
        k = 'bk' if g == 'bunker' else 'wa' if (g in ('water_hazard', 'lateral_water_hazard') or t.get('natural') == 'water') else None
        if k:
            for gm in geoms(e):
                if len(gm) >= 3: feats_ll.append((k, gm))
    hc = [(h, cen(h['geometry'])) for h in holes]
    polys = []
    for c in courses:
        rs = [g for g in geoms(c) if len(g) >= 3]
        if not rs: continue
        allp = [p for g in rs for p in g]; cy, cx = cen(allp)
        polys.append((c, rs, cy, cx))
    owner = {}
    for h, (hy, hx) in hc:
        best = None
        for c, rs, cy, cx in polys:
            if any(inside((hx, hy), [(p['lon'], p['lat']) for p in g]) for g in rs):
                a = sum(abs(sum(g[i]['lon'] * g[i - 1]['lat'] - g[i - 1]['lon'] * g[i]['lat'] for i in range(len(g)))) for g in rs)
                if best is None or a < best[0]: best = (a, c['type'][0] + str(c['id']))
        if not best and polys:
            dmin = None
            for c, rs, cy, cx in polys:
                for g in rs:
                    for p in g[::max(1, len(g) // 200)]:
                        dd = ((p['lat'] - hy) * 111000) ** 2 + ((p['lon'] - hx) * 111000 * math.cos(math.radians(hy))) ** 2
                        if dmin is None or dd < dmin[0]: dmin = (dd, c['type'][0] + str(c['id']))
            if dmin and dmin[0] < 350 ** 2: best = (0, dmin[1])
        if best: owner.setdefault(best[1], []).append(h)
        else: owner.setdefault('orphan', []).append(h)
    if owner.get('orphan'):
        pts = [p for h in owner['orphan'] for p in h['geometry']]; oy, ox = cen(pts)
        polys.append(({'type': 'orphan', 'id': '-%.4f_%.4f' % (oy, ox), 'tags': {}}, [], oy, ox))
        owner['o-%.4f_%.4f' % (oy, ox)] = owner.pop('orphan')
    units = []
    for c, rs, cy, cx in polys:
        cid = c['type'][0] + str(c['id'])
        hs = owner.get(cid, [])
        loops = chains(hs) if any(len([h for h in hs if iref(h['tags']) == n]) > 1 for n in range(1, 19)) else None
        if loops:
            for i, L in enumerate(loops):
                ly, lx = cen([p for h in L for p in h['geometry']])
                units.append((dict(c, tags=dict(c.get('tags', {}), name=(c.get('tags', {}).get('name') or 'Unnamed') + ' (routing %d)' % (i + 1))), rs, ly, lx, cid + '#%d' % (i + 1), L))
        else: units.append((c, rs, cy, cx, cid, hs))
    for c, rs, cy, cx, cid, hs in units:
        if not (S <= cy < N and W <= cx < E): continue      # each course once: the tile that holds its centre
        t = c.get('tags', {})
        refs = {}
        for h in hs:
            r = iref(h['tags'])
            if r: refs.setdefault(r, []).append(h)
        one = all(len(refs.get(n, [])) == 1 for n in range(1, 19))
        pars = one and all(ipar(refs[n][0]['tags']) for n in range(1, 19))
        dup = any(len(v) > 1 for v in refs.values())
        status = 'ready' if one and pars else 'two courses in one outline' if dup else 'no pars' if one else ('%d holes mapped' % len(hs) if hs else 'not mapped')
        rec = {'id': cid, 'name': t.get('name') or t.get('official_name'), 'state': t.get('addr:state'), 'city': t.get('addr:city'),
               'lat': round(cy, 4), 'lon': round(cx, 4), 'holes': len(hs), 'status': status,
               'access': t.get('access'), 'bunkers': 0, 'water': 0}
        if status == 'ready':
            LAT0, LON0 = cy, cx
            xy = lambda p: ((p['lon'] - LON0) * math.cos(math.radians(LAT0)) * 111320 / YD, (p['lat'] - LAT0) * 110574 / YD)
            feats = [(k, [xy(p) for p in g]) for k, g in feats_ll if abs(g[0]['lat'] - cy) < 0.03 and abs(g[0]['lon'] - cx) < 0.04]
            rec['bunkers'] = sum(1 for k, _ in feats if k == 'bk'); rec['water'] = sum(1 for k, _ in feats if k == 'wa')
            course = {'holes': {}}; bad = False
            for n in range(1, 19):
                h = refs[n][0]; L = [xy(p) for p in h['geometry']]; yards = round(line_len(L))
                if not 60 <= yards <= 720: bad = True; break
                course['holes'][str(n)] = {'par': ipar(h['tags']), 'yards': yards, 'mappedYards': yards, 'hazards': hazards(L, yards, feats), 'mapped': sorted({k for k, _ in feats})}
            if bad: rec['status'] = 'hole lines need checking'
            else:
                rec['par'] = sum(v['par'] for v in course['holes'].values()); rec['yards'] = sum(v['yards'] for v in course['holes'].values())
                os.makedirs(OUT + '/c', exist_ok=True); json.dump(course, open('%s/c/%s.json' % (OUT, cid), 'w'), separators=(',', ':'))
        out.append(rec)
    return out

def run(tile, depth=0):
    key = '%g_%g_%g_%g' % tile; fn = '%s/t_%s.json' % (OUT, key)
    if os.path.exists(fn): return
    for i in range(3):
        try:
            els = fetch(*tile); break
        except Exception as ex:
            err = ex; time.sleep(10 + 10 * i)
    else:
        if tile[2] - tile[0] > 0.5:
            s, w, n, e = tile; ms, mw = (s + n) / 2, (w + e) / 2
            for t in [(s, w, ms, mw), (s, mw, ms, e), (ms, w, n, mw), (ms, mw, n, e)]: run(t, depth + 1)
            return
        print('FAILED', key, err, flush=True); return
    recs = process(els, tile)
    json.dump(recs, open(fn, 'w'), separators=(',', ':'))
    print(key, len(recs), 'courses', sum(1 for r in recs if r['status'] == 'ready'), 'ready', flush=True)

if __name__ == '__main__':
    if len(sys.argv) > 2: s, w, n, e, st = map(float, sys.argv[2].split(','))
    else: s, w, n, e, st = 24, -125, 50, -66, 2
    tiles = []
    y = s
    while y < n:
        x = w
        while x < e: tiles.append((y, x, min(y + st, n), min(x + st, e))); x += st
        y += st
    fl = lambda t: abs((t[0] + t[2]) / 2 - 28) + abs((t[1] + t[3]) / 2 + 81.5) / 2
    tiles.sort(key=fl)                     # Florida first
    qq = queue.Queue(); [qq.put(t) for t in tiles]
    def worker():
        while True:
            try: t = qq.get_nowait()
            except queue.Empty: return
            try: run(t)
            except Exception as ex: print('ERR', t, ex, flush=True)
    th = [threading.Thread(target=worker) for _ in range(2)]; [x.start() for x in th]; [x.join() for x in th]
    print('DONE', flush=True)
