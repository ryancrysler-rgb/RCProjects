# Julian Perico · State of the Game · Danish Golf Championship 2026 (ONE tournament) · the COACH-READY EDITION.
# Owner 2026-12-16: "it's only one tournament create a state of the game style report for that tournament in simple english".
# Anatomy: GOLD-STANDARDS "STATE OF THE GAME" + "TOUR PLAYER REPORTS" + "THE COACH-READY EDITION" (gold: Rickie Fowler for Butch Harmon;
# generator style copied from Mingbo Jiang fall 2026). Scoped to ONE week, 4 rounds: no season trends.
# SOURCES (all in ../../build, the same files the four Raws and the summary were built from):
#   graded-r1..4.json  the graded shot tables (the tour's shot tracker, every hole checked against the official card)
#   rd-r1..4.json      each round's Raw report_data (facets, rule grades, patterns, Clutch Factor)
#   holestats.json     the field's scoring average on every hole, each round (the tracker's own hole stats)
#   card.json          course + official cards · bag-perico.json  the ESTIMATED bag (PW 155, owner 2026-12-16)
#   week.json          written by facts.js: tournament-summary.assemble + summary-rules.page() over the four graded rounds (the website's code)
# Numbers through research/season-2026/players/plain.py; the build ends with no_decimals(). race.js runs at the end.
import re, sys, subprocess, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); SE = '/home/user/rc-greenlight/research/season-2026'
DATA = os.path.normpath(HERE + '/../../build')
OUT = os.environ.get('OUT', os.path.normpath(HERE + '/../Julian Perico - State of the Game - Danish Golf Championship 2026.html'))
KIRIL = '/home/user/rc-greenlight/deliverables/Kiril Engeli Poretti - State of the Game.html'
src = open(KIRIL).read()
head = src[:src.index('<section')].replace('Kiril Engeli Poretti', 'Julian Perico')
head = re.sub(r'<title>.*?</title>', '<title>Julian Perico · State of the Game · Danish Golf Championship 2026</title>', head, flags=re.S)
exec(open(SE + '/cam-smith/_helpers.py').read())
sys.path.insert(0, SE + '/players'); from plain import fr, shots, sh, ev, rnd, ten, no_decimals
subprocess.run(['node', HERE + '/facts.js', HERE + '/week.json'], check=True, env=dict(os.environ, W=DATA), stdout=subprocess.DEVNULL)
WK = json.load(open(HERE + '/week.json'))
RD = {r: json.load(open(f'{DATA}/rd-r{r}.json')) for r in (1, 2, 3, 4)}
GR = {r: json.load(open(f'{DATA}/graded-r{r}.json')) for r in (1, 2, 3, 4)}
HS = json.load(open(DATA + '/holestats.json')); CARD = json.load(open(DATA + '/card.json'))
BAG = json.load(open(DATA + '/bag-perico.json'))
RP = WK['rulesPage']; WO = RP['workOrder']; FAC = WK['facets']
EDITION = RP['houseRulesName']; assert EDITION == '2027 House Rules'
EVENT, COURSE, PAR = 'Danish Golf Championship', 'Great Northern, Kerteminde', 72
R4 = (1, 2, 3, 4)
MN = lambda v: 'E' if v == 0 else (f'+{v}' if v > 0 else f'−{-v}')
pc = lambda a, b: f'{round(100 * a / b)}%'
def ab(s): a, b = [int(x) for x in re.findall(r'\d+', s)[:2]]; return a, b
def grp(name):
    for g in RP['groups']:
        for r in g['rules']:
            nm = re.sub(r'^\d+ ', '', r['name'])
            if nm == name or nm.startswith(name): return r
    raise KeyError(name)
def row(name, i=0): return grp(name)['rows'][i]

# ---------------- THE WEEK ----------------
SC = WK['scores']; TOT = WK['total']; TOPAR = WK['toPar']; FIN = WK['finish']
assert SC == [69, 66, 74, 70] and TOT == 279 and TOPAR == -9 and FIN == 'T13'
START = {r: CARD['cards'][str(r)]['start'] for r in R4}
VSF = {}
for r in R4:
    fld = sum(HS[str(r)][h]['averageHoleScore'] for h in HS[str(r)])
    VSF[r] = fld - (SC[r - 1] - PAR)                      # + = better than the field's average on those holes that day
VSW = sum(VSF.values())
assert round(VSW) == 8 and [round(VSF[r]) for r in R4] == [2, 5, -2, 2]
BIRD = {r: RD[r]['patterns']['birdies'] for r in R4}; BOG = {r: RD[r]['patterns']['bogeys'] for r in R4}
NB, NBOG = sum(BIRD.values()), sum(BOG.values())
assert NB == 19 and NBOG == 10
DBL = row('Take the bogey before the double', 1)['week']; assert DBL == 0
FW = {r: ab(RD[r]['totals']['fw']) for r in R4}; GIR = {r: ab(RD[r]['totals']['gir']) for r in R4}; PUT = {r: RD[r]['putts'] for r in R4}
FWW = (sum(a for a, b in FW.values()), sum(b for a, b in FW.values())); GIRW = ab(FAC['app']['gir']); PUTW = FAC['putt']['total']
assert FWW == (32, 56) and GIRW == (51, 72) and PUTW == 113
CPR = {r: RD[r]['facets']['putt']['clutchPuttingRating'] for r in R4}
CPRM = sum(RD[r]['facets']['putt']['cprMade'] for r in R4); CPRA = sum(RD[r]['facets']['putt']['cprAtt'] for r in R4)
avg = lambda x: ('.' + f'{x:.3f}'.split('.')[1])
CPRW = CPRM / CPRA
assert avg(CPRW) == '.236' and [avg(CPR[r]) for r in R4] == ['.220', '.243', '.130', '.423'] and (round(CPRM), round(CPRA)) == (332, 1408)
PT = {p['par']: p for p in WK['parTypes']}
WORST = max(SC) - PAR; AVG = TOPAR / 4                   # +2 · −2¼
DRV = round(sum(RD[r]['facets']['ott']['avg'] for r in R4) / 4)
LONG = FAC['ott']['longest']
GOOD = [ab(dict((x[0], x[1]) for x in RD[r]['facets']['ott']['rows'])['Good drive']) for r in R4]; GOODW = (sum(a for a, b in GOOD), sum(b for a, b in GOOD))
PEN = row('Carry by 15, or lay back by 15', 1)['week']; assert PEN == 2
STR = {r: RD[r]['patterns']['stretches'] for r in R4}
STRK = sum(1 for r in R4 for s in STR[r] if s['toPar'] <= 0); assert STRK == 9
LVL = {x['n']: x['level'] for x in RP['levels']}
# tee shots on par 4s and 5s, and where they finished (clubs estimated from distance)
TEE = {}; TEESAND = []
for r in R4:
    for h in GR[r]['holes']:
        if h['par'] > 3:
            s = h['shots'][0]; TEE.setdefault(r, []).append(s)
            if 'Bunker' in s['endLie']: TEESAND.append((r, h['hole'], s['club'], h['score'] - h['par']))
assert len(TEESAND) == 6
# the two short par 4s (H4 323 yd, H16 329 yd): where the driver finished and what it scored
SP4 = []
for r in R4:
    for h in GR[r]['holes']:
        if h['hole'] in (4, 16):
            t = h['shots'][0]; nx = h['shots'][1]
            SP4.append(dict(r=r, h=h['hole'], club=t['club'], leave=nx.get('startYd'), lie=nx['startLie'], toPar=h['score'] - h['par']))
SP4_IN40 = [x for x in SP4 if x['club'] == 'Driver' and x['leave'] < 40]
SP4_DZ = [x for x in SP4 if 40 <= x['leave'] < 75]
assert len(SP4_IN40) == 4 and sum(x['toPar'] for x in SP4_IN40) == -3 and len(SP4_DZ) == 3
SP4TOT = sum(x['toPar'] for x in SP4); assert SP4TOT == -4

# ---------------- the rules page (summary-rules.page over all four graded rounds) ----------------
NN = {g['n']: g for g in RP['graded']}
LB = row('Lay back and you hit the fairway', 1); WG = row('Wedges always find the green', 1); WF = row('Wedges always find the green', 2); WC = row('Wedges always find the green', 3)
DZ = row('Never leave 40–74 yards', 1)
IN6 = row('Inside 6 feet is sacred'); IN36 = row('Inside 6 feet is sacred', 1)
P5 = row('Every par 5 on the green in three'); A40 = row('Approach inside 40 feet'); LAG = row('Beyond 24 feet, the target is the leave')
BADW = row('Take the bogey before the double'); SG6 = row('Short game finishes inside 6 feet'); _c = [tuple(int(v) for v in x.split('/')) for x in SG6['cells']]; CH12 = (_c[0][0]+_c[1][0], _c[0][1]+_c[1][1]); CH34 = (_c[2][0]+_c[3][0], _c[2][1]+_c[3][1]); BC = row('Birdie conversion')
LP4 = row('Long par 4s: bogey is the enemy'); RESET = row('The reset hole'); LAY = row('A par-5 lay-up stays in the fairway')
assert IN6['week'] == [53, 55] and DZ['week'] == 4 and BADW['week'] == [1, 7] and RESET['week'] == [3, 10]
CF = {k: row(k) for k in ('Clutch Factor Ball Striking', 'Clutch Factor Putting', 'Clutch Factor Response', 'Clutch Factor Damage Control')}
CR = [float(x) for x in row('Clutch Rating')['cells']]; CRW = sum(CR) / 4
CBF = int(row('Comeback Factor')['weekText']); SAC = float(row('Strokes Above The Cut')['weekText'].split()[0])
RPM = row('Rule Plus/Minus')['weekText']; (KW, KL), (NW, NL) = [tuple(int(v) for v in re.findall(r'\d+', p)) for p in RPM.split('/')]
assert (KW, KL, NW, NL) == (42, 15, 3, 12)
BTS = [int(x) for x in row('Big Time Shot')['cells']]; BTSW = sum(BTS)
DOM = row('Clutch Factor Dominance')['weekText']
# where the strokes came from (each round's round-patterns: birdies by the shot that made them, bogeys by the earliest link)
PARTS = ['Off the tee', 'Approach', 'Short game', 'Putting']
MAK = {p: sum(len(RD[r]['patterns']['makers'][p]) for r in R4) for p in PARTS}
ROOT = {p: sum(len(RD[r]['patterns']['roots'][p]) for r in R4) for p in PARTS}
ROOTAPP = [(r, x) for r in R4 for x in RD[r]['patterns']['roots']['Approach']]
APPYD = sorted(int(re.search(r'(\d+) →', x['note']).group(1)) for r, x in ROOTAPP)
assert sum(MAK.values()) == NB and sum(ROOT.values()) == NBOG and APPYD[0] >= 190
BANDS = FAC['app']['bands']
def band(lbl): return next(b for b in BANDS if b[0] == lbl)
def bgreens(b): return round(b[1] * b[2] / 100)
IN160 = ab(FAC['app']['inside160'])
B181 = [band(x) for x in ('181–200', '201–220', '220+')]; L181 = (sum(bgreens(b) for b in B181), sum(b[1] for b in B181))
assert IN160 == (31, 36) and L181 == (14, 24)
SCR = ab(FAC['arg']['scrambled']); ONEP = sum(int(dict((x[0], x[1]) for x in RD[r]['facets']['putt']['rows'])['One-putts']) for r in R4)
FPG = {r: dict((x[0], x[1]) for x in RD[r]['facets']['putt']['rows'])['Avg 1st · GIR'] for r in R4}
WEDGEMISS = NN[2]
PWY = BAG['wedgeMaxYd']; BAGTXT = ' · '.join(f"{c['name']} {c['total']}" for c in BAG['bag']['clubs'])
# lay-up leaves on the par 5s (the second dead zone, 121 yd and more, is a reading here: the engine grades the fairway)
LAYL = [(r, p['h'], p['leave']) for r in R4 for p in RD[r]['patterns']['par5'] if not p['went'] and p['leave']]
LAY121 = [x for x in LAYL if x[2] >= 121]
WOI = WO['items']; LEAVE = WO['leaveAlone']
S = []

def gr_(t, k='a'): return f'<span class="gr gr-{k}">{t}</span>'
cells = lambda c: ' · '.join(c)

# 01 COVER
S.append(f'''<section data-label="Cover" data-screen-label="01" style="background:var(--g950);color:#fff;display:flex;flex-direction:column;justify-content:space-between;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.12;"><ellipse cx="830" cy="180" rx="520" ry="330" stroke="#5BD891" stroke-width="1.2"/><ellipse cx="830" cy="180" rx="400" ry="240" stroke="#5BD891" stroke-width="1.1"/><ellipse cx="830" cy="180" rx="270" ry="155" stroke="#5BD891" stroke-width="1"/><ellipse cx="200" cy="700" rx="380" ry="250" stroke="#B4EA32" stroke-width="1.1"/><ellipse cx="200" cy="700" rx="240" ry="150" stroke="#B4EA32" stroke-width="1"/></svg>
  <div style="position:relative;padding:52px 64px 0;display:flex;justify-content:space-between;align-items:flex-start;">
    <div class="lock"><div><div class="wm"><span style="color:#fff;">RCGreen</span><span style="color:var(--g400);">light</span></div><div class="desc" style="color:var(--g300);">Course strategy · built on your numbers</div></div></div>
    <div class="kick" style="color:var(--g200);border:1px solid var(--bi);border-radius:999px;padding:9px 17px;">State of the Game · one tournament</div>
  </div>
  <div style="position:relative;padding:0 64px;margin-top:48px;">
    <div class="kick" style="color:var(--lime4);margin-bottom:20px;">Julian Perico · {EVENT} 2026 · {COURSE} · 4 rounds</div>
    <h1 class="dsp" style="font-size:74px;line-height:.93;color:#fff;margin-bottom:24px;">Inside 160 yards, a winner’s week.<br><span style="color:var(--lime);">The next shot to master:<br>the chip inside 6 feet.</span></h1>
    <p style="font-size:17px;line-height:1.5;color:var(--g200);max-width:820px;">{'–'.join(map(str, SC))}, {TOT} ({MN(TOPAR)}), {FIN}. He beat the field’s average by {shots(VSW / 4)} a round, made no double bogey and no three-putt in 72 holes. The shots he gave back started with an iron from 190 yards and out, and with the tee shot in round 3.</p>
  </div>
  <div style="position:absolute;left:0;right:0;bottom:0;padding:0 64px 52px;display:flex;gap:14px;">
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">The week</div><div class="big mono" style="font-size:38px;color:var(--lime);">{MN(TOPAR)} · {FIN}</div><div class="fnw" style="margin-top:4px;">{TOT} over four rounds</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Against the field</div><div class="big mono" style="font-size:38px;color:#fff;">+{round(VSW)}</div><div class="fnw" style="margin-top:4px;">shots for the week · 3 of 4 rounds better</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Greens from 160 and in</div><div class="big mono" style="font-size:38px;color:#fff;">{IN160[0]} of {IN160[1]}</div><div class="fnw" style="margin-top:4px;">from 181 yards and out, {L181[0]} of {L181[1]}</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Clutch Putting Rating</div><div class="big mono" style="font-size:38px;color:#fff;">{avg(CPRW)}</div><div class="fnw" style="margin-top:4px;">tour .222 · winners .257</div></div>
  </div>
</section>''')

# 02 THE WEEK IN THREE LINES
S.append(f'''<section data-label="The Week" data-screen-label="02" style="background:var(--g950);color:#fff;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.08;"><ellipse cx="528" cy="408" rx="540" ry="360" stroke="#5BD891" stroke-width="1.1"/><ellipse cx="528" cy="408" rx="380" ry="250" stroke="#5BD891" stroke-width="1"/></svg>
  <div style="position:absolute;inset:0;padding:56px 64px;display:flex;flex-direction:column;justify-content:center;">
    <div class="kick" style="color:var(--lime4);margin-bottom:22px;">The week in three lines</div>
    <h2 class="dsp" style="font-size:42px;line-height:1.08;color:#fff;margin-bottom:30px;">The irons were ready inside 160 yards.<br>The weekend chips stopped finishing close.<br>The saves went with them.</h2>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:880px;margin-bottom:16px;"><b style="color:var(--lime4);">What he does well:</b> {IN160[0]} of {IN160[1]} greens from 160 yards and in; {IN6['week'][0]} of {IN6['week'][1]} putts holed from 6 feet and in; no three-putt and no double bogey all week; {abs(PT[5]['toPar'])} under par on the par 5s.</p>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:880px;margin-bottom:16px;"><b style="color:var(--lime4);">What cost him:</b> all {len(ROOTAPP)} bogeys that started with the approach came from {APPYD[0]} to {APPYD[-1]} yards. From 181 yards and out he hit {L181[0]} of {L181[1]} greens.</p>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:880px;"><b style="color:var(--lime4);">The shape of the week:</b> {SC[0]} and {SC[1]} beat the field by {round(VSF[1])} and {round(VSF[2])} shots. In round 3 he hit {FW[3][0]} of {FW[3][1]} fairways and shot {SC[2]}, {shots(-VSF[3])} behind the field. He came back with {SC[3]} on Sunday.</p>
  </div>
</section>''')

# 03 HOW WE READ THIS WEEK
rc = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
rc += card('One tournament, four rounds', bd(f'<b>Everything here is one week</b>: {EVENT}, {COURSE}, par {PAR}, four rounds, 72 holes.') + bd('<b>Four rounds is a small sample.</b> It shows what happened this week, not what always happens. Read it as the week’s story, not a season.') + bd(f'Round 1 started on the 10th; rounds 2 to 4 on the 1st. Every hole is counted in the order he played it.'), 1)
rc += card('Where the numbers come from', bd('<b>Every shot</b> from the tour’s shot tracker, every hole checked against the official scorecard.') + bd('<b>“The field”</b> = the field’s average score on each hole, that day, from the same tracker. A hole is won when he beats it.') + bd(f'<b>Clubs are estimated.</b> The tracker names no club, so each one is read from distance using an estimated bag (pitching wedge {BAG["bag"]["clubs"][-1]["total"]} yards).'), 1)
rc += card('How the rules are read', bd(f'<b>The {EDITION}, literally.</b> Each rule’s own name and words. One miss and the rule is not kept for that round.') + bd('<b>A reading</b> is a number we show but never grade.') + bd('<b>“Not measured”</b> means the files cannot show it (no pin positions, so the long side / open side; no leaderboard after rounds 1 to 3, so Clutch Factor Closing).'), 1)
rc += '</div>'
S.append(paper(3, 'How We Read The Week', '— How to read this report', 'One week.<br>Read literally.', '4 rounds · 72 holes', rc,
 f'Field = the tracker’s own average score on every hole, each round. Clubs estimated from distance ({BAGTXT} yards). Finish {FIN} from the published result; his place after rounds 1 to 3 and shots behind the leader are not on file.'))

# 04 THE FIVE NON-NEGOTIABLES · EXPLAINED (published words verbatim)
NNSAYS = [('Lay back and you hit the fairway', 'If you leave the driver in the bag to play safe, the safer club has to find the fairway. Every time.'),
          ('Wedges always find the green', 'Any shot with a wedge finishes on the green: full swing, pitch, chip or bunker shot. The green is the minimum; inside 6 feet is the target.'),
          ('Never leave 40–74 yards', 'Don’t plan a shot that leaves 40–74 yards. Leave a distance you hit greens from, full wedge or three-quarter.'),
          ('Carry by 15, or lay back by 15', 'Clear every hazard by at least 15 yards, or stop at least 15 yards short of it. Never play to the edge.'),
          ('Choose to play stress free', 'Play the shot you know works, not the one that might. When two options are close, take the one you can commit to.')]
HRSAYS = [(1, 'Inside 6 feet is sacred', 'Make every putt from 6 feet and in. 100%, every round. One miss is noted.'),
          (2, 'Every par 5 on the green in three, with the go line', 'Every par 5 is on the green in three or fewer. Going for it in two is your call if either is true: you hit 40% of greens from that distance, or the likely miss finishes within 40 yards of the green. If both are true, the go is the plan. On a par 4 of 360 yards or less, if your tee club finishes inside 40 yards, going is the plan, unless water or out of bounds is in play.'),
          (3, 'Approach inside 40 feet', 'Plan every approach to finish inside 40 feet. For most golfers, inside 40 feet is a great shot.'),
          (4, 'Beyond 24 feet, the target is the leave', 'From 24 feet and out, putt to a distance, not the hole. Finish within a tenth of the putt: from 30 feet, inside 3.'),
          (5, 'Take the bogey before the double', 'When a hole goes wrong, the job is a bogey at worst. From a bad lie (waste area, native grass, cart path, a bunker off the tee), take the club that gets you back to a normal lie, never a driver or fairway wood; then the middle of the green and two putts.'),
          (6, 'Short game finishes inside 6 feet', 'Every chip and pitch aims at a 6-foot circle. The green is the minimum; inside 6 feet is the target.'),
          (7, 'Birdie conversion', 'Birdies (eagles count) divided by greens hit in regulation. Elite is 35%; a winning week is 41%.'),
          (8, 'Long par 4s: bogey is the enemy', 'On a par 4 of 400 yards or more, bogey is the enemy. Take the tee club that finds a good drive, not the longest one; play the approach to finish inside 40 feet, on the long side / open side; a par is a good score.'),
          (9, 'The reset hole', 'After a bogey or a double, the next hole is about righting the ship: your normal club, fully committed, then the middle of the green. A par is the job.'),
          (10, 'A par-5 lay-up stays in the fairway, as close as it allows', 'From the fairway on a par 5, the lay-up has to stay in the fairway, and leave the third shot as close as the fairway allows. Two dead zones: 40–74 yards and 121 yards or more.'),
          (11, 'Miss on the long side / open side', 'Your safe miss is the long side or the open side of the green. Never short-side yourself. When the pin is at the front, the long side is past it: play at least 5 yards past, wedges included.')]
# the published words, checked against house-rules.js at build time
HRJS = json.loads(subprocess.run(['node', '-e', "const H=require('/home/user/rc-greenlight/automation/house-rules.js');console.log(JSON.stringify({nn:H.NON_NEGOTIABLES.map(r=>[r.name,(r.plain||{}).says||r.says]),hr:H.rankedHouseRules().map(r=>[r.rank,r.name,(r.plain||{}).says||r.says])}))"], capture_output=True, text=True, check=True).stdout)
assert [list(x) for x in NNSAYS] == HRJS['nn'] and [list(x) for x in HRSAYS] == HRJS['hr'], 'published words drifted'
def ex(n, name, says, why=''):
    return f'<div class="bl" style="display:flex;gap:14px;align-items:flex-start;padding:10px 14px;"><span class="mono" style="font-size:18px;font-weight:700;color:var(--g600);width:22px;">{n}</span><div style="flex:1;"><div class="dsp" style="font-size:15px;color:var(--ink9);margin-bottom:3px;">{name}</div><p class="bd" style="font-size:12.3px;">{says}</p>{f"<p class=fn style=margin-top:3px;>{why}</p>" if why else ""}</div></div>'
NNWHY = ['Graded on every lay-back tee shot. A driver is never a lay-back.', 'Graded on every PW, GW, SW or LW: full shots, pitches, chips and bunker shots.', 'Graded on every leave in 40–74 yards. Planned or not, the leave is counted.', 'No hazard lines in the files, so penalty strokes stand in for it (the one named stand-in).', 'Graded as a level, LOW, MEDIUM or HIGH, from the earliest link that slipped: every tee shot in play and 64% of fairways first.']
nb = '<div style="display:flex;flex-direction:column;gap:8px;flex:1;min-height:0;">' + ''.join(ex(i + 1, n, s, NNWHY[i]) for i, (n, s) in enumerate(NNSAYS)) + '</div>'
S.append(paper(4, 'Non-Negotiables Explained', f'— The coach’s guide · the five non-negotiables · the {EDITION}', 'Five rules,<br>in this order.', 'Kept, or not kept', nb,
 'The rule’s published words, then (small) how this report grades it. A non-negotiable not kept is the first work in the order of work.'))
hb = '<div style="display:flex;gap:10px;flex:1;min-height:0;"><div style="flex:1;display:flex;flex-direction:column;gap:7px;">' + ''.join(ex(n, nm, s) for n, nm, s in HRSAYS[:6]) + '</div>'
hb += '<div style="flex:1;display:flex;flex-direction:column;gap:7px;">' + ''.join(ex(n, nm, s) for n, nm, s in HRSAYS[6:]) + '</div></div>'
S.append(paper(5, 'House Rules Explained', f'— The coach’s guide · the eleven house rules, ranked · the {EDITION}', 'Eleven house rules,<br>ranked.', 'The published words', hb.replace('font-size:12.3px', 'font-size:10.9px').replace('padding:10px 14px', 'padding:7px 12px').replace('font-size:15px;color:var(--ink9);margin-bottom:3px', 'font-size:13px;color:var(--ink9);margin-bottom:2px'),
 'Ranked by how much each rule is worth to a score. After the non-negotiables, the work goes down this list where the player is behind.'))

# 06 CLUTCH FACTOR · EXPLAINED
CFX = [('Clutch Factor Putting', 'Par-saving putts from 5 feet and out: how many he holes.'),
       ('Clutch Factor Ball Striking', 'After trouble (a recovery shot), par or better.'),
       ('Clutch Factor Response', 'After a bogey, the next three holes: no bogey in them.'),
       ('Clutch Factor Damage Control', 'Trouble holes held to bogey or better.'),
       ('Clutch Factor Dominance', 'A round that never needed to be clutch.'),
       ('Clutch Factor Closing', 'The last nine holes of a round started within 3 of the lead.'),
       ('Clutch Rating', 'Holes kept out of 18: clean holes plus comebacks, less lost holes. Tour 14, winners 16.'),
       ('Comeback Factor', 'Comebacks after a bad shot against the tour’s odds from the same spots. Tour 100, winners 112.'),
       ('Rule Plus/Minus', 'Holes won and lost against the field, with every rule kept and with one not kept.'),
       ('Strokes Above The Cut', 'Shots a round better than the player who just makes the cut. A winner’s week is about 5.'),
       ('Big Time Shot', 'Inside 6 feet (or holed) from 40 yards and out, a par-3 tee shot, or a drive on a par 4 of 360 yards or less. Tour 1 a round, winners about 1⅓.'),
       ('Clutch Putting Rating', 'Feet of putts holed divided by feet putted, printed like a batting average. Tour .222, winners .257. New in the 2027 House Rules.')]
cx = '<div style="display:flex;gap:10px;flex:1;min-height:0;">'
for half in (CFX[:6], CFX[6:]):
    cx += '<div style="flex:1;display:flex;flex-direction:column;gap:7px;">' + ''.join(f'<div class="blw" style="padding:9px 13px;"><div class="dsp" style="font-size:14px;color:#fff;margin-bottom:3px;">{n}</div><p class="bdw" style="font-size:11.6px;line-height:1.4;color:var(--g100);">{d}</p></div>' for n, d in half) + '</div>'
cx += '</div>'
S.append(dark(6, 'Clutch Factor Explained', '— The coach’s guide · Clutch Factor, in one line each', 'Clutch Factor:<br>the shots under pressure.', 'Readings, never graded', cx,
 'Clutch Factor is the umbrella name. Every Clutch Factor stat is a reading: it describes the week, it is never a grade.'))

# 07 THE WEEK AT A GLANCE
rowsR = []
for r in R4:
    rowsR.append([f'Round {r}', f'{START[r]}th' if START[r] == 10 else '1st', str(SC[r - 1]), MN(SC[r - 1] - PAR), sh(VSF[r]), f'{FW[r][0]} of {FW[r][1]}', f'{GIR[r][0]} of {GIR[r][1]}', str(PUT[r]), str(BIRD[r]), str(BOG[r]), avg(CPR[r])])
rowsR.append(['The week', '', str(TOT), MN(TOPAR), '+' + str(round(VSW)), f'{FWW[0]} of {FWW[1]}', f'{GIRW[0]} of {GIRW[1]}', str(PUTW), str(NB), str(NBOG), avg(CPRW)])
gl = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
gl += tile('Score', f'{TOT} ({MN(TOPAR)})', f'{FIN} · par {PAR}', 'var(--g700)')
gl += tile('Against the field', f'+{round(VSW)} shots', f'about {shots(VSW / 4)} a round better', 'var(--g700)')
gl += tile('Doubles · three-putts', '0 · 0', 'in 72 holes', 'var(--g700)')
gl += tile('Par 3s · 4s · 5s', f'E · {PT[4]["toPar"]} · {PT[5]["toPar"]}'.replace('-', '−'), 'to par for the week')
gl += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
gl += card('Round by round', tbl(['', 'Start', 'Score', 'To par', 'vs field', 'Fairways', 'Greens', 'Putts', 'Birdies', 'Bogeys', 'Clutch Putting Rating'], rowsR, 4), 1)
gl += '</div>'
S.append(paper(7, 'The Week At A Glance', '— The week at a glance', 'Three rounds better than the field.<br>One round to learn from.', f'{EVENT} · {FIN}', gl,
 'vs field = shots better (+) or worse (−) than the field’s average on the same holes that day. Fairways = par 4s and par 5s. Greens = greens in regulation. Clutch Putting Rating = feet of putts holed ÷ feet putted.'))

# 08 THE FLOOR
fl = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
fl += tile('Worst round of the week', f'+{WORST}', 'round 3 · a winner’s worst day is a par day', 'var(--bogT)')
fl += tile('His average round', f'−{fr(-AVG)}', f'so the worst was {fr(WORST - AVG)} shots above it', 'var(--ink9)')
fl += tile('Fairways in round 3', f'{FW[3][0]} of {FW[3][1]}', f'the other rounds {FW[1][0]}, {FW[2][0]} and {FW[4][0]} of 14', 'var(--bogT)')
fl += tile('Doubles in round 3', '0', 'five bogeys, never worse', 'var(--g700)')
fl += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
r3t = RD[3]['patterns']['roots']['Off the tee']; r3a = RD[3]['patterns']['roots']['Approach']
fl += card('What happened in round 3', bd(f'<b>The tee shot was the earliest link</b> on three of the five bogeys: {", ".join(f"H{x["h"]} " + x["note"].replace("Dr ", "driver ").replace("→", "into the") for x in r3t)}.') + bd(f'<b>The other two started with a long iron</b>: {", ".join(f"H{x["h"]} from {re.search(r"(\d+) →", x["note"]).group(1)} yards" for x in r3a)}.') + bd(f'<b>Two bogeys came straight after a bogey</b> (H3 then H4, H10 then H11): the reset hole asks for a par there.') + bd(f'<b>The putter went quiet</b>: {PUT[3]} putts, a Clutch Putting Rating of {avg(CPR[3])}. It came back to {avg(CPR[4])} on Sunday.'), 1.25)
fl += card('What the house rules ask', bd('“The house rules exist to raise the floor: to make your worst round of the week better.”', 13.5) + bd(f'His floor this week was <b>+{WORST}</b> with <b>no double</b>: the bogey was always the worst score. That is take the bogey before the double, kept.', 13.5) + bd(f'<b>The next step</b> is the tee shot that stays in play on the bad day, so a +2 becomes a par round.', 13.5), 1)
fl += '</div>'
S.append(paper(8, 'The Floor', '— The purpose · raise the floor', 'The worst round was +2,<br>with no double.', 'Official scores', fl,
 f'Worst round against his own average ({MN(TOPAR)} over four rounds, −{fr(-AVG)} a round); par is the tour line. Earliest link = the first shot on the hole that slipped (round-patterns, the Raw’s own count). Clubs estimated from distance.'))

# 09 OFF THE TEE
ot = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
ot += tile('Fairways hit', pc(*FWW), f'{FWW[0]} of {FWW[1]} · our line is 64%', 'var(--bogT)')
ot += tile('Driving distance', f'{DRV} yd', f'average · longest {LONG.replace("yd", "yards")}')
ot += tile('Good drives', f'{GOODW[0]} of {GOODW[1]}', 'in play and a full swing at the green', 'var(--g700)')
ot += tile('Penalty strokes', str(PEN), 'both with the driver (R2 H7, R4 H9)', 'var(--bogT)')
ot += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
ot += card('Fairways, round by round', tbl(['Round', 'Fairways', 'Rate', 'Tee shots in sand'], [[f'Round {r}', f'{FW[r][0]} of {FW[r][1]}', pc(*FW[r]), str(sum(1 for x in TEESAND if x[0] == r))] for r in R4] + [['The week', f'{FWW[0]} of {FWW[1]}', pc(*FWW), str(len(TEESAND))]], 2), 1)
ot += card('The read', bd(f'<b>Long and mostly in play</b>: {DRV} yards a drive, and {GOODW[0]} of {GOODW[1]} tee shots left a full swing at the green.') + bd(f'<b>The fairway number is the work</b>: {pc(*FWW)} for the week, under the 64% line. Two of four rounds were at or over it (rounds 2 and 4).') + bd(f'<b>Lay-backs</b> (clubs estimated): {LB["week"][0]} of {LB["week"][1]} in the fairway. All three misses were in round 3.') + bd(f'<b>The short par 4s</b> (H4 323, H16 329 yards): when the driver finished inside 40 yards he made {-sum(x["toPar"] for x in SP4_IN40)} birdies and a par on {len(SP4_IN40)} holes.'), 1.2)
ot += '</div>'
S.append(paper(9, 'Off The Tee', '— Off the tee · non-negotiables 1 and 5', 'Long and in play.<br>The fairway is the number.', 'Every tee shot in play · 64% fairways', ot,
 f'Fairways on par 4s and par 5s. Good drive = in play with a full swing at the green. Clubs estimated from distance ({BAGTXT} yards): a lay-back is any tee club that is not the driver.'))

# 10 APPROACH LADDER
rowsA = []
for b in BANDS:
    g = bgreens(b); rowsA.append([b[0], str(b[1]), f'{g} of {b[1]}' if b[1] else '—', f'{b[2]}%' if b[1] else '—'])
apx = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
apx += card('Greens hit, by the published ladder (yards)', tbl(['From', 'Shots', 'Greens', 'Rate'], rowsA, 3), 1.15)
apx += card('The read', bd(f'<b>From 160 yards and in he was a winner</b>: {IN160[0]} of {IN160[1]} greens, every band 67% or better.') + bd(f'<b>From 181 yards and out, {L181[0]} of {L181[1]}</b>. From 220 and out, none of 4.') + bd(f'<b>That is where the bogeys started</b>: all {len(ROOTAPP)} bogeys that began with the approach came from {APPYD[0]} to {APPYD[-1]} yards.') + bd(f'<b>Inside 40 feet</b> (house rule 3): {A40["week"][0]} of {A40["week"][1]} regulation approaches, {A40["weekPct"]}%. The long iron is most of the gap.'), 1)
apx += '</div>'
S.append(paper(10, 'Approach Map', '— Approach · the published ladder', 'From 160 in, ready.<br>From 181 out, the work.', 'Scoring zone is 160 yards and in', apx,
 'The regulation approach only (the shot played at par minus 2), sorted onto the fixed ladder; every band shows. Greens = on the green with that shot.'))

# 11 AROUND THE GREEN
cm = ab(FAC['arg']['chips']); fwg = ab(FAC['arg']['fullWedge'])
ag = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
ag += tile('Up and down', f'{SCR[0]} of {SCR[1]}', f'{pc(*SCR)} · rounds 1 and 2: 8 of 9', 'var(--ink9)')
ag += tile('Chips onto the green', f'{cm[0]} of {cm[1]}', 'the green is the minimum', 'var(--g700)')
ag += tile('Chips inside 6 ft', f'{SG6["week"][0]} of {SG6["week"][1]}', 'inside 6 feet is the target', 'var(--bogT)')
ag += tile('Full wedges on the green', f'{fwg[0]} of {fwg[1]}', '40 yards to the pitching wedge', 'var(--g700)')
ag += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
ag += card('Round by round', tbl(['', 'R1', 'R2', 'R3', 'R4', 'Week'], [['Up and down', *[x.strip() for x in FAC['arg']['byRound'].split('·')], pc(*SCR)], ['Chips on the green', *WC['cells'], f'{WC["week"][0]} of {WC["week"][1]}'], ['Chips inside 6 ft', *SG6['cells'], f'{SG6["week"][0]} of {SG6["week"][1]}']], 5), 1.3)
ag += card('The read', bd(f'<b>The green is almost always found</b>: {cm[0]} of {cm[1]} chips, pitches and bunker shots.') + bd(f'<b>The 6-foot circle is the next step</b>: about half finished inside it ({SG6["weekPct"]}%). In rounds 3 and 4 it was {SG6["cells"][2]} and {SG6["cells"][3]}, and the up-and-downs fell with it.') + bd('Take the lower shot that runs to the hole.'), 1)
ag += '</div>'
S.append(paper(11, 'Around The Green', '— Around the green · non-negotiable 2 · house rule 6', 'On the green every time.<br>Next: inside 6 feet.', 'The green is the minimum · inside 6 ft is the target', ag,
 'Up and down = par or better after a missed green. Chips = chips, pitches and bunker shots from inside 40 yards. Clubs estimated from distance.'))

# 12 PUTTING
pu = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
pu += tile('Holed from 6 ft and in', f'{IN6["week"][0]} of {IN6["week"][1]}', 'two misses, from 3 and 4 feet, both on the 11th', 'var(--g700)')
pu += tile('Three-putts', '0', 'in 72 holes', 'var(--g700)')
pu += tile('Long first putts left close', f'{LAG["week"][0]} of {LAG["week"][1]}', 'from 24 ft and out, within a tenth', 'var(--ink9)')
pu += tile('Clutch Putting Rating', avg(CPRW), f'{round(CPRM)} of {round(CPRA):,} feet holed · tour .222', 'var(--g700)')
pu += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
pu += card('Round by round', tbl(['', 'R1', 'R2', 'R3', 'R4', 'Week'], [['Putts', *[str(PUT[r]) for r in R4], str(PUTW)], ['One-putts', *[dict((x[0], x[1]) for x in RD[r]['facets']['putt']['rows'])['One-putts'] for r in R4], str(ONEP)], ['Inside 6 ft holed', *IN6['cells'], f'{IN6["week"][0]} of {IN6["week"][1]}'], ['First putt on a green hit (ft)', *[str(round(float(FPG[r].split()[0]))) for r in R4], ''], ['Clutch Putting Rating', *[avg(CPR[r]) for r in R4], avg(CPRW)]], 5), 1.35)
pu += card('The read', bd(f'<b>A tour putter this week</b>: {avg(CPRW)} against the tour’s .222, no three-putt, and {IN6["week"][0]} of {IN6["week"][1]} from 6 feet and in.') + bd(f'<b>Round 4 was a winner’s putting round</b>: {avg(CPR[4])}, {PUT[4]} putts, and the first putt started closer ({round(float(FPG[4].split()[0]))} feet on the greens he hit).') + bd(f'<b>Round 3 was the quiet one</b>: {avg(CPR[3])}, {PUT[3]} putts, first putts from {round(float(FPG[3].split()[0]))} feet.') + bd('Inside 6 feet is 100%: two misses is two to put away.'), 1)
pu += '</div>'
S.append(paper(12, 'Putting', '— Putting · house rules 1 and 4 · Clutch Putting Rating', 'No three-putts.<br>A tour putter.', 'Inside 6 ft is 100%', pu,
 'A putt = a stroke from on the green. Clutch Putting Rating = feet of putts holed ÷ feet of every putt hit, each putt by the distance it started from (tour .222, winners .257: PGA TOUR 2026, 3,065 made-cut rounds).'))

# 13 WHERE THE STROKES CAME FROM
ws = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
ws += card(f'The {NB} birdies · the shot that made each one', tbl(['Part of the game', 'Birdies'], [[p, str(MAK[p])] for p in PARTS], 1) + bd(f'<b>The irons and wedges made {MAK["Approach"]} of {NB}</b>: an approach to 10 feet or closer, then the putt.', 12.3) + bd(f'<b>The putter made {MAK["Putting"]}</b> from 13 to 36 feet.', 12.3), 1)
ws += card(f'The {NBOG} bogeys · the earliest shot that slipped', tbl(['Part of the game', 'Bogeys'], [[p, str(ROOT[p])] for p in PARTS], 1) + bd(f'<b>{ROOT["Approach"]} started with an approach</b>, every one from {APPYD[0]} to {APPYD[-1]} yards (clubs estimated: 4- to 7-iron).', 12.3) + bd(f'<b>{ROOT["Off the tee"]} started on the tee</b>: three in round 3, one a penalty in round 2.', 12.3) + bd('<b>None started with a chip or a putt.</b>', 12.3), 1)
ws += card('Par 3s, 4s and 5s · six-hole stretches', tbl(['', 'Holes', 'To par'], [[f'Par {p}s', str(PT[p]['holes']), MN(PT[p]['toPar'])] for p in (3, 4, 5)], 2) + bd(f'<b>Six-hole stretches level or better: {STRK} of 12.</b> Round 3 opened +2, round 4’s middle six were +2.', 12.3) + bd(f'<b>The short par 4s</b>, H4 and H16: {MN(SP4TOT)} for the week.', 12.3), 1)
ws += '</div>'
S.append(paper(13, 'Where The Strokes Came From', '— Where the strokes came from · the whole week', 'The iron made the birdies.<br>The long iron started the bogeys.', f'{NB} birdies · {NBOG} bogeys · 0 doubles', ws,
 'Each round’s own count (the Raw’s “where the strokes came from”): a birdie goes to the shot that made it; a bogey to the earliest shot on the hole that slipped. Clubs estimated from distance.'))

# 14 THE NON-NEGOTIABLES, GRADED
def nnrow(n, name, ch, txt, hl=False):
    sty = 'border-color:var(--bog);background:color-mix(in oklch,var(--bog) 8%,#fff);' if hl else ''
    return f'<div class="bl" style="display:flex;gap:14px;align-items:flex-start;{sty}"><span class="mono" style="font-size:19px;font-weight:700;color:var(--ink4);width:20px;">{n}</span><div style="flex:1;"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:4px;"><span class="dsp" style="font-size:15px;color:var(--ink9);">{name}</span>{ch}<span class="mono" style="font-size:10.5px;color:var(--ink5);margin-left:auto;">{txt[0]}</span></div><p class="bd" style="font-size:12px;">{txt[1]}</p></div></div>'
st = lambda c: ' · '.join({'kept': 'kept', 'broken': 'not kept', 'attention': 'attention'}.get(x, x) for x in c)
nb = '<div style="display:flex;flex-direction:column;gap:8px;flex:1;min-height:0;">'
nb += nnrow(1, NNSAYS[0][0], gr_(f'KEPT {NN[1]["kept"]} OF 4 ROUNDS', 'a'), ('R1–R4: ' + st(row(NNSAYS[0][0])['cells']), f'Lay-back tee shots in the fairway: <b>{LB["week"][0]} of {LB["week"][1]}</b> (clubs estimated). Round 3 missed three: the 4-iron and 3-wood into bunkers on H4 and H6, and one more in the rough.'))
nb += nnrow(2, NNSAYS[1][0], gr_(f'KEPT {NN[2]["kept"]} OF 4 ROUNDS', 'b'), ('R1–R4: ' + st(row(NNSAYS[1][0])['cells']), f'Wedge shots on the green: <b>{WG["week"][0]} of {WG["week"][1]}</b>. Of the {WG["week"][1] - WG["week"][0]} that missed, four were full wedges from 94 to 123 yards and two from beside the green; five of the six were played from the rough or sand.'), True)
nb += nnrow(3, NNSAYS[2][0], gr_(f'KEPT {NN[3]["kept"]} OF 4 ROUNDS', 'b'), ('R1–R4: ' + st(row(NNSAYS[2][0])['cells']), f'<b>{DZ["week"]}</b> leaves in 40–74 yards: three were the drive on the short par 4s (56, 50 and 62 yards), one a third shot from the rough. All four found the green. The written exception (his own band) is the coach’s call; 3 shots is too few to own one.'), True)
nb += nnrow(4, NNSAYS[3][0], gr_(f'KEPT {NN[4]["kept"]} OF 4 ROUNDS', 'b'), ('R1–R4: ' + st(row(NNSAYS[3][0])['cells']), f'Penalty strokes stand in (no hazard lines in the files): <b>{PEN}</b>, both from the driver (R2 H7 bogey, R4 H9 par).'), True)
nb += nnrow(5, NNSAYS[4][0], gr_('ONE MEDIUM, THREE HIGH', 'b'), ('R1–R4: ' + ' · '.join(LVL[r] for r in R4), f'The earliest link every round was the tee shot: fairways {" · ".join(pc(*FW[r]) for r in R4)} against the 64% line. Round 2 (71%) was the medium one. Six-hole stretches level or better: {STRK} of 12.'), True)
nb += '</div>'
S.append(paper(14, 'The Non-Negotiables', f'— The five non-negotiables, graded · the {EDITION}', 'One miss and the rule<br>is not kept for the round.', '4 rounds · graded literally', nb,
 f'Graded literally from the shot files. Rules 1 and 2 use clubs read from an ESTIMATED bag ({BAGTXT} yards; wedges = inside {PWY}). Rule 4 uses penalty strokes as its one named stand-in. Rule 5 is a level from the earliest link.'))

# 15 THE HOUSE RULES, RANKED
WOKEY = {}
for it in WOI: WOKEY[it['name']] = 'work'
for it in LEAVE: WOKEY[it['name']] = 'leave alone'
for it in WO['readings']: WOKEY[it['name']] = 'reading'
for it in WO['notMeasured']: WOKEY[it['name']] = 'not measured'
def hrrow(n, name, r, extra=''):
    k = WOKEY.get(name, '')
    if r.get('kind') == 'na': return [str(n), name, 'not measured', '—', 'no pin positions in the files']
    wk = f'{r["week"][0]} of {r["week"][1]}' if isinstance(r.get('week'), list) else str(r.get('week'))
    return [str(n), name, wk, ' · '.join(r['cells']), k + extra]
HRT = [hrrow(1, 'Inside 6 feet is sacred', IN6), hrrow(2, 'Every par 5 on the green in three, with the go line', P5), hrrow(3, 'Approach inside 40 feet', A40),
       hrrow(4, 'Beyond 24 feet, the target is the leave', LAG), hrrow(5, 'Take the bogey before the double', BADW, ' · 0 doubles'), hrrow(6, 'Short game finishes inside 6 feet', SG6),
       hrrow(7, 'Birdie conversion', BC), hrrow(8, 'Long par 4s: bogey is the enemy', LP4), hrrow(9, 'The reset hole', RESET),
       hrrow(10, 'A par-5 lay-up stays in the fairway, as close as it allows', LAY), hrrow(11, 'Miss on the long side / open side', row('Miss on the long side / open side'))]
HRT[4][1] += ' (bad lies played with a driver or wood)'; HRT[7][1] += ' (bogey or worse, 400 yd+)'; HRT[8][1] += ' (bogey after a bogey)'
hr = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
hr += card('The eleven house rules, ranked · his week', re.sub(r'(<t[dh] style="text-align:)right(;[^>]*>[^<]*</t[dh]>)(?=(?:<t[dh][^>]*>[^<]*</t[dh]>){3}</tr>)', r'\1left\2', tbl(['#', 'House rule', 'Week', 'R1 · R2 · R3 · R4', 'Order of work'], HRT, 2)).replace('font-size:12px', 'font-size:11px'), 2.1)
hr += card('The read', bd(f'<b>Ahead, leave alone</b>: the par 5s ({P5["week"][0]} of {P5["week"][1]} on in three) and birdie conversion ({BC["weekPct"]}%, elite is 35%).', 12) + bd(f'<b>First, the chip (rule 6)</b>: {SG6["week"][0]} of {SG6["week"][1]} inside 6 feet beats the field’s 35%, but it fell from {CH12[0]} of {CH12[1]} in rounds 1–2 to {CH34[0]} of {CH34[1]} at the weekend. We lead with it.', 12) + bd(f'<b>Behind</b>: inside 6 feet (two misses), the approach inside 40 feet ({A40["weekPct"]}%), the long putt leave, the reset hole ({RESET["week"][0]} of {RESET["week"][1]}) and one par-5 lay-up off the fairway.', 12) + bd(f'<b>Rule 5</b>: no double all week. One bad lie was played with a wood (R4 H17, a 3-wood from the fairway bunker, estimated; par).', 12) + bd('<b>Rule 11 is not measured</b>: no pin positions in the files.', 12), 1)
hr += '</div>'
S.append(paper(15, 'House Rules', f'— The house rules, ranked · the {EDITION}', 'Par 5s and birdies ahead.<br>Five rules to sharpen.', 'Each rule’s own measure', hr,
 f'Order of work (the website’s work-order code): “work” = behind the standard or the tour line; “leave alone” = kept or ahead; rule 8 is a reading, never graded. Par-5 lay-ups leaving 121 yards or more (a reading): {len(LAY121)} of {len(LAYL)}.'))

# 16 CLUTCH FACTOR
cfv = lambda k: f'{CF[k]["week"][0]} of {CF[k]["week"][1]}'
cl = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
cl += tile('Clutch Putting Rating', avg(CPRW), 'tour .222 · winners .257', 'var(--g700)')
cl += tile('Clutch Rating', f'{fr(CRW)} of 18', 'holes kept a round · tour 14 · winners 16', 'var(--g700)')
cl += tile('Strokes Above The Cut', f'+{fr(SAC)}', 'shots a round · a winner’s week about 5', 'var(--g700)')
cl += tile('Big Time Shot', f'{BTSW} this week', 'tour about 4 a week · winners about 5', 'var(--bogT)')
cl += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
cl += card('The family, week and round by round', tbl(['Stat', 'Week', 'R1 · R2 · R3 · R4'], [
    ['Clutch Factor Putting', cfv('Clutch Factor Putting'), cells(CF['Clutch Factor Putting']['cells'])],
    ['Clutch Factor Ball Striking', cfv('Clutch Factor Ball Striking'), cells(CF['Clutch Factor Ball Striking']['cells'])],
    ['Clutch Factor Response', cfv('Clutch Factor Response'), cells(CF['Clutch Factor Response']['cells'])],
    ['Clutch Factor Damage Control', cfv('Clutch Factor Damage Control'), cells(CF['Clutch Factor Damage Control']['cells'])],
    ['Clutch Factor Dominance', DOM, 'round 1'],
    ['Clutch Factor Closing', 'not measured', 'no leaderboard after R1–R3'],
    ['Comeback Factor', str(CBF), cells(row('Comeback Factor')['cells'])],
    ['Rule Plus/Minus · every rule kept', f'{KW}–{KL} ({pc(KW, KW + KL)})', cells(row('Rule Plus/Minus')['cells'])],
    ['Rule Plus/Minus · one not kept', f'{NW}–{NL} ({pc(NW, NW + NL)})', 'tour 63% / 25%'],
    ['Clutch Putting Rating', avg(CPRW), cells([avg(CPR[r]) for r in R4])]], 1).replace('font-size:12px', 'font-size:11.2px').replace('padding:5px 6px', 'padding:4px 6px'), 1.45)
cl += card('The read', bd(f'<b>When he kept every rule he won the hole {pc(KW, KW + KL)} of the time</b> ({KW} won, {KL} lost); the tour wins 63%. With one rule not kept he won {NW} and lost {NL}.', 12.3) + bd(f'<b>Damage Control {cfv("Clutch Factor Damage Control")}</b>: every trouble hole held to bogey or better.', 12.3) + bd(f'<b>Big Time Shot is the next number</b>: {BTSW} in four rounds, the tour about 4. It comes from the long iron and a good leave.', 12.3) + bd(f'<b>Clutch Factor Response</b>: after a bogey, {CF["Clutch Factor Response"]["week"][0]} of {CF["Clutch Factor Response"]["week"][1]} times no bogey in the next three.', 12.3), 1)
cl += '</div>'
S.append(paper(16, 'Clutch Factor', '— Clutch Factor · the shots under pressure', 'Kept the rules, won the holes.<br>The Big Time Shot is next.', 'Readings, never graded', cl,
 'Tour and winner lines: our tour studies (Clutch Rating, Comeback Factor and Rule Plus/Minus: 36 events; Big Time Shot: PGA TOUR 2026, 1 a round, winners about 1⅓; Clutch Putting Rating: PGA TOUR 2026, 3,065 made-cut rounds). Clutch Factor Closing needs his place after each round.'))

# 17 THE ORDER OF WORK
def ow(tag, name, state, plan, lead=False):
    sty = 'background:color-mix(in oklch,var(--lime) 13%,transparent);border-color:var(--lime6);' if lead else ''
    return f'<div class="blw" style="padding:8px 13px;{sty}"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:3px;"><span class="mono" style="font-size:10px;color:var(--lime4);letter-spacing:.06em;">{tag}</span><span class="dsp" style="font-size:13.5px;color:#fff;">{name}</span><span class="mono" style="font-size:10px;color:var(--g300);margin-left:auto;">{state}</span></div><p class="bdw" style="font-size:11.1px;line-height:1.36;color:var(--g100);">{plan}</p></div>'
Lw = '<div style="display:flex;flex-direction:column;gap:7px;flex:1;min-height:0;"><div class="kick" style="color:var(--lime4);font-size:9px;">First · the non-negotiables, in order</div>'
Lw += ow('NN 3', NNSAYS[2][0], f'kept {NN[3]["kept"]} of 4', 'On H4 and H16 (323 and 329 yards) pick the tee club before he gets there: the driver that finishes inside 40 yards (house rule 2: going is the plan), or a lay-back to a full-swing number. Not 40–74.')
Lw += ow('NN 4', NNSAYS[3][0], f'{PEN} penalty strokes', 'Both came from the driver. Two clubs at trouble: the one that clears it by 15, the one that stops 15 short.')
Lw += ow('NN 5', NNSAYS[4][0], 'one MEDIUM, three HIGH', f'The tee shot was the first link every round: {pc(*FWW)} of fairways, the line is 64%. Commit to the tee club that finds the fairway.')
Lw += f'<div class="blw" style="padding:8px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Counted from the estimated bag · shown as counts</div><p class="bdw" style="font-size:11.1px;line-height:1.36;color:var(--g100);">Non-negotiable 1: lay-backs {LB["week"][0]} of {LB["week"][1]} in the fairway. Non-negotiable 2: wedges {WG["week"][0]} of {WG["week"][1]} on the green. Clubs are read from distance, so they are counts, not items of work.</p></div></div>'
Rw = '<div style="display:flex;flex-direction:column;gap:7px;flex:1;min-height:0;"><div class="kick" style="color:var(--lime4);font-size:9px;">Then · the house rules, by rank, where he is behind</div>'
Rw += ow('HR 6 · LEADS', 'Short game finishes inside 6 feet', f'{CH12[0]} of {CH12[1]} → {CH34[0]} of {CH34[1]}', f'The coach’s pick to lead: rounds 1–2 {CH12[0]} of {CH12[1]} inside 6 feet, the weekend {CH34[0]} of {CH34[1]}. Of the ten weekend chips outside 6 feet, five were from the fairway and five from sand or rough. The lower shot that runs to the hole.', True)
Rw += ow('HR 1', 'Inside 6 feet is sacred', f'{IN6["week"][0]} of {IN6["week"][1]}', 'Two misses from 3 and 4 feet. The rule is 100%, every round.')
Rw += ow('HR 3', 'Approach inside 40 feet', f'{A40["weekPct"]}%', f'{A40["week"][0]} of {A40["week"][1]}. From the 181–200, 201–220 and 220+ bands, the middle of the green is the target.')
Rw += ow('HR 4', 'Beyond 24 feet, the target is the leave', f'{LAG["week"][0]} of {LAG["week"][1]}', 'Four long first putts finished outside a tenth, three in round 3. Putt to a distance.')
Rw += ow('HR 5', 'Take the bogey before the double', '0 doubles', 'One bad lie played with a 3-wood (estimated). From a bad lie, an iron back to a normal lie.')
Rw += ow('HR 9', 'The reset hole', f'{RESET["week"][0]} of {RESET["week"][1]} bogeys followed', 'The hole after a bogey: normal club, fully committed, middle of the green.')
Rw += ow('HR 10', 'A par-5 lay-up stays in the fairway, as close as it allows', f'{LAY["week"][0]} of {LAY["week"][1]}', 'One lay-up off the fairway (round 3).')
Rw += f'<div class="blw" style="padding:8px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Leave alone</div><p class="bdw" style="font-size:11.1px;line-height:1.36;color:var(--g100);">The par 5s, the chip onto the green, birdie conversion, the irons from 160 and in, no three-putts.</p></div></div>'
S.append(dark(17, 'The Order Of Work', '— The non-negotiables first, then the house rules by rank', 'Fix them in order.', 'From the website’s work-order code', '<div style="display:flex;gap:14px;flex:1;min-height:0;">' + Lw + Rw + '</div>'))

# 18 THE PRACTICE PLAN (games and gates from the house game bank, word for word)
GB = {g['name']: g for g in json.load(open('/home/user/rc-greenlight/site/practice-elements.json'))['games']}
def blk(n, rule, game, why, lead=False):
    g = GB[game]; sty = 'border-color:var(--g600);' if lead else ''
    return f'<div class="bl" style="display:flex;gap:14px;align-items:flex-start;padding:9px 14px;{sty}"><span class="mono" style="font-size:18px;font-weight:700;color:var(--g600);width:20px;">{n}</span><div style="flex:1;"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:3px;"><span class="dsp" style="font-size:14.5px;color:var(--ink9);">{game}</span><span class="kick" style="color:var(--ink5);font-size:8.6px;">{rule}</span></div><p class="bd" style="font-size:11.6px;"><b>Gate: {g["gate"]}.</b> {why}</p></div></div>'
pp = '<div style="display:flex;flex-direction:column;gap:7px;flex:1;min-height:0;">'
pp += blk(1, 'House rule 6 · leads', 'Short Sided', 'A good lie, then a bad one: half the weekend misses were from sand or rough. Opens every session.', True)
pp += blk(2, 'Non-negotiables 3 and 4', 'The Ladder', 'Call a number, carry it by 15 or stop 15 short. Never in between: the short par 4 tee shot and the trouble off the tee.')
pp += blk(3, 'Non-negotiable 5', 'The Link', 'The tee shot through the window, then the iron on the green, as one pair.')
pp += blk(4, 'House rule 1', 'The Clock', 'Four balls at 6 feet, then one must-make. Ends every session.')
pp += blk(5, 'House rule 4', 'The Putting 100', 'One foot at a time out to the marked hole, no three-putt.')
pp += blk(6, 'House rule 5', 'Back to a Normal Lie', 'Ten bad lies, an iron, hybrid or wedge back to a normal lie, never a wood.')
pp += blk(7, 'House rule 9', 'The Reset', 'Nine holes; the hole after each marked bogey is played for par.')
pp += blk(8, 'House rule 10', 'Lay-Up Lane', 'The lay-up in the fairway, a number inside his best band.')
pp += '</div>'
S.append(paper(18, 'The Practice Plan', '— Practice in the order of the rules · the house games', 'One game for each item,<br>in order.', 'Every gate from the game bank', pp,
 'Every game and gate is the house game bank’s, word for word. House rule 3 (approach inside 40 feet) has no house game yet: it is played on the course: from the 181–200, 201–220 and 220+ bands, the middle of the green. Equipment and the swing are the coach’s call.'))

# 19 CLOSE
S.append(f'''<section data-label="Close" data-screen-label="19" style="background:var(--g950);color:#fff;display:flex;flex-direction:column;justify-content:space-between;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.12;"><ellipse cx="830" cy="180" rx="520" ry="330" stroke="#5BD891" stroke-width="1.2"/><ellipse cx="200" cy="700" rx="380" ry="250" stroke="#B4EA32" stroke-width="1.1"/></svg>
  <div style="position:relative;padding:52px 64px 0;"><div class="lock"><div><div class="wm"><span style="color:#fff;">RCGreen</span><span style="color:var(--g400);">light</span></div><div class="desc" style="color:var(--g300);">State of the Game · Julian Perico</div></div></div></div>
  <div style="position:relative;padding:0 64px;">
    <h2 class="dsp" style="font-size:58px;line-height:1.0;color:#fff;margin-bottom:24px;">The irons and the putter are ready.<br><span style="color:var(--lime);">Next to master: the chip<br>inside 6 feet.</span></h2>
    <p style="font-size:17px;line-height:1.5;color:var(--g200);max-width:840px;margin-bottom:14px;">One tournament, four rounds: a small sample, read literally. What would sharpen the grading: his own yardage for each club (every club here is estimated from distance), the pin positions for the long side / open side, and his place after each round for Clutch Factor Closing.</p>
  </div>
  <div style="position:relative;padding:0 64px 44px;"><div class="kick" style="color:var(--g300);">Every number ends with a choice</div></div>
</section>''')

# 20 THE GAME PLAN
def f_(nm, col, t, p): return f'<div class="f"><span class="nm" style="color:{col};">{nm}</span><div><div class="t">{t}</div><p>{p}</p></div></div>'
def a_(n, t, p, r): return f'<div class="a"><span class="n">{n}</span><div><div class="t">{t}</div><p>{p}</p><div class="r">{r}</div></div></div>'
found = (f_(f'{IN160[0]}/{IN160[1]}', 'var(--g600)', 'Greens from 160 yards and in.', f'From 181 and out, {L181[0]} of {L181[1]}: every approach bogey started there.')
         + f_('0', 'var(--g600)', 'Doubles and three-putts.', f'72 holes. Clutch Putting Rating {avg(CPRW)}, the tour .222.')
         + f_(pc(*FWW), 'var(--bogT)', 'Fairways hit.', f'The line is 64%. Round 3: {FW[3][0]} of {FW[3][1]}, and three bogeys started on the tee.')
         + f_(f'{DZ["week"]}', 'var(--bogT)', 'Leaves in 40–74 yards.', 'Three from the driver on the short par 4s, H4 and H16.')
         + f_(f'{KW}–{KL}', 'var(--g600)', 'Holes won–lost with every rule kept.', f'{pc(KW, KW + KL)}, the tour 63%. Keep the rules and the holes follow.'))
work = (a_(1, 'The chip finishes inside 6 feet.', f'Rounds 1–2: {CH12[0]} of {CH12[1]}. The weekend: {CH34[0]} of {CH34[1]}. The lower shot that runs to the hole.', 'House rule 6 · Short game finishes inside 6 feet')
        + a_(2, 'Decide the short par 4 before the tee.', 'Driver inside 40 yards, or lay back to a full swing. Never 40–74.', 'Non-negotiable 3 · Never leave 40–74 yards')
        + a_(3, 'Two clubs at trouble off the tee.', 'The one that clears it by 15, the one that stops 15 short.', 'Non-negotiable 4 · Carry by 15, or lay back by 15')
        + a_(4, 'The tee shot that finds the fairway.', 'Commit to it: 64% of fairways is the line.', 'Non-negotiable 5 · Choose to play stress free')
        + a_(5, 'Every putt from 6 feet.', 'Holed. The Clock ends every session.', 'House rule 1 · Inside 6 feet is sacred')
        + a_(6, 'From 181–200, 201–220 and 220+: the middle of the green.', 'Inside 40 feet is a great shot; the long putt to a distance.', 'House rules 3 and 4'))
gp = f'''<section data-label="The Game Plan" data-screen-label="20" class="gp" style="background:var(--paper);color:var(--ink9);">
  <div style="position:absolute;inset:0;padding:30px 40px 22px;display:flex;flex-direction:column;">
    <div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px solid var(--bs);padding-bottom:12px;margin-bottom:12px;">
      <div><div class="kick" style="color:var(--g700);margin-bottom:8px;">Julian Perico · {EVENT} 2026 · the order of work</div><h2 class="h2" style="font-size:34px;">The Game Plan.</h2><p style="font-size:13.5px;color:var(--ink7);margin-top:7px;max-width:660px;line-height:1.45;">What we found in one week, the work in order, and what he already has. The story behind every number is in the pages before this one.</p></div>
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
          <div class="card" style="flex:1;padding:10px 13px;"><div class="kick" style="color:var(--g700);font-size:8.6px;margin-bottom:5px;">What he already has</div><p style="font-size:11px;line-height:1.42;color:var(--ink7);">Irons and wedges from 160 in, the chip onto the green, the par 5s, no three-putts: leave alone.</p></div>
          <div class="card" style="flex:1;padding:10px 13px;"><div class="kick" style="color:var(--g700);font-size:8.6px;margin-bottom:5px;">What would sharpen it</div><p style="font-size:11px;line-height:1.42;color:var(--ink7);">His own club yardages, pin positions, and his place after each round.</p></div>
        </div>
      </div>
    </div>
    <p class="fn" style="margin-top:9px;">{EVENT} 2026, {COURSE}: four rounds from the tour’s shot tracker, graded against the {EDITION}. Field = the field’s average on each hole, each round. Clubs estimated from distance.</p>
  </div>
</section>'''
S.append(gp)
for i in (2, 6, 7, 8, 9, 10, 11, 12):
    S[i] = S[i].replace('font-size:12.5px;margin-bottom:8px', 'font-size:14px;margin-bottom:12px').replace('font-size:12.3px;margin-bottom:8px', 'font-size:13.6px;margin-bottom:11px')
for i in (6, 8, 10, 11, 12):
    S[i] = S[i].replace('padding:5px 6px;font-size:12px', 'padding:8px 6px;font-size:13.5px')
S = [re.sub(r'data-screen-label="\d+"', f'data-screen-label="{i+1:02d}"', x, count=1) for i, x in enumerate(S)]
no_decimals(S)
vis = re.sub(r'<[^>]+>', ' ', '\n'.join(S))
assert not re.search(r'\bv2\d|house-rules-v|fat side|Clutch Putting(?! Rating)', vis), 'a stamp, "fat side" or a short Clutch name shows'
html = head + '\n\n'.join(S) + '\n\n</deck-stage>\n</body>\n</html>\n'
open(OUT, 'w').write(html)
print('ok', len(S), 'slides', dict(vsf=[round(VSF[r], 2) for r in R4], vsw=round(VSW, 2), cpr=avg(CPRW), cr=round(CRW, 2), sac=SAC, bts=BTSW, rpm=(KW, KL, NW, NL), mak=MAK, root=ROOT, appyd=APPYD, lay121=LAY121))
subprocess.run(['node', '/home/user/rc-greenlight/research/season-2026/players/race.js', OUT], check=True)
