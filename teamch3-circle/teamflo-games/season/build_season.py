# TeamCH3 TeamFLO 2027 season cards: Tue/Wed/Thu/Fri, Jan 5 to May 28 2027 (84 one-page cards).
# Run from teamflo-games/: python3 season/build_season.py
# Output: pdf/TeamFLO Season 2027/<Week NN>/<date> <Day> - <title>.pdf and a combined review PDF.
import datetime as dt, html, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import *
OUT = os.path.join(ROOT, 'pdf', 'TeamFLO Season 2027'); TMP = os.path.join(ROOT, '.build', 'season')
e = html.escape
START, END = dt.date(2027, 1, 5), dt.date(2027, 5, 28)

CSS = """
@font-face{font-family:Anton;src:url(../../assets/Anton.ttf)}
@font-face{font-family:B;font-weight:600;src:url(../../assets/Barlow600.ttf)}
@font-face{font-family:B;font-weight:700;src:url(../../assets/Barlow700.ttf)}
@page{size:8.5in 11in;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:B;font-weight:600;color:#253746;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:8.5in;height:11in;position:relative;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.hd{background:#253746;height:1.05in;display:flex;align-items:center;justify-content:space-between;padding:0 .55in;border-bottom:6px solid #E04E39;flex:none}
.hd .m{height:52px}.hd .f{height:44px}.hd .t{font:700 15px/1 B;letter-spacing:.28em;color:#F47C67}
.bd{flex:1;padding:.3in .55in .22in;display:flex;flex-direction:column;min-height:0}
.fit{display:flex;flex-direction:column;flex:1;min-height:0}
.eb{font:700 14px/1.2 B;letter-spacing:.2em;color:#C9432F;text-transform:uppercase}
h1{font:400 48px/.95 Anton;text-transform:uppercase;margin:8px 0 0;color:#253746}
.sub{font:700 20px/1.2 B;color:#536676;margin-top:7px}
.intro{font-size:14.5px;line-height:1.4;color:#33475A;margin-top:8px}
.rule{width:90px;height:5px;background:#E04E39;margin:12px 0;flex:none}
.lab{font:700 11px/1 B;letter-spacing:.22em;text-transform:uppercase;color:#C9432F}
/* Tue/Thu rounds */
.rounds{display:flex;flex-direction:column;gap:8px}
.rd{display:grid;grid-template-columns:.55in 2.15in 1fr;border:1.5px solid #D5DCE2;border-radius:4px;overflow:hidden}
.no{background:#253746;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}
.no b{font:400 34px/1 Anton;color:#E04E39}.no span{font:700 9px/1 B;letter-spacing:.2em;color:#A6B1BA;writing-mode:vertical-rl;transform:rotate(180deg);text-transform:uppercase}
.wo{background:#F2F4F6;padding:8px 12px;border-right:4px solid #E04E39;position:relative}
.wn{font:400 20px/1.05 Anton;text-transform:uppercase;margin:5px 0 2px}.wt{font:700 11px/1 B;letter-spacing:.12em;color:#7A8A98;text-transform:uppercase}
.wo ul{margin:6px 0 0;padding:0;list-style:none}.wo li{font-size:13.5px;line-height:1.25;padding:2px 0 2px 16px;position:relative}
.wo li:before{content:'';position:absolute;left:0;top:8px;width:8px;height:3px;background:#E04E39}
.rd .wo:after{content:'';position:absolute;right:-13px;top:50%;margin-top:-9px;border:9px solid transparent;border-left-color:#E04E39;z-index:2}
.tk{padding:8px 14px 8px 20px;display:flex;flex-direction:column}
.tn{font:400 22px/1.05 Anton;text-transform:uppercase;margin:5px 0 4px}
.tx{font-size:14px;line-height:1.35;color:#33475A}
.pf{margin-top:auto;display:grid;grid-template-columns:1fr 1.3fr auto;gap:10px;padding-top:8px;align-items:end}
.pf div{font-size:13px;line-height:1.3;color:#33475A}.pf em{font:700 10px/1 B;letter-spacing:.2em;text-transform:uppercase;font-style:normal;display:block;margin-bottom:3px}
.ok em{color:#2E7D4F}.ms em{color:#C9432F}
.ck{width:62px;text-align:center}.ck em{color:#7A8A98}.ck i{display:block;height:24px;border:1.5px solid #B8C3CC;border-radius:3px}
/* Wednesday */
.wwo{display:grid;grid-template-columns:.55in 1fr;border:1.5px solid #D5DCE2;border-radius:4px;overflow:hidden}
.wwo .wo{border-right:0}.wwo ul{display:flex;flex-wrap:wrap;column-gap:28px}
.games{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
.gm{border:1.5px solid #D5DCE2;border-radius:4px;padding:10px 14px;display:flex;flex-direction:column;min-height:2.15in}
.chip{display:inline-block;font:700 10px/1 B;letter-spacing:.18em;text-transform:uppercase;padding:5px 8px;border-radius:3px;color:#fff;background:#253746;align-self:flex-start}
.chip.h{background:#E04E39}
.gm .tn{margin-top:8px}
.gm .pf{grid-template-columns:1fr auto}
/* Friday */
.blk{border:1.5px solid #D5DCE2;border-radius:4px;overflow:hidden;margin-bottom:10px}
.bh{background:#253746;color:#fff;padding:9px 14px;display:flex;justify-content:space-between;align-items:center}
.bh b{font:400 22px/1 Anton;text-transform:uppercase;letter-spacing:.01em}.bh span{font:700 11px/1 B;letter-spacing:.2em;color:#F47C67;text-transform:uppercase}
.bb{padding:10px 14px;font-size:14px;line-height:1.35;color:#33475A}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.bb ul{margin:5px 0 0;padding:0;list-style:none}.bb li{padding:2px 0 2px 16px;position:relative}
.bb li:before{content:'';position:absolute;left:0;top:9px;width:8px;height:3px;background:#E04E39}
.q{margin-top:10px;background:#F2F4F6;border-left:5px solid #E04E39;padding:9px 12px;font:700 16px/1.3 B;color:#253746}
.ft2{font:400 19px/1.1 Anton;text-transform:uppercase;color:#253746;margin-bottom:3px}
.lines{margin-top:6px;flex:1;min-height:.6in;background:repeating-linear-gradient(#fff 0 27px,#D5DCE2 27px 28px)}
/* shared */
.adv{margin-top:auto;background:#F2F4F6;border-left:5px solid #253746;padding:9px 14px;border-radius:3px;flex:none}
.sp{height:10px;flex:none}
.adv .lab{color:#253746;margin-bottom:5px}.adv div{font-size:14px;line-height:1.35;color:#33475A}
.ft{background:#253746;color:#A6B1BA;font:700 12px/1 B;letter-spacing:.2em;padding:13px .55in;display:flex;justify-content:space-between;text-transform:uppercase;flex:none}
.ft b{color:#F47C67}
"""
FIT = ("<script>const b=document.querySelector('.bd'),f=document.querySelector('.fit');let z=1;"
       "while(b.scrollHeight>b.clientHeight+1&&z>0.8){z-=0.01;f.style.zoom=z;}"
       "if(b.scrollHeight>b.clientHeight+1)document.body.setAttribute('data-overflow','1')</script>")

def head(eb, title, sub, intro=None):
    s = ['<div class="pg"><div class="hd"><img class="m" src="../../assets/mark.png"><div class="t">TEAMCH3 · TEAMFLO</div>'
         '<img class="f" src="../../assets/flor-white.png"></div><div class="bd"><div class="fit">',
         f'<div class="eb">{e(eb)}</div><h1>{e(title)}</h1><div class="sub">{e(sub)}</div>']
    if intro: s.append(f'<div class="intro">{e(intro)}</div>')
    s.append('<div class="rule"></div>'); return ''.join(s)

def foot(advice, label):
    return (f'<div class="sp"></div><div class="adv"><div class="lab">Doc\'s advice</div><div>{e(advice)}</div></div></div></div>'
            f'<div class="ft"><span>TeamFLO · the CH3 academy at the Floridian</span><span><b>TEAMCH3</b> · {e(label)}</span></div></div>')

def wo_html(w, extra=''):
    name, moves = w
    return (f'<div class="wo"><div class="lab">Workout</div><div class="wn">{e(name)}</div><div class="wt">About 2 min · no equipment</div><ul>'
            + ''.join(f'<li>{e(m)}</li>' for m in moves) + '</ul></div>')

def fmt(d): return d.strftime('%A, %B ') + str(d.day) + d.strftime(', %Y')

def tue_thu(d, wk, ph, plan, workouts, advice, title, label):
    o = [head(f'Week {wk} · {PHASES[ph]} · {fmt(d)}', title, 'Get the heart rate up, then execute.',
              'Four rounds. A short workout, no equipment, right where you practice, then straight into the task while your heart is still pounding. '
              + ('The gate is 5 of 5: any miss starts the task over.' if d.weekday() == 1 else
                 'The gate is 9 of 10: one miss is allowed, a second miss starts the task over.')),
         '<div class="rounds">']
    for i, ((area, lib), w) in enumerate(zip(plan, workouts), 1):
        t = lib[(wk - 1) % 7]
        o.append(f'<div class="rd"><div class="no"><b>{i:02d}</b><span>{e(area)}</span></div>{wo_html(w)}'
                 f'<div class="tk"><div class="lab">Then · {e(area)}</div><div class="tn">{e(t["task"])}</div><div class="tx">{e(t["text"])}</div>'
                 f'<div class="pf"><div class="ok"><em>To pass</em>{e(t["wins"][ph])}</div><div class="ms"><em>Miss</em>{e(t["fail"])}</div>'
                 '<div class="ck"><em>Done</em><i></i></div></div></div></div>')
    o.append('</div>'); o.append(foot(advice, label)); return ''.join(o)

def wed(d, wk, ph, w):
    o = [head(f'Week {wk} · {PHASES[ph]} · {fmt(d)}', 'Wednesday · Course Games', 'Warm up, then play your game.',
              'Do the workout together, then your coach gives each group one of the four games below. Two are on the Harmon Course, our 9-hole par 3 course, and two are on the Championship Course (9 or 18 holes).'),
         f'<div class="wwo"><div class="no"><b>W</b><span>Warm-up</span></div>{wo_html(w)}</div><div class="games">']
    gs = [('h', 'Harmon Course · Par 3', HARMON[(2 * (wk - 1)) % 8]), ('h', 'Harmon Course · Par 3', HARMON[(2 * (wk - 1) + 1) % 8]),
          ('c', 'Championship Course', CHAMP[(2 * (wk - 1)) % 8]), ('c', 'Championship Course', CHAMP[(2 * (wk - 1) + 1) % 8])]
    for i, (k, course, g) in enumerate(gs, 1):
        o.append(f'<div class="gm"><span class="chip {k}">Game {i} · {e(course)}</span><div class="tn">{e(g["game"])}</div><div class="tx">{e(g["text"])}</div>'
                 f'<div class="pf"><div class="ok"><em>To win</em>{e(g["wins"][ph])}</div><div class="ck"><em>Score</em><i></i></div></div></div>')
    o.append('</div><div class="intro" style="margin-top:10px">Course rule: hit every green and never go over par. Miss a green, go over par or miss the target and you start over: do the workout again, then replay from the first hole. Post your result in the TeamFLO basecamp.</div>')
    o.append(foot(ADVICE[(wk + 4) % 21], 'Wednesday · Course games')); return ''.join(o)

def fri(d, wk, ph):
    pt, pb = PLAN[wk - 1]; tt, tb = TOUCH[wk - 1]
    o = [head(f'Week {wk} · {PHASES[ph]} · {fmt(d)}', 'Friday · Round Defense', 'Defend your round. Plan the next one.'),
         '<div class="blk"><div class="bh"><b>Round Defense</b><span>9:00 to 11:00 · Filmed live</span></div><div class="bb"><div class="cols">'
         '<div><div class="lab">Bring</div><ul><li>Your scorecard from your most recent round</li><li>Fairways, greens, putts, up-and-downs and penalties</li><li>The 3 decisions that decided your score</li></ul></div>'
         '<div><div class="lab">Defend</div><ul><li>Walk the coaches through it, hole by hole</li><li>Explain every decision: club, target and why</li><li>The coaches push back. Defend it or own it.</li></ul></div>'
         f'</div><div class="q"><div class="lab" style="margin-bottom:5px">This week\'s question</div>{e(DEFENSE_Q[wk - 1])}</div></div></div>',
         f'<div class="blk"><div class="bh"><b>Game Planning</b><span>After Round Defense</span></div><div class="bb"><div class="ft2">{e(pt)}</div><ul>'
         + ''.join(f'<li>{e(x)}</li>' for x in pb) + '</ul></div></div>',
         f'<div class="blk"><div class="bh"><b>Swing + Game Touch-ups</b><span>One-on-one with the coaches</span></div><div class="bb"><div class="ft2">{e(tt)}</div>{e(tb)}'
         '<div class="lab" style="margin-top:10px">Your notes</div><div class="lines" style="height:1.75in"></div></div></div>']
    o.append(foot(ADVICE[(wk + 14) % 21], 'Friday · Round defense')); return ''.join(o)

def sessions():
    d = START
    while d <= END:
        if d.weekday() in (1, 2, 3, 4):
            wk = (d - START).days // 7 + 1; ph = (wk - 1) // 7; day = d.weekday()
            if day == 1:
                ws = [WORKOUTS[((wk - 1) * 4 + r) % 24] for r in range(4)]
                yield d, wk, 'Tue', 'Long Game', tue_thu(d, wk, ph, TUE, ws, ADVICE[(wk - 1) % 21], 'Tuesday · Long Game', 'Tuesday · Long game')
            elif day == 2:
                yield d, wk, 'Wed', 'Course Games', wed(d, wk, ph, WORKOUTS[((wk - 1) * 5 + 2) % 24])
            elif day == 3:
                ws = [WORKOUTS[((wk - 1) * 4 + 12 + r) % 24] for r in range(4)]
                yield d, wk, 'Thu', 'Short Game', tue_thu(d, wk, ph, THU, ws, ADVICE[(wk + 9) % 21], 'Thursday · Short Game', 'Thursday · Short game')
            else:
                yield d, wk, 'Fri', 'Round Defense', fri(d, wk, ph)
        d += dt.timedelta(1)

if __name__ == '__main__':
    os.makedirs(TMP, exist_ok=True); jobs = []; index = []
    for d, wk, day, name, body in sessions():
        folder = os.path.join(OUT, f'Week {wk:02d}'); os.makedirs(folder, exist_ok=True)
        stem = f'{d.isoformat()} {day} - TeamFLO {name}'
        h = os.path.join(TMP, stem + '.html')
        open(h, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{FIT}</body></html>')
        pdf = os.path.join(folder, stem + '.pdf'); jobs.append([h, pdf]); index.append(dict(date=d.isoformat(), week=wk, day=day, title=name, pdf=os.path.relpath(pdf, ROOT)))
    json.dump(jobs, open(os.path.join(TMP, 'jobs.json'), 'w'))
    json.dump(index, open(os.path.join(OUT, 'index.json'), 'w'), indent=1)
    subprocess.run(['node', os.path.join(ROOT, 'render.js'), os.path.join(TMP, 'jobs.json')], check=True)
    subprocess.run(['pdfunite'] + [p for _, p in jobs] + [os.path.join(OUT, 'TeamFLO Season 2027 - all 84 sessions (review).pdf')], check=True)
    print(len(jobs), 'cards')
