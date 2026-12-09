# Rickie Fowler · State of the Game (2026 PGA TOUR season), the 2027 House Rules (internal stamp v20.2) + the Clutch Factor, in YARDS.
# Owner 2026-12-09: "can you do a deep dive report for Rickie Fowler from shotlink" · "State of the game report I mean" · "Then compare
# Rickie to Scottie in a slide or two at the end". Template = the Scottie Scheffler State of the Game (build_scheffler.py), slide 18 = the
# order of work (automation/work-order.js), 19–20 = Rickie against Scottie, both read by sotg_data.py from their own graded folders.
# Data (RCProjects data/players-2026/rickie-fowler-2026.tgz): 22 events, 78 rounds (official results, pgatour.com; the Hero World
# Challenge, unofficial, left out); 74 shot by shot (ShotLink via the parse.bot scraper), 72 graded: The American Express R1–R2 were on
# courses with no shot tracking (no lies), left out as for Scheffler; The Open published no shot data (scores only).
# Recipe: convert_player.js fowler.json → grade.js csv <tour csv> out 150 yd → cam-smith/clutch.py → scheffler_rpm.js → this → race.js.
import json, re, statistics as St, os, sys, collections, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); SE = '/home/user/rc-greenlight/research/season-2026'   # the shared generators (helpers, primer, race.js) stay in rc-greenlight
sys.path.insert(0, HERE); import sotg_data as D
SPR = '/tmp/claude-0/s/393309832847/scratchpad/'
SP, SSP = SPR + 'fowler/', SPR + 'scottie/'
OUT = os.environ.get('OUT', SPR + 'fowler/Rickie Fowler - State of the Game 2026.html')
KIRIL = '/home/user/rc-greenlight/deliverables/Kiril Engeli Poretti - State of the Game.html'
TOUR_ROWS = SP + 'out-tour/rows.json'
X = D.load(SP, 'Rickie Fowler', TOUR_ROWS); Y = D.load(SSP, 'Scottie Scheffler', TOUR_ROWS)
XS, YS = D.summary(X), D.summary(Y)
FAM, C, T, sC, sT = X['FAM'], X['C'], X['T'], X['sC'], X['sT']
NR, NRT = X['NR'], X['NRT']
inplay, tp, ap, pt = D.inplay, D.tp, D.ap, D.pt
pr = lambda a, b: f'{a / b:.2f}'
src = open(KIRIL).read()
head = src[:src.index('<section')].replace('Kiril Engeli Poretti', 'Rickie Fowler')
head = re.sub(r'<title>.*?</title>', '<title>Rickie Fowler · State of the Game</title>', head, flags=re.S)
exec(open(SE + '/cam-smith/_helpers.py').read())
EDITION = '2027 House Rules'
# ---- the counts
R_IN6, T_IN6, R_36, T_36 = X['IN6'], X['T_IN6'], X['I36'], X['T_I36']
R_P5, T_P5, R_40, T_40, R_24, T_24 = X['P5'], X['T_P5'], X['A40'], X['T_A40'], X['L24'], X['T_L24']
DBL, TDBL, R_SG, T_SG, R_BC, T_BC = X['DBL'], X['T_DBL'], X['SG'], X['T_SG'], X['BC'], X['T_BC']
R_LP4, T_LP4, R_RS, T_RS, R_LU, T_LU = X['LP4'], X['T_LP4'], X['RS'], X['T_RS'], X['LU'], X['T_LU']
R_WG, R_FW, R_CH, T_FW, T_CH = X['WG'], X['FW'], X['CH'], X['T_FW'], X['T_CH']
DZ, TDZ, PEN, TPEN, BOG, TBOG = X['DZ'], X['T_DZ'], X['PEN'], X['T_PEN'], X['BOG'], X['T_BOG']
CF, TCF, RK = X['CF'], X['T_CF'], X['RK']
WL, WLT = X['WL'], D.J(SE + '/forrest/wl_tour.json'); wp = X['wp']
PM, PMT = X['PMH'], X['PMT']
KR, NKR = PM['holesKept'] / NR, PM['holesBroken'] / NR; GAIN, GIVE = KR * PM['kept'], NKR * abs(PM['broken'])
SGF, SGB, SGR = C['sg']['Fairway'], C['sg']['Bunker'], C['sg']['Rough']; TSGF, TSGB, TSGR = T['sg']['Fairway'], T['sg']['Bunker'], T['sg']['Rough']
B40, TB40, B75 = ap(C, '40–74'), ap(T, '40–74'), ap(C, '75–100')
FWP = sC['fairwaysPct']
assert X['RPM']['season']['rulePlusMinusRounds'] == NR and not X['RPM']['skip']
# ---- every round of the season (official results + each event leaderboard's field average for that round)
MAJ = {'R2026033', 'R2026026', 'R2026100'}
NOSHOT = {'R2026100': 'scores only', 'R2026002': 'R1–R2 untracked'}
SHORT = {'R2026002': 'The American Express', 'R2026003': 'Phoenix Open', 'R2026005': 'Pebble Beach Pro-Am', 'R2026007': 'Genesis Invitational',
         'R2026009': 'Arnold Palmer Invitational', 'R2026011': 'THE PLAYERS', 'R2026020': 'Houston Open', 'R2026041': 'Valero Texas Open',
         'R2026012': 'RBC Heritage', 'R2026556': 'Cadillac Championship', 'R2026480': 'Truist Championship', 'R2026033': 'PGA Championship',
         'R2026021': 'Charles Schwab Challenge', 'R2026023': 'the Memorial', 'R2026026': 'U.S. Open', 'R2026034': 'Travelers',
         'R2026030': 'John Deere Classic', 'R2026100': 'The Open', 'R2026524': 'Rocket Classic', 'R2026027': 'FedEx St. Jude',
         'R2026028': 'BMW Championship', 'R2026527': 'Baycurrent Classic'}
EV = X['EV']
for e in EV: e['name'] = SHORT[e['id']]; e['maj'] = e['id'] in MAJ
ALLR, NEV, OVER, WORST, WVO, VSM, BETTER, PARW = X['ALLR'], X['NEV'], X['OVER'], X['WORST'], X['WVO'], X['VSM'], X['BETTER'], X['PARW']
assert NR == 72 and ALLR == 78 and NEV == 22, (NR, ALLR, NEV)
TOP10, CUTS = X['TOP10'], X['CUTS']
best = max(EV, key=lambda e: e['vs']); low = min(EV, key=lambda e: e['vs']); NBEAT = sum(e['vs'] > 0 for e in EV)
MJ = [e for e in EV if e['maj']]; OT = [e for e in EV if not e['maj']]
VS_MAJ = St.mean(a - b for e in MJ for a, b in zip(e['fa'], e['rs'])); VS_OT = St.mean(a - b for e in OT for a, b in zip(e['fa'], e['rs']))
# the season in two halves: through the Truist Championship (his T2, 10 May) and from the PGA Championship on
H1IDS = ['R2026002', 'R2026003', 'R2026005', 'R2026007', 'R2026009', 'R2026011', 'R2026020', 'R2026041', 'R2026012', 'R2026556', 'R2026480']
H1 = [e for e in EV if e['id'] in H1IDS]; H2 = [e for e in EV if e['id'] not in H1IDS]
VS1 = St.mean(a - b for e in H1 for a, b in zip(e['fa'], e['rs'])); VS2 = St.mean(a - b for e in H2 for a, b in zip(e['fa'], e['rs']))
T10_1 = sum(1 for e in H1 if e['pos'].lstrip('T').isdigit() and int(e['pos'].lstrip('T')) <= 10); T10_2 = TOP10 - T10_1
CUT1 = sum(1 for e in H1 if e['pos'] == 'CUT'); CUT2 = CUTS - CUT1
assert VS1 > 1 and VS2 < 0 and len(H1) == 11 and len(H2) == 11
MEM = next(e for e in EV if e['id'] == 'R2026023'); TRU = next(e for e in EV if e['id'] == 'R2026480')
assert best['id'] == 'R2026480' and low['id'] == 'R2026023'
DPR, TDPR = DBL / NR, TDBL / NRT; BPR, TBPR = BOG / NR, TBOG / NRT
assert DPR > TDPR and BPR < TBPR, 'the doubles claim does not hold'
ahead = [a['band'] for a, c in zip(C['app'], T['app']) if a['gpct'] > c['gpct']]
behind = [a['band'] for a, c in zip(C['app'], T['app']) if a['gpct'] < c['gpct']]
assert set(behind) == {'40–74', '101–120', '121–140', '161–180'} and set(ahead) == {'141–160', '181–200', '201–220'}, (ahead, behind)
assert R_IN6[2] > T_IN6[2] and R_36[2] > T_36[2] and sC['threePuttsPerRound'] < sT['threePuttsPerRound'] and R_24[2] > T_24[2]
assert SGB['on'] < TSGB['on'] and SGR['on'] < TSGR['on'] and sC['teeOutPerRound'] > sT['teeOutPerRound']
# ---- the order of work = automation/work-order.js on the counted season page (the one door)
WO = json.loads(subprocess.run(['node', '-e', "const W=require('/home/user/rc-greenlight/automation/work-order.js');console.log(JSON.stringify(W.fromPage(require(process.argv[1]))))", SP + 'out/page.json'], capture_output=True, text=True, check=True).stdout)
for i in WO['items'] + WO['leaveAlone']:
    if i['kind'] == 'house': i['kind'], i['n'] = 'hr', i['rank']
WOK = [(i['kind'], i['n']) for i in WO['items']]
assert WOK == [('nn', 3), ('nn', 4), ('nn', 5), ('hr', 3), ('hr', 4), ('hr', 7), ('hr', 10)], WOK
LEAVE = [i['n'] for i in WO['leaveAlone'] if i['kind'] == 'hr']; assert LEAVE == [1, 2, 6, 9], LEAVE
tL = round(100 * sT['levels']['LOW STRESS'] / sT['rounds']); tM = round(100 * sT['levels']['MEDIUM STRESS'] / sT['rounds']); tH = 100 - tL - tM
HIGHP = round(100 * sC['levels']['HIGH STRESS'] / sC['rounds'])
S = []
# 01 COVER
S.append(f'''<section data-label="Cover" data-screen-label="01" style="background:var(--g950);color:#fff;display:flex;flex-direction:column;justify-content:space-between;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.12;"><ellipse cx="830" cy="180" rx="520" ry="330" stroke="#5BD891" stroke-width="1.2"/><ellipse cx="830" cy="180" rx="400" ry="240" stroke="#5BD891" stroke-width="1.1"/><ellipse cx="830" cy="180" rx="270" ry="155" stroke="#5BD891" stroke-width="1"/><ellipse cx="200" cy="700" rx="380" ry="250" stroke="#B4EA32" stroke-width="1.1"/><ellipse cx="200" cy="700" rx="240" ry="150" stroke="#B4EA32" stroke-width="1"/></svg>
  <div style="position:relative;padding:52px 64px 0;display:flex;justify-content:space-between;align-items:flex-start;">
    <div class="lock"><div><div class="wm"><span style="color:#fff;">RCGreen</span><span style="color:var(--g400);">light</span></div><div class="desc" style="color:var(--g300);">Course strategy · built on your numbers</div></div></div>
    <div class="kick" style="color:var(--g200);border:1px solid var(--bi);border-radius:999px;padding:9px 17px;">State of the Game · 2026 season · internal</div>
  </div>
  <div style="position:relative;padding:0 64px;margin-top:64px;">
    <div class="kick" style="color:var(--lime4);margin-bottom:20px;">Rickie Fowler · PGA TOUR 2026 · from ShotLink</div>
    <h1 class="dsp" style="font-size:80px;line-height:.92;color:#fff;margin-bottom:24px;">The putter is ahead<br><span style="color:var(--lime);">of the tour. The floor<br>is the double.</span></h1>
    <p style="font-size:17px;line-height:1.5;color:var(--g200);max-width:780px;">{TOP10} top-10s in {NEV} events, a runner-up at the Truist. Inside 6 feet, the long first putt and the three-putt are all ahead of the tour. The strokes go to the double bogey, the tee shot out of play and the iron from 101 to 140 yards.</p>
  </div>
  <div style="position:absolute;left:0;right:0;bottom:0;padding:0 64px 52px;display:flex;gap:14px;">
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Worst round of the week</div><div class="big mono" style="font-size:38px;color:var(--lime);">{WORST:+.1f}</div><div class="fnw" style="margin-top:4px;">to par · average of {NEV} events</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Holed inside 6 feet</div><div class="big mono" style="font-size:38px;color:var(--lime);">{R_IN6[2]}%</div><div class="fnw" style="margin-top:4px;">tour {T_IN6[2]}%</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Beat the field by</div><div class="big mono" style="font-size:38px;color:#fff;">{VSM:.1f}</div><div class="fnw" style="margin-top:4px;">strokes a round · {BETTER} of {ALLR} rounds</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Rounds studied</div><div class="big mono" style="font-size:38px;color:#fff;">{ALLR}</div><div class="fnw" style="margin-top:4px;">{NR} shot by shot · {NEV} events</div></div>
  </div>
</section>''')
# 02 THESIS
S.append(f'''<section data-label="The Thesis" data-screen-label="02" style="background:var(--g950);color:#fff;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.08;"><ellipse cx="528" cy="408" rx="540" ry="360" stroke="#5BD891" stroke-width="1.1"/><ellipse cx="528" cy="408" rx="380" ry="250" stroke="#5BD891" stroke-width="1"/></svg>
  <div style="position:absolute;inset:0;padding:56px 64px;display:flex;flex-direction:column;justify-content:center;">
    <div class="kick" style="color:var(--lime4);margin-bottom:22px;">The thesis</div>
    <h2 class="dsp" style="font-size:56px;line-height:1.02;color:#fff;margin-bottom:28px;">Fewer bogeys than the tour.<br>More doubles.<br>That is the whole floor.</h2>
    <p style="font-size:18px;line-height:1.5;color:var(--g100);max-width:850px;margin-bottom:22px;">On the green he is ahead: <b style="color:#fff;">{R_IN6[2]}% holed inside 6 feet</b> (tour {T_IN6[2]}%), <b style="color:#fff;">{sC['threePuttsPerRound']:.2f} three-putts a round</b> (tour {sT['threePuttsPerRound']:.2f}). He makes fewer bogeys than the tour, {BPR:.1f} a round to {TBPR:.1f}. But <b style="color:#fff;">{DBL} of them became doubles or worse</b>: {DPR:.2f} a round, the tour {TDPR:.2f}.</p>
    <p style="font-size:18px;line-height:1.5;color:var(--g100);max-width:850px;">Through the Truist (his T2) he beat the field by <b style="color:var(--lime4);">{VS1:.1f} a round</b>. From the PGA Championship on, the field beat him by {-VS2:.1f}. <b style="color:#fff;">The work is the floor: the bad hole held to a bogey, the tee shot kept on the grass, the short iron on the green.</b></p>
  </div>
</section>''')
sys.path.insert(0, SE + '/blades-brown'); import primer
S.extend(primer.primer(paper, dark, card, bd))
# 08 THE READ
def frow(name, a, b, note, good=True):
    col = 'var(--g700)' if good else 'var(--bogT)'
    return f'<div class="bl" style="display:flex;gap:12px;align-items:center;padding:11px 14px;"><div style="flex:1.2;"><div class="dsp" style="font-size:15px;color:var(--ink9);">{name}</div><div class="fn" style="margin-top:3px;">{note}</div></div><div class="big mono" style="font-size:24px;color:{col};width:110px;text-align:right;">{a}</div><div class="mono" style="font-size:12px;color:var(--ink5);width:110px;text-align:right;">tour {b}</div></div>'
read = '<div style="display:flex;gap:14px;flex:1;min-height:0;"><div style="flex:1.5;display:flex;flex-direction:column;gap:8px;">'
read += frow('Off the tee · out of play a round', f"{sC['teeOutPerRound']:.1f}", f"{sT['teeOutPerRound']:.1f}", f"par-4 and par-5 tee shots · {inplay(C)}% in play, fairways {FWP:.1f}%", False)
read += frow('Approach · on the green inside 40 ft', f'{R_40[2]}%', f'{T_40[2]}%', f"regulation approaches, house rule 3 · {sC['greens']:.1f} greens a round, tour {sT['greens']:.1f}", R_40[2] >= T_40[2])
read += frow('Around the green · inside 6 ft', f'{R_SG[2]}%', f'{T_SG[2]}%', f'chips and bunker shots, house rule 6 · from the sand on the green {SGB["on"]}%, tour {TSGB["on"]}%', R_SG[2] >= T_SG[2])
read += frow('Putting · holed inside 6 ft', f"{R_IN6[2]}%", f"{T_IN6[2]}%", f"house rule 1 · three-putts {sC['threePuttsPerRound']:.2f} a round, tour {sT['threePuttsPerRound']:.2f}")
read += '</div>'
read += card('Traditional stats · no tour line on these', bd(f"Scoring average <b>{X['TO_PAR']:+.1f}</b> to par, {ALLR} rounds") + bd(f"Birdies a round <b>{FAM['birdies']:.1f}</b>") + bd(f"Greens in regulation <b>{sC['greens']:.1f}</b> of 18") + bd(f"Putts per green hit <b>{sC['ppg']:.2f}</b>") + bd(f"Bogeys or worse a round <b>{pr(BOG, NR)}</b> (tour {pr(TBOG, NRT)})") + bd(f"Doubles or worse a round <b>{pr(DBL, NR)}</b> (tour {pr(TDBL, NRT)})"), 1)
read += '</div>'
S.append(paper(8, 'The Read', '— The read · four parts of the game against the tour', 'A tour ball-striker.<br>A better putter.', f'{NR} rounds shot by shot', read,
 'Tour = the 36-event winners-vs-field study (1,306 PGA TOUR rounds) graded by the same house-rules engine. He played in that study too: the tour line includes some of his own weeks.'))
# 09 THE FLOOR
fl = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
fl += tile('Worst round of the week, to par', f"{WORST:+.1f}", f'average of {NEV} events · the tour line is par', 'var(--bogT)')
fl += tile('Worst round vs his own average', f"+{WVO:.1f}", 'strokes · every event')
fl += tile('Rounds over par', f"{OVER} of {ALLR}", 'every round of the season')
fl += tile('Doubles or worse a round', f"{DPR:.2f}", f'{DBL} in {NR} rounds · tour {TDPR:.2f}', 'var(--bogT)')
fl += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
fl += card('What the purpose asks', bd('“The house rules exist to raise the floor: to make your worst round of the week better.”', 14) + bd('The tour line: “A winner’s worst day is a par day.”', 14) + bd(f"His worst day averages <b>{WORST:+.1f}</b>; in <b>{PARW} of {NEV}</b> events it was par or better. It sits <b>{WVO:.1f} strokes</b> above his own average for the week. <b>The house rules aim at this number first.</b>", 14), 1.2)
hi = sorted(((max(e['rs']) - e['par'], e['name'], max(e['rs'])) for e in EV), reverse=True)[:4]
fl += card('Where his highest rounds came', bd('His highest rounds against par: ' + ', '.join(f"{s} at the {n}" if not n.startswith(('the ', 'THE ')) else f"{s} at {n}" for d, n, s in hi) + '.') + bd(f"<b>The Memorial</b>: {MEM['rs'][0]} and {MEM['rs'][1]}, his one week {-MEM['vs']:.1f} strokes a round behind the field.") + bd(f"<b>The doubles</b>: fewer bogeys than the tour ({BPR:.1f} a round to {TBPR:.1f}) but more doubles ({DPR:.2f} to {TDPR:.2f}). One bad hole becoming two is where his floor goes.") + bd('<b>The lesson:</b> take the bogey before the double. From a bad spot, the shot back to the short grass.'), 1)
fl += '</div>'
S.append(paper(9, 'The Floor', '— The purpose · raise the floor', 'Fewer bogeys.<br>The doubles set the floor.', 'Every round, scores from the official results', fl,
 'Worst round = the highest score of each event, against that event’s par and against his own average that week (missed cuts: two rounds). Field average = every player who posted that round on the event leaderboard. Doubles and bogeys: the 72 shot-by-shot rounds.'))
# 10 OFF THE TEE
ot = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
ot += tile('Tee shots in play', f"{inplay(C)}%", f"tour {inplay(T)}% · par 4s and 5s")
ot += tile('Out of play a round', f"{sC['teeOutPerRound']:.1f}", f"tour {sT['teeOutPerRound']:.1f} · bunkers off the tee included", 'var(--bogT)')
ot += tile('Fairways', f"{FWP:.1f}%", f"tour {sT['fairwaysPct']:.1f}% · the line is 64%", 'var(--bogT)')
ot += tile('Penalties off the tee', f"{C['tee']['Penalty']}", f"in {NR} rounds · {tp(C,'Penalty')}% of tee shots, tour {tp(T,'Penalty')}%", 'var(--bogT)')
ot += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
rowsT = [[x, f"{tp(C,k)}%", f"{tp(T,k)}%"] for x, k in [('Fairway', 'Fairway'), ('Rough', 'Rough'), ('Bunker off the tee', 'Bunker'), ('Recovery lie (trees, waste, native)', 'Other'), ('Penalty', 'Penalty')]]
ot += card('Where the tee shot finished · par 4s and 5s', tbl(['', 'Fowler', 'Tour'], rowsT, 1), 1.2)
ot += card('The read', bd(f"<b>The fairway is the tour’s</b>: {tp(C,'Fairway')}% to the tour {tp(T,'Fairway')}%, {FWP:.1f}% against the 64% line.") + bd(f"<b>The miss is where it costs</b>: {tp(C,'Rough')}% in the rough (tour {tp(T,'Rough')}%), but more in the sand, the trees and the penalty: {sC['teeOutPerRound']:.1f} out of play a round to the tour’s {sT['teeOutPerRound']:.1f}.") + bd(f"<b>{C['tee']['Penalty']} tee-shot penalties</b> in {NR} rounds. The tee shot was the first link to break in {sC['cause'].get('fairways',0)} of his {NR} rounds.") + bd('<b>The lesson:</b> on the tight holes, the club that keeps the miss on the grass.'), 1)
ot += '</div>'
S.append(paper(10, 'Off The Tee', '— Off the tee · non-negotiables 1 and 5', 'Tour fairways.<br>A costlier miss.', 'Every tee shot in play · 64% fairways', ot,
 'In play = fairway, rough or the green off the tee. Out of play = a bunker, a recovery lie or a penalty (house rule 5). ShotLink names no club, so the lay-back rule is not measured.'))
# 11 APPROACH
rowsA = [[a['band'] + ' yd', f"{a['gpct']}%", f"{c['gpct']}%", f"{a['ft']:.0f} ft" if a['ft'] else '—', f"{c['ft']:.0f} ft" if c['ft'] else '—', str(a['n'])] for a, c in zip(C['app'], T['app'])]
apx = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
apx += card('Greens hit by distance · fairway and rough, par-3 tee shots included', tbl(['Yards', 'Fowler', 'Tour', 'His leave', 'Tour leave', 'Shots'], rowsA, 1), 1.55)
apx += card('The read', bd(f"<b>Ahead of the tour from 141 yards out</b>: {ap(C,'141–160')['gpct']}% from 141–160 (tour {ap(T,'141–160')['gpct']}%), {ap(C,'181–200')['gpct']}% from 181–200 (tour {ap(T,'181–200')['gpct']}%), {ap(C,'201–220')['gpct']}% from 201–220 (tour {ap(T,'201–220')['gpct']}%).") + bd(f"<b>Behind it with the shorter irons and wedges</b>: {ap(C,'101–120')['gpct']}% from 101–120 (tour {ap(T,'101–120')['gpct']}%), {ap(C,'121–140')['gpct']}% from 121–140 (tour {ap(T,'121–140')['gpct']}%), {ap(C,'161–180')['gpct']}% from 161–180 (tour {ap(T,'161–180')['gpct']}%).") + bd(f"From 40–74 yards {B40['gpct']}% of greens (tour {TB40['gpct']}%), and the leave {B40['ft']:.0f} feet to the tour’s {TB40['ft']:.0f}: one more reason to stay out of the dead zone.") + bd(f"House rule 3, approach inside 40 feet: <b>{R_40[2]}%</b>, tour {T_40[2]}%."), 1)
apx += '</div>'
S.append(paper(11, 'Approach Map', '— The approach ladder · greens hit', 'Long irons ahead.<br>The short irons are the work.', 'Scoring zone is 160 yards and in', apx,
 'Leave = the first putt’s length after a green hit. Bands are the published approach ladder; 221+ groups 221 and longer. Rough and fairway together.'))
# 12 AROUND THE GREEN
ag = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
ag += tile('Inside 6 ft · all', f'{R_SG[2]}%', f'house rule 6 · tour {T_SG[2]}%', 'var(--g700)')
ag += tile('Chips on the green', f"{R_CH[2]}%", f"{R_CH[0]} of {R_CH[1]} · tour {T_CH[2]}%", 'var(--bogT)')
ag += tile('Inside 6 ft · short grass', f"{SGF['in6']}%", f"tour {TSGF['in6']}% · {SGF['n']} chips", 'var(--g700)')
ag += tile('From the sand · on the green', f"{SGB['on']}%", f"tour {TSGB['on']}% · {SGB['n']} shots", 'var(--bogT)')
ag += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
rowsG = [[lie, f"{C['sg'][k]['on']}% · {C['sg'][k]['in6']}%", f"{T['sg'][k]['on']}% · {T['sg'][k]['in6']}%"] for lie, k in [('Short grass (fairway, fringe)', 'Fairway'), ('Rough', 'Rough'), ('Bunker', 'Bunker')]]
ag += card('Under 40 yd · on the green · inside 6 ft', tbl(['From', 'Fowler', 'Tour'], rowsG, 1), 1.3)
ag += card('The read', bd(f'<b>When it reaches the green, it is close</b>: {R_SG[2]}% of chips and bunker shots finished inside 6 feet, the tour {T_SG[2]}%; from the rough {SGR["in6"]}% to {TSGR["in6"]}%.') + bd(f'<b>The green is the work</b>: {SGR["on"]}% on from the rough (tour {TSGR["on"]}%) and {SGB["on"]}% from the sand (tour {TSGB["on"]}%). From short grass he is the tour, {SGF["on"]}%.') + bd(f'He needed it more: {sC["greenside"]:.1f} short-game shots a round, the tour {sT["greenside"]:.1f}. A chip that stays off the green is where a bogey becomes a double.'), 1)
ag += '</div>'
S.append(paper(12, 'Around The Green', '— Around the green · house rule 6', 'Close when it’s on.<br>The green first.', 'The green is the minimum · inside 6 ft is the target', ag,
 'A shot “inside 6 ft” = holed, or the next putt starts from 6 feet or less. Under 40 yd is the first band of the ladder. Recovery shots (trees, waste) are left out.'))
# 13 PUTTING
rowsP = [[(a['band'].replace('40–200', '40+')) + ' ft', f"{a['make']}%", f"{c['make']}%", str(a['n'])] for a, c in zip(C['putt'], T['putt'])]
pu = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
pu += tile('Holed inside 6 ft', f'{R_IN6[2]}%', f'{R_IN6[0]} of {R_IN6[1]} · tour {T_IN6[2]}%', 'var(--g700)')
pu += tile('Putts per green hit', f"{sC['ppg']:.2f}", f"the line is 1.72 · tour {sT['ppg']:.2f}", 'var(--bogT)')
pu += tile('Three-putts a round', f"{sC['threePuttsPerRound']:.2f}", f"tour {sT['threePuttsPerRound']:.2f}", 'var(--g700)')
pu += tile('Long putts left within a tenth', f"{R_24[2]}%", f"24 ft and out · tour {T_24[2]}%", 'var(--g700)')
pu += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
pu += card('Holed, by first-putt distance', tbl(['Feet', 'Fowler', 'Tour', 'Putts'], rowsP, 1), 1.2)
pu += card('The read', bd(f"<b>Inside 6 feet he is ahead</b>: {R_IN6[2]}% holed (tour {T_IN6[2]}%), {R_36[2]}% from 3–6 feet (tour {T_36[2]}%). Inside 3 feet, {pt(C,'0–3')['made']} of {pt(C,'0–3')['n']}.") + bd(f"<b>And the speed</b>: {R_24[2]}% of first putts from 24 feet and out finish within a tenth of the distance (tour {T_24[2]}%), {sC['threePuttsPerRound']:.2f} three-putts a round.") + bd(f"<b>The one gap is the middle distance</b>: {pt(C,'15–25')['make']}% from 15–25 feet, the tour {pt(T,'15–25')['make']}%. Putts per green hit {sC['ppg']:.2f}, just over the 1.72 line."), 1)
pu += '</div>'
S.append(paper(13, 'Putting', '— Putting · house rules 1 and 4', 'Ahead inside 6 feet.<br>Ahead on the speed.', 'Inside 6 ft is 100%', pu,
 'Make rates by every putt’s starting length. Putts per green hit counts greens in regulation only.'))
# 14 NON-NEGOTIABLES
def nn(n, name, ch, txt, hl=False):
    sty = 'border-color:var(--bog);background:color-mix(in oklch,var(--bog) 8%,#fff);' if hl else ''
    return f'<div class="bl" style="display:flex;gap:14px;align-items:flex-start;{sty}"><span class="mono" style="font-size:19px;font-weight:700;color:var(--ink4);width:20px;">{n}</span><div style="flex:1;"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:4px;"><span class="dsp" style="font-size:15px;color:var(--ink9);">{name}</span>{ch}</div><p class="bd" style="font-size:12px;">{txt}</p></div></div>'
cz = sC['cause']
nb = '<div style="display:flex;flex-direction:column;gap:8px;flex:1;min-height:0;">'
nb += nn(1, 'Lay back and you hit the fairway', chip('NOT MEASURED', 'a'), 'ShotLink names no club, so a lay-back cannot be told from a driver. The rule is left ungraded and says so.')
nb += nn(2, 'Wedges always find the green', chip('NOT KEPT'), f'<b>{R_WG[0]} of {R_WG[1]}</b> shots inside the wedge ceiling on the green ({R_WG[2]}%), read by distance: no stock yardages on file, so the tour study’s 150-yard ceiling. Chips, pitches and bunker shots {R_CH[2]}% (tour {T_CH[2]}%); full wedges from 40 yards {R_FW[2]}% (tour {T_FW[2]}%).', True)
nb += nn(3, 'Never leave 40–74 yards', chip('ATTENTION', 'a'), f'<b>{DZ} leaves</b> in {NR} rounds, {pr(DZ, NR)} a round (tour {pr(TDZ, NRT)}): fewer than the tour, kept in {WO["items"][0]["number"].split(" rounds")[0]} rounds. From there {B40["gpct"]}% of greens (tour {TB40["gpct"]}%).', True)
nb += nn(4, 'Carry by 15, or lay back by 15', chip('STAND-IN · REVIEW', 'a'), f'No hazard lines in the files, so penalty strokes stand in (the one named stand-in): <b>{pr(PEN, NR)}</b> a round, tour {pr(TPEN, NRT)}.')
nb += nn(5, 'Choose to play stress free', chip(f"LOW {sC['levels']['LOW STRESS']} · MEDIUM {sC['levels']['MEDIUM STRESS']} · HIGH {sC['levels']['HIGH STRESS']}", 'a'), f"A level each round, not pass or fail. The tour: {tL}% low, {tM}% medium, {tH}% high; him {HIGHP}% high. The earliest link that fired: <b>the tee shot</b> in {cz.get('fairways',0)} of {NR} rounds.", True)
nb += '</div>'
S.append(paper(14, 'The Non-Negotiables', f'— The five non-negotiables · the {EDITION}', 'Graded literally:<br>the tee shot is the first link.', f'{NR} rounds shot by shot', nb,
 'Graded by the house-rules engine (summary-rules / nn-grade), literally: one miss breaks a rule for the round.'))
# 15 HOUSE RULES RANKED
HRT = [('1', 'Inside 6 feet is sacred', f'{R_IN6[2]}%', f'{T_IN6[2]}%'), ('2', 'Every par 5 on the green in three, with the go line', f'{R_P5[2]}%', f'{T_P5[2]}%'),
       ('3', 'Approach inside 40 feet', f'{R_40[2]}%', f'{T_40[2]}%'), ('4', 'Beyond 24 feet, the target is the leave', f'{R_24[2]}%', f'{T_24[2]}%'),
       ('5', 'Take the bogey before the double · doubles a round (a reading)', pr(DBL, NR), pr(TDBL, NRT)), ('6', 'Short game finishes inside 6 feet', f'{R_SG[2]}%', f'{T_SG[2]}%'),
       ('7', 'Birdie conversion', f'{R_BC[2]}%', f'{T_BC[2]}%'), ('8', 'Long par 4s: bogey is the enemy · bogey+ (a reading)', f'{R_LP4[2]}%', f'{T_LP4[2]}%'),
       ('9', 'The reset hole · bogey+ after a bogey', f'{R_RS[2]}%', f'{T_RS[2]}%'), ('10', 'A par-5 lay-up stays in the fairway, as close as it allows', f'{R_LU[2]}%', f'{T_LU[2]}%'),
       ('11', 'Miss on the long side / open side', 'not measured', 'needs pins')]
AHEADHR = sum([R_IN6[2] > T_IN6[2], R_P5[2] > T_P5[2], R_40[2] > T_40[2], R_24[2] > T_24[2], R_SG[2] > T_SG[2], R_RS[2] < T_RS[2], R_LU[2] > T_LU[2]])
assert AHEADHR == 7 and R_BC[2] < T_BC[2] and DPR > TDPR
hr = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
hr += card('The eleven house rules, ranked · season counts', tbl(['#', 'House rule', 'Fowler', 'Tour'], [list(x) for x in HRT], 1), 1.7)
hr += card('The read', bd(f'<b>Ahead of the tour on seven of the eight graded rules</b>: 1, 2, 3, 4, 6, 9 and 10.') + bd(f'<b>Behind on rule 7</b>, birdie conversion ({R_BC[2]}%, tour {T_BC[2]}%). <b>And the doubles</b>, rule 5’s reading ({DBL} in {NR} rounds, one every {NR*18//DBL} holes; the tour one every {NRT*18//TDBL}).') + bd(f'The reset hole holds: bogey or worse after a bogey {R_RS[2]}%, the tour {T_RS[2]}%. The double comes on the hole itself, not the one after.') + bd('Rule 5 itself asks for the club out of a bad lie, which the files do not carry: the doubles are its reading. Rule 11 needs pin positions.'), 1)
hr += '</div>'
S.append(paper(15, 'House Rules', f'— The house rules, ranked · the {EDITION}', 'Seven rules ahead of the tour.<br>The double and the birdie.', 'Each rule’s own measure', hr,
 'Rule 5 and rule 9 are counts where lower is better. Rule 8 is a reading, not graded; long par 4s = 400 yards and longer.'))
# 16 CLUTCH FACTOR
th = lambda n: f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
cf = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
cf += tile('Clutch Rating', f"{FAM['cr']:.1f}", f"holes kept of 18 · tour 14.4 · {th(RK['cr'])} of {RK['players']}")
cf += tile('Strokes Above The Cut', f"{FAM['sac']:+.1f}", f"a round · {th(RK['sac'])} of {RK['players']}", 'var(--g700)')
cf += tile('Comeback Factor', f"{FAM['cf']}", f"tour = 100 · {th(RK['cf'])} of {RK['players']}", 'var(--g700)')
cf += tile('Big Time Shot', f"{X['BTS']:.1f}", 'a round · tour 1.0 · winners 1.3')
cf += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
rowsC = [['Par or better after trouble (Ball Striking)', f"{CF['Ball Striking'][2]}%", f"{TCF['Ball Striking'][2]}%"], ['Par-saving putts from 5 ft+ (Putting)', f"{CF['Putting'][2]}%", f"{TCF['Putting'][2]}%"],
         ['No bogey in the 3 holes after one (Response)', f"{CF['Response'][2]}%", f"{TCF['Response'][2]}%"], ['Trouble held to bogey (Damage Control)', f"{CF['Damage Control'][2]}%", f"{TCF['Damage Control'][2]}%"],
         ['Holes with a bad shot, a round', f"{FAM['tests']:.1f}", '4.5'], ['Bad shots saved for par', f"{FAM['saved']*100:.0f}%", '59%'], ['Birdies a round', f"{FAM['birdies']:.1f}", '—'],
         ['Rule Plus/Minus · every rule kept: won–lost', f"{WL['kept']['win']}–{WL['kept']['loss']}", f"{wp(WLT['kept'])}% won"], ['Rule Plus/Minus · a rule not kept: won–lost', f"{WL['not']['win']}–{WL['not']['loss']}", f"{wp(WLT['not'])}% won"]]
cf += card('Clutch Factor stats and Rule Plus/Minus', tbl(['', 'Fowler', 'Tour'], rowsC, 1), 1.45)
sp = FAM['sacParts']
assert CF['Response'][2] > TCF['Response'][2] and CF['Damage Control'][2] < TCF['Damage Control'][2] and FAM['tests'] > 4.5 and FAM['saved'] > .59
cf += card('The read', bd(f"<b>More holes with a bad shot than the tour</b> ({FAM['tests']:.1f} a round to 4.5), and he saves more of them: {FAM['saved']*100:.0f}% for par, the tour 59%. Comeback Factor {FAM['cf']}.") + bd(f"<b>The one that gets away is the damage</b>: trouble held to bogey {CF['Damage Control'][2]}% of the time, the tour {TCF['Damage Control'][2]}%. That is the double.") + bd(f"<b>Where his {FAM['sac']:.1f} strokes a round above the cut come from</b>: birdies {sp['birdies']:.1f}, comebacks {sp['comebacks']:.1f}, fewer lost holes {sp['fewerLost']:.1f}, fewer bad shots {sp['fewerBad']:.1f}.") + bd(f"<b>Rule Plus/Minus, in plain English:</b> a hole is a win when he beats the field’s average on it that day. He wins {wp(WL['kept'])}% of the holes where he keeps every rule (tour {wp(WLT['kept'])}%) and {wp(WL['not'])}% when one is not kept (tour {wp(WLT['not'])}%): his {KR:.1f} clean holes a round gain about {GAIN:.1f} strokes, his {NKR:.1f} others give back {GIVE:.1f}."), 1)
cf += '</div>'
S.append(paper(16, 'Clutch Factor', '— The Clutch Factor', 'He saves more than the tour.<br>The damage is the leak.', f"Ranks among {RK['players']} players with 12+ rounds", cf,
 f'Rule Plus/Minus = his score against the field’s scoring average on the same hole, the same round (pgatour.com course stats), all {NR} rounds; a tie is neither won nor lost. Ranks: the 36-event winners-vs-field study (his own study weeks taken out) with his {NR} rounds added; most of the others are winners in their winning weeks. Big Time Shot = approaches from 40+ yards, par-3 tee shots and short par-4 drives finishing inside 6 feet or holed.'))
# 17 EVENT BY EVENT
def erow(e):
    nm = e['name'] + (' ★' if e['maj'] else '') + (' · ' + NOSHOT[e['id']] if e['id'] in NOSHOT else '')
    return [nm, e['pos'], ' '.join(map(str, e['rs'])), f"{e['toPar']:+d}" if e['toPar'] else 'E', f"{e['vs']:+.1f}", f"{e['worst']:+d}" if e['worst'] else 'E']
def tbl_s(head, rows):
    th_ = ''.join(f'<th style="text-align:{"left" if i < 1 else "right"};padding:3px 6px;font-family:var(--fm);font-size:8.4px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink5);font-weight:500;border-bottom:1px solid var(--bs);">{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:{"left" if i < 1 else "right"};padding:2.1px 6px;font-size:10.2px;line-height:1.22;border-bottom:1px solid var(--bs);color:{"var(--ink9)" if i == 4 else "var(--ink7)"};{"font-weight:700;" if i == 4 else ""}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<table style="width:100%;border-collapse:collapse;"><tr>{th_}</tr>{tr}</table>'
tw = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
tw += card('Every event of 2026 · official scores', tbl_s(['Event', 'Finish', 'Rounds', 'To par', 'vs field', 'Worst'], [erow(e) for e in EV]), 1.75)
tw += card('The read', bd(f"<b>Through the Truist</b> (11 events): {T10_1} top-10s, the T2 at the Truist, {CUT1} missed cuts, {VS1:+.1f} a round on the field.") + bd(f"<b>From the PGA Championship on</b> (11 events): {T10_2} top-10{'s' if T10_2 != 1 else ''}, {CUT2} missed cuts, {VS2:+.1f} a round.") + bd(f"<b>Best week</b>: the {best['name']}, {best['vs']:.1f} a round better than the field. <b>The hardest</b>: the Memorial, {MEM['rs'][0]}–{MEM['rs'][1]}.") + bd(f"He beat the field in {NBEAT} of {NEV} events; in the majors (★) by {VS_MAJ:.1f} a round."), 1)
tw += '</div>'
S.append(paper(17, 'Event By Event', '— His twenty-two events, side by side', 'A stroke a round on the field<br>until May.', f'{ALLR} rounds · {NEV} events', tw,
 'vs field = the field’s average score that round minus his, averaged over his rounds (+ = better). Worst = his highest round against par. ★ = major. The Open published no shot data; The American Express R1–R2 were on courses with no shot tracking. The Hero World Challenge (unofficial) is left out.'))
# 18 THE ORDER OF WORK
def ow(tag, name, state, plan, lead=False):
    sty = 'background:color-mix(in oklch,var(--lime) 13%,transparent);border-color:var(--lime6);' if lead else ''
    return f'<div class="blw" style="padding:9px 13px;{sty}"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:3px;"><span class="mono" style="font-size:10px;color:var(--lime4);letter-spacing:.06em;">{tag}</span><span class="dsp" style="font-size:14.5px;color:#fff;">{name}</span><span class="mono" style="font-size:10px;color:var(--g300);margin-left:auto;">{state}</span></div><p class="bdw" style="font-size:11.6px;line-height:1.38;color:var(--g100);">{plan}</p></div>'
PLAN = {('nn', 3): f"The lay-up number: one exact yardage inside 75–100 ({B75['gpct']}% greens), never 40–74 ({B40['gpct']}% from there), never 121+. {pr(DZ, NR)} leaves a round today, fewer than the tour.",
        ('nn', 4): f"The stand-in is the penalty: {pr(PEN, NR)} a round (tour {pr(TPEN, NRT)}), {C['tee']['Penalty']} of them off the tee. Two clubs only: the one that clears by 15 and the one that stops 15 short.",
        ('nn', 5): f"HIGH stress in {HIGHP}% of rounds (tour {tH}%); the tee shot is the first link in {cz.get('fairways',0)} of {NR}. The club that keeps the miss on the grass.",
        ('hr', 3): f"Every approach planned inside 40 feet ({R_40[2]}% today): the work is the 101–120 and 121–140 yard bands ({ap(C,'101–120')['gpct']}% and {ap(C,'121–140')['gpct']}% greens, tour {ap(T,'101–120')['gpct']}% and {ap(T,'121–140')['gpct']}%) and 161–180 ({ap(C,'161–180')['gpct']}%).",
        ('hr', 4): f"Already ahead of the tour ({R_24[2]}%, tour {T_24[2]}%); the rule asks for every first putt from 24 feet left within a tenth.",
        ('hr', 7): f"Birdie or better on {R_BC[2]}% of greens hit (tour {T_BC[2]}%): it follows rule 3. A green inside 40 feet is a birdie putt worth the name.",
        ('hr', 10): f"Every par-5 lay-up in the fairway ({R_LU[2]}% today, tour {T_LU[2]}%): the lay-up club is the one that holds the short grass."}
items = WO['items']
Lw = '<div style="display:flex;flex-direction:column;gap:7px;flex:1;min-height:0;"><div class="kick" style="color:var(--lime4);font-size:9px;">First · the non-negotiables, in order</div>'
for i, it in enumerate(x for x in items if x['kind'] == 'nn'): Lw += ow(f"NN {it['n']}", it['name'], it['number'].replace(' rounds kept', ' kept'), PLAN[('nn', it['n'])], i == 0)
Lw += '<div class="blw" style="padding:9px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Not measured from these files</div><p class="bdw" style="font-size:11.6px;line-height:1.38;color:var(--g100);">Non-negotiable 1 (no club named), house rule 5 (the club out of a bad lie; his doubles are its reading) and house rule 11 (pins).</p></div></div>'
Rw = '<div style="display:flex;flex-direction:column;gap:7px;flex:1;min-height:0;"><div class="kick" style="color:var(--lime4);font-size:9px;">Then · the house rules, by rank, short of the standard</div>'
for it in (x for x in items if x['kind'] == 'hr'): Rw += ow(f"HR {it['n']}", it['name'], it['number'], PLAN[('hr', it['n'])])
Rw += f'<div class="blw" style="padding:9px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Leave alone</div><p class="bdw" style="font-size:11.6px;line-height:1.38;color:var(--g100);">House rule 1, inside 6 feet ({R_36[2]}% from 3–6 ft, the field {T_36[2]}%). House rule 2, par 5s on in three. House rule 6, the short game. House rule 9, the reset hole.</p></div>'
Rw += '</div>'
S.append(dark(18, 'The Order Of Work', '— The non-negotiables first, then the house rules by rank', 'Fix them in order.', 'Read by automation/work-order.js', '<div style="display:flex;gap:14px;flex:1;min-height:0;">' + Lw + Rw + '</div>'))
# 19 RICKIE AGAINST SCOTTIE · THE NUMBERS
f1 = lambda v: f'{v:.1f}'; f2 = lambda v: f'{v:.2f}'; pc = lambda v: f'{v:.0f}%'; sg1 = lambda v: f'{v:+.1f}'
TSUM = dict(vsm=None, worst=None, gir=sT['greens'], a40=T_40[2], bc=T_BC[2], ppg=sT['ppg'], three=sT['threePuttsPerRound'], inplay=inplay(T), out=sT['teeOutPerRound'],
            sg6=T_SG[2], in6=T_IN6[2], i36=T_36[2], p5=T_P5[2], reset=T_RS[2], l24=T_24[2], dbl=TDPR, cr=14.4, cf=100, sac=PMT['strokesAboveCutTour'], bts=1.0, wk=wp(WLT['kept']))
CMP = [('Beat the field by, a round', 'vsm', sg1, True), ('Worst round of the week, to par', 'worst', sg1, False), ('Tee shots out of play a round', 'out', f1, False),
       ('Greens in regulation a round', 'gir', f1, True), ('Approach on the green inside 40 ft · rule 3', 'a40', pc, True), ('Birdie or better, of greens hit · rule 7', 'bc', pc, True),
       ('Par 5s on the green in 3 · rule 2', 'p5', pc, True), ('Short game inside 6 ft · rule 6', 'sg6', pc, True), ('Holed inside 6 ft · rule 1', 'in6', pc, True),
       ('Long first putts left within a tenth · rule 4', 'l24', pc, True), ('Three-putts a round', 'three', f2, False), ('Doubles or worse a round', 'dbl', f2, False),
       ('Bogey+ after a bogey · rule 9', 'reset', pc, False), ('Clutch Rating · holes kept of 18', 'cr', f1, True), ('Comeback Factor · tour 100', 'cf', lambda v: f'{v:.0f}', True),
       ('Strokes Above The Cut', 'sac', sg1, True), ('Big Time Shot a round', 'bts', f1, True), ('Rule Plus/Minus · clean holes won', 'wk', pc, True)]
LEADS = [k for _, k, _, hi in CMP if (XS[k] > YS[k] if hi else XS[k] < YS[k])]
assert set(LEADS) == {'in6', 'l24', 'reset'} or set(LEADS) == {'in6', 'l24'}, LEADS
LEVEL = [k for _, k, fn, _ in CMP if fn(XS[k]) == fn(YS[k])]
def mark(k, v, hi, fn):
    s = fn(v); return f'<b style="color:var(--g700);">{s}</b>' if k in LEADS else s
cm = [[lbl, mark(k, XS[k], hi, fn), fn(YS[k]), fn(TSUM[k]) if TSUM.get(k) is not None else ('par' if k == 'worst' else '0.0')] for lbl, k, fn, hi in CMP]
GAP = YS['vsm'] - XS['vsm']
vs = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
vs += card('Rickie against Scottie · 2026 PGA TOUR, the same engine', tbl(['', 'Fowler', 'Scheffler', 'Tour'], cm, 1) + f'<p class="fn" style="margin-top:6px;">Shot by shot: Fowler {XS["n"]} rounds, Scheffler {YS["n"]}. Green = Rickie ahead of Scottie.</p>', 1.75)
vs += card('The read', bd(f"<b>{GAP:.1f} strokes a round apart</b> on the field: Scottie {YS['vsm']:+.1f}, Rickie {XS['vsm']:+.1f}.") + bd(f"<b>On the green Rickie is level or ahead</b>: {XS['in6']}% inside 6 feet to {YS['in6']}%, long putts left close {XS['l24']}% to {YS['l24']}%, the same {XS['three']:.2f} three-putts a round.") + bd(f"<b>The gap is before the green</b>: {YS['gir']:.1f} greens a round to {XS['gir']:.1f}, inside 40 feet {YS['a40']}% to {XS['a40']}%, birdie conversion {YS['bc']}% to {XS['bc']}%.") + bd(f"<b>And the double</b>: Scottie {YS['dbl']:.2f} a round, Rickie {XS['dbl']:.2f}."), 1)
vs += '</div>'
S.append(paper(19, 'Rickie vs Scottie', '— The comparison · Rickie Fowler against Scottie Scheffler', 'Level on the green.<br>Two strokes before it.', 'One engine, two seasons', vs,
 f'Both seasons graded from ShotLink by the same engine against the {EDITION}: Scheffler {YS["nev"]} events, {YS["allr"]} rounds (through the TOUR Championship); Fowler {XS["nev"]} events, {XS["allr"]} rounds. Tour = the 36-event study. Worst round = average of each event’s highest round, to par.'))
# 20 RICKIE AGAINST SCOTTIE · WHERE THE STROKES GO
BADK = [('tee out of play', 'Tee shot out of play'), ('approach 160 in off green', 'Approach from 160 in, off the green'), ('short game off green', 'Short-game shot off the green'), ('short putt', 'Putt from 6 ft and in missed'), ('three-putt', 'Three-putt')]
rb = [[lbl, f"{XS['bad'][k]:.2f}", f"{YS['bad'][k]:.2f}", f"{XS['bad'][k] - YS['bad'][k]:+.2f}"] for k, lbl in BADK]
rb.append(['<b>Holes with a bad shot, a round</b>', f"<b>{XS['tests']:.1f}</b>", f"<b>{YS['tests']:.1f}</b>", f"{XS['tests'] - YS['tests']:+.1f}"])
PARTS = [('birdies', 'Birdies'), ('comebacks', 'Comebacks above the odds'), ('fewerLost', 'Fewer holes lost'), ('fewerBad', 'Fewer bad shots')]
rs_ = [[lbl, f"{XS['sacParts'][k]:+.2f}", f"{YS['sacParts'][k]:+.2f}", f"{YS['sacParts'][k] - XS['sacParts'][k]:.2f}"] for k, lbl in PARTS]
rs_.append(['<b>Strokes Above The Cut</b>', f"<b>{XS['sac']:+.1f}</b>", f"<b>{YS['sac']:+.1f}</b>", f"{YS['sac'] - XS['sac']:.1f}"])
BG = YS['sacParts']['birdies'] - XS['sacParts']['birdies']; SACG = YS['sac'] - XS['sac']
assert BG > SACG / 2 and XS['bad']['short putt'] < YS['bad']['short putt'] and XS['bad']['short game off green'] > YS['bad']['short game off green']
wg = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
wg += '<div style="flex:1.6;display:flex;flex-direction:column;gap:12px;min-height:0;">'
wg += card('Bad shots a round, by type', tbl(['', 'Fowler', 'Scheffler', 'Difference'], rb, 1), 1)
wg += card('Where the strokes above the cut come from', tbl(['', 'Fowler', 'Scheffler', 'Gap'], rs_, 1), 1)
wg += '</div>'
wg += card('The read', bd(f"<b>Birdies are more than half the gap</b>: {BG:.1f} of the {SACG:.1f} strokes a round between them. Scottie makes {YS['bird']:.1f} birdies a round, Rickie {XS['bird']:.1f}, and it starts with the green: {YS['gir']:.1f} to {XS['gir']:.1f}.") + bd(f"<b>Rickie misses fewer short putts</b> ({XS['bad']['short putt']:.2f} a round to {YS['bad']['short putt']:.2f}). <b>He has more chips that stay off the green</b> ({XS['bad']['short game off green']:.2f} to {YS['bad']['short game off green']:.2f}) and more tee shots out of play ({XS['bad']['tee out of play']:.2f} to {YS['bad']['tee out of play']:.2f}).") + bd(f"<b>What Rickie takes from Scottie, in order</b>: the iron in the 101–120 and 121–140 yard bands that finds the green ({YS['app']['121–140']}% from 121–140 to his {XS['app']['121–140']}%); the bad hole held to a bogey; the chip that finds the green first."), 1)
wg += '</div>'
S.append(paper(20, 'Where The Two Strokes Go', '— The comparison · where the strokes go', 'The birdie and the double.<br>Not the putter.', 'Strokes Above The Cut, part by part', wg,
 'Bad shot = a tee shot out of play on a par 4 or 5, an approach from 160 yards in that misses the green, a short-game shot from 50 yards in that misses the green, a miss from 6 feet and in, a three-putt. Strokes Above The Cut = strokes a round better than a player who finishes around the cut line (Clutch Factor).'))
# 21 CLOSE
S.append(f'''<section data-label="Close" data-screen-label="21" style="background:var(--g950);color:#fff;display:flex;flex-direction:column;justify-content:space-between;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.12;"><ellipse cx="830" cy="180" rx="520" ry="330" stroke="#5BD891" stroke-width="1.2"/><ellipse cx="200" cy="700" rx="380" ry="250" stroke="#B4EA32" stroke-width="1.1"/></svg>
  <div style="position:relative;padding:52px 64px 0;"><div class="lock"><div><div class="wm"><span style="color:#fff;">RCGreen</span><span style="color:var(--g400);">light</span></div><div class="desc" style="color:var(--g300);">State of the Game · Rickie Fowler</div></div></div></div>
  <div style="position:relative;padding:0 64px;">
    <h2 class="dsp" style="font-size:60px;line-height:1.0;color:#fff;margin-bottom:24px;">The putter is ready.<br><span style="color:var(--lime);">Hold the bad hole<br>to a bogey.</span></h2>
    <p style="font-size:17px;line-height:1.5;color:var(--g200);max-width:780px;">{ALLR} rounds of the 2026 season, {NR} shot by shot. To grade the last rules literally we would need the exact club on each shot (non-negotiables 1 and 2, house rule 5) and the pin sheets (house rule 11). Internal study: his name stays off every public page.</p>
  </div>
  <div style="position:relative;padding:0 64px 44px;"><div class="kick" style="color:var(--g300);">Every number ends with a choice</div></div>
</section>''')
# 22 THE GAME PLAN (one page, the last slide)
def f_(nm, col, t, p): return f'<div class="f"><span class="nm" style="color:{col};">{nm}</span><div><div class="t">{t}</div><p>{p}</p></div></div>'
def a_(n, t, p, r): return f'<div class="a"><span class="n">{n}</span><div><div class="t">{t}</div><p>{p}</p><div class="r">{r}</div></div></div>'
found = (f_(f"{R_IN6[2]}%", 'var(--g600)', 'Holed inside 6 feet.', f"The tour {T_IN6[2]}%; {sC['threePuttsPerRound']:.2f} three-putts a round, the tour {sT['threePuttsPerRound']:.2f}.")
         + f_(f"{DPR:.2f}", 'var(--bogT)', 'Doubles a round.', f"The tour {TDPR:.2f}, with fewer bogeys than the tour: the floor is the double.")
         + f_(f"{sC['teeOutPerRound']:.1f}", 'var(--bogT)', 'Tee shots out of play a round.', f"The tour {sT['teeOutPerRound']:.1f}; the first link in {cz.get('fairways',0)} of {NR} rounds.")
         + f_(f"{R_40[2]}%", 'var(--g600)', 'Approach inside 40 feet.', f"The tour {T_40[2]}%; behind it in the 101–120, 121–140 and 161–180 yard bands.")
         + f_(f"{VS1:+.1f}", 'var(--g600)', 'A round on the field to May.', f"Then {VS2:+.1f} from the PGA Championship on."))
work = (a_(1, 'The lay-up number.', f"One yardage inside 75–100 ({B75['gpct']}% greens), never 40–74, never 121+.", 'Non-negotiable 3 · Never leave 40–74 yards')
        + a_(2, 'Two clubs at a hazard.', 'The one that clears by 15 and the one that stops 15 short; the tee club that keeps the miss on the grass.', 'Non-negotiables 4 and 5')
        + a_(3, 'The iron finds the green.', f"The 101–120, 121–140 and 161–180 yard bands: the middle of the green, the long side / open side as the miss. {R_40[2]}% inside 40 feet and {R_BC[2]}% birdie or better today.", 'House rules 3 and 7 · Approach inside 40 feet · Birdie conversion')
        + a_(4, 'The lay-up holds the short grass.', f"Every par-5 lay-up in the fairway ({R_LU[2]}% today, the tour {T_LU[2]}%), as close as it allows.", 'House rule 10 · A par-5 lay-up stays in the fairway'))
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
          <div class="card" style="flex:1;padding:10px 13px;"><div class="kick" style="color:var(--g700);font-size:8.6px;margin-bottom:5px;">What he already has</div><p style="font-size:11px;line-height:1.42;color:var(--ink7);">Inside 6 feet and the long-putt speed, ahead of the tour. The par 5 on in three and the reset hole: leave alone.</p></div>
          <div class="card" style="flex:1;padding:10px 13px;"><div class="kick" style="color:var(--g700);font-size:8.6px;margin-bottom:5px;">What would finish the grading</div><p style="font-size:11px;line-height:1.42;color:var(--ink7);">The exact club on each shot (his stock yardages) and the pin sheets (house rule 11).</p></div>
        </div>
      </div>
    </div>
    <p class="fn" style="margin-top:9px;">2026 PGA TOUR season: {ALLR} rounds in {NEV} events, {NR} shot by shot, graded against the {EDITION} and the Clutch Factor. Tour = the 36-event winners-vs-field study. Internal use only.</p>
  </div>
</section>'''
S.append(gp)
S = [re.sub(r'data-screen-label="\d+"', f'data-screen-label="{i+1:02d}"', x, count=1) for i, x in enumerate(S)]
open(OUT, 'w').write(head + '\n\n'.join(S) + '\n\n</deck-stage>\n</body>\n</html>\n')
print('ok', len(S), 'slides', dict(worst=round(WORST, 2), wvo=round(WVO, 2), vsm=round(VSM, 2), vs1=round(VS1, 2), vs2=round(VS2, 2), better=BETTER, over=OVER, parw=PARW, leads=LEADS, gap=round(GAP, 2)))
subprocess.run(["node", "/home/user/rc-greenlight/research/season-2026/players/race.js", OUT], check=True)
