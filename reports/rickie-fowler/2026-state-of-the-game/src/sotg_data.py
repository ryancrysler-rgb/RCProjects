# One State of the Game player's season numbers, from his own graded folder (grade.js out/, clutch.py family.json, scheffler_rpm.js
# rpm.json + wl.json, the results map and each event's leaderboard). Shared by build_fowler.py for Rickie Fowler and for the Rickie vs
# Scottie slides, so both players are read the same way. Tour = the 36-event winners-vs-field study (1,306 rounds) graded by grade.js.
import json, statistics as St
J = lambda p: json.load(open(p))
SE = '/home/user/rc-greenlight/research/season-2026'
TROWS = None
def rows_of(p): return {(str(r[1]), r[2]): r for r in J(p)['rows']}
def rate_of(rows, key):
    r = rows.get(key); v = json.loads(r[4]) if r else None
    return (v[0], v[1], round(100 * v[0] / v[1])) if isinstance(v, list) and v[1] else None
def cnt_of(rows, key):
    r = rows.get(key); return json.loads(r[4]) if r else None
def inplay(d): t = d['tee']; return round(100 * (t['Fairway'] + t['Rough'] + t['Green']) / t['n'])
def tp(d, k): return round(100 * d['tee'][k] / d['tee']['n'])
def ap(d, band): return next(a for a in d['app'] if a['band'] == band)
def pt(d, band): return next(a for a in d['putt'] if a['band'] == band)
P5K = '2 Every par 5 on the green in three, with the go line'
LUK = '10 A par-5 lay-up stays in the fairway, as close as it allows'
CFL = [('Ball Striking', 'Par or better after trouble'), ('Putting', 'Par-saving putts from 5 ft+ holed'), ('Response', 'No bogey in the 3 holes after one'), ('Damage Control', 'Trouble held to bogey or better')]
FOUR = J(SE + '/clutch-rating/sample/four.json')['pl']
def ranks(name, fam, rpm):
    """His place among the study's 12+ round players, his own study weeks taken out (he is added once, with his season)."""
    pl = [p for p in FOUR if p['name'] != name]; n = len(pl) + 1
    return dict(players=n, cr=1 + sum(p['cr'] > fam['cr'] for p in pl), cf=1 + sum(p['cf'] > (fam['cf'] or 0) for p in pl),
                sac=1 + sum(p['sac'] > fam['sac'] for p in pl))
def load(SP, name, tour_rows_path):
    F, FAM = J(SP + 'out/facets.json'), J(SP + 'out/family.json'); RW = rows_of(SP + 'out/rows.json'); TR = rows_of(tour_rows_path)
    RPM = J(SP + 'out/rpm.json'); WL = J(SP + 'out/wl.json')
    C, T, sC, sT = F['cam'], F['tour'], F['stressCam'], F['stressTour']
    K = lambda a, b: rate_of(RW, (a, b)); TK = lambda a, b: rate_of(TR, (a, b))
    d = dict(name=name, F=F, FAM=FAM, RW=RW, TR=TR, RPM=RPM, WL=WL, C=C, T=T, sC=sC, sT=sT, NR=C['rounds'], NRT=T['rounds'])
    d['IN6'], d['T_IN6'] = K('1 Inside 6 feet is sacred', 'Holed inside 6 ft'), TK('1 Inside 6 feet is sacred', 'Holed inside 6 ft')
    d['I36'], d['T_I36'] = K('1 Inside 6 feet is sacred', 'Holed from 3–6 ft'), TK('1 Inside 6 feet is sacred', 'Holed from 3–6 ft')
    d['P5'], d['T_P5'] = K(P5K, 'Par 5s on the green in 3 or fewer'), TK(P5K, 'Par 5s on the green in 3 or fewer')
    d['A40'], d['T_A40'] = K('3 Approach inside 40 feet', 'Regulation approaches on the green, under 40 ft'), TK('3 Approach inside 40 feet', 'Regulation approaches on the green, under 40 ft')
    d['L24'], d['T_L24'] = K('4 Beyond 24 feet, the target is the leave', 'First putts from 24 ft and out, left within 10%'), TK('4 Beyond 24 feet, the target is the leave', 'First putts from 24 ft and out, left within 10%')
    d['DBL'], d['T_DBL'] = cnt_of(RW, ('5 Take the bogey before the double', 'Doubles or worse')), cnt_of(TR, ('5 Take the bogey before the double', 'Doubles or worse'))
    d['SG'], d['T_SG'] = K('6 Short game finishes inside 6 feet', 'Chips and bunker shots finishing inside 6 ft'), TK('6 Short game finishes inside 6 feet', 'Chips and bunker shots finishing inside 6 ft')
    d['BC'], d['T_BC'] = K('7 Birdie conversion', 'Birdie or better, of greens hit'), TK('7 Birdie conversion', 'Birdie or better, of greens hit')
    lk = next(k for k in RW if k[0].startswith('8 Long par 4s')); tlk = next(k for k in TR if k[0].startswith('8 Long par 4s'))
    d['LP4'], d['T_LP4'] = rate_of(RW, lk), rate_of(TR, tlk)
    d['RS'], d['T_RS'] = K('9 The reset hole', 'Bogey or worse after a bogey'), TK('9 The reset hole', 'Bogey or worse after a bogey')
    d['LU'], d['T_LU'] = K(LUK, 'Par-5 lay-ups in the fairway'), TK(LUK, 'Par-5 lay-ups in the fairway')
    wgk = next(k for k in RW if k[0] == 'Wedges always find the green' and (k[1].startswith('Shots inside the wedge ceiling') or k[1] == 'Wedge shots on the green')); d['WG'] = rate_of(RW, wgk)
    d['FW'], d['CH'] = K('Wedges always find the green', 'Full wedges (40 yd+)'), K('Wedges always find the green', 'Chips, pitches and bunker shots')
    d['T_FW'], d['T_CH'] = TK('Wedges always find the green', 'Full wedges (40 yd+)'), TK('Wedges always find the green', 'Chips, pitches and bunker shots')
    lbk = next((k for k in RW if k[0] == 'Lay back and you hit the fairway' and k[1] == 'Lay-back tee shots in the fairway'), None); d['LB'] = rate_of(RW, lbk) if lbk else None
    d['DZ'] = cnt_of(RW, ('Never leave 40–74 yards', 'Leaves in 40–74 yd'))
    d['T_DZ'] = next(json.loads(r[4]) for k, r in TR.items() if k[0] == 'Never leave 40–74 yards' and r[3] == 'count')
    d['PEN'] = next(json.loads(r[4]) for k, r in RW.items() if k[0] == 'Carry by 15, or lay back by 15' and r[3] == 'count')
    d['T_PEN'] = next(json.loads(r[4]) for k, r in TR.items() if k[0] == 'Carry by 15, or lay back by 15' and r[3] == 'count')
    d['CF'] = {k: K('Clutch Factor ' + k, l) for k, l in CFL}; d['T_CF'] = {k: TK('Clutch Factor ' + k, l) for k, l in CFL}
    d['BOG'], d['T_BOG'] = cnt_of(RW, ('Mistakes', 'Bogeys or worse')), cnt_of(TR, ('Mistakes', 'Bogeys or worse'))
    d['RK'] = ranks(name, FAM, RPM)
    S = RPM['season']; d['BTS'] = S['bigTimeShot']['perRound']; d['PMH'] = S['perHole']; d['PMT'] = RPM['tour']
    d['wp'] = lambda x: round(100 * x['win'] / (x['win'] + x['loss']))
    # every 2026 round: official results + each event leaderboard's field average for that round
    RES = J(SP + 'results-map.json') if __import__('os').path.exists(SP + 'results-map.json') else J(SP + 'results-2026.json')
    EV = []
    for k, f in RES.items():
        L = J(SP + 'data/%s/leaderboard.json' % k)
        while 'players' not in L: L = L['data']
        rs = [int(x) for x in f[3:7] if x.isdigit()]; par = round((int(f[7]) - (0 if f[8] == 'E' else int(f[8]))) / len(rs))
        fa = [St.mean([int(p['rounds'][i]) for p in L['players'] if len(p['rounds']) > i and p['rounds'][i].isdigit()]) for i in range(len(rs))]
        EV.append(dict(id=k, full=f[1], pos=f[2], rs=rs, par=par, fa=fa, toPar=sum(rs) - par * len(rs), worst=max(rs) - par,
                       vs=St.mean(a - b for a, b in zip(fa, rs))))
    d['EV'] = EV; d['ALLR'] = sum(len(e['rs']) for e in EV); d['NEV'] = len(EV)
    d['OVER'] = sum(1 for e in EV for r in e['rs'] if r > e['par'])
    d['WORST'] = St.mean(e['worst'] for e in EV); d['WVO'] = St.mean(max(e['rs']) - St.mean(e['rs']) for e in EV)
    VS = [a - b for e in EV for a, b in zip(e['fa'], e['rs'])]; d['VSM'] = St.mean(VS); d['BETTER'] = sum(1 for v in VS if v > 0)
    d['TO_PAR'] = St.mean(r - e['par'] for e in EV for r in e['rs'])
    d['PARW'] = sum(1 for e in EV if e['worst'] <= 0)
    d['CUTS'] = sum(1 for e in EV if e['pos'] == 'CUT')
    d['TOP10'] = sum(1 for e in EV if e['pos'].lstrip('T').isdigit() and int(e['pos'].lstrip('T')) <= 10)
    d['WINS'] = sum(1 for e in EV if e['pos'] == '1')
    return d
def summary(d):
    C, T, sC = d['C'], d['T'], d['sC']; FAM = d['FAM']
    return dict(n=d['NR'], allr=d['ALLR'], nev=d['NEV'], wins=d['WINS'], top10=d['TOP10'], cuts=d['CUTS'], vsm=d['VSM'], worst=d['WORST'], topar=d['TO_PAR'],
                gir=sC['greens'], a40=d['A40'][2], bc=d['BC'][2], bird=FAM['birdies'], ppg=sC['ppg'], three=sC['threePuttsPerRound'],
                inplay=inplay(C), out=sC['teeOutPerRound'], fw=sC['fairwaysPct'], sg6=d['SG'][2], in6=d['IN6'][2], i36=d['I36'][2], p5=d['P5'][2],
                reset=d['RS'][2], l24=d['L24'][2], dbl=d['DBL'] / d['NR'], dz=d['DZ'] / d['NR'], pen=d['PEN'] / d['NR'],
                cr=FAM['cr'], cf=FAM['cf'], sac=FAM['sac'], tests=FAM['tests'], saved=FAM['saved'], bts=d['BTS'],
                wk=d['wp'](d['WL']['kept']), wn=d['wp'](d['WL']['not']), bad=FAM['bad'], sacParts=FAM['sacParts'],
                app={a['band']: a['gpct'] for a in C['app']}, putt={a['band']: a['make'] for a in C['putt']}, sg=C['sg'])
