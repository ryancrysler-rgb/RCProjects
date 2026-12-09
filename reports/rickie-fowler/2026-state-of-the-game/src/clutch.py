# Cameron Smith 2026 — the Clutch Factor (Clutch Rating, Comeback Factor, bad shots) on his metre shot tables, with the SAME
# definitions as the 36-event tour study (clutch-rating/sample/count.py + xcb.py + four.py): a bad shot = a tee shot out of play
# (penalty, bunker or recovery lie on a par 4/5), an approach from 160 yd (146 m) in that misses the green, a short-game shot from
# 50 yd (46 m) in that misses the green, a miss from 6 ft and in, a three-putt. Thresholds are the study's yards; his metres are
# read back to yards (÷ 0.9144) only to bucket them against the tour odds, never printed. Usage: python3 clutch.py <csv dir> <out json>
import csv, json, os, re, sys, collections, statistics as S
D, OUT = sys.argv[1], sys.argv[2]
SAMPLE = '/home/user/rc-greenlight/research/season-2026/clutch-rating/sample/'
T = json.load(open('/tmp/claude-0/s/393309832847/scratchpad/cr/tests.json'))
def key(t): return (t['type'], t['lie'], t['band'], max(-1, min(t['left'], 3)))
G = collections.defaultdict(list); TY = collections.defaultdict(list)
for t in T: G[key(t)].append(t['cb']); TY[(t['type'], max(-1, min(t['left'], 3)))].append(t['cb'])
def odds(t):
    g = G.get(key(t), []); ty = TY.get((t['type'], max(-1, min(t['left'], 3))), [0.5]); k = 20
    return (sum(g) + k * S.mean(ty)) / (len(g) + k)
def dist(s):
    s = (s or '').strip()
    m = re.match(r'^([\d.]+) m$', s)
    if m: return float(m.group(1)) / 0.9144, False
    m = re.match(r'^([\d.]+) ft$', s)
    if m: return float(m.group(1)) / 3, True
    m = re.match(r'^([\d.]+) yds?$', s)
    if m: return float(m.group(1)), False
    return None, False
def band(lie, d):
    if d is None: return 'na'
    if lie == 'Green':
        f = d * 3
        for c in [3, 6, 10, 20, 40]:
            if f <= c: return 'g%d' % c
        return 'g40+'
    for c in [10, 20, 30, 50, 100, 150, 200]:
        if d <= c: return 'y%d' % c
    return 'y200+'
REC = ('Bunker', 'Other')
def lieclass(l):
    if l == 'Green': return 'Green'
    if 'Bunker' in l: return 'Bunker'
    if l in ('Fairway', 'Fringe'): return 'Fairway'
    if l == 'Rough': return 'Rough'
    return 'Recovery'
rounds = []
for f in sorted(os.listdir(D)):
    if not f.endswith('.csv'): continue
    rows = list(csv.DictReader(open(os.path.join(D, f))))
    holes = collections.OrderedDict()
    for r in rows: holes.setdefault(int(r['Hole']), []).append(r)
    rd = dict(file=f, clean=0, tests=0, cb=0, x=0.0, lost=0, birdies=0, bad=collections.Counter(), score=0)
    for hn, sh in holes.items():
        par = int(sh[0]['Par']); score = len(sh); rd['score'] += score; rel = score - par
        if rel < 0: rd['birdies'] += 1
        bad = []; first = None; putts = 0; used = 0
        for i, s in enumerate(sh):
            used += 1
            if s['Penalty'] == 'yes': continue
            nxt = sh[i + 1] if i + 1 < len(sh) else None; pen = nxt is not None and nxt['Penalty'] == 'yes'
            frm, to = s['Start Lie'], s['End Lie']; holed = to == 'In The Hole'
            start, _ = dist(s['Start Distance'])
            nreal = next((x for x in sh[i + 1:] if x['Penalty'] != 'yes'), None)
            rem = 0 if holed else (dist(nreal['Start Distance'])[0] if nreal else None)
            bt = None
            if frm == 'Green':
                putts += 1
                if start is not None and start * 3 <= 6.0 and not holed: bt = 'short putt'; bad.append('short putt')
            elif i == 0 and par >= 4:
                nl = nreal['Start Lie'] if nreal else None
                if pen or to in REC or nl in REC: bt = 'tee'; bad.append('tee out of play')
            elif start is not None and start <= 160 and not holed and to != 'Green':
                bt = 'approach' if start > 50 else 'short game'; bad.append('approach 160 in off green' if start > 50 else 'short game off green')
            if bt and first is None:
                lie = 'Penalty' if pen else lieclass(to)
                first = dict(type=bt, lie=lie, band=band('Green' if lie == 'Green' else lie, rem), left=par - used - (1 if pen else 0))
        if putts >= 3:
            bad.append('three-putt')
            if first is None: first = dict(type='three-putt', lie='Green', band='g3', left=-1)
        for b in set(bad): rd['bad'][b] += 1
        if not bad:
            if rel <= 0: rd['clean'] += 1
        else:
            rd['tests'] += 1; rd['x'] += odds(first); rd['cb'] += int(rel <= 0)
            if rel >= 2: rd['lost'] += 1
    rounds.append(rd)
n = len(rounds); m = lambda k: sum(r[k] for r in rounds) / n
xs = sum(r['x'] for r in rounds)
out = dict(rounds=n, cr=m('clean') + .75 * m('x') + (m('cb') - m('x')) - m('lost'), cf=round(100 * sum(r['cb'] for r in rounds) / xs) if xs else None,
           clean=m('clean'), tests=m('tests'), saved=sum(r['cb'] for r in rounds) / max(1, sum(r['tests'] for r in rounds)), lost=m('lost'), birdies=m('birdies'),
           bad={k: round(sum(r['bad'][k] for r in rounds) / n, 2) for k in ['tee out of play', 'approach 160 in off green', 'short game off green', 'short putt', 'three-putt']},
           perRound=[dict(file=r['file'], score=r['score'], x=round(r['x'], 4), tests=r['tests'], clean=r['clean'], cb=r['cb'], lost=r['lost']) for r in rounds])
# the tour lines and his place among the 31 players with 12+ rounds (four.json)
F4 = json.load(open(SAMPLE + 'four.json')); pl = F4['pl']
out['rankCr'] = 1 + sum(1 for p in pl if p['cr'] > out['cr']); out['rankCf'] = 1 + sum(1 for p in pl if p['cf'] > (out['cf'] or 0)); out['players'] = len(pl) + 1
json.dump(out, open(OUT, 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'perRound'}, indent=1))
# Strokes Above The Cut, the study's formula (four.py): against the players who finished 50th or worse (the cut-line player)
rep = F4['rep']; VT, VC, VL = 0.634, 1.27, 1.18
cbx = (sum(r['cb'] for r in rounds) - xs) / n
parts = dict(fewerBad=(rep['tests'] - out['tests']) * VT, comebacks=(cbx - rep['cbx']) * VC, fewerLost=(rep['lost'] - out['lost']) * VL, birdies=out['birdies'] - rep['bird'])
out['sac'] = sum(parts.values()); out['sacParts'] = parts; out['rankSac'] = 1 + sum(1 for p in pl if p['sac'] > out['sac'])
json.dump(out, open(OUT, 'w'), indent=1); print('sac', round(out['sac'], 2), {k: round(v, 2) for k, v in parts.items()}, 'rank', out['rankSac'])
