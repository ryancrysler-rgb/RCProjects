import sys, json, re, math, os, shutil
sys.path.insert(0, '/tmp/claude-0/s/393309832847/scratchpad/courses'); sys.argv = ['x', 'cp']
import tilepull as T
exec(open('coursepull.py').read().split('C = [', 1)[1].join(['C = [', '']).split('\nonly =')[0]) if False else None
src = open('coursepull.py').read(); C = eval(src[src.index('C = [') + 4:src.index(']\n', src.index('C = [')) + 1])
NOTE = {  # what we found, in plain words, where the map alone can't settle it
 'kingsmill-plantation': 'Holes 1–7 and 10–18 are on the map; holes 8 and 9 are not.',
 'pine-lakes': 'Jekyll Island’s courses are mapped as three routings in one outline; the map does not say which one is Pine Lakes.',
 'starmount': 'All 18 holes are on the map, but hole 18 has no par.',
 'savannah-harbor': 'Holes 14, 15 and 16 are not on the map.',
 'muthaiga': 'The hole lines are on the map without hole numbers or pars.',
 'doha': 'Only a 9-hole course is mapped near the venue.',
}
OUT = '/home/user/RCProjects/data/course-store-2026-12-15'; os.makedirs(OUT + '/courses', exist_ok=True)
cat = []
for key, label, rx, la, lo, grp in C:
    R = 0.022; fn = 'cp/raw-%s.json' % key
    rec = {'key': key, 'label': label, 'group': grp}
    if not os.path.exists(fn): rec.update(status='not pulled'); cat.append(rec); continue
    els = json.load(open(fn))['elements']
    if key == 'kingsmill-plantation': R = 0.05
    recs = T.process(els, (la - R, lo - R, la + R, lo + R))
    near = lambda r: math.hypot((r['lat'] - la) * 111, (r['lon'] - lo) * 111 * math.cos(math.radians(la)))
    pick = None
    if key == 'kingsmill-river': pick = next((r for r in recs if r['status'] == 'ready' and r['par'] == 71 and 'River' in (r['name'] or '')), None)
    elif key in NOTE: pick = None
    else:
        named = [r for r in recs if r['name'] and re.search(rx, r['name'], re.I) and r['status'] == 'ready']
        unnamed = [r for r in recs if r['status'] == 'ready' and not r['name'] and near(r) < 2.5]
        pick = (sorted(named, key=near) or sorted(unnamed, key=near) or [None])[0]
    if pick:
        cf = 'cp/c/%s.json' % pick['id']
        shutil.copy(cf, '%s/courses/%s.json' % (OUT, key))
        rec.update(status='ready', osm=pick['id'], osmName=pick['name'], par=pick['par'], yards=pick['yards'], bunkers=pick['bunkers'], water=pick['water'])
    else:
        rec.update(status='not mapped', why=NOTE.get(key, 'The course’s holes are not on the map.'))
    cat.append(rec)
json.dump(cat, open(OUT + '/catalog.json', 'w'), indent=1, ensure_ascii=False)
for r in cat: print(r['status'].ljust(10), r['label'], '|', r.get('par'), r.get('yards'), r.get('bunkers'), r.get('water'), r.get('osmName') or r.get('why', ''))
