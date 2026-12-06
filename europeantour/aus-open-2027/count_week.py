"""What Winners Do · Melbourne: the winner's 72 holes from the official cards, in playing order (tee-time feed),
against the players who made the cut (that round's hole averages). Card-measurable house rules only."""
import json, sys
D = sys.argv[1]
PAR = [4,3,4,4,4,4,4,5,4, 5,3,4,4,4,4,4,3,4]
lb = json.load(open(D+'/leaderboard.json')); cards = json.load(open(D+'/scorecards.json')); tt = json.load(open(D+'/teetimes.json'))
W = lb['Players'][0]['PlayerId']
def holes(pid, r):
    c = cards.get(str(pid)) or {}
    for R in c.get('Rounds', []):
        if R['RoundNo'] == r:
            h = {x['HoleNo']: x['Strokes'] for x in R['Holes'] if x.get('Strokes')}
            return [h.get(i) for i in range(1,19)] if len(h) == 18 else None
    return None
made = [p['PlayerId'] for p in lb['Players'] if all(holes(p['PlayerId'], r) for r in (1,2,3,4))]
tee = {}
for r, d in tt.items():
    for c in d['Courses']:
        for m in c['Matches']:
            for x in m['Players']: tee[(x['PlayerId'], int(r))] = int(m['Tee'])
def order(pid, r):
    t = tee.get((pid, r), 1)
    return list(range(9,18)) + list(range(0,9)) if t == 10 else list(range(18))
avg = {r: [sum(holes(p,r)[i] for p in made)/len(made) for i in range(18)] for r in (1,2,3,4)}
def week(pid):
    o = dict(dbl=0, bog=0, after=0, after_ok=0, won=0, lost=0, strokes=0.0, st=0, st_ok=0, birdies=0, missing_tee=0)
    for r in (1,2,3,4):
        s = holes(pid, r); seq = order(pid, r)
        if (pid, r) not in tee: o['missing_tee'] += 1
        for k, i in enumerate(seq):
            d = s[i] - PAR[i]
            if d >= 2: o['dbl'] += 1
            if d >= 1: o['bog'] += 1
            if d <= -1: o['birdies'] += 1
            if k > 0 and s[seq[k-1]] - PAR[seq[k-1]] >= 1:
                o['after'] += 1; o['after_ok'] += (d <= 0)
            a = avg[r][i]
            if s[i] < a: o['won'] += 1
            elif s[i] > a: o['lost'] += 1
            o['strokes'] += a - s[i]
        for j in range(3):
            o['st'] += 1; o['st_ok'] += sum(s[i]-PAR[i] for i in seq[6*j:6*j+6]) <= 0
    return o
w = week(W); F = [week(p) for p in made]
n = len(F); mean = lambda k: sum(f[k] for f in F)/n
print('winner', W, json.dumps(w))
print('made cut', n, 'field means:', {k: round(mean(k),2) for k in ('dbl','bog','won','lost','strokes','st_ok','birdies')})
print('field reset %', round(100*sum(f['after_ok'] for f in F)/sum(f['after'] for f in F),1),
      '| no doubles:', sum(1 for f in F if f['dbl']==0), 'of', n)
print('winner rounds', [sum(holes(W,r)) for r in (1,2,3,4)], 'tees', [tee.get((W,r)) for r in (1,2,3,4)])
for r in (1,2,3,4):
    s = holes(W,r); seq = order(W,r)
    print('R%d'%r, ' '.join('%d:%+d'%(i+1, s[i]-PAR[i]) for i in seq if s[i]!=PAR[i]),
          '| stretches', [sum(s[i]-PAR[i] for i in seq[6*j:6*j+6]) for j in range(3)])
