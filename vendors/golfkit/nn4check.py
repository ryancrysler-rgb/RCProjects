"""Non-negotiable 4 (carry by 15, or lay back by 15) for each tee shot of a shot file, against GolfKit's
mapped hazards. The mapped hazard reach/carry is moved by the day's tee shift (card yards - mapped yards).
Usage: python3 -I nn4check.py <shots.csv> <courseId> <tee name>
Prints to the screen only: GolfKit's terms forbid storing its numbers."""
import sys, csv
from gk import call
path, cid, tee_name = sys.argv[1], sys.argv[2], sys.argv[3]
first = {}
for r in csv.DictReader(open(path)):
    first.setdefault(int(r['Hole']), r)
for n in sorted(first):
    t = first[n]; d = float(t['Shot Distance'].split()[0])
    h = call('get_hole', courseId=cid, hole=n, tee=tee_name, gender='M')['data']
    shift = int(t['Distance']) - h['yards']
    tee = h['tee']
    hz = call('get_hazard_distances', courseId=cid, hole=n, latitude=tee['latitude'],
              longitude=tee['longitude']).get('data', {}).get('hazards', [])
    res = []
    for x in hz:
        r0, c0 = x['reachYards'] + shift, x['carryYards'] + shift
        if r0 - 15 < d < c0 + 15:
            how = 'IN IT' if r0 <= d <= c0 else ('short by %d' % (r0 - d) if d < r0 else 'past by %d' % (d - c0))
            res.append('%s %s %d-%d (%s)' % (x['kind'], x['side'], r0, c0, how))
    print('H%-2d %-12s %3d shift %+3d rec %-9s | %s' % (n, t['Club'][:12], d, shift, t['End Lie'], '; '.join(res) or 'clear'))
