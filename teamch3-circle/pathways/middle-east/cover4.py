# @teamflogolf carousel: the 2027 Pathways (cover + America, Europe, Asia handout pages), 1080x1350.
# Run: python3 make_pathways.py -> out/pathways/01..04 *.png + caption.txt
import html, json, os, subprocess
from PIL import Image
import sys; sys.path.insert(0,'/home/user/RCProjects/teamch3-circle/teamflo-games/season/instagram')
from build_ig import CSS, FIT, HERE
OUT = '/tmp/claude-0/s/110197614718/scratchpad/pw/four'; e = html.escape
PDFS = os.path.join(HERE, '..', '..', '..', 'pathways')
PATHS = [('America', 'Earn PGA Tour Americas status. Play for a 2028 Korn Ferry or Challenger Series spot.'),
         ('Europe', 'Summer in Europe. Reach DP World Tour Q-School ready for it.'),
         ('Asia', 'Train in Thailand with CH3. Win a 2028 card.'),
         ('Middle East', 'Earn MENA Golf Tour status. Spend the winter at CH3 Dubai.')]

body = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap">'
        f'<div class="top"><img src="file://{HERE}/mark.png"><div class="wm">TEAM<b>FLO</b></div></div>'
        '<div class="eb">Player handouts · 2027</div>'
        '<h1>Four<span>Pathways</span></h1><div class="rule"></div>'
        + ''.join(f'<div class="row"><div class="l">{e(n)}</div><div class="t">{e(t)}</div></div>' for n, t in PATHS)
        + '<div class="row one"><div class="l">Jan 5</div><div class="t">Every pathway starts with TeamFLO.</div></div>'
        '<div class="bot"><div class="bar"><i style="width:0%"></i></div>'
        '<div class="bl"><span>Swipe · <b>your year, mapped</b></span><span>TeamCH3.com · @teamflogolf</span></div></div>'
        f'</div>{FIT}</body></html>')
h = os.path.join(OUT, 'cover.html'); open(h, 'w').write(body)
cover = os.path.join(OUT, '01 Four Pathways cover.png')
js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});"
      f"await p.goto('file://'+{json.dumps(h)});await p.waitForTimeout(300);"
      "if(await p.evaluate(()=>document.body.hasAttribute('data-overflow')))console.log('OVERFLOW');"
      f"await p.screenshot({{path:{json.dumps(cover)}}});await b.close()}})()")
subprocess.run(['node', '-e', js], check=True)

