"""Eagle Trace pocket book data: every hole's three plans, hazards (from the card tee), landing points, his numbers."""
import json, math, re
D = '/tmp/claude-0/s/393309832847/scratchpad/'
src = open(D + 'pb/geo2.py').read().split("res = {'holes'")[0]
import os; os.chdir(D + 'pb'); exec(src)
G = json.load(open('et2.json'))['holes']
CF = {h['n']: h for h in json.load(open('plan3.json'))['holes']}
P = json.load(open(D + 'ybet/plan.json')); SENT = {h['n']: h for h in P['holes'] + P['holesIn']}
HIS = {1:('3W','140'),2:('Dr','140'),3:('7i','green'),4:('5W','125'),5:('3W','100'),6:('Dr','75'),
 7:(None,'green'),8:('5W','100'),9:('Dr','165'),10:('Dr','go'),11:('5i','green'),12:('5i','160'),
 13:('Dr','160'),14:('4i','155'),15:('Dr','80'),16:('Dr','120'),17:(None,'green'),18:('Dr','175')}
HISNOTE = {4:'270 to first trap on right', 5:'3W 265, 3-shot', 6:'265 carry on trap', 8:'3-shot; Dr if need birdie',
 10:'go in 2', 12:'5i (200 shot)', 13:'Dr 290', 14:'4i (220)', 15:'go ≤235 (lists par 4)', 16:'Dr 290', 1:'3W 260', 4.5:''}
LAD = [(0,39,'under 40',78),(40,74,'40–74',89),(75,100,'75–100',100),(101,120,'101–120',86),(121,140,'121–140',69),
 (141,160,'141–160',60),(161,180,'161–180',53),(181,200,'181–200',58),(201,220,'201–220',31),(221,9999,'220+',50)]
CNT = {'40–74':(7,9,9),'75–100':(11,14,28),'101–120':(27,30,15),'121–140':(31,41,17),'141–160':(34,52,22),
 '161–180':(24,50,28),'181–200':(14,27,18),'201–220':(2,6,10),'220+':(2,5,31)}
def band(y): return next(b for b in LAD if b[0] <= y <= b[1])
AB = {'Driver':'Dr','6 Iron':'6i','4 Iron':'4i','5 Iron':'5i','7 Iron':'7i','8 Iron':'8i','9 Iron':'9i'}
ab = lambda c: AB.get(c, c)
TOT = {'Dr':290,'2W':275,'3W':260,'5W':260,'4i':201,'5i':193,'6i':187,'7i':174,'8i':164,'9i':146,'PW':136}
irons = [('4i',201),('5i',193),('6i',187),('7i',174),('8i',164),('9i',146),('PW',136)]
out = {}
for n in range(1, 19):
    g = G[str(n)]; cf = CF[n]; s = SENT[n]; par, yds = g['par'], g['yards']
    L = holes[n]['line']; Lm = line_len(L); t0 = Lm - yds
    pl = round((g['elev'][-1][1] - (g['elev'][0][1] if par == 3 else min(g['elev'], key=lambda t: abs(t[0] - (cf['tee']['T'] if cf.get('tee') else 0)))[1])) / 3)
    H = {'n': n, 'par': par, 'yards': yds, 'playsLike': pl, 'elevFt': cf['elevFt']}
    # his plan
    hc, hl = HIS[n]
    HT = {5: 265, 8: 250, 12: 200, 13: 290, 16: 290, 4: 250, 14: 220, 1: 260}
    if hl == 'green': H['his'] = {'txt': hc or '—', 'gir': band(yds)[3], 'land': None}
    elif hl == 'go': H['his'] = {'txt': 'Dr → go %d' % (yds - 290), 'gir': band(yds - 290)[3], 'land': 290}
    elif par == 5: H['his'] = {'txt': '%s → lay %s' % (hc, hl), 'gir': band(int(hl))[3], 'land': HT.get(n, TOT[hc]), 'leave': int(hl)}
    else: H['his'] = {'txt': '%s → %s' % (hc, hl), 'gir': band(int(hl))[3], 'land': HT.get(n, 290 if hc == 'Dr' else yds - int(hl)), 'leave': int(hl)}
    H['his']['note'] = HISNOTE.get(n, '')
    # sent, with the Rev 428 correction on H12
    if par == 3: H['sent'] = {'txt': s['tee'], 'gir': s['gir'], 'land': None}
    else:
        lv = int(s['leave']); mode = s.get('glMode')
        t = '%s → %s' % (s['tee'], ('go ' if mode == 'Go' else 'lay ' if mode == 'Layup' else '') + str(lv))
        H['sent'] = {'txt': t, 'gir': s['gir'], 'land': (yds - lv) if mode != 'Layup' else None}
        if mode == 'Layup': H['sent']['land'] = 265
        if n == 12: H['sent'] = {'txt': '5i → 188', 'gir': 58, 'land': 200, 'was': '5i → 123', 'corrected': True}
    # course-first
    if par == 3:
        y = yds + pl; front = max([z['carry'] for z in g['hazards'] if z['side'] == 'C'] or [0])
        ok = [c for c in irons if c[1] >= front + 15] or irons
        c = min(ok, key=lambda c: (abs(c[1] - y), -c[1]))
        H['cf'] = {'txt': c[0], 'club': c[0], 'gir': band(yds)[3], 'land': None, 'clubYds': c[1]}
    else:
        t = cf['tee']; club = ab(t['club'])
        if 'go from' in cf['play']: txt = '%s → go %d' % (club, cf['goLeave'])
        elif 'lay up' in cf['play']: txt = '%s → lay %d' % (club, cf['lay'])
        else: txt = '%s → %d' % (club, t['leave'])
        H['cf'] = {'txt': txt, 'club': club, 'gir': cf['gir'], 'land': t['T'], 'leave': t['leave'], 'alt': cf.get('alt'), 'why': cf['why'],
                   'flag': cf.get('flag'), 'goLeave': cf.get('goLeave'), 'goGir': cf.get('goGir'), 'lay': cf.get('lay')}
    H['hazards'] = g['hazards']
    CARRY = {290: 290, 275: 275}
    def nn4(T, carry=None):
        f = []
        for z in g['hazards']:
            if T <= z['reach'] - 15: continue
            if (carry or T) >= z['carry'] + 15: continue
            f.append(z)
        return f
    for k in ('his', 'sent', 'cf'):
        T = H[k].get('land')
        if T: H[k]['flirt'] = nn4(T, CARRY.get(T) if k != 'sent' else None)
    out[n] = H
json.dump(out, open('book/holes.json', 'w'), indent=1, ensure_ascii=False)
for n, H in out.items():
    print(n, H['par'], H['yards'], 'pl%+d' % H['playsLike'], '| HIS', H['his']['txt'], H['his']['gir'], '| SENT', H['sent']['txt'], H['sent']['gir'], '| CF', H['cf']['txt'], H['cf']['gir'], '|', H['cf'].get('alt'))
