# Rickie Fowler · State of the Game 2026 · the BUTCH HARMON EDITION (2027 House Rules, internal stamp v20.2, + the Clutch Factor, YARDS).
# Owner 2026-12-09: "put the hero back in. I'd like this custom built for Butch Harmon so we need to simplify our report findings and instead
# of decimal numbers convert them to simple shots per round or something he can understand. Find Rickie's published shot yardages as well.
# then grade 1 and 2".
# - The Hero World Challenge is IN: 23 events, 82 rounds, 76 graded shot by shot (The American Express R1–R2 untracked, The Open scores only).
# - NO DECIMALS on any slide: counts a round to the nearest third or half ("2½ a round"), what happens less than once a round as
#   "one every N rounds", strokes as whole numbers or fractions, rates as whole percentages.
# - THE BAG: no club-by-club yardages of his own are published (searched 2026-12-09: Golf Monthly, Golf Digest, Golf.com, GolfWRX, Today's
#   Golfer, Cobra, TrackMan, PGA TOUR; only an unverified aggregator table). Owner rule 2026-11-24: then the TrackMan tour-average bag on his
#   known set (Golf Monthly WITB, 27 May 2026), labelled an ESTIMATE. bag.json = Driver 282 · Mini Driver 249 (3W avg) · 18° wood 236 (5W avg)
#   · 4i 209 · 5i 199 · 6i 188 · 7i 176 · 8i 164 · 9i 152 · PW 142 (the wedge ceiling). Non-negotiables 1 and 2 are graded literally from it
#   and, per work-order v2, stated as counts, never as the thing to master.
# Recipe: convert_player.js → teedist_pga.py → BAG=bag.json forrest/grade_bag.js csv <tour csv> out 142 yd → clutch.py → scheffler_rpm.js
#   → forrest/teeclubs.js csv bag.json → this → race.js → fit → Handcraft Gate.
import json, re, statistics as St, os, sys, subprocess
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); SE = '/home/user/rc-greenlight/research/season-2026'
sys.path.insert(0, HERE); import sotg_data as D
SPR = '/tmp/claude-0/s/393309832847/scratchpad/'
SP, SSP = SPR + 'fowler/', SPR + 'scottie/'
OUT = os.environ.get('OUT', SPR + 'fowler/Rickie Fowler - State of the Game 2026 - for Butch Harmon.html')
KIRIL = '/home/user/rc-greenlight/deliverables/Kiril Engeli Poretti - State of the Game.html'
TOUR_ROWS = SP + 'out-tour/rows.json'
X = D.load(SP, 'Rickie Fowler', TOUR_ROWS); Y = D.load(SSP, 'Scottie Scheffler', TOUR_ROWS)
XS, YS = D.summary(X), D.summary(Y)
FAM, C, T, sC, sT = X['FAM'], X['C'], X['T'], X['sC'], X['sT']
NR, NRT = X['NR'], X['NRT']
inplay, tp, ap, pt = D.inplay, D.tp, D.ap, D.pt
TEE = json.loads(subprocess.run(['node', SE + '/forrest/teeclubs.js', SP + 'csv', SP + 'bag.json'], capture_output=True, text=True, check=True).stdout)
src = open(KIRIL).read()
head = src[:src.index('<section')].replace('Kiril Engeli Poretti', 'Rickie Fowler')
head = re.sub(r'<title>.*?</title>', '<title>Rickie Fowler · State of the Game · for Butch Harmon</title>', head, flags=re.S)
exec(open(SE + '/cam-smith/_helpers.py').read())
EDITION = '2027 House Rules'
# ---- plain numbers: no decimals anywhere a reader sees
FR = [(0, ''), (Fraction(1, 4), '¼'), (Fraction(1, 3), '⅓'), (Fraction(1, 2), '½'), (Fraction(2, 3), '⅔'), (Fraction(3, 4), '¾'), (1, '')]
def fr(x):
    """x to the nearest whole, quarter, third, half: 2.43 → 2½, 0.31 → ⅓, 14.28 → 14¼ (whole numbers from 10 up)."""
    x = abs(x)
    if x >= 10: return str(round(x))
    w = int(x); f = x - w; best = min(FR, key=lambda p: abs(float(p[0]) - f))
    if best[0] == 1: w, best = w + 1, (0, '')
    return (str(w) if w else ('' if best[1] else '0')) + best[1]
def shots(x):
    """strokes in words: half a shot, a third of a shot, 1 shot, 1½ shots, 2 shots."""
    f = fr(x)
    return {'½': 'half a shot', '⅓': 'a third of a shot', '¼': 'a quarter of a shot', '⅔': 'two-thirds of a shot', '¾': 'three-quarters of a shot', '1': '1 shot', '0': 'level'}.get(f, f + ' shots')
def sh(x):
    """signed strokes: +1½, −7, level."""
    s = fr(x); return 'level' if s == '0' else ('+' if x > 0 else '−') + s
def ev(x):
    """something that happens less than once a round: one every N rounds (N to the nearest half)."""
    if x >= .67: return f'{round(10 * x)} every 10 rounds'
    n = round(2 / x) / 2; s = str(int(n)) if n == int(n) else (str(int(n)) + '½' if int(n) else '½')
    return 'every round' if n == 1 else f'one every {s} rounds'
def rnd(x): return f'{fr(x)} a round' if x >= .9 else ev(x)
def ten(a, b): return f'{round(10 * a / b)} in 10'
PCT = lambda v: f'{v:.0f}%'
# ---- the counts
R_IN6, T_IN6, R_36, T_36 = X['IN6'], X['T_IN6'], X['I36'], X['T_I36']
R_P5, T_P5, R_40, T_40, R_24, T_24 = X['P5'], X['T_P5'], X['A40'], X['T_A40'], X['L24'], X['T_L24']
DBL, TDBL, R_SG, T_SG, R_BC, T_BC = X['DBL'], X['T_DBL'], X['SG'], X['T_SG'], X['BC'], X['T_BC']
R_LP4, T_LP4, R_RS, T_RS, R_LU, T_LU = X['LP4'], X['T_LP4'], X['RS'], X['T_RS'], X['LU'], X['T_LU']
R_WG, R_FW, R_CH, T_FW, T_CH, R_LB = X['WG'], X['FW'], X['CH'], X['T_FW'], X['T_CH'], X['LB']
DZ, TDZ, PEN, TPEN, BOG, TBOG = X['DZ'], X['T_DZ'], X['PEN'], X['T_PEN'], X['BOG'], X['T_BOG']
CF, TCF, RK = X['CF'], X['T_CF'], X['RK']
WL, WLT = X['WL'], D.J(SE + '/forrest/wl_tour.json'); wp = X['wp']
PM, PMT = X['PMH'], X['PMT']
KR, NKR = PM['holesKept'] / NR, PM['holesBroken'] / NR; GAIN, GIVE = KR * PM['kept'], NKR * abs(PM['broken'])
SGF, SGB, SGR = C['sg']['Fairway'], C['sg']['Bunker'], C['sg']['Rough']; TSGF, TSGB, TSGR = T['sg']['Fairway'], T['sg']['Bunker'], T['sg']['Rough']
B40, TB40, B75 = ap(C, '40–74'), ap(T, '40–74'), ap(C, '75–100')
assert X['RPM']['season']['rulePlusMinusRounds'] == NR and not X['RPM']['skip']
# ---- every round of the season
MAJ = {'R2026033', 'R2026026', 'R2026100'}
NOSHOT = {'R2026100': 'scores only', 'R2026002': 'R1–R2 untracked'}
SHORT = {'R2026002': 'The American Express', 'R2026003': 'Phoenix Open', 'R2026005': 'Pebble Beach Pro-Am', 'R2026007': 'Genesis Invitational',
         'R2026009': 'Arnold Palmer Invitational', 'R2026011': 'THE PLAYERS', 'R2026020': 'Houston Open', 'R2026041': 'Valero Texas Open',
         'R2026012': 'RBC Heritage', 'R2026556': 'Cadillac Championship', 'R2026480': 'Truist Championship', 'R2026033': 'PGA Championship',
         'R2026021': 'Charles Schwab Challenge', 'R2026023': 'the Memorial', 'R2026026': 'U.S. Open', 'R2026034': 'Travelers',
         'R2026030': 'John Deere Classic', 'R2026100': 'The Open', 'R2026524': 'Rocket Classic', 'R2026027': 'FedEx St. Jude',
         'R2026028': 'BMW Championship', 'R2026527': 'Baycurrent Classic', 'R2026478': 'Hero World Challenge'}
EV = X['EV']
for e in EV: e['name'] = SHORT[e['id']]; e['maj'] = e['id'] in MAJ
ALLR, NEV, OVER, WORST, WVO, VSM, BETTER, PARW = X['ALLR'], X['NEV'], X['OVER'], X['WORST'], X['WVO'], X['VSM'], X['BETTER'], X['PARW']
assert NR == 76 and ALLR == 82 and NEV == 23, (NR, ALLR, NEV)
TOP10, CUTS = X['TOP10'], X['CUTS']
best = max(EV, key=lambda e: e['vs']); NBEAT = sum(e['vs'] > 0 for e in EV)
H1IDS = ['R2026002', 'R2026003', 'R2026005', 'R2026007', 'R2026009', 'R2026011', 'R2026020', 'R2026041', 'R2026012', 'R2026556', 'R2026480']
H1 = [e for e in EV if e['id'] in H1IDS]; H2 = [e for e in EV if e['id'] not in H1IDS]
VS1 = St.mean(a - b for e in H1 for a, b in zip(e['fa'], e['rs'])); VS2 = St.mean(a - b for e in H2 for a, b in zip(e['fa'], e['rs']))
T10_1 = sum(1 for e in H1 if e['pos'].lstrip('T').isdigit() and int(e['pos'].lstrip('T')) <= 10); T10_2 = TOP10 - T10_1
CUT1 = sum(1 for e in H1 if e['pos'] == 'CUT'); CUT2 = CUTS - CUT1
assert VS1 > 1 and VS2 < 0 and len(H1) == 11 and len(H2) == 12
MEM = next(e for e in EV if e['id'] == 'R2026023'); HERO = next(e for e in EV if e['id'] == 'R2026478')
assert best['id'] == 'R2026480'
DPR, TDPR = DBL / NR, TDBL / NRT; BPR, TBPR = BOG / NR, TBOG / NRT
assert DPR > TDPR and BPR < TBPR, 'the doubles claim does not hold'
behind = [a['band'] for a, c in zip(C['app'], T['app']) if a['gpct'] < c['gpct']]
assert set(behind) == {'40–74', '101–120', '121–140', '161–180'}, behind
assert R_IN6[2] > T_IN6[2] and R_36[2] > T_36[2] and sC['threePuttsPerRound'] < sT['threePuttsPerRound'] and R_24[2] > T_24[2]
assert SGB['on'] < TSGB['on'] and SGR['on'] < TSGR['on'] and sC['teeOutPerRound'] > sT['teeOutPerRound']
# ---- the bag: tee clubs and wedges as read from it (an estimate)
TD = TEE['tee']; DRV = TD['Driver']; LBK = {k: v for k, v in TD.items() if k not in ('Driver',)}
LBN = sum(v['n'] for v in LBK.values()); LBF = sum(v['fw'] for v in LBK.values())
assert (LBF, LBN) == (R_LB[0], R_LB[1]), ((LBF, LBN), R_LB)
NNG = {}
for g in D.J(SP + 'out/page.json')['groups']:
    for r in g['rules']:
        if r.get('n') in (1, 2):
            st = next(row for row in r['rows'] if row['label'] == 'The grade')['cells']
            NNG[r['n']] = dict(kept=st.count('kept'), broken=st.count('broken'), none=st.count('no-opportunity'))
LBR = NNG[1]['kept'] + NNG[1]['broken']
WMISS, FWMISS, CHMISS = R_WG[1] - R_WG[0], R_FW[1] - R_FW[0], R_CH[1] - R_CH[0]
# ---- the order of work = automation/work-order.js on the counted season page (the one door)
WO = json.loads(subprocess.run(['node', '-e', "const W=require('/home/user/rc-greenlight/automation/work-order.js');console.log(JSON.stringify(W.fromPage(require(process.argv[1]))))", SP + 'out/page.json'], capture_output=True, text=True, check=True).stdout)
for i in WO['items'] + WO['leaveAlone']:
    if i['kind'] == 'house': i['kind'], i['n'] = 'hr', i['rank']
WOK = [(i['kind'], i['n']) for i in WO['items']]
assert WOK == [('nn', 3), ('nn', 4), ('nn', 5), ('hr', 3), ('hr', 4), ('hr', 5), ('hr', 7), ('hr', 10)], WOK
assert [(i['n']) for i in WO['byBag']] == [1, 2]
LEAVE = [i['n'] for i in WO['leaveAlone'] if i['kind'] == 'hr']; assert LEAVE == [1, 2, 6, 9], LEAVE
BADLIE = next(json.loads(r[4]) for k, r in X['RW'].items() if k[0].startswith('5 Take the bogey') and r[2] == 'Bad lies played with a driver or wood')
HIGHP = round(100 * sC['levels']['HIGH STRESS'] / sC['rounds']); tH = round(100 * sT['levels']['HIGH STRESS'] / sT['rounds'])
cz = sC['cause']
S = []
# 01 COVER
S.append(f'''<section data-label="Cover" data-screen-label="01" style="background:var(--g950);color:#fff;display:flex;flex-direction:column;justify-content:space-between;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.12;"><ellipse cx="830" cy="180" rx="520" ry="330" stroke="#5BD891" stroke-width="1.2"/><ellipse cx="830" cy="180" rx="400" ry="240" stroke="#5BD891" stroke-width="1.1"/><ellipse cx="830" cy="180" rx="270" ry="155" stroke="#5BD891" stroke-width="1"/><ellipse cx="200" cy="700" rx="380" ry="250" stroke="#B4EA32" stroke-width="1.1"/><ellipse cx="200" cy="700" rx="240" ry="150" stroke="#B4EA32" stroke-width="1"/></svg>
  <div style="position:relative;padding:52px 64px 0;display:flex;justify-content:space-between;align-items:flex-start;">
    <div class="lock"><div><div class="wm"><span style="color:#fff;">RCGreen</span><span style="color:var(--g400);">light</span></div><div class="desc" style="color:var(--g300);">Course strategy · built on your numbers</div></div></div>
    <div class="kick" style="color:var(--g200);border:1px solid var(--bi);border-radius:999px;padding:9px 17px;">State of the Game · prepared for Butch Harmon</div>
  </div>
  <div style="position:relative;padding:0 64px;margin-top:64px;">
    <div class="kick" style="color:var(--lime4);margin-bottom:20px;">Rickie Fowler · PGA TOUR 2026 · every shot from ShotLink</div>
    <h1 class="dsp" style="font-size:80px;line-height:.92;color:#fff;margin-bottom:24px;">He putts better<br><span style="color:var(--lime);">than the tour.<br>The double costs him.</span></h1>
    <p style="font-size:17px;line-height:1.5;color:var(--g200);max-width:780px;">{TOP10} top-10s in {NEV} events, a runner-up at the Truist. Short putts and long-putt speed are better than the tour. The shots go to the double bogey, the tee shot out of play and the short iron that misses the green.</p>
  </div>
  <div style="position:absolute;left:0;right:0;bottom:0;padding:0 64px 52px;display:flex;gap:14px;">
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Short putts holed</div><div class="big mono" style="font-size:38px;color:var(--lime);">{R_IN6[2]} in 100</div><div class="fnw" style="margin-top:4px;">6 feet and in · tour {T_IN6[2]}</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Double bogeys</div><div class="big mono" style="font-size:38px;color:var(--lime);">{ev(DPR).replace('one ', '1 ')}</div><div class="fnw" style="margin-top:4px;">tour {ev(TDPR)}</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Worst round of the week</div><div class="big mono" style="font-size:38px;color:#fff;">{fr(WORST)} over</div><div class="fnw" style="margin-top:4px;">par, on average · {NEV} events</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Rounds studied</div><div class="big mono" style="font-size:38px;color:#fff;">{ALLR}</div><div class="fnw" style="margin-top:4px;">{NR} shot by shot · Hero included</div></div>
  </div>
</section>''')
# 02 THE SEASON IN PLAIN WORDS
S.append(f'''<section data-label="The Season" data-screen-label="02" style="background:var(--g950);color:#fff;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.08;"><ellipse cx="528" cy="408" rx="540" ry="360" stroke="#5BD891" stroke-width="1.1"/><ellipse cx="528" cy="408" rx="380" ry="250" stroke="#5BD891" stroke-width="1"/></svg>
  <div style="position:absolute;inset:0;padding:56px 64px;display:flex;flex-direction:column;justify-content:center;">
    <div class="kick" style="color:var(--lime4);margin-bottom:22px;">The season in three lines</div>
    <h2 class="dsp" style="font-size:54px;line-height:1.02;color:#fff;margin-bottom:30px;">Fewer bogeys than the tour.<br>More doubles.<br>That is the floor.</h2>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:860px;margin-bottom:16px;"><b style="color:var(--lime4);">What he does better:</b> holes {R_IN6[2]} of every 100 putts from 6 feet and in (tour {T_IN6[2]}), three-putts {ev(sC['threePuttsPerRound'])} (tour {ev(sT['threePuttsPerRound'])}).</p>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:860px;margin-bottom:16px;"><b style="color:var(--lime4);">What costs him:</b> a double bogey {ev(DPR)} (tour {ev(TDPR)}); {fr(sC['teeOutPerRound'])} tee shots out of play a round (tour {fr(sT['teeOutPerRound'])}); the iron from 101 to 140 yards finds the green about {ten(ap(C,'101–120')['gpct'] + ap(C,'121–140')['gpct'], 200)} times (tour {ten(ap(T,'101–120')['gpct'] + ap(T,'121–140')['gpct'], 200)}).</p>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:860px;"><b style="color:var(--lime4);">The shape of the year:</b> through the Truist he beat the field by {shots(VS1)} a round. From the PGA Championship to the Hero, the field beat him by {shots(-VS2)} a round.</p>
  </div>
</section>''')
sys.path.insert(0, SE + '/blades-brown'); import primer
S.extend(primer.primer(paper, dark, card, bd))
# 08 THE READ
def frow(name, a, b, note, good=True):
    col = 'var(--g700)' if good else 'var(--bogT)'
    return f'<div class="bl" style="display:flex;gap:12px;align-items:center;padding:11px 14px;"><div style="flex:1.2;"><div class="dsp" style="font-size:15px;color:var(--ink9);">{name}</div><div class="fn" style="margin-top:3px;">{note}</div></div><div class="big mono" style="font-size:22px;color:{col};width:150px;text-align:right;">{a}</div><div class="mono" style="font-size:12px;color:var(--ink5);width:120px;text-align:right;">tour {b}</div></div>'
read = '<div style="display:flex;gap:14px;flex:1;min-height:0;"><div style="flex:1.5;display:flex;flex-direction:column;gap:8px;">'
read += frow('Off the tee · out of play', f"{fr(sC['teeOutPerRound'])} a round", f"{fr(sT['teeOutPerRound'])}", f"sand, trees or a penalty off a par-4 or par-5 tee · one more than the tour {ev(sC['teeOutPerRound'] - sT['teeOutPerRound']).replace('one ', '')}", False)
read += frow('Approach · on the green inside 40 ft', f'{R_40[2]}%', f'{T_40[2]}%', f"house rule 3 · {fr(sC['greens'])} greens a round, the tour {fr(sT['greens'])}", R_40[2] >= T_40[2])
read += frow('Around the green · on the green', f"{R_CH[2]}%", f"{T_CH[2]}%", f'chips, pitches and bunker shots · from the sand {SGB["on"]}%, the tour {TSGB["on"]}%', R_CH[2] >= T_CH[2])
read += frow('Putting · holed from 6 ft and in', f"{R_IN6[2]}%", f"{T_IN6[2]}%", f"house rule 1 · a three-putt {ev(sC['threePuttsPerRound'])}, the tour {ev(sT['threePuttsPerRound'])}")
read += '</div>'
read += card('The scorecard · his season', bd(f"Scoring average <b>{fr(X['TO_PAR'])} under par</b>, {ALLR} rounds") + bd(f"Birdies <b>{fr(FAM['birdies'])} a round</b>") + bd(f"Greens in regulation <b>{fr(sC['greens'])} of 18</b> (tour {fr(sT['greens'])})") + bd(f"Bogeys or worse <b>{fr(BPR)} a round</b> (tour {fr(TBPR)})") + bd(f"Doubles or worse <b>{ev(DPR)}</b> (tour {ev(TDPR)})"), 1)
read += '</div>'
S.append(paper(8, 'The Read', '— The read · four parts of the game against the tour', 'A tour ball-striker.<br>A better putter.', f'{NR} rounds shot by shot', read,
 'Tour = 1,306 PGA TOUR rounds from 36 events (every winner and his field), graded by the same house-rules engine. He played some of those weeks, so the tour line includes a few of his own rounds.'))
# 09 THE FLOOR
fl = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
fl += tile('Worst round of the week', f"{fr(WORST)} over par", f'average of {NEV} events · the tour line is par', 'var(--bogT)')
fl += tile('Worst round vs his week', shots(WVO), 'above his own average that week')
fl += tile('Rounds over par', f"{OVER} of {ALLR}", 'every round of the season')
fl += tile('Double bogeys', f"{DBL}", f'in {NR} rounds · {ev(DPR)} · tour {ev(TDPR)}', 'var(--bogT)')
fl += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
fl += card('What the house rules ask', bd('“The house rules exist to raise the floor: to make your worst round of the week better.”', 14) + bd('A winner’s worst day is a par day.', 14) + bd(f"His worst day averages <b>{fr(WORST)} over par</b>; in <b>{PARW} of {NEV}</b> events it was par or better. It sits <b>{shots(WVO)}</b> above his own average for the week.", 14), 1.2)
hi = sorted(((max(e['rs']) - e['par'], e['name'], max(e['rs'])) for e in EV), reverse=True)[:4]
fl += card('Where the high rounds came', bd('His highest rounds against par: ' + ', '.join(f"{s} at the {n}" if not n.startswith(('the ', 'THE ')) else f"{s} at {n}" for d, n, s in hi) + '.') + bd(f"<b>The doubles:</b> he makes fewer bogeys than the tour, but more of them turn into doubles: {DBL} in {NR} rounds, {ev(DPR)}. The tour: {ev(TDPR)}.") + bd('<b>The fix:</b> take the bogey before the double. From a bad spot, the shot back to the short grass.'), 1)
fl += '</div>'
S.append(paper(9, 'The Floor', '— The purpose · raise the floor', 'Fewer bogeys.<br>The doubles set the floor.', 'Every round, official scores', fl,
 f'Worst round = the highest score of each event, against par and against his own average that week (missed cuts: two rounds). Doubles and bogeys: the {NR} shot-by-shot rounds.'))
# 10 OFF THE TEE
pc = lambda o, k: round(100 * o[k] / o['n'])
CLN = {'Driver': 'Driver', 'Mini Driver': 'Mini driver', '5W': '18° wood', '4i': '4-iron', '5i': '5-iron', 'PW': 'Wedge'}
rowsK = [[CLN.get(k, k), str(v['n']), f"{pc(v,'fw')}%", f"{pc(v,'inplay')}%"] for k, v in sorted(TD.items(), key=lambda kv: -kv[1]['n']) if v['n'] >= 5]
ot = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
ot += tile('Tee shots out of play', f"{fr(sC['teeOutPerRound'])} a round", f"tour {fr(sT['teeOutPerRound'])} · sand, trees or a penalty", 'var(--bogT)')
ot += tile('Fairways hit', f"{round(sC['fairwaysPct'])}%", f"tour {round(sT['fairwaysPct'])}% · the line is 64%")
ot += tile('Driver tee shots', f"{fr(DRV['n'] / NR)} a round", f"{pc(DRV,'fw')}% in the fairway")
ot += tile('Penalties off the tee', f"{C['tee']['Penalty']}", f"in {NR} rounds · {ev(C['tee']['Penalty'] / NR)}", 'var(--bogT)')
ot += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
ot += card('Tee shots on par 4s and 5s, by club', tbl(['Club', 'Tee shots', 'Fairway', 'In play'], rowsK, 1) + '<p class="fn" style="margin-top:6px;">Club read from his bag at tour-average yardages: an estimate (slide 14).</p>', 1.2)
ot += card('The read', bd(f"<b>The fairway is the tour’s</b>: {round(sC['fairwaysPct'])}% to {round(sT['fairwaysPct'])}%.") + bd(f"<b>The miss costs more</b>: {fr(sC['teeOutPerRound'])} tee shots a round in the sand, the trees or a penalty, the tour {fr(sT['teeOutPerRound'])}. That is one extra {ev(sC['teeOutPerRound'] - sT['teeOutPerRound']).replace('one ', '')}, and {C['tee']['Penalty']} penalties off the tee.") + bd(f"The tee shot was the first thing to go wrong in <b>{cz.get('fairways',0)} of his {NR} rounds</b>.") + bd('<b>The fix:</b> on the tight holes, the club that keeps the miss on the grass.'), 1)
ot += '</div>'
S.append(paper(10, 'Off The Tee', '— Off the tee · non-negotiables 1 and 5', 'Tour fairways.<br>A costlier miss.', 'Every tee shot in play · 64% fairways', ot,
 'In play = fairway, rough or the green. Out of play = a bunker, a recovery lie (trees, waste, native) or a penalty. ShotLink names no club: each tee shot’s club is the one in his bag closest to how far it went.'))
# 11 APPROACH
rowsA = [[a['band'] + ' yd', f"{a['gpct']}%", f"{c['gpct']}%", f"{a['ft']:.0f} ft" if a['ft'] else '—', f"{c['ft']:.0f} ft" if c['ft'] else '—', str(a['n'])] for a, c in zip(C['app'], T['app'])]
apx = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
apx += card('Greens hit by distance · fairway and rough, par-3 tee shots included', tbl(['Yards', 'Fowler', 'Tour', 'His putt', 'Tour putt', 'Shots'], rowsA, 1), 1.55)
apx += card('The read', bd(f"<b>Better than the tour from 141 yards out</b>: {ap(C,'141–160')['gpct']}% of greens from 141–160 (tour {ap(T,'141–160')['gpct']}%), {ap(C,'181–200')['gpct']}% from 181–200 (tour {ap(T,'181–200')['gpct']}%).") + bd(f"<b>Behind with the short irons</b>: {ap(C,'101–120')['gpct']}% from 101–120 (tour {ap(T,'101–120')['gpct']}%), {ap(C,'121–140')['gpct']}% from 121–140 (tour {ap(T,'121–140')['gpct']}%), {ap(C,'161–180')['gpct']}% from 161–180 (tour {ap(T,'161–180')['gpct']}%).") + bd(f"<b>From 101–140 he hits {fr((C['app'][2]['n'] + C['app'][3]['n']) / NR)} shots a round</b>: the short iron is where most of his approaches are."), 1)
apx += '</div>'
S.append(paper(11, 'Approach Map', '— The approach ladder · greens hit', 'Long irons ahead.<br>The short irons are the work.', 'Scoring zone is 160 yards and in', apx,
 'His putt = the first putt’s length after a green hit, in whole feet. Bands are the published approach ladder; 221+ groups 221 and longer. Rough and fairway together.'))
# 12 AROUND THE GREEN
ag = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
ag += tile('On the green', f"{R_CH[2]}%", f"chips, pitches, bunker shots · tour {T_CH[2]}%", 'var(--bogT)')
ag += tile('Missed the green', f"{rnd(CHMISS / NR)}", f"{CHMISS} in {NR} rounds", 'var(--bogT)')
ag += tile('From the sand', f"{SGB['on']}%", f"on the green · tour {TSGB['on']}%", 'var(--bogT)')
ag += tile('Inside 6 ft · all', f'{R_SG[2]}%', f'house rule 6 · tour {T_SG[2]}%', 'var(--g700)')
ag += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
rowsG = [[lie, f"{C['sg'][k]['on']}%", f"{T['sg'][k]['on']}%", f"{C['sg'][k]['in6']}%", f"{T['sg'][k]['in6']}%"] for lie, k in [('Short grass (fairway, fringe)', 'Fairway'), ('Rough', 'Rough'), ('Bunker', 'Bunker')]]
ag += card('Under 40 yards', tbl(['From', 'On green', 'Tour', 'Inside 6 ft', 'Tour'], rowsG, 1), 1.3)
ag += card('The read', bd(f'<b>When it reaches the green, it is close</b>: {R_SG[2]}% finish inside 6 feet, the tour {T_SG[2]}%.') + bd(f'<b>The green comes first</b>: from the rough {SGR["on"]}% (tour {TSGR["on"]}%), from the sand {SGB["on"]}% (tour {TSGB["on"]}%). From short grass he matches the tour.') + bd('A chip that stays off the green is where a bogey becomes a double.'), 1)
ag += '</div>'
S.append(paper(12, 'Around The Green', '— Around the green · house rule 6', 'Close when it’s on.<br>The green first.', 'The green is the minimum · inside 6 ft is the target', ag,
 '“Inside 6 ft” = holed, or the next putt starts from 6 feet or less. Under 40 yards is the first band of the ladder. Recovery shots (trees, waste) are left out.'))
# 13 PUTTING
rowsP = [[(a['band'].replace('40–200', '40+')) + ' ft', f"{a['make']}%", f"{c['make']}%", str(a['n'])] for a, c in zip(C['putt'], T['putt'])]
p03 = pt(C, '0–3')
pu = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
pu += tile('Holed from 6 ft and in', f'{R_IN6[2]}%', f'{R_IN6[0]} of {R_IN6[1]} · tour {T_IN6[2]}%', 'var(--g700)')
pu += tile('Holed from 3–6 ft', f"{R_36[2]}%", f"tour {T_36[2]}%", 'var(--g700)')
pu += tile('Three-putts', f"{ev(sC['threePuttsPerRound']).replace('one ', '1 ')}", f"tour {ev(sT['threePuttsPerRound'])}", 'var(--g700)')
pu += tile('Long putts left close', f"{R_24[2]}%", f"24 ft and out · tour {T_24[2]}%", 'var(--g700)')
pu += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
pu += card('Holed, by the length of the putt', tbl(['Feet', 'Fowler', 'Tour', 'Putts'], rowsP, 1), 1.2)
pu += card('The read', bd(f"<b>The best part of his game</b>: {R_IN6[2]}% from 6 feet and in, the tour {T_IN6[2]}%. Inside 3 feet, {p03['made']} of {p03['n']}.") + bd(f"<b>And the speed</b>: {R_24[2]}% of first putts from 24 feet and out finish within a tenth of the distance (tour {T_24[2]}%). A three-putt {ev(sC['threePuttsPerRound'])}.") + bd(f"<b>The one gap is 15–25 feet</b>: {pt(C,'15–25')['make']}% holed, the tour {pt(T,'15–25')['make']}%."), 1)
pu += '</div>'
S.append(paper(13, 'Putting', '— Putting · house rules 1 and 4', 'Ahead inside 6 feet.<br>Ahead on the speed.', 'Inside 6 ft is 100%', pu,
 'Make rates by every putt’s starting length. Left close = the first putt finishes within a tenth of its length.'))
# 14 NON-NEGOTIABLES
def nn(n, name, ch, txt, hl=False):
    sty = 'border-color:var(--bog);background:color-mix(in oklch,var(--bog) 8%,#fff);' if hl else ''
    return f'<div class="bl" style="display:flex;gap:14px;align-items:flex-start;{sty}"><span class="mono" style="font-size:19px;font-weight:700;color:var(--ink4);width:20px;">{n}</span><div style="flex:1;"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:4px;"><span class="dsp" style="font-size:15px;color:var(--ink9);">{name}</span>{ch}</div><p class="bd" style="font-size:12px;">{txt}</p></div></div>'
nb = '<div style="display:flex;flex-direction:column;gap:8px;flex:1;min-height:0;">'
nb += nn(1, 'Lay back and you hit the fairway', chip(f"KEPT IN {NNG[1]['kept']} OF {LBR} ROUNDS", 'a'), f"<b>{R_LB[0]} of {R_LB[1]}</b> lay-back tee shots in the fairway ({ten(R_LB[0], R_LB[1])}): the mini driver {TD['Mini Driver']['fw']} of {TD['Mini Driver']['n']}, the 18° wood {TD['5W']['fw']} of {TD['5W']['n']}, the 4-iron {TD['4i']['fw']} of {TD['4i']['n']}. He laid back in {LBR} of {NR} rounds, about twice when he did.")
nb += nn(2, 'Wedges always find the green', chip(f"KEPT IN {NNG[2]['kept']} OF {NR} ROUNDS", 'a'), f"<b>{R_WG[0]:,} of {R_WG[1]:,}</b> wedge shots on the green ({ten(R_WG[0], R_WG[1])}): {fr(R_WG[1] / NR)} wedges a round, {fr(WMISS / NR)} miss the green. Full wedges from 40 yards {R_FW[2]}% (tour {T_FW[2]}%); chips, pitches and bunker shots {R_CH[2]}% (tour {T_CH[2]}%).", True)
nb += nn(3, 'Never leave 40–74 yards', chip('ATTENTION', 'a'), f'<b>{DZ} leaves</b> in {NR} rounds, {ev(DZ / NR)} (tour {rnd(TDZ / NRT)}): fewer than the tour, kept in {WO["items"][0]["number"].split(" rounds")[0]} rounds. From there {B40["gpct"]}% of greens (tour {TB40["gpct"]}%).', True)
nb += nn(4, 'Carry by 15, or lay back by 15', chip('STAND-IN · REVIEW', 'a'), f'No hazard lines in the files, so penalty strokes stand in: <b>{PEN}</b> in {NR} rounds, {ev(PEN / NR)} (tour {ev(TPEN / NRT)}).')
nb += nn(5, 'Choose to play stress free', chip(f"LOW {sC['levels']['LOW STRESS']} · MEDIUM {sC['levels']['MEDIUM STRESS']} · HIGH {sC['levels']['HIGH STRESS']}", 'a'), f"A level each round, not pass or fail: high in {HIGHP}% of his rounds, the tour {tH}%. The first link to go: <b>the tee shot</b>, in {cz.get('fairways',0)} of {NR} rounds.", True)
nb += '</div>'
S.append(paper(14, 'The Non-Negotiables', f'— The five non-negotiables · the {EDITION}', 'One miss breaks it for the round:<br>the tee shot is the first link.', f'{NR} rounds shot by shot', nb,
 'Graded literally: one miss breaks a rule for the round. ShotLink names no club, and Rickie has no published club yardages, so clubs are read from his 2026 set (Golf Monthly, May 2026) at the TrackMan tour-average distance for each club, an ESTIMATE: driver 282, mini driver 249, 18° wood 236, 4-iron 209 down to the PW 142; a shot inside 142 yards reads as a wedge. Rules 1 and 2 are counts from that bag, not items of work.'))
# 15 HOUSE RULES RANKED
HRT = [('1', 'Inside 6 feet is sacred', f'{R_IN6[2]}%', f'{T_IN6[2]}%'), ('2', 'Every par 5 on the green in three', f'{R_P5[2]}%', f'{T_P5[2]}%'),
       ('3', 'Approach inside 40 feet', f'{R_40[2]}%', f'{T_40[2]}%'), ('4', 'Beyond 24 feet, the target is the leave', f'{R_24[2]}%', f'{T_24[2]}%'),
       ('5', 'Take the bogey before the double · doubles', ev(DPR), ev(TDPR)), ('6', 'Short game finishes inside 6 feet', f'{R_SG[2]}%', f'{T_SG[2]}%'),
       ('7', 'Birdie conversion', f'{R_BC[2]}%', f'{T_BC[2]}%'), ('8', 'Long par 4s · bogey or worse (a reading)', f'{R_LP4[2]}%', f'{T_LP4[2]}%'),
       ('9', 'The reset hole · bogey or worse after a bogey', f'{R_RS[2]}%', f'{T_RS[2]}%'), ('10', 'A par-5 lay-up stays in the fairway', f'{R_LU[2]}%', f'{T_LU[2]}%'),
       ('11', 'Miss on the long side / open side', 'not measured', 'needs pins')]
AHEADHR = sum([R_IN6[2] > T_IN6[2], R_40[2] >= T_40[2], R_24[2] > T_24[2], R_SG[2] > T_SG[2], R_RS[2] < T_RS[2], R_LU[2] > T_LU[2]])
assert R_P5[2] == T_P5[2] and R_40[2] == T_40[2] and AHEADHR == 6 and R_BC[2] < T_BC[2]
hr = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
hr += card('The eleven house rules, ranked · his season', tbl(['#', 'House rule', 'Fowler', 'Tour'], [list(x) for x in HRT], 1), 1.7)
hr += card('The read', bd('<b>Better than the tour on rules 1, 4, 6, 9 and 10</b>, level on 2 and 3.') + bd(f'<b>Behind on rule 7</b>, birdies: {R_BC[2]}% of greens hit, the tour {T_BC[2]}%. <b>And rule 5</b>: a double {ev(DPR)}, the tour {ev(TDPR)}.') + bd(f'<b>The reset hole holds</b>: after a bogey he makes another only {R_RS[2]}% of the time, the tour {T_RS[2]}%. The double comes on the hole itself.'), 1)
hr += '</div>'
S.append(paper(15, 'House Rules', f'— The house rules, ranked · the {EDITION}', 'Better than the tour on five.<br>The double and the birdie.', 'Each rule’s own measure', hr,
 'Rules 5 and 9: lower is better. Rule 8 is a reading, not graded; long par 4s = 400 yards and longer. Rule 11 needs pin positions.'))
# 16 CLUTCH FACTOR
th = lambda n: f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
cf = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
cf += tile('Clutch Rating', f"{fr(FAM['cr'])} of 18", f"holes kept a round · tour 14 · {th(RK['cr'])} of {RK['players']}")
cf += tile('Strokes Above The Cut', shots(FAM['sac']), f"a round · {th(RK['sac'])} of {RK['players']}", 'var(--g700)')
cf += tile('Comeback Factor', f"{FAM['cf']}", f"tour = 100 · {th(RK['cf'])} of {RK['players']}", 'var(--g700)')
cf += tile('Big Time Shots', f"{round(X['BTS'] * 4)} a week", 'tour 4 · winners 5')
cf += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
rowsC = [['After a bad shot, still made par (Ball Striking)', f"{CF['Ball Striking'][2]}%", f"{TCF['Ball Striking'][2]}%"], ['Par-saving putts from 5 ft+ (Putting)', f"{CF['Putting'][2]}%", f"{TCF['Putting'][2]}%"],
         ['No bogey in the 3 holes after one (Response)', f"{CF['Response'][2]}%", f"{TCF['Response'][2]}%"], ['Trouble held to bogey (Damage Control)', f"{CF['Damage Control'][2]}%", f"{TCF['Damage Control'][2]}%"],
         ['Holes with a bad shot, a round', fr(FAM['tests']), '4½'], ['Bad shots saved for par', f"{FAM['saved']*100:.0f}%", '59%'],
         ['Holes won–lost · every rule kept', f"{WL['kept']['win']}–{WL['kept']['loss']}", f"{wp(WLT['kept'])}% won"], ['Holes won–lost · a rule not kept', f"{WL['not']['win']}–{WL['not']['loss']}", f"{wp(WLT['not'])}% won"]]
cf += card('The Clutch Factor stats and Rule Plus/Minus', tbl(['', 'Fowler', 'Tour'], rowsC, 1), 1.45)
sp = FAM['sacParts']
assert CF['Damage Control'][2] < TCF['Damage Control'][2] and FAM['tests'] > 4.5 and FAM['saved'] > .59
cf += card('The read', bd(f"<b>He gets into trouble more than the tour</b> ({fr(FAM['tests'])} holes a round with a bad shot, the tour 4½) <b>and gets out of it more</b>: {FAM['saved']*100:.0f}% saved for par, the tour 59%.") + bd(f"<b>The one that gets away is the damage</b>: trouble held to a bogey {CF['Damage Control'][2]}% of the time, the tour {TCF['Damage Control'][2]}%. That is the double.") + bd(f"<b>Rule Plus/Minus:</b> a hole is won when he beats the field’s average on it that day. Keep every rule and he wins {wp(WL['kept'])}% of the holes he doesn’t tie (tour {wp(WLT['kept'])}%): about {round(KR)} such holes a round, worth about {shots(GAIN)}. A rule not kept, he wins {wp(WL['not'])}%: about {round(NKR)} holes a round that give back about {shots(GIVE)}."), 1)
cf += '</div>'
S.append(paper(16, 'Clutch Factor', '— The Clutch Factor', 'He saves more than the tour.<br>The damage is the leak.', f"Ranks among {RK['players']} players with 12+ rounds", cf,
 f'Rule Plus/Minus = his score against the field’s average on the same hole, the same round (pgatour.com course stats), all {NR} rounds; ties are neither. Ranks: the 36-event study’s players with 12 rounds or more, his own study weeks taken out, his season added. Big Time Shot = an approach from 40+ yards, a par-3 tee shot or a short par-4 drive that finishes inside 6 feet or in the hole; a week = 4 rounds.'))
# 17 EVENT BY EVENT
def erow(e):
    nm = e['name'] + (' ★' if e['maj'] else '') + (' · ' + NOSHOT[e['id']] if e['id'] in NOSHOT else '')
    return [nm, e['pos'], ' '.join(map(str, e['rs'])), f"{e['toPar']:+d}" if e['toPar'] else 'E', sh(e['vs']), f"{e['worst']:+d}" if e['worst'] else 'E']
def tbl_s(head, rows):
    th_ = ''.join(f'<th style="text-align:{"left" if i < 1 else "right"};padding:3px 6px;font-family:var(--fm);font-size:8.4px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink5);font-weight:500;border-bottom:1px solid var(--bs);">{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:{"left" if i < 1 else "right"};padding:1.7px 6px;font-size:10px;line-height:1.2;border-bottom:1px solid var(--bs);color:{"var(--ink9)" if i == 4 else "var(--ink7)"};{"font-weight:700;" if i == 4 else ""}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<table style="width:100%;border-collapse:collapse;"><tr>{th_}</tr>{tr}</table>'
tw = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
tw += card('Every event of 2026 · official scores', tbl_s(['Event', 'Finish', 'Rounds', 'To par', 'vs field', 'Worst'], [erow(e) for e in EV]), 1.75)
tw += card('The read', bd(f"<b>Through the Truist</b> (11 events): {T10_1} top-10s, the T2 at the Truist, {CUT1} missed cuts, {shots(VS1)} a round better than the field.") + bd(f"<b>From the PGA Championship to the Hero</b> (12 events): {T10_2} top-10, {CUT2} missed cuts, {shots(-VS2)} a round worse than the field.") + bd(f"<b>Best week</b>: the {best['name']}, {shots(best['vs'])} a round better than the field. <b>The hardest</b>: the Memorial, {MEM['rs'][0]}–{MEM['rs'][1]}.") + bd(f"<b>The Hero</b>: {'–'.join(map(str, HERO['rs']))}, {HERO['pos']}th of 20, {shots(-HERO['vs'])} a round behind the field."), 1)
tw += '</div>'
S.append(paper(17, 'Event By Event', f'— His {NEV} events, side by side', 'Better than the field<br>until May.', f'{ALLR} rounds · {NEV} events', tw,
 'vs field = the field’s average score that round minus his, averaged over his rounds, in shots (+ = better). Worst = his highest round against par. ★ = major. The Open published no shot data; The American Express R1–R2 had no shot tracking. The Hero World Challenge is unofficial (20 players, no cut).'))
# 18 THE ORDER OF WORK
def ow(tag, name, state, plan, lead=False):
    sty = 'background:color-mix(in oklch,var(--lime) 13%,transparent);border-color:var(--lime6);' if lead else ''
    return f'<div class="blw" style="padding:8px 13px;{sty}"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:3px;"><span class="mono" style="font-size:10px;color:var(--lime4);letter-spacing:.06em;">{tag}</span><span class="dsp" style="font-size:14px;color:#fff;">{name}</span><span class="mono" style="font-size:10px;color:var(--g300);margin-left:auto;">{state}</span></div><p class="bdw" style="font-size:11.3px;line-height:1.36;color:var(--g100);">{plan}</p></div>'
PLAN = {('nn', 3): f"One exact lay-up yardage in 75–100 ({B75['gpct']}% greens), never 40–74 ({B40['gpct']}% from there). He leaves one {ev(DZ / NR).replace('one ', '')}, fewer than the tour.",
        ('nn', 4): f"The penalty stands in: {PEN} in {NR} rounds, {C['tee']['Penalty']} off the tee. Two clubs only: the one that clears by 15, the one that stops 15 short.",
        ('nn', 5): f"High stress in {HIGHP}% of rounds (tour {tH}%); the tee shot goes first in {cz.get('fairways',0)} of {NR}. The club that keeps the miss on the grass.",
        ('hr', 3): f"The 101–120 and 121–140 yard irons: {ap(C,'101–120')['gpct']}% and {ap(C,'121–140')['gpct']}% of greens, the tour {ap(T,'101–120')['gpct']}% and {ap(T,'121–140')['gpct']}%. The middle of the green.",
        ('hr', 4): f"Already better than the tour ({R_24[2]}% to {T_24[2]}%); every first putt from 24 feet left within a tenth.",
        ('hr', 5): f"From a bad lie, the club back to the short grass, never the wood: {BADLIE[0]} times in {NR} rounds (clubs from the bag, an estimate). A double {ev(DPR)} today.",
        ('hr', 7): f"Birdie on {R_BC[2]}% of greens hit (tour {T_BC[2]}%). It follows rule 3: the iron inside 40 feet.",
        ('hr', 10): f"Every par-5 lay-up in the fairway: {R_LU[2]}% today, the tour {T_LU[2]}%."}
items = WO['items']
Lw = '<div style="display:flex;flex-direction:column;gap:6px;flex:1;min-height:0;"><div class="kick" style="color:var(--lime4);font-size:9px;">First · the non-negotiables, in order</div>'
for i, it in enumerate(x for x in items if x['kind'] == 'nn'): Lw += ow(f"NN {it['n']}", it['name'], it['number'].replace(' rounds kept', ' kept'), PLAN[('nn', it['n'])], i == 0)
Lw += f'<div class="blw" style="padding:8px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Counted from the bag · an estimate</div><p class="bdw" style="font-size:11.3px;line-height:1.36;color:var(--g100);">Non-negotiable 1: kept in {NNG[1]["kept"]} of {LBR} rounds with a lay-back. Non-negotiable 2: kept in {NNG[2]["kept"]} of {NR}. Counts, not items of work, until his own yardages are on file.</p></div></div>'
Rw = '<div style="display:flex;flex-direction:column;gap:6px;flex:1;min-height:0;"><div class="kick" style="color:var(--lime4);font-size:9px;">Then · the house rules, by rank, short of the standard</div>'
for it in (x for x in items if x['kind'] == 'hr'): Rw += ow(f"HR {it['n']}", it['name'], it['number'], PLAN[('hr', it['n'])])
Rw += '<div class="blw" style="padding:8px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Leave alone</div><p class="bdw" style="font-size:11.3px;line-height:1.36;color:var(--g100);">House rules 1 (inside 6 feet), 2 (par 5s on in three), 6 (the short game) and 9 (the reset hole).</p></div>'
Rw += '</div>'
S.append(dark(18, 'The Order Of Work', '— The non-negotiables first, then the house rules by rank', 'Fix them in order.', 'Read by automation/work-order.js', '<div style="display:flex;gap:14px;flex:1;min-height:0;">' + Lw + Rw + '</div>'))
# 19 RICKIE AGAINST SCOTTIE · THE NUMBERS
f1 = lambda v: fr(v); fe = lambda v: ev(v).replace('one every ', '1 every ').replace(' rounds', ''); pc_ = lambda v: f'{v:.0f}%'
TSUM = dict(vsm=None, worst=None, gir=sT['greens'], a40=T_40[2], bc=T_BC[2], three=sT['threePuttsPerRound'], out=sT['teeOutPerRound'],
            sg6=T_SG[2], in6=T_IN6[2], p5=T_P5[2], l24=T_24[2], dbl=TDPR, cr=14.4, cf=100, sac=PMT['strokesAboveCutTour'], bird=None, wk=wp(WLT['kept']))
CMP = [('Better than the field, shots a round', 'vsm', sh, True), ('Worst round of the week, over par', 'worst', f1, False), ('Tee shots out of play a round', 'out', f1, False),
       ('Greens in regulation a round', 'gir', f1, True), ('Birdies a round', 'bird', f1, True), ('Approach on the green inside 40 ft · rule 3', 'a40', pc_, True),
       ('Birdie or better, of greens hit · rule 7', 'bc', pc_, True), ('Par 5s on the green in 3 · rule 2', 'p5', pc_, True), ('Short game inside 6 ft · rule 6', 'sg6', pc_, True),
       ('Holed from 6 ft and in · rule 1', 'in6', pc_, True), ('Long first putts left close · rule 4', 'l24', pc_, True), ('A three-putt, every … rounds', 'three', fe, False),
       ('A double bogey, every … rounds', 'dbl', fe, False), ('Clutch Rating · holes kept of 18', 'cr', f1, True), ('Comeback Factor · tour 100', 'cf', lambda v: f'{v:.0f}', True),
       ('Strokes Above The Cut, shots a round', 'sac', f1, True), ('Rule Plus/Minus · clean holes won', 'wk', pc_, True)]
LEADS = [k for _, k, fn, hi in CMP if fn(XS[k]) != fn(YS[k]) and (XS[k] > YS[k] if hi else XS[k] < YS[k])]
assert {'in6', 'l24'} <= set(LEADS) and len(LEADS) <= 4, LEADS
def mark(k, v, fn): s = fn(v); return f'<b style="color:var(--g700);">{s}</b>' if k in LEADS else s
cm = [[lbl, mark(k, XS[k], fn), fn(YS[k]), fn(TSUM[k]) if TSUM.get(k) is not None else ('par' if k == 'worst' else ('—' if k == 'bird' else 'level'))] for lbl, k, fn, hi in CMP]
GAP = YS['vsm'] - XS['vsm']
vs = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
vs += card('Rickie against Scottie · 2026 PGA TOUR, the same engine', tbl(['', 'Fowler', 'Scheffler', 'Tour'], cm, 1) + f'<p class="fn" style="margin-top:6px;">Shot by shot: Fowler {XS["n"]} rounds, Scheffler {YS["n"]}. Green = Rickie ahead of Scottie.</p>', 1.75)
vs += card('The read', bd(f"<b>{shots(GAP)} a round apart</b> against the field: Scottie {shots(YS['vsm'])} a round better than the field, Rickie {shots(XS['vsm'])}.") + bd(f"<b>On the green Rickie is level or ahead</b>: {XS['in6']}% from 6 feet and in to {YS['in6']}%, long putts left close {XS['l24']}% to {YS['l24']}%.") + bd(f"<b>The gap is before the green</b>: {fr(YS['gir'])} greens a round to {fr(XS['gir'])}, {fr(YS['bird'])} birdies a round to {fr(XS['bird'])}.") + bd(f"<b>And the double</b>: Scottie {ev(YS['dbl'])}, Rickie {ev(XS['dbl'])}."), 1)
vs += '</div>'
S.append(paper(19, 'Rickie vs Scottie', '— The comparison · Rickie Fowler against Scottie Scheffler', 'Level on the green.<br>Two shots before it.', 'One engine, two seasons', vs,
 f'Both seasons graded from ShotLink by the same engine against the {EDITION}: Scheffler {YS["nev"]} events, {YS["allr"]} rounds (through the TOUR Championship, and his Hero win); Fowler {XS["nev"]} events, {XS["allr"]} rounds, the Hero included for both. Tour = the 36-event study.'))
# 20 WHERE THE TWO SHOTS GO
BADK = [('tee out of play', 'Tee shot out of play'), ('approach 160 in off green', 'Approach from 160 in, missed green'), ('short game off green', 'Chip or pitch, missed green'), ('short putt', 'Putt from 6 ft and in, missed'), ('three-putt', 'Three-putt')]
per10 = lambda v: str(round(10 * v))
rb = [[lbl, per10(XS['bad'][k]), per10(YS['bad'][k])] for k, lbl in BADK]
PARTS = [('birdies', 'Birdies'), ('comebacks', 'Comebacks (saves after a bad shot)'), ('fewerLost', 'Fewer holes lost'), ('fewerBad', 'Fewer bad shots')]
rs_ = [[lbl, fr(XS['sacParts'][k]), fr(YS['sacParts'][k])] for k, lbl in PARTS]
rs_.append(['<b>Shots a round better than the cut line</b>', f"<b>{fr(XS['sac'])}</b>", f"<b>{fr(YS['sac'])}</b>"])
BG = YS['sacParts']['birdies'] - XS['sacParts']['birdies']; SACG = YS['sac'] - XS['sac']
assert BG > SACG / 2 and XS['bad']['short putt'] < YS['bad']['short putt'] and XS['bad']['short game off green'] > YS['bad']['short game off green']
wg = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
wg += '<div style="flex:1.6;display:flex;flex-direction:column;gap:12px;min-height:0;">'
wg += card('Bad shots every 10 rounds', tbl(['', 'Fowler', 'Scheffler'], rb, 1), 1)
wg += card('Shots a round better than a cut-line player, part by part', tbl(['', 'Fowler', 'Scheffler'], rs_, 1), 1)
wg += '</div>'
wg += card('The read', bd(f"<b>Birdies are more than half the gap</b>: about {fr(BG)} of the {shots(SACG)} a round between them. Scottie makes {fr(YS['bird'])} birdies a round, Rickie {fr(XS['bird'])}, and it starts with greens hit.") + bd(f"<b>Rickie misses fewer short putts</b>: {per10(XS['bad']['short putt'])} every 10 rounds to Scottie’s {per10(YS['bad']['short putt'])}. <b>He has more chips that miss the green</b> ({per10(XS['bad']['short game off green'])} to {per10(YS['bad']['short game off green'])}) and more tee shots out of play ({per10(XS['bad']['tee out of play'])} to {per10(YS['bad']['tee out of play'])}).") + bd(f"<b>What Rickie takes from Scottie, in order</b>: the 101–140 yard iron on the green ({YS['app']['121–140']}% from 121–140 to his {XS['app']['121–140']}%); the bad hole held to a bogey; the chip that finds the green first."), 1)
wg += '</div>'
S.append(paper(20, 'Where The Two Shots Go', '— The comparison · where the shots go', 'The birdie and the double.<br>Not the putter.', 'Strokes Above The Cut, part by part', wg,
 'Bad shot = a tee shot out of play on a par 4 or 5, an approach from 160 yards in that misses the green, a chip or pitch from 50 yards in that misses the green, a miss from 6 feet and in, a three-putt. Strokes Above The Cut = shots a round better than a player who finishes around the cut line.'))
# 21 CLOSE
S.append(f'''<section data-label="Close" data-screen-label="21" style="background:var(--g950);color:#fff;display:flex;flex-direction:column;justify-content:space-between;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.12;"><ellipse cx="830" cy="180" rx="520" ry="330" stroke="#5BD891" stroke-width="1.2"/><ellipse cx="200" cy="700" rx="380" ry="250" stroke="#B4EA32" stroke-width="1.1"/></svg>
  <div style="position:relative;padding:52px 64px 0;"><div class="lock"><div><div class="wm"><span style="color:#fff;">RCGreen</span><span style="color:var(--g400);">light</span></div><div class="desc" style="color:var(--g300);">State of the Game · Rickie Fowler</div></div></div></div>
  <div style="position:relative;padding:0 64px;">
    <h2 class="dsp" style="font-size:60px;line-height:1.0;color:#fff;margin-bottom:24px;">The putter is ready.<br><span style="color:var(--lime);">Hold the bad hole<br>to a bogey.</span></h2>
    <p style="font-size:17px;line-height:1.5;color:var(--g200);max-width:800px;">{ALLR} rounds of the 2026 season, {NR} shot by shot, the Hero included. His own club yardages would turn the bag estimate into his numbers; the pin sheets would grade house rule 11. Prepared for Butch Harmon.</p>
  </div>
  <div style="position:relative;padding:0 64px 44px;"><div class="kick" style="color:var(--g300);">Every number ends with a choice</div></div>
</section>''')
# 22 THE GAME PLAN
def f_(nm, col, t, p): return f'<div class="f"><span class="nm" style="color:{col};">{nm}</span><div><div class="t">{t}</div><p>{p}</p></div></div>'
def a_(n, t, p, r): return f'<div class="a"><span class="n">{n}</span><div><div class="t">{t}</div><p>{p}</p><div class="r">{r}</div></div></div>'
found = (f_(f"{R_IN6[2]}%", 'var(--g600)', 'Holed from 6 feet and in.', f"The tour {T_IN6[2]}%; a three-putt {ev(sC['threePuttsPerRound'])}, the tour {ev(sT['threePuttsPerRound'])}.")
         + f_(f"{DBL}", 'var(--bogT)', f'Doubles in {NR} rounds.', f"One {ev(DPR).replace('one ', '')}; the tour {ev(TDPR)}, with more bogeys than him.")
         + f_(f"{fr(sC['teeOutPerRound'])}", 'var(--bogT)', 'Tee shots out of play a round.', f"The tour {fr(sT['teeOutPerRound'])}; the first link in {cz.get('fairways',0)} of {NR} rounds.")
         + f_(f"{ap(C,'121–140')['gpct']}%", 'var(--bogT)', 'Greens from 121–140 yards.', f"The tour {ap(T,'121–140')['gpct']}%; from 101–120 {ap(C,'101–120')['gpct']}% to {ap(T,'101–120')['gpct']}%.")
         + f_(sh(VS1), 'var(--g600)', 'A round better than the field, to May.', f"Then {shots(-VS2)} a round behind from the PGA Championship to the Hero."))
work = (a_(1, 'The lay-up number.', f"One yardage in 75–100 ({B75['gpct']}% greens), never 40–74, never 121+.", 'Non-negotiable 3 · Never leave 40–74 yards')
        + a_(2, 'Two clubs at a hazard.', 'The one that clears by 15 and the one that stops 15 short; the tee club that keeps the miss on the grass.', 'Non-negotiables 4 and 5')
        + a_(3, 'The short iron finds the green.', f"The 101–120 and 121–140 yard bands: the middle of the green, the long side / open side as the miss. Birdie or better on {R_BC[2]}% of greens today.", 'House rules 3 and 7 · Approach inside 40 feet · Birdie conversion')
        + a_(4, 'Take the bogey before the double.', 'From a bad lie, the club back to the short grass. Every par-5 lay-up in the fairway.', 'House rules 5 and 10'))
gp = f'''<section data-label="The Game Plan" data-screen-label="22" class="gp" style="background:var(--paper);color:var(--ink9);">
  <div style="position:absolute;inset:0;padding:30px 40px 22px;display:flex;flex-direction:column;">
    <div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px solid var(--bs);padding-bottom:12px;margin-bottom:12px;">
      <div><div class="kick" style="color:var(--g700);margin-bottom:8px;">Rickie Fowler · 2026 season · the order of work</div><h2 class="h2" style="font-size:34px;">The Game Plan.</h2><p style="font-size:13.5px;color:var(--ink7);margin-top:7px;max-width:660px;line-height:1.45;">What we found in his season, the work in order, and what he already has. The story behind every number is in the pages before this one.</p></div>
      <div style="text-align:right;"><div style="font-family:var(--fd);font-weight:800;font-size:18px;letter-spacing:-.02em;"><span style="color:var(--ink9);">RCGreen</span><span style="color:var(--g600);">light</span></div><div class="kick" style="color:var(--ink5);font-size:8.5px;margin-top:5px;">Every number ends with a choice</div></div>
    </div>
    <div style="display:flex;gap:14px;flex:1;min-height:0;">
      <div class="card" style="flex:1.05;padding:12px 16px;display:flex;flex-direction:column;">
        <div class="kick" style="color:var(--g700);font-size:9px;margin-bottom:2px;">What we found</div>
        {found}
      </div>
      <div style="flex:1;display:flex;flex-direction:column;gap:12px;min-height:0;">
        <div style="background:var(--g950);border-radius:16px;padding:12px 16px;flex:1;display:flex;flex-direction:column;">
          <div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:2px;">The work, in order</div>
          {work}
        </div>
        <div style="display:flex;gap:12px;">
          <div class="card" style="flex:1;padding:10px 13px;"><div class="kick" style="color:var(--g700);font-size:8.6px;margin-bottom:5px;">What he already has</div><p style="font-size:11px;line-height:1.42;color:var(--ink7);">Short putts and long-putt speed, better than the tour. Par 5s on in three and the reset hole: leave alone.</p></div>
          <div class="card" style="flex:1;padding:10px 13px;"><div class="kick" style="color:var(--g700);font-size:8.6px;margin-bottom:5px;">What would sharpen it</div><p style="font-size:11px;line-height:1.42;color:var(--ink7);">His own stock yardages (rules 1 and 2 now use the tour-average bag) and the pin sheets (house rule 11).</p></div>
        </div>
      </div>
    </div>
    <p class="fn" style="margin-top:9px;">2026 PGA TOUR season: {ALLR} rounds in {NEV} events, {NR} shot by shot, the Hero World Challenge included, graded against the {EDITION} and the Clutch Factor. Tour = the 36-event winners-vs-field study. Prepared for Butch Harmon.</p>
  </div>
</section>'''
S.append(gp)
S = [re.sub(r'data-screen-label="\d+"', f'data-screen-label="{i+1:02d}"', x, count=1) for i, x in enumerate(S)]
html = head + '\n\n'.join(S) + '\n\n</deck-stage>\n</body>\n</html>\n'
# no decimals on the slides: strip tags/scripts/styles and look for a digit.digit in what a reader sees (slides 1–2, 8–22; the primer is shared)
vis = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', '\n'.join(S[:2] + S[7:]), flags=re.S); vis = re.sub(r'<[^>]+>', ' ', vis)
DEC = sorted(set(re.findall(r'\d\.\d', vis))); assert not DEC, DEC
open(OUT, 'w').write(html)
print('ok', len(S), 'slides', dict(worst=round(WORST, 2), wvo=round(WVO, 2), vsm=round(VSM, 2), vs1=round(VS1, 2), vs2=round(VS2, 2), leads=LEADS, gap=round(GAP, 2), nn1=NNG[1], nn2=NNG[2], badlie=BADLIE))
subprocess.run(["node", "/home/user/rc-greenlight/research/season-2026/players/race.js", OUT], check=True)
