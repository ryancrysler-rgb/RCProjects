# One-off @teamflogolf announcement: TeamFLO returns January 5 (season summary, no drills).
# Run: python3 make_returns.py -> out/announce/TeamFLO Returns January 5 - IG.png + caption.txt
import html, json, os, subprocess
from build_ig import CSS, FIT, HERE
OUT = os.path.join(HERE, 'out', 'announce'); os.makedirs(OUT, exist_ok=True); e = html.escape
rows = [("The season", "84 sessions. 21 weeks. Tuesday to Friday,\u00a0Jan\u00a05 to May\u00a028. No breaks."),
        ("Three phases", "Foundation. Build. Compete."),
        ("The standard", "No partial credit. Miss and you start over.")]
body = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap">'
        f'<div class="top"><img src="file://{HERE}/mark.png"><div class="wm">TEAM<b>FLO</b></div></div>'
        '<div class="eb">Opening Day · Tuesday · January 5, 2027</div>'
        '<h1>TeamFLO<span>Returns</span></h1><div class="rule"></div>'
        + ''.join(f'<div class="row"><div class="l">{e(l)}</div><div class="t">{e(t)}</div></div>' for l, t in rows)
        + '<div class="row one"><div class="l">1%<small>Better</small></div><div class="t">84 days. 1% at a time.</div></div>'
        '<div class="bot"><div class="bar"><i style="width:0.6%"></i></div>'
        '<div class="bl"><span>The climb · <b>starts Jan 5</b></span><span>TeamCH3.com · @teamflogolf</span></div></div>'
        f'</div>{FIT}</body></html>')
h = os.path.join(OUT, 'announce.html'); open(h, 'w').write(body)
png = os.path.join(OUT, 'TeamFLO Returns January 5 - IG.png')
js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});"
      f"await p.goto('file://'+{json.dumps(h)});await p.waitForTimeout(300);"
      "if(await p.evaluate(()=>document.body.hasAttribute('data-overflow')))console.log('OVERFLOW');"
      f"await p.screenshot({{path:{json.dumps(png)}}});await b.close()}})()")
subprocess.run(['node', '-e', js], check=True)
caption = """TeamFLO returns. Tuesday, January 5.

84 sessions. 21 weeks. Tuesday to Friday, all the way to May 28.
Foundation. Build. Compete.
No partial credit. Miss and you start over.

Every training day we'll post the goal, the mindset and what gets 1% better. The work stays in house. The results won't.

84 days. 1% at a time. Follow the climb.

TeamFLO at the Butch Harmon Floridian · Train with us: TeamCH3.com

#TeamFLO #TeamCH3 #1PercentBetter #ButchHarmonFloridian #golftraining #juniorgolf"""
open(os.path.join(OUT, 'caption.txt'), 'w').write(caption)
print(png)
