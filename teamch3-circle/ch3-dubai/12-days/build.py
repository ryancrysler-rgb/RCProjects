# 12 Days of Christmas Golf Challenge, rebranded for TeamCH3 / CH3 Dubai. python3 build.py
import html, subprocess, os
e = html.escape
A = '../../teamflo-games/assets'
DAYS = [
 ('Must-Make 6-Footer', 'Hole one 6-foot putt. One ball, one attempt.'),
 ('Up and Down', 'Get up and down in 2 shots or fewer from at least 4 paces off the green.'),
 ('Three 30-Yard Wedges', 'Finish three 30-yard wedge shots inside the circle.'),
 ('Two Drives or a Two-Putt', 'Hit 2 drives in a row inside the 40-yard fairway marked by the canopy floodlights, or two-putt from 40 feet. If the first putt stays out, drag the ball one putter length straight back from the hole before the second putt.'),
 ('Five Squat Jumps', 'Complete 5 squat jumps.'),
 ('60-Yard Bunker Shot', 'Hole out in 3 shots or fewer, starting in the bunker 60 yards from the hole.'),
 ('Three 7-Irons', 'Hit 3 consecutive 7-irons between the red flags.'),
 ('80-Yard Recovery Shot', 'Hole out in 3 shots or fewer from the recovery lie 80 yards from the hole (orange cone).'),
 ('Nine-Shot Short Game Card', 'Play one ball from the fairway, one from the rough and one from the waste area (white cones). Hole out all three in 9 shots or fewer in total.'),
 ('Ten 4-Foot Putts', 'Make ten 4-foot putts in a row.'),
 ('11-Shot Combine', 'Hit 11 shots with 11 different clubs, landing in the front bunker on the range. 7 of 11 to pass.'),
 ('Assault Bike and Return Leg', 'Complete 12 calories on the Assault Bike, then work back down from Day 11 to Day 1. Hole the final 6-foot putt to complete Day 12.'),
]
RULES = [
 ('On the way up', 'Advance one day after a pass. After a miss, drop back one day and pass it before retrying the day you missed. Miss at Day 1 and you run one shuttle, cone to cone, before retrying.'),
 ('On the way back down', 'After a miss, replay the day you just passed, then retry the one you missed. Miss at Day 7: replay Day 8, then Day 7.'),
 ('Order of Merit', 'Each day scores once, 10 points. The final 10 come from holing the 6-foot putt at the end of the return leg.'),
]
CSS = f"""
@font-face{{font-family:Anton;src:url({A}/Anton.ttf)}}
@font-face{{font-family:B;font-weight:600;src:url({A}/Barlow600.ttf)}}
@font-face{{font-family:B;font-weight:700;src:url({A}/Barlow700.ttf)}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:B;font-weight:600;color:#253746;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.hd{{background:#253746;height:25mm;display:flex;align-items:center;justify-content:space-between;padding:0 14mm;border-bottom:6px solid #E04E39;flex:none}}
.hd img{{height:50px}}.hd .t{{font:700 14px/1 B;letter-spacing:.28em;color:#F47C67}}
.bd{{flex:1;padding:7mm 14mm 5mm;display:flex;flex-direction:column;min-height:0}}
.eb{{font:700 14px/1.2 B;letter-spacing:.2em;color:#C9432F;text-transform:uppercase}}
h1{{font:400 46px/.95 Anton;text-transform:uppercase;margin:6px 0 0}}h1 span{{color:#E04E39}}
.intro{{font-size:15px;line-height:1.4;color:#33475A;margin-top:8px}}.intro b{{color:#253746}}
.rule{{width:90px;height:5px;background:#E04E39;margin:10px 0;flex:none}}
table{{width:100%;border-collapse:separate;border-spacing:0 4px}}
td{{vertical-align:middle;padding:8px 12px;font-size:14px;line-height:1.28;color:#33475A;background:#F2F4F6}}
td.n{{width:14mm;background:#253746;text-align:center;font:400 24px/1 Anton;color:#E04E39;border-radius:3px 0 0 3px}}
td.c{{width:52mm;font:400 17px/1.05 Anton;text-transform:uppercase;color:#253746;border-right:3px solid #E04E39}}
td.k{{width:12mm;border-radius:0 3px 3px 0;text-align:center}}td.k i{{display:inline-block;width:18px;height:18px;border:1.5px solid #B8C3CC;border-radius:3px;background:#fff}}
.rules{{margin-top:12px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}}
.rules div{{background:#F2F4F6;border-top:4px solid #253746;padding:10px 12px;font-size:13.5px;line-height:1.3;color:#33475A;border-radius:0 0 3px 3px}}
.lab{{font:700 11px/1 B;letter-spacing:.2em;text-transform:uppercase;color:#C9432F;display:block;margin-bottom:5px}}
.house{{margin-top:12px;background:#253746;color:#fff;padding:8px 12px;font-size:14px;line-height:1.3;border-radius:3px}}.house b{{color:#F47C67;letter-spacing:.14em;text-transform:uppercase;font-size:12px;margin-right:8px}}
.ft{{background:#253746;color:#A6B1BA;font:700 12px/1 B;letter-spacing:.2em;padding:12px 14mm;display:flex;justify-content:space-between;text-transform:uppercase;flex:none}}.ft b{{color:#F47C67}}
"""
rows = ''.join(f'<tr><td class="n">{i}</td><td class="c">{e(c)}</td><td>{e(p)}</td><td class="k"><i></i></td></tr>' for i, (c, p) in enumerate(DAYS, 1))
rules = ''.join(f'<div><span class="lab">{e(h)}</span>{e(t)}</div>' for h, t in RULES)
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="pg">
<div class="hd"><img src="{A}/mark.png"><div class="t">TEAMCH3 · CH3 DUBAI</div></div><div class="bd">
<div class="eb">Holiday challenge · 12-day ladder · Order of Merit</div>
<h1>12 Days of <span>Christmas</span></h1>
<div class="intro">Start at Day 1 and climb the ladder. <b>Every day you pass earns 10 Order of Merit points. Finish all 12 for 120.</b></div>
<div class="rule"></div><table>{rows}</table><div class="rules">{rules}</div>
<div class="house"><b>House rule</b>One ball. One decision. Full routine. Accept the result, reset and commit to the next shot.</div>
</div><div class="ft"><span>CH3 Dubai</span><span><b>TEAMCH3</b> · Holiday challenge</span></div></div>
<script>const b=document.querySelector('.bd');if(b.scrollHeight>b.clientHeight+1)document.body.setAttribute('data-overflow','1')</script></body></html>'''
open('card.html', 'w').write(page)
