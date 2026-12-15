import sys, json, csv, io
sys.path.insert(0, '.'); from gk import call
rows = list(csv.DictReader(io.StringIO(open(sys.argv[1]).read())))
by = {}
for r in rows: by.setdefault(int(r['Hole']), []).append(r)
yd = lambda s: float(s.split()[0])
out = []
for n in range(int(sys.argv[2]) if len(sys.argv) > 2 else 1, 19):
    s = by[n]; t1 = s[0]; nxt = s[1] if len(s) > 1 else None
    h = call('get_hole', courseId='83', hole=n, tee='Championship Tees', gender='M')['data']
    tee = h['tee']; a = dict(courseId='83', hole=n, latitude=tee['latitude'], longitude=tee['longitude'])
    d = yd(t1['Shot Distance'])
    lay = call('get_layup', shotYards=d, **a); ld = lay.get('data') or {}
    land = ld.get('landing'); left = ld.get('remainingToGreenCenterYards')
    zone = None
    if land:
        lg = call('locate_golfer', courseId='83', latitude=land['latitude'], longitude=land['longitude']).get('data') or {}
        zone = lg.get('lie') or lg.get('lieZone') or lg.get('zone')
        if zone is None: zone = {k: v for k, v in lg.items() if k not in ('terms', 'license', 'notice', 'attribution', 'licenseUrl')}
    hz = call('get_hazard_distances', **a).get('data', {}).get('hazards', [])
    margin = ['%s %s %d-%d' % (x['kind'], x['side'], x['reachYards'], x['carryYards']) for x in hz
              if x['reachYards'] - 15 < d < x['carryYards'] + 15]
    near = ['%s' % x.get('kind') for x in ld.get('hazardsNearLanding', [])]
    out.append(dict(hole=n, par=int(t1['Par']), card=int(t1['Distance']), gk=h['yards'], club=t1['Club'], shot=d,
                    lie=t1['End Lie'], gk_zone=zone, gk_left=left, next=yd(nxt['Shot Distance']) if nxt else None,
                    near=near, margin=margin, score=int(t1['Score'])))
    o = out[-1]
    print('H%-2d p%d %3d/%3d %-6s %3d -> rec %-9s | map: %-16s left %4s vs next %5s | near %s | 15-yd margin %s' % (
        n, o['par'], o['card'], o['gk'], o['club'][:6], d, o['lie'], str(o['gk_zone'])[:16], o['gk_left'], o['next'], near or '-', margin or 'clear'))
print('balance', call('get_balance')['data']['balanceUsd'])
