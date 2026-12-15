# Mingbo Jiang · State of the Game · Fall 2026 (college) · the COACH-READY EDITION (2027 House Rules, internal stamp v20.3).
# Owner 2026-12-15: "can you make sense of these two reports and rebrand into RC Greenlight State of the Game" · "yes use the rickie model
# for plain coaching english".
# SOURCES (the player's two provider reports, no shot file):
#   S = Fall 2026 season report, 5 pages (images): 17 rounds = 12 tournament + 5 qualifying, strokes gained by part, approach / around the
#       green / putting tables with the provider's tour line.
#   C = custom report, 11 pages (text): 15 rounds (the 12 tournament rounds + 3 of the 5 qualifying: 1,105 = 897 + 208), putts by the foot,
#       lag proximity, scrambling by distance, approach by 25-yard band, birdie conversion.
# Rules: provider categories are READINGS; our ladder only where a band fits; no club = non-negotiables 1 and 2 not measured; rule 4 =
# penalty stand-in; comparisons are with the provider's own tour line (like with like). Coach-ready numbers via plain.py (no decimals).
import re, sys, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__)); SE = '/home/user/rc-greenlight/research/season-2026'
OUT = os.environ.get('OUT', HERE + '/../Mingbo Jiang - State of the Game - Fall 2026.html')
KIRIL = '/home/user/rc-greenlight/deliverables/Kiril Engeli Poretti - State of the Game.html'
src = open(KIRIL).read()
head = src[:src.index('<section')].replace('Kiril Engeli Poretti', 'Mingbo Jiang')
head = re.sub(r'<title>.*?</title>', '<title>Mingbo Jiang · State of the Game · Fall 2026</title>', head, flags=re.S)
exec(open(SE + '/cam-smith/_helpers.py').read())
sys.path.insert(0, SE + '/players'); from plain import fr, shots, sh, ev, rnd, ten, no_decimals
EDITION = '2027 House Rules'

# ---------------- THE DATA (typed from the two reports; page in brackets) ----------------
NR, NT, NQ, NC = 17, 12, 5, 15                     # S p1: 17 rounds, 12 tournament + 5 qualifying; C p1: 15 rounds
EVENTS = [  # S p1: event, finish, par, rounds
    ('Inverness Intercollegiate', 'T88', 71, [81, 78, 77]),
    ('Ben Hogan Collegiate', 'T72', 70, [68, 79, 79]),
    ('Golf Club of Georgia Collegiate', 'T27', 72, [74, 73, 71]),
    ('Steelwood Collegiate', 'T41', 72, [70, 73, 74]),
]
QUAL = 344                                          # S p1: five qualifying rounds, 68.8 average
SG = {  # strokes a round against the provider's tour line (S p2): all · tournament · qualifying
    'Off the tee': (0.00, -0.07, 0.16), 'Approach': (-0.82, -1.40, 0.56), 'Around the green': (-1.05, -1.65, 0.40),
    'Putting': (-0.91, -1.06, -0.54), 'Total': (-2.78, -4.19, 0.58)}
PARTYPE = {'Par 3s': (3.23, 15), 'Par 4s': (4.17, 33), 'Par 5s': (4.80, -9)}   # S p2: average, strokes to par over the 17 rounds
DIST = dict(eagle=2, birdie=48, par=182, bogey=59, double=13, other=2)        # S p2: 306 holes
GOAT = [  # S p2: a round, his · tour
    ('Three-putts', 0.88, 0.50), ('Bogey or worse on a par 5', 0.47, 0.25), ('Bogeys from 150 yards and in', 0.76, 0.60),
    ('Easy up-and-downs missed', 0.71, 0.55), ('Double bogey or worse', 0.88, 0.30), ('Two chips on one hole', 1.12, 0.47),
    ('Penalty strokes', 0.47, 0.38)]
DBL_LOST, DBL_LOST_T = 1.86, 0.50                   # strokes lost to doubles a round
DRIVE = dict(dist=279.9, dist_t=300.2, fw=70.8, fw_t=61.3, w15=64.4, sg_dist=-0.51, sg_acc=0.51, left=13.7, right=9.9, longest=328)
GIRFW = (75.7, 67.8, 77.1)                          # greens from the fairway: tournament · qualifying · tour (S p2)
BIRD = (23.7, 23.0, 31.0)                           # provider's birdie conversion
BOUNCE = (11.7, 18.2, 21.6)                         # provider's bounce back
APP = [  # S p3, from: shots, greens %, tour %, proximity ft, tour ft
    ('Fairway · under 100', 11, 81.8, 87.0, 19.4, 17.3), ('Fairway · 100–150', 83, 84.3, 83.0, 23.1, 22.4),
    ('Fairway · 150–200', 84, 65.5, 75.4, 30.4, 31.3), ('Fairway · 200+', 65, 40.0, 59.2, 50.8, 48.8),
    ('Rough · under 150', 28, 60.7, 70.4, 35.7, 32.1), ('Rough · 150–200', 16, 37.5, 57.9, 49.4, 46.9)]
GIR_C, GIR_CN = 165, 270                            # C: greens hit, holes (15 rounds)
PROX_C = 36                                         # C: 35 ft 10 in average approach proximity
ARG = dict(save=47.5, save_t=64.4, prox=13.0, prox_t=9.2)                    # S p4
ARGLIE = [('Fairway', 68.2, 82.2, 8.2, 4.8), ('Rough', 37.3, 58.1, 14.6, 10.8), ('Sand', 41.4, 52.6, 15.9, 12.2)]  # saved %, tour, prox ft, tour
SHORTSIDED = [('Rough, 20–30 yards', 6, 0), ('Sand, 10–20 yards', 3, 1)]     # S p4 opportunities: shots, saved
SCRAM = dict(all=(43.8, 105), u10=76.9, d10_20=46.5, d20_30=26.3, sand=(40.7, 27))   # C
PUTT = dict(putts=30.71, putts_t=29.06, one=31.7, one_t=39.1)               # S p5
MAKE = [('3 ft and in', 99.0, 99.4), ('4–5 ft', 86.5, 86.4), ('6–8 ft', 54.8, 61.3), ('9–10 ft', 41.7, 44.6), ('11–15 ft', 22.4, 31.0)]
FOOT = {3: (179, 181), 4: (28, 32), 5: (14, 17), 6: (7, 10)}               # C: holed / putts, by the foot (3 = 3 ft and in)
LAG = [  # S p5 three-putt % · C average leave (inches)
    ('16–20 ft', 2.9, 20), ('21–25 ft', 0.0, 22), ('26–30 ft', 0.0, 24), ('31–35 ft', 19.0, 46), ('36–40 ft', 16.7, 43), ('41 ft and out', 21.4, 64)]

# ---------------- what follows from it ----------------
TOT = sum(sum(r) for *_, r in EVENTS)
assert TOT == 897 and (TOT + QUAL) == 1241 and round((TOT + QUAL) / NR, 2) == 73.0 and round(1105 / NC, 2) == 73.67
assert sum(DIST.values()) == NR * 18 and DIST['par'] + DIST['birdie'] + DIST['eagle'] + DIST['bogey'] + DIST['double'] + DIST['other'] == 306
assert sum(v for _, v in PARTYPE.values()) == 39   # +2.29 a round × 17
EVP = [(n, f, p, r, sum(r) - 3 * p, max(r) - p, min(r) - p) for n, f, p, r in EVENTS]
WORST = sum(e[5] for e in EVP) / len(EVP)           # 5.75
TPR = [e[4] / 3 for e in EVP]                       # to par a round, event by event
TOPAR = 39 / NR
DBLN = DIST['double'] + DIST['other']               # 15 doubles or worse
BIRDN = DIST['birdie'] + DIST['eagle']
IN6 = (sum(a for a, b in FOOT.values()), sum(b for a, b in FOOT.values()))   # 228 of 240
MISS6 = IN6[1] - IN6[0]
P46 = (sum(FOOT[k][0] for k in (4, 5, 6)), sum(FOOT[k][1] for k in (4, 5, 6)))
assert IN6 == (228, 240) and MISS6 == 12 and P46 == (49, 59)
# THE BAG (owner 2026-12-15: "Let's go with club yardages that are 10% below tour average so pitching wedge should be about 140";
# "this system doesn't have shot by shot with each club"): the TrackMan PGA TOUR average carries (rev-history 2026-11-13) less 10%,
# an ESTIMATE; the PW set to 140 by the owner.
TOURBAG = [('Driver', 282), ('3W', 249), ('5W', 236), ('Hybrid', 231), ('3i', 218), ('4i', 209), ('5i', 199), ('6i', 188), ('7i', 176), ('8i', 164), ('9i', 152), ('PW', 142)]
BAG = [(c, round(y * 0.9)) for c, y in TOURBAG]
BAG[-1] = ('PW', 140)   # owner 2026-12-15: "Set PW to 140" (10% below would be 128); the rest stay 10% below
BAG[-2] = ('9i', 150)   # owner 2026-12-15: "9 around 150" (10% below would be 137)
PWY = BAG[-1][1]
assert PWY == 140 and BAG[-2] == ('9i', 150) and BAG[0][1] == 254
WEDGE = [('fairway', 8, 10), ('rough', 3, 8), ('sand', 2, 2)]   # C: greens hit from inside 100 yards (80% of 10, 37.5% of 8, 100% of 2)
WON, WN = sum(a for _, a, b in WEDGE), sum(b for _, a, b in WEDGE); WMISS = WN - WON
assert (WON, WN) == (13, 20)
BAGTXT = ' · '.join(f'{c} {y}' for c, y in BAG)
PEN = round(0.47 * NR)                              # 8
SSN = sum(n for _, n, s in SHORTSIDED); SSS = sum(s for _, n, s in SHORTSIDED)
BCONV = round(21.2)                                 # C: birdie conversion 21.2% of 165 greens hit
pc = lambda v: f'{v:.0f}%'
ft = lambda v: f'{v:.0f} ft'
inch = lambda i: f'{i // 12} ft {i % 12} in' if i % 12 else f'{i // 12} ft'
S = []

# 01 COVER
S.append(f'''<section data-label="Cover" data-screen-label="01" style="background:var(--g950);color:#fff;display:flex;flex-direction:column;justify-content:space-between;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.12;"><ellipse cx="830" cy="180" rx="520" ry="330" stroke="#5BD891" stroke-width="1.2"/><ellipse cx="830" cy="180" rx="400" ry="240" stroke="#5BD891" stroke-width="1.1"/><ellipse cx="830" cy="180" rx="270" ry="155" stroke="#5BD891" stroke-width="1"/><ellipse cx="200" cy="700" rx="380" ry="250" stroke="#B4EA32" stroke-width="1.1"/><ellipse cx="200" cy="700" rx="240" ry="150" stroke="#B4EA32" stroke-width="1"/></svg>
  <div style="position:relative;padding:52px 64px 0;display:flex;justify-content:space-between;align-items:flex-start;">
    <div class="lock"><div><div class="wm"><span style="color:#fff;">RCGreen</span><span style="color:var(--g400);">light</span></div><div class="desc" style="color:var(--g300);">Course strategy · built on your numbers</div></div></div>
    <div class="kick" style="color:var(--g200);border:1px solid var(--bi);border-radius:999px;padding:9px 17px;">State of the Game · Fall 2026</div>
  </div>
  <div style="position:relative;padding:0 64px;margin-top:56px;">
    <div class="kick" style="color:var(--lime4);margin-bottom:20px;">Mingbo Jiang · college fall season · {NT} tournament rounds + {NQ} qualifying</div>
    <h1 class="dsp" style="font-size:78px;line-height:.92;color:#fff;margin-bottom:24px;">Better every event.<br><span style="color:var(--lime);">The floor is the work:<br>the double and the chip.</span></h1>
    <p style="font-size:17px;line-height:1.5;color:var(--g200);max-width:800px;">His scoring came down at every event of the fall: from {fr(TPR[0])} over par a round at the first to {fr(TPR[3])} over at the last. The driver is already a strength. The shots go to the double bogey, the chip that stays off the green and the putt from 6 to 15 feet.</p>
  </div>
  <div style="position:absolute;left:0;right:0;bottom:0;padding:0 64px 52px;display:flex;gap:14px;">
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Fairways hit</div><div class="big mono" style="font-size:38px;color:var(--lime);">{pc(DRIVE['fw'])}</div><div class="fnw" style="margin-top:4px;">tour {pc(DRIVE['fw_t'])}</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Double bogeys or worse</div><div class="big mono" style="font-size:38px;color:#fff;">{DBLN} in {NR}</div><div class="fnw" style="margin-top:4px;">rounds · tour {ev(GOAT[4][2])}</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Worst round of the week</div><div class="big mono" style="font-size:38px;color:#fff;">{fr(WORST)} over</div><div class="fnw" style="margin-top:4px;">par, on average · {len(EVENTS)} events</div></div>
    <div class="blw" style="flex:1;"><div class="kick" style="color:var(--g300);font-size:9px;margin-bottom:7px;">Rounds studied</div><div class="big mono" style="font-size:38px;color:#fff;">{NR}</div><div class="fnw" style="margin-top:4px;">{NT} tournament · {NQ} qualifying</div></div>
  </div>
</section>''')

# 02 THE SEASON IN THREE LINES
S.append(f'''<section data-label="The Season" data-screen-label="02" style="background:var(--g950);color:#fff;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.08;"><ellipse cx="528" cy="408" rx="540" ry="360" stroke="#5BD891" stroke-width="1.1"/><ellipse cx="528" cy="408" rx="380" ry="250" stroke="#5BD891" stroke-width="1"/></svg>
  <div style="position:absolute;inset:0;padding:56px 64px;display:flex;flex-direction:column;justify-content:center;">
    <div class="kick" style="color:var(--lime4);margin-bottom:22px;">The season in three lines</div>
    <h2 class="dsp" style="font-size:54px;line-height:1.02;color:#fff;margin-bottom:30px;">Better every week.<br>A tour driver already.<br>The doubles set the floor.</h2>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:860px;margin-bottom:16px;"><b style="color:var(--lime4);">What he does well:</b> {pc(DRIVE['fw'])} of fairways (tour {pc(DRIVE['fw_t'])}); holes {pc(MAKE[1][1])} from 4–5 feet, level with the tour ({pc(MAKE[1][2])}); {abs(PARTYPE['Par 5s'][1])} under par on the par 5s for the fall.</p>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:860px;margin-bottom:16px;"><b style="color:var(--lime4);">What costs him:</b> a double bogey or worse {ev(GOAT[4][1])} (tour {ev(GOAT[4][2])}); around the green he gives up {shots(-SG['Around the green'][1])} a round in tournaments; from 6 to 15 feet he holes fewer than the tour.</p>
    <p style="font-size:19px;line-height:1.5;color:var(--g100);max-width:860px;"><b style="color:var(--lime4);">The shape of the fall:</b> {fr(TPR[0])} over par a round at the first event, {fr(TPR[1])} at the second, then {fr(TPR[2])} and {fr(TPR[3])}. In qualifying he was {shots(SG['Total'][2])} a round better than the tour line; in tournaments, {shots(-SG['Total'][1])} behind it.</p>
  </div>
</section>''')

# 03 WHAT THE TWO REPORTS SAY
rc = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
rc += card('The season report', bd(f'<b>{NR} rounds</b>: the {NT} tournament rounds of four events and {NQ} qualifying rounds.') + bd(f'Scoring average <b>73</b>, about {fr(TOPAR)} over par a round. Qualifying average about <b>{round(QUAL / NQ)}</b>.') + bd('Shots a round against the tour line, part by part; greens, chips and putts by distance; the five “bogey makers”.'), 1)
rc += card('The custom report', bd(f'<b>{NC} rounds</b>: the same {NT} tournament rounds and {NC - NT} of the {NQ} qualifying rounds (1,105 strokes = 897 + 208).') + bd('Putts holed foot by foot, how close the long putts finish, chips saved by distance, approaches by 25-yard band.') + bd('Same player, same fall: the two agree wherever they overlap.'), 1)
rc += card('How this deck reads them', bd('<b>Their categories are readings.</b> We grade the 2027 House Rules only where a number measures the rule as written.') + bd('<b>The tour line is theirs</b>, so every comparison is like with like.') + bd(f'<b>No club for each shot</b>: clubs are read from a bag 10% below the tour average (pitching wedge {PWY} yards), an estimate. The rules it can’t reach are marked and listed on the last page.'), 1)
rc += '</div>'
S.append(paper(3, 'Two Reports', '— What the two reports say · and how they fit', 'One fall season.<br>Two windows on it.', f'{NR} rounds · {NC} rounds', rc,
 f'Check: the four events add to 897 strokes; with the five qualifying rounds (344) that is 1,241 in {NR} rounds, the season report’s 73 average. The custom report’s 1,105 strokes = 897 + 208, three qualifying rounds.'))

# 04 THE READ
def frow(name, a, b, note, good=True):
    col = 'var(--g700)' if good else 'var(--bogT)'
    return f'<div class="bl" style="display:flex;gap:12px;align-items:center;padding:11px 14px;"><div style="flex:1.2;"><div class="dsp" style="font-size:15px;color:var(--ink9);">{name}</div><div class="fn" style="margin-top:3px;">{note}</div></div><div class="big mono" style="font-size:22px;color:{col};width:130px;text-align:right;">{a}</div><div class="mono" style="font-size:12px;color:var(--ink5);width:120px;text-align:right;">qualifying {b}</div></div>'
read = '<div style="display:flex;gap:14px;flex:1;min-height:0;"><div style="flex:1.5;display:flex;flex-direction:column;gap:8px;">'
for k in ('Off the tee', 'Approach', 'Around the green', 'Putting'):
    a, t, q = SG[k]
    note = {'Off the tee': f'{pc(DRIVE["fw"])} fairways, {round(DRIVE["dist"])} yards a drive · straight wins back what the length gives up',
            'Approach': f'greens from 150–200 yards {pc(APP[2][2])} (tour {pc(APP[2][3])}), from 200+ {pc(APP[3][2])} (tour {pc(APP[3][3])})',
            'Around the green': f'up and down {pc(ARG["save"])} of the time (tour {pc(ARG["save_t"])}) · a chip finishes {ft(ARG["prox"])} away (tour {ft(ARG["prox_t"])})',
            'Putting': f'{fr(PUTT["putts"])} putts a round (tour {fr(PUTT["putts_t"])}) · a three-putt {ev(GOAT[0][1])}'}[k]
    read += frow(k + ' · tournaments', sh(t), sh(q), note, t > -0.25)
read += '</div>'
read += card('The scorecard · all ' + str(NR) + ' rounds', bd(f'Over par <b>{fr(TOPAR)} a round</b>') + bd(f'Birdies or better <b>{fr(BIRDN / NR)} a round</b>') + bd(f'Bogeys <b>{fr(DIST["bogey"] / NR)} a round</b>') + bd(f'Doubles or worse <b>{ev(DBLN / NR)}</b> (tour {ev(GOAT[4][2])})') + bd(f'Par 3s <b>+{PARTYPE["Par 3s"][1]}</b> · par 4s <b>+{PARTYPE["Par 4s"][1]}</b> · par 5s <b>−{abs(PARTYPE["Par 5s"][1])}</b>, strokes for the fall'), 1)
read += '</div>'
S.append(paper(4, 'The Read', '— The read · four parts of the game against the tour line', 'Level off the tee.<br>The shots go around the green.', f'{NT} tournament rounds', read,
 'Shots a round against the season report’s tour line (+ = better). Tournaments: the 12 rounds of the four events; qualifying: the five qualifying rounds. Scorecard: all 17 rounds, 306 holes.'))

# 05 THE FLOOR
fl = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
fl += tile('Worst round of the week', f'{fr(WORST)} over par', f'average of {len(EVENTS)} events · a winner’s is par', 'var(--bogT)')
fl += tile('Doubles or worse', f'{DBLN}', f'in {NR} rounds · tour {ev(GOAT[4][2])}', 'var(--bogT)')
fl += tile('Strokes lost to them', shots(DBL_LOST), f'a round · tour {shots(DBL_LOST_T)}', 'var(--bogT)')
fl += tile('Best event', f'+{EVP[3][4]}', f'{EVP[3][0]} · {EVP[3][1]}', 'var(--g700)')
fl += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
rowsE = [[n, f, '–'.join(map(str, r)), ('+' if t > 0 else '') + str(t), f'+{w}' if w > 0 else str(w)] for n, f, p, r, t, w, b in EVP]
fl += card('Event by event', tbl(['Event', 'Finish', 'Rounds', 'To par', 'Worst round'], rowsE, 3), 1.35)
fl += card('What the house rules ask', bd('“The house rules exist to raise the floor: to make your worst round of the week better.”', 13.5) + bd(f'His worst round went from <b>+{EVP[0][5]}</b> and <b>+{EVP[1][5]}</b> at the first two events to <b>+{EVP[2][5]}</b> at each of the last two.', 13.5) + bd(f'<b>The doubles set the floor</b>: {DBLN} in {NR} rounds cost him {shots(DBL_LOST)} a round, the tour half a shot. Take the bogey before the double.', 13.5), 1)
fl += '</div>'
S.append(paper(5, 'The Floor', '— The purpose · raise the floor', 'The worst round came down<br>every event.', 'Official scores', fl,
 'Worst round = the highest round of each event against that course’s par (Inverness par 71, Ben Hogan par 70, Georgia and Steelwood par 72). Doubles and strokes lost: the season report, all 17 rounds.'))

# 06 OFF THE TEE
ot = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
ot += tile('Fairways hit', pc(DRIVE['fw']), f"tour {pc(DRIVE['fw_t'])} · our line is 64%", 'var(--g700)')
ot += tile('Driving distance', f"{round(DRIVE['dist'])} yd", f"tour {round(DRIVE['dist_t'])} · longest {DRIVE['longest']}")
ot += tile('Within 15 yards of the fairway', pc(DRIVE['w15']), 'of every drive', 'var(--g700)')
ot += tile('Off the tee · tournaments', sh(SG['Off the tee'][1]), f"shots a round · qualifying {sh(SG['Off the tee'][2])}")
ot += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
ot += card('Where the drive goes', tbl(['', 'Mingbo', 'Tour'], [['Fairway', pc(DRIVE['fw']), pc(DRIVE['fw_t'])], ['Left rough', pc(DRIVE['left']), '—'], ['Right rough', pc(DRIVE['right']), '—'], ['Distance', f"{round(DRIVE['dist'])} yd", f"{round(DRIVE['dist_t'])} yd"]], 1) + f'<p class="fn" style="margin-top:6px;">The length costs him {shots(-DRIVE["sg_dist"])} a round; the accuracy wins {shots(DRIVE["sg_acc"])} back.</p>', 1.1)
ot += card('The read', bd(f'<b>The tee shot is a strength</b>: {pc(DRIVE["fw"])} of fairways, about ten more in every hundred than the tour. Level with the tour line overall.') + bd(f'<b>The miss is a little more left than right</b>: {pc(DRIVE["left"])} in the left rough, {pc(DRIVE["right"])} in the right.') + bd('<b>Leave alone.</b> Distance will come with the body; the fairway is the habit to keep.'), 1)
ot += '</div>'
S.append(paper(6, 'Off The Tee', '— Off the tee · non-negotiables 1 and 5', 'Straight wins back<br>what the length gives up.', 'Every tee shot in play · 64% fairways', ot,
 'From the season report (17 rounds) and the custom report (left / right rough, longest drive; 15 rounds). The reports name no club, so non-negotiable 1 (the lay-back club in the fairway) cannot be graded.'))

# 07 APPROACH
rowsA = [[n, str(k), pc(g), pc(gt), ft(p), ft(pt)] for n, k, g, gt, p, pt in APP]
apx = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
apx += card('Greens hit by where it came from', tbl(['From (yards)', 'Shots', 'Greens', 'Tour', 'Left', 'Tour'], rowsA, 2), 1.55)
apx += card('The read', bd(f'<b>From 100–150 yards off the fairway he is the tour</b>: {pc(APP[1][2])} of greens (tour {pc(APP[1][3])}), {APP[1][1]} shots.') + bd(f'<b>From 150 out the green gets away</b>: {pc(APP[2][2])} from 150–200 (tour {pc(APP[2][3])}) and {pc(APP[3][2])} from 200+ (tour {pc(APP[3][3])}). The 200+ shot alone costs him about a third of a shot a round.') + bd(f'<b>From the rough</b>: {pc(APP[4][2])} under 150 (tour {pc(APP[4][3])}).') + bd(f'In {NC} rounds: {fr(GIR_C / NC)} greens a round, {pc(100 * GIR_C / GIR_CN)}.'), 1)
apx += '</div>'
S.append(paper(7, 'Approach Map', '— Approach · greens hit', 'The scoring iron is the tour’s.<br>The long iron is the work.', 'Scoring zone is 160 yards and in', apx,
 'The season report’s own distance groups (17 rounds); “left” = how far the ball finished from the hole. Our published ladder needs a shot file: these groups do not line up with its bands, so they read as they are.'))

# 08 AROUND THE GREEN
ag = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
ag += tile('Up and down', pc(ARG['save']), f"tour {pc(ARG['save_t'])}", 'var(--bogT)')
ag += tile('A chip finishes', ft(ARG['prox']), f"from the hole · tour {ft(ARG['prox_t'])}", 'var(--bogT)')
ag += tile('Two chips on a hole', rnd(GOAT[5][1]), f"tour {ev(GOAT[5][2])}", 'var(--bogT)')
ag += tile('Around the green · tournaments', sh(SG['Around the green'][1]), f"shots a round · qualifying {sh(SG['Around the green'][2])}", 'var(--bogT)')
ag += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
rowsG = [[l, pc(s), pc(st), ft(p), ft(pt)] for l, s, st, p, pt in ARGLIE]
rowsG += [['Inside 10 yards', pc(SCRAM['u10']), '—', '', ''], ['10–20 yards', pc(SCRAM['d10_20']), '—', '', ''], ['20–30 yards', pc(SCRAM['d20_30']), '—', '', '']]
ag += card('Saved, by the lie and the distance', tbl(['From', 'Saved', 'Tour', 'Left', 'Tour'], rowsG, 1), 1.3)
ag += card('The read', bd(f'<b>The biggest gap in his game</b>: {shots(-SG["Around the green"][1])} a round in tournaments. From the fairway he saves {pc(ARGLIE[0][1])} (tour {pc(ARGLIE[0][2])}); from the rough {pc(ARGLIE[1][1])} (tour {pc(ARGLIE[1][2])}).') + bd(f'<b>Short-sided</b>: at least {SSN} times, saved {SSS}. From 20–30 yards in the rough, short-sided, {SHORTSIDED[0][2]} of {SHORTSIDED[0][1]}.') + bd('<b>A chip that stays off the green is where a bogey becomes a double.</b> The green first, then the 6-foot circle.'), 1)
ag += '</div>'
S.append(paper(8, 'Around The Green', '— Around the green · house rules 6 and 11', 'The green first.<br>Then inside 6 feet.', 'The green is the minimum · inside 6 ft is the target', ag,
 'Saved = up and down (the season report by lie, 17 rounds; by distance from the custom report, 15 rounds). “Left” = how far the chip finished from the hole, on average.'))

# 09 PUTTING
rowsP = [[b, pc(m), pc(t)] for b, m, t in MAKE]
rowsL = [[b, inch(i), pc(t)] for b, t, i in LAG]
pu = '<div style="display:flex;gap:12px;margin-bottom:14px;">'
pu += tile('Holed from 6 ft and in', f'{IN6[0]} of {IN6[1]}', f'{MISS6} missed in {NC} rounds · the rule is 100%', 'var(--bogT)')
pu += tile('Holed from 4–6 ft', f'{P46[0]} of {P46[1]}', 'level with the tour from 4–5 ft', 'var(--g700)')
pu += tile('Three-putts', rnd(GOAT[0][1]), f'tour {ev(GOAT[0][2])}', 'var(--bogT)')
pu += tile('Putts a round', fr(PUTT['putts']), f"tour {fr(PUTT['putts_t'])}")
pu += '</div><div style="display:flex;gap:14px;flex:1;min-height:0;">'
pu += card('Holed, by the length', tbl(['Feet', 'Mingbo', 'Tour'], rowsP, 1), 1)
pu += card('The long putt: where it finishes', tbl(['First putt', 'Left, on average', 'Three-putts'], rowsL, 1), 1.15)
pu += card('The read', bd('<b>Inside 5 feet he is the tour.</b>') + bd(f'<b>From 6 to 15 feet he holes fewer</b>: {pc(MAKE[2][1])} from 6–8 (tour {pc(MAKE[2][2])}), {pc(MAKE[4][1])} from 11–15 (tour {pc(MAKE[4][2])}).') + bd(f'<b>Inside 30 feet the speed is good</b>: no three-putts from 21–30 feet. <b>From the 31–35, 36–40 and 41+ ft rows it leaves 3½ to 5½ feet</b>, and the three-putts come from those rows.'), 1)
pu += '</div>'
S.append(paper(9, 'Putting', '— Putting · house rules 1 and 4', 'Inside 5 feet, the tour.<br>From 31 feet, the leave.', 'Inside 6 ft is 100%', pu,
 'Holed by length and three-putts: the season report (17 rounds). Foot-by-foot counts and where the long putt finished: the custom report (15 rounds); “3 ft and in” there counts every putt of 3 feet or less.'))

# 10 NON-NEGOTIABLES
def nn(n, name, ch, txt, hl=False):
    sty = 'border-color:var(--bog);background:color-mix(in oklch,var(--bog) 8%,#fff);' if hl else ''
    return f'<div class="bl" style="display:flex;gap:14px;align-items:flex-start;{sty}"><span class="mono" style="font-size:19px;font-weight:700;color:var(--ink4);width:20px;">{n}</span><div style="flex:1;"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:4px;"><span class="dsp" style="font-size:15px;color:var(--ink9);">{name}</span>{ch}</div><p class="bd" style="font-size:12px;">{txt}</p></div></div>'
nb = '<div style="display:flex;flex-direction:column;gap:8px;flex:1;min-height:0;">'
nb += nn(1, 'Lay back and you hit the fairway', chip('NOT MEASURED · NO LAY-BACK SHOWS', 'b'), f'Every tee shot reads as a driver: {round(DRIVE["dist"])} yards a drive on all drives and on driver holes alike, so no lay-back can be picked out from the bag. A reading: <b>{pc(DRIVE["fw"])}</b> of all tee shots in the fairway (tour {pc(DRIVE["fw_t"])}).')
nb += nn(2, 'Wedges always find the green', chip(f'NOT KEPT · {WMISS} OFF THE GREEN', 'b'), f'Every shot inside {PWY} yards reads as a wedge. Inside 100 yards <b>{WON} of {WN}</b> found the green in {NC} rounds: from the {WEDGE[0][0]} {WEDGE[0][1]} of {WEDGE[0][2]}, the {WEDGE[1][0]} {WEDGE[1][1]} of {WEDGE[1][2]}, the {WEDGE[2][0]} {WEDGE[2][1]} of {WEDGE[2][2]}. Around the green a second chip {rnd(GOAT[5][1])} (tour {ev(GOAT[5][2])}).', True)
nb += nn(3, 'Never leave 40–74 yards', chip('READING', 'b'), f'No leave is recorded shot by shot. A reading: <b>3</b> approaches from the fairway at 50–75 yards in {NC} rounds; the 40–49 yard shots are not in the report.')
nb += nn(4, 'Carry by 15, or lay back by 15', chip('STAND-IN · REVIEW', 'b'), f'No hazard lines, so penalty strokes stand in: <b>{PEN}</b> in {NR} rounds, {ev(GOAT[6][1])} (tour {ev(GOAT[6][2])}).', True)
nb += nn(5, 'Choose to play stress free', chip('READING', 'b'), f'The level needs each hole shot by shot. Readings: <b>{DBLN}</b> doubles or worse and <b>{round(GOAT[0][1] * NR)}</b> three-putts in {NR} rounds, {PEN} penalty strokes.', True)
nb += '</div>'
S.append(paper(10, 'The Non-Negotiables', f'— The five non-negotiables · the {EDITION}', 'Graded only where<br>the numbers measure the rule.', f'{NR} rounds · no shot file', nb,
 f'Graded literally: one miss breaks a rule. No club is recorded for each shot, so clubs are read from a bag at the TrackMan tour-average carry less 10%, the 9-iron set at 150 and the pitching wedge at 140, an ESTIMATE: {BAGTXT} yards. The reports print greens from inside 100 yards only, not 100–{PWY}. Rules 1, 3 and 5 need each shot’s distance and lie in order. Rule 4 uses penalty strokes as its named stand-in.'))

# 11 HOUSE RULES RANKED
HRT = [('1', 'Inside 6 feet is sacred', f'{IN6[0]} of {IN6[1]}', 'not kept · 100%'),
       ('2', 'Every par 5 on the green in three', 'not measured', f'par-5 bogeys {ev(GOAT[1][1])}'),
       ('3', 'Approach inside 40 feet', 'reading', f'average {PROX_C} ft · {pc(100 * GIR_C / GIR_CN)} greens'),
       ('4', 'Beyond 24 feet, the target is the leave', 'reading', '31–35, 36–40, 41+ ft rows leave 3½–5½ ft'),
       ('5', 'Take the bogey before the double', f'{DBLN} in {NR}', f'tour {ev(GOAT[4][2])}'),
       ('6', 'Short game finishes inside 6 feet', 'reading', f'average {ft(ARG["prox"])} · tour {ft(ARG["prox_t"])}'),
       ('7', 'Birdie conversion', f'{BCONV}%', f'tour {pc(BIRD[2])} · winning week 41%'),
       ('8', 'Long par 4s: bogey is the enemy', 'not measured', 'needs hole lengths'),
       ('9', 'The reset hole', 'not measured', 'needs each hole in order'),
       ('10', 'A par-5 lay-up stays in the fairway', 'not measured', 'needs the shot file'),
       ('11', 'Miss on the long side / open side', 'reading', f'short-sided {SSN}+ times, saved {SSS}')]
hr = '<div style="display:flex;gap:14px;flex:1;min-height:0;">'
hr += card('The eleven house rules, ranked · his fall', tbl(['#', 'House rule', 'Mingbo', 'Against'], [list(x) for x in HRT], 1), 1.75)
hr += card('The read', bd(f'<b>Three are graded and behind</b>: rule 1 ({MISS6} short putts missed in {NC} rounds), rule 5 (the doubles) and rule 7 (birdies on {BCONV}% of greens, the tour {pc(BIRD[2])}).') + bd('<b>Three readings point the same way</b>: the chip (rule 6), the short side (rule 11) and the long putt (rule 4).') + bd('<b>Four need a shot file</b>: rules 2, 8, 9 and 10.'), 1)
hr += '</div>'
S.append(paper(11, 'House Rules', f'— The house rules, ranked · the {EDITION}', 'The short putt, the double<br>and the birdie.', 'Each rule’s own measure', hr,
 'Rule 1 from the custom report’s foot-by-foot counts (15 rounds). Rule 5 = doubles or worse (17 rounds). Rule 7 = birdies on greens hit (15 rounds); the tour figure is the season report’s. A reading is the report’s nearest number, not the rule’s own measure.'))

# 12 THE ORDER OF WORK
def ow(tag, name, state, plan, lead=False):
    sty = 'background:color-mix(in oklch,var(--lime) 13%,transparent);border-color:var(--lime6);' if lead else ''
    return f'<div class="blw" style="padding:9px 13px;{sty}"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:3px;"><span class="mono" style="font-size:10px;color:var(--lime4);letter-spacing:.06em;">{tag}</span><span class="dsp" style="font-size:14px;color:#fff;">{name}</span><span class="mono" style="font-size:10px;color:var(--g300);margin-left:auto;">{state}</span></div><p class="bdw" style="font-size:11.4px;line-height:1.38;color:var(--g100);">{plan}</p></div>'
Lw = '<div style="display:flex;flex-direction:column;gap:7px;flex:1;min-height:0;"><div class="kick" style="color:var(--lime4);font-size:9px;">First · the non-negotiables, in order</div>'
Lw += ow('NN 2', 'Wedges always find the green', f'{WMISS} off the green', f'Inside 100 yards {WON} of {WN} on the green; from the rough {WEDGE[1][1]} of {WEDGE[1][2]}. Every wedge finishes on the green: the middle of it, not the flag. A chip that leaves a second chip is a wedge off the green.', True)
Lw += ow('NN 4', 'Carry by 15, or lay back by 15', f'{PEN} penalty strokes', f'One every 2 rounds, the tour {ev(GOAT[6][2])}. Two clubs at a hazard: the one that clears it by 15, the one that stops 15 short. Nothing in between.')
Lw += '<div class="blw" style="padding:9px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Not graded yet · non-negotiables 1, 3 and 5</div><p class="bdw" style="font-size:11.4px;line-height:1.38;color:var(--g100);">They need each shot’s distance and lie, in order. With a shot-by-shot file they go into this list where they are not kept.</p></div>'
Lw += '<div class="blw" style="padding:9px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Leave alone</div><p class="bdw" style="font-size:11.4px;line-height:1.38;color:var(--g100);">The driver (71% fairways), the 100–150 yard iron off the fairway, putts inside 5 feet, the par 5s.</p></div></div>'
Rw = '<div style="display:flex;flex-direction:column;gap:7px;flex:1;min-height:0;"><div class="kick" style="color:var(--lime4);font-size:9px;">Then · the house rules, by rank, short of the standard</div>'
Rw += ow('HR 1', 'Inside 6 feet is sacred', f'{MISS6} missed', f'{IN6[0]} of {IN6[1]} holed in {NC} rounds. From 6–8 feet {pc(MAKE[2][1])}, the tour {pc(MAKE[2][2])}. The rule is 100%: every round.')
Rw += ow('HR 5', 'Take the bogey before the double', f'{DBLN} in {NR}', f'A double {ev(GOAT[4][1])}, the tour {ev(GOAT[4][2])}. From a bad spot, the shot back to the short grass; the chip that finds the green first.')
Rw += ow('HR 7', 'Birdie conversion', f'{BCONV}%', f'Birdies on {BCONV}% of greens hit, the tour {pc(BIRD[2])}; a winning week is 41%. It follows the putt in the 6–8, 9–10 and 11–15 ft rows and the iron from 150–200 and 200+ yards.')
Rw += f'<div class="blw" style="padding:9px 13px;"><div class="kick" style="color:var(--lime4);font-size:9px;margin-bottom:4px;">Readings that point the same way</div><p class="bdw" style="font-size:11.4px;line-height:1.38;color:var(--g100);">Rule 6, the chip ({ft(ARG["prox"])} away, the tour {ft(ARG["prox_t"])}); rule 11, the short side; rule 4, the first putt in the 31–35, 36–40 and 41+ ft rows. Confirm with a shot file.</p></div>'
Rw += '</div>'
S.append(dark(12, 'The Order Of Work', '— The non-negotiables first, then the house rules by rank', 'Fix them in order.', 'Graded rules only', '<div style="display:flex;gap:14px;flex:1;min-height:0;">' + Lw + Rw + '</div>'))

# 13 THE PRACTICE PLAN
def blk(n, rule, game, gate, why, lead=False):
    sty = 'border-color:var(--g600);' if lead else ''
    return f'<div class="bl" style="display:flex;gap:14px;align-items:flex-start;{sty}"><span class="mono" style="font-size:19px;font-weight:700;color:var(--g600);width:20px;">{n}</span><div style="flex:1;"><div style="display:flex;align-items:baseline;gap:9px;margin-bottom:3px;"><span class="dsp" style="font-size:15px;color:var(--ink9);">{game}</span><span class="kick" style="color:var(--ink5);font-size:8.6px;">{rule}</span></div><p class="bd" style="font-size:12px;"><b>Gate: {gate}.</b> {why}</p></div></div>'
pp = '<div style="display:flex;flex-direction:column;gap:8px;flex:1;min-height:0;">'
pp += blk(1, 'Non-negotiable 2', 'Sudden-Death Wedges', '15/15 greens', '30 push-ups or 50 high-knee jumps first, then 5 balls with each wedge, 15 in all: every one on the green.', True)
pp += blk(2, 'Non-negotiable 4', 'Hazard Both Sides', '18/18 at least 15 yards clear of the hazard line', 'Hazard left for three balls, right for three. The club that clears by 15, or the one that stops 15 short.')
pp += blk(3, 'House rule 1', 'The Clock', '5 in a row from 6 ft', 'Four balls at 6 feet round the hole, then one must-make. Ends a session; a miss starts it again.')
pp += blk(4, 'House rule 5', 'Survivor', 'Survive all 9 holes', 'Nine holes on the course: a bogey knocks you out unless a birdie came first. A double is never an option.')
pp += blk(5, 'House rules 6 and 11', 'Short Sided', '7/12 inside 6 ft', 'A short-sided chip, good lie then bad lie. The green first, the 6-foot circle the target.')
pp += blk(6, 'House rule 7', 'Convert', 'Birdies on 41% of greens hit or better', 'Nine approaches from 160 yards and in, each from a different number; every green hit is putted out for birdie.')
pp += blk(7, 'House rule 4 · a reading', 'The Putting 100', 'Zero three-putts; every putt from 24 ft and out within a tenth', 'One foot at a time out to the marked hole. The long first putt finishes within a tenth of its length: the 31–35, 36–40 and 41+ ft rows are the ones to fix.')
pp += '</div>'
S.append(paper(13, 'The Practice Plan', '— Practice in the order of the rules · the house games', 'One game for each item,<br>in order.', 'Gates set above the tour line', pp,
 'Every game and gate is the house game bank’s, word for word. Block 1 first in every session; then the house rules in rank order. Equipment and the swing are the coach’s call.'))

# 14 CLOSE
S.append(f'''<section data-label="Close" data-screen-label="14" style="background:var(--g950);color:#fff;display:flex;flex-direction:column;justify-content:space-between;">
  <svg class="ctour" viewBox="0 0 1056 816" fill="none" aria-hidden="true" style="opacity:.12;"><ellipse cx="830" cy="180" rx="520" ry="330" stroke="#5BD891" stroke-width="1.2"/><ellipse cx="200" cy="700" rx="380" ry="250" stroke="#B4EA32" stroke-width="1.1"/></svg>
  <div style="position:relative;padding:52px 64px 0;"><div class="lock"><div><div class="wm"><span style="color:#fff;">RCGreen</span><span style="color:var(--g400);">light</span></div><div class="desc" style="color:var(--g300);">State of the Game · Mingbo Jiang</div></div></div></div>
  <div style="position:relative;padding:0 64px;">
    <h2 class="dsp" style="font-size:60px;line-height:1.0;color:#fff;margin-bottom:24px;">The driver is ready.<br><span style="color:var(--lime);">The green first,<br>then the bogey, not the double.</span></h2>
    <p style="font-size:17px;line-height:1.5;color:var(--g200);max-width:820px;margin-bottom:14px;">{NR} rounds of the fall, from two reports. Clubs are read from a bag 10% below the tour average. What would grade every rule: each shot’s distance and lie in order, his own yardage for each club, and the hole lengths and pin positions.</p>
  </div>
  <div style="position:relative;padding:0 64px 44px;"><div class="kick" style="color:var(--g300);">Every number ends with a choice</div></div>
</section>''')

# 15 THE GAME PLAN
def f_(nm, col, t, p): return f'<div class="f"><span class="nm" style="color:{col};">{nm}</span><div><div class="t">{t}</div><p>{p}</p></div></div>'
def a_(n, t, p, r): return f'<div class="a"><span class="n">{n}</span><div><div class="t">{t}</div><p>{p}</p><div class="r">{r}</div></div></div>'
found = (f_(pc(DRIVE['fw']), 'var(--g600)', 'Fairways hit.', f"The tour {pc(DRIVE['fw_t'])}; {round(DRIVE['dist'])} yards a drive.")
         + f_(f'{DBLN}', 'var(--bogT)', f'Doubles or worse in {NR} rounds.', f"{ev(GOAT[4][1]).capitalize()}; the tour {ev(GOAT[4][2])}.")
         + f_(f'{WMISS}', 'var(--bogT)', 'Wedges off the green inside 100 yards.', f"{WON} of {WN} on in {NC} rounds; from the rough {WEDGE[1][1]} of {WEDGE[1][2]}. The rule is every one.")
         + f_(f'{MISS6}', 'var(--bogT)', f'Putts missed from 6 ft and in.', f"{IN6[0]} of {IN6[1]} in {NC} rounds; from 6–8 ft {pc(MAKE[2][1])}, the tour {pc(MAKE[2][2])}.")
         + f_(f'+{EVP[3][4]}', 'var(--g600)', 'His last event.', f"From +{EVP[0][4]} at the first: better at every event."))
work = (a_(1, 'Every wedge on the green.', 'The middle of the green, not the flag; the chip on the green first.', 'Non-negotiable 2 · Wedges always find the green')
        + a_(2, 'Two clubs at a hazard.', 'The one that clears it by 15, the one that stops 15 short.', 'Non-negotiable 4 · Carry by 15, or lay back by 15')
        + a_(3, 'Every putt from 6 feet.', 'Holed. The Clock ends every session.', 'House rule 1 · Inside 6 feet is sacred')
        + a_(4, 'Take the bogey before the double.', 'From a bad spot, back to the short grass; the chip on the green first.', 'House rule 5')
        + a_(5, 'The birdie putt.', 'The 6–8, 9–10 and 11–15 ft putts; the iron from 150–200 and 200+ yards.', 'House rule 7 · Birdie conversion'))
gp = f'''<section data-label="The Game Plan" data-screen-label="15" class="gp" style="background:var(--paper);color:var(--ink9);">
  <div style="position:absolute;inset:0;padding:30px 40px 22px;display:flex;flex-direction:column;">
    <div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px solid var(--bs);padding-bottom:12px;margin-bottom:12px;">
      <div><div class="kick" style="color:var(--g700);margin-bottom:8px;">Mingbo Jiang · fall 2026 · the order of work</div><h2 class="h2" style="font-size:34px;">The Game Plan.</h2><p style="font-size:13.5px;color:var(--ink7);margin-top:7px;max-width:660px;line-height:1.45;">What we found in his fall, the work in order, and what he already has. The story behind every number is in the pages before this one.</p></div>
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
          <div class="card" style="flex:1;padding:10px 13px;"><div class="kick" style="color:var(--g700);font-size:8.6px;margin-bottom:5px;">What he already has</div><p style="font-size:11px;line-height:1.42;color:var(--ink7);">The driver, the 100–150 yard iron, putts inside 5 feet and the par 5s: leave alone.</p></div>
          <div class="card" style="flex:1;padding:10px 13px;"><div class="kick" style="color:var(--g700);font-size:8.6px;margin-bottom:5px;">What would sharpen it</div><p style="font-size:11px;line-height:1.42;color:var(--ink7);">Each shot’s distance and lie, and his own yardages for the bag: non-negotiables 1, 3 and 5 and house rules 2, 8, 9 and 10.</p></div>
        </div>
      </div>
    </div>
    <p class="fn" style="margin-top:9px;">Fall 2026: {NR} rounds ({NT} tournament, {NQ} qualifying) from the player’s season report and custom report, graded against the {EDITION}. Tour = the season report’s own tour line.</p>
  </div>
</section>'''
S.append(gp)
S = [re.sub(r'data-screen-label="\d+"', f'data-screen-label="{i+1:02d}"', x, count=1) for i, x in enumerate(S)]
no_decimals(S)
html = head + '\n\n'.join(S) + '\n\n</deck-stage>\n</body>\n</html>\n'
open(OUT, 'w').write(html)
print('ok', len(S), 'slides', dict(worst=WORST, tpr=[round(t, 2) for t in TPR], topar=round(TOPAR, 2), in6=IN6, bconv=BCONV, pen=PEN))
subprocess.run(['node', '/home/user/rc-greenlight/research/season-2026/players/race.js', OUT], check=True)
