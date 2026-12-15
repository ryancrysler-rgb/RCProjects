"""Per-hole map geometry for the yardage book: each hole in its own frame, in yards, tee at (0,0), green straight up.
Usage: python3 -I mapgeo.py <raw osm.json> <course id from tilepull.process, or ref:<name regex>> <s,w,n,e> <out.json>"""
import sys, json, math, re
sys.path.insert(0, '/tmp/claude-0/s/393309832847/scratchpad/courses'); A = sys.argv[1:]; sys.argv = ['x', 'cp']
import tilepull as T
raw, cid, box, out = A
S_, W_, N_, E_ = map(float, box.split(','))
els = json.load(open(raw))['elements']
# the same hole selection process() makes: rerun it with a hook that records the 18 hole ways of the chosen unit
picked = {}
orig_ipar = T.ipar
src = T.process
recs = T.process(els, (S_, W_, N_, E_))
rec = next((r for r in recs if r['id'] == cid), None)
if not rec or rec['status'] != 'ready': sys.exit('not ready: %s %s' % (cid, rec and rec['status']))
cy, cx = rec['lat'], rec['lon']
# rebuild the unit's holes exactly as process() does
holes = [e for e in els if e['type'] == 'way' and e.get('tags', {}).get('golf') == 'hole' and len(e.get('geometry') or []) >= 2]
def ll(p): return ((p['lon'] - cx) * math.cos(math.radians(cy)) * 111320 / T.YD, (p['lat'] - cy) * 110574 / T.YD)
course = json.load(open('/tmp/claude-0/s/393309832847/scratchpad/courses/cp/c/%s.json' % cid))['holes']
# match each numbered hole by ref + par + mapped length (unique within the unit)
byref = {}
for h in holes:
    r = T.iref(h['tags'])
    if r: byref.setdefault(r, []).append(h)
feats = []
for e in els:
    t = e.get('tags', {}); g = t.get('golf')
    k = {'bunker': 'bk', 'fairway': 'fw', 'green': 'gr', 'tee': 'te', 'water_hazard': 'wa', 'lateral_water_hazard': 'wa', 'rough': None}.get(g)
    if not k and t.get('natural') == 'water': k = 'wa'
    if not k: continue
    for gm in T.geoms(e):
        if len(gm) >= 3 and abs(gm[0]['lat'] - cy) < 0.03 and abs(gm[0]['lon'] - cx) < 0.04: feats.append((k, [ll(p) for p in gm]))
res = {'id': cid, 'holes': {}}
for n in range(1, 19):
    want = course[str(n)]
    cands = [h for h in byref.get(n, []) if T.ipar(h['tags']) == want['par'] and round(T.line_len([ll(p) for p in h['geometry']])) == want['yards']]
    if len(cands) != 1: sys.exit('hole %d: %d candidates' % (n, len(cands)))
    L = [ll(p) for p in cands[0]['geometry']]; Lm = T.line_len(L)
    a, b = L[0], L[-1]; ang = math.atan2(b[0] - a[0], b[1] - a[1]); ca, sa = math.cos(ang), math.sin(ang)
    rot = lambda q: (round((q[0] - a[0]) * ca - (q[1] - a[1]) * sa, 1), round((q[0] - a[0]) * sa + (q[1] - a[1]) * ca, 1))
    near = []
    for k, r in feats:
        if max(q[0] for q in r) < min(p[0] for p in L) - 120 or min(q[0] for q in r) > max(p[0] for p in L) + 120: continue
        if max(q[1] for q in r) < min(p[1] for p in L) - 120 or min(q[1] for q in r) > max(p[1] for p in L) + 120: continue
        ps = [T.project(L, q) for q in r]
        lo = min(x for x, _ in ps); hi = max(x for x, _ in ps); md = min(abs(o) for _, o in ps)
        if hi < -40 or lo > Lm + 40: continue
        if md > {'fw': 30, 'gr': 25, 'te': 25, 'bk': 45, 'wa': 60}[k]: continue
        step = max(1, len(r) // 60)
        near.append([k, [c for q in r[::step] for c in rot(q)]])
    res['holes'][str(n)] = {'Lm': round(Lm), 'line': [c for q in L for c in rot(q)], 'f': near}
json.dump(res, open(out, 'w'), separators=(',', ':'))
print('ok', cid, sum(len(v['f']) for v in res['holes'].values()), 'shapes')
