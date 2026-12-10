# TeamCH3 TeamFLO workout + task session cards: 4 rounds, each a short no-equipment workout followed by a drill,
# task or course game. One 8.5 x 11 page per session.  Run: python3 workouts/build_workout.py
import html, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'pdf', 'Workout Sessions'); TMP = os.path.join(ROOT, '.build'); e = html.escape

SESSIONS = [dict(
  key='session-1', title='Heart Rate Session 1', sub='Get the heart rate up, then execute.',
  intro="Four rounds. A short workout with no equipment, right where you practice, then straight into the task while your heart is still pounding.",
  rounds=[
   dict(area='Driving', wo='Wake-up', time='About 2 min',
        moves=['20 jumping jacks', '10 bodyweight squats', '10 push-ups', '20 mountain climbers'],
        task='Load Up the Cannon',
        text='Pick a fairway window between two flags. Full routine on every ball. Hit 5 drivers.',
        win='3 of 5 in the window.', fail='Repeat the workout and hit 5 more.'),
   dict(area='Wedges', wo='Legs', time='About 2 min',
        moves=['10 reverse lunges each leg', '15 squat jumps', '30-second plank'],
        task='Money Makers',
        text='Three wedge targets: 50, 75 and 100 yards. Three balls to each, a new target every ball.',
        win='6 of 9 inside 20 feet.', fail='Repeat the workout and go again.'),
   dict(area='Putting', wo='Burner', time='About 2 min',
        moves=['10 burpees', '20 high knees', '10 push-ups'],
        task='The Hyped 4-Footer',
        text='Ten putts from 4 feet at the specially marked hole, around the clock.',
        win='10 in a row.', fail='10 push-ups, then start the ten again.'),
   dict(area='Course game', wo='Finisher', time='About 2 min',
        moves=['20 mountain climbers', '10 squat jumps', '30-second squat hold'],
        task='Close It Out',
        text='Go to the closing hole on the Harmon and play it with your full routine. One ball. No mulligans.',
        win='Par or better.', fail="Do the finisher again and replay the hole until you make par."),
  ],
  advice="Scoring well with an elevated heart rate is a skill. Train it, and the last holes of a tournament feel normal.")]

CSS = """
@font-face{font-family:Anton;src:url(../assets/Anton.ttf)}
@font-face{font-family:B;font-weight:600;src:url(../assets/Barlow600.ttf)}
@font-face{font-family:B;font-weight:700;src:url(../assets/Barlow700.ttf)}
@page{size:8.5in 11in;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:B;font-weight:600;color:#253746;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:8.5in;height:11in;position:relative;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.hd{background:#253746;height:1.05in;display:flex;align-items:center;justify-content:space-between;padding:0 .55in;border-bottom:6px solid #E04E39;flex:none}
.hd .m{height:52px}.hd .f{height:44px}.hd .t{font:700 15px/1 B;letter-spacing:.28em;color:#F47C67}
.bd{flex:1;padding:.3in .55in .22in;display:flex;flex-direction:column;min-height:0}
.eb{font:700 15px/1.2 B;letter-spacing:.2em;color:#C9432F;text-transform:uppercase}
h1{font:400 48px/.95 Anton;text-transform:uppercase;margin:8px 0 0;color:#253746}
.sub{font:700 21px/1.2 B;color:#536676;margin-top:8px}
.intro{font-size:15px;line-height:1.4;color:#33475A;margin-top:10px}
.rule{width:90px;height:5px;background:#E04E39;margin:12px 0 12px;flex:none}
.rounds{display:flex;flex-direction:column;gap:8px}
.rd{display:grid;grid-template-columns:.55in 2.15in 1fr;border:1.5px solid #D5DCE2;border-radius:4px;overflow:hidden}
.no{background:#253746;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}
.no b{font:400 34px/1 Anton;color:#E04E39}.no span{font:700 9px/1 B;letter-spacing:.2em;color:#A6B1BA;writing-mode:vertical-rl;transform:rotate(180deg);text-transform:uppercase}
.wo{background:#F2F4F6;padding:8px 12px;border-right:4px solid #E04E39;position:relative}
.lab{font:700 11px/1 B;letter-spacing:.22em;text-transform:uppercase;color:#C9432F}
.wn{font:400 20px/1.05 Anton;text-transform:uppercase;margin:5px 0 2px}.wt{font:700 11px/1 B;letter-spacing:.12em;color:#7A8A98;text-transform:uppercase}
.wo ul{margin:7px 0 0;padding:0;list-style:none}.wo li{font-size:13.5px;line-height:1.25;padding:2px 0 2px 16px;position:relative;color:#253746}
.wo li:before{content:'';position:absolute;left:0;top:8px;width:8px;height:3px;background:#E04E39}
.wo:after{content:'';position:absolute;right:-13px;top:50%;margin-top:-9px;border:9px solid transparent;border-left-color:#E04E39;z-index:2}
.tk{padding:8px 14px 8px 20px;display:flex;flex-direction:column}
.tn{font:400 22px/1.05 Anton;text-transform:uppercase;margin:5px 0 4px}
.tx{font-size:14px;line-height:1.35;color:#33475A}
.pf{margin-top:auto;display:grid;grid-template-columns:1fr 1.3fr auto;gap:10px;padding-top:8px;align-items:end}
.pf div{font-size:13px;line-height:1.3;color:#33475A}.pf em{font:700 10px/1 B;letter-spacing:.2em;text-transform:uppercase;font-style:normal;display:block;margin-bottom:3px}
.ok em{color:#2E7D4F}.no2 em{color:#C9432F}
.ck{width:62px;text-align:center}.ck em{color:#7A8A98}.ck i{display:block;height:24px;border:1.5px solid #B8C3CC;border-radius:3px}
.adv{margin-top:auto;background:#F2F4F6;border-left:5px solid #253746;padding:10px 14px;border-radius:3px;flex:none}
.rounds+.adv{margin-top:12px}.adv .lab{color:#253746;margin-bottom:5px}.adv div{font-size:14.5px;line-height:1.35;color:#33475A}
.ft{background:#253746;color:#A6B1BA;font:700 12px/1 B;letter-spacing:.2em;padding:13px .55in;display:flex;justify-content:space-between;text-transform:uppercase;flex:none}
.ft b{color:#F47C67}
"""
CHECK = "<script>const b=document.querySelector('.bd');if(b.scrollHeight>b.clientHeight+1||[...document.querySelectorAll('.rd *')].some(x=>x.scrollHeight>x.clientHeight+1&&getComputedStyle(x).overflow!='visible'))document.body.setAttribute('data-overflow','1')</script>"

def page(s):
    o = ['<div class="pg"><div class="hd"><img class="m" src="../assets/mark.png"><div class="t">TEAMCH3 · TEAMFLO</div>'
         '<img class="f" src="../assets/flor-white.png"></div><div class="bd">',
         '<div class="eb">Workout + task · 4 rounds · no equipment</div>', f'<h1>{e(s["title"])}</h1>',
         f'<div class="sub">{e(s["sub"])}</div><div class="intro">{e(s["intro"])}</div><div class="rule"></div><div class="rounds">']
    for i, r in enumerate(s['rounds'], 1):
        o.append(f'<div class="rd"><div class="no"><b>{i:02d}</b><span>{e(r["area"])}</span></div>'
                 f'<div class="wo"><div class="lab">Workout</div><div class="wn">{e(r["wo"])}</div><div class="wt">{e(r["time"])}</div><ul>'
                 + ''.join(f'<li>{e(m)}</li>' for m in r['moves']) + '</ul></div>'
                 f'<div class="tk"><div class="lab">Then · {e(r["area"])}</div><div class="tn">{e(r["task"])}</div><div class="tx">{e(r["text"])}</div>'
                 f'<div class="pf"><div class="ok"><em>To pass</em>{e(r["win"])}</div><div class="no2"><em>Miss</em>{e(r["fail"])}</div>'
                 '<div class="ck"><em>Done</em><i></i></div></div></div></div>')
    o.append(f'</div><div class="adv"><div class="lab">Doc\'s advice</div><div>{e(s["advice"])}</div></div></div>'
             '<div class="ft"><span>TeamFLO · the CH3 academy at the Floridian</span><span><b>TEAMCH3</b> · Workout sessions</span></div></div>')
    return ''.join(o)

os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True); jobs = []
for s in SESSIONS:
    fn = os.path.join(TMP, f'wo-{s["key"]}.html')
    open(fn, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{page(s)}{CHECK}</body></html>')
    jobs.append([fn, os.path.join(OUT, f'TeamCH3 TeamFLO - {s["title"]}.pdf')])
json.dump(jobs, open(os.path.join(TMP, 'wo-jobs.json'), 'w'))
subprocess.run(['node', os.path.join(ROOT, 'render.js'), os.path.join(TMP, 'wo-jobs.json')], check=True)
