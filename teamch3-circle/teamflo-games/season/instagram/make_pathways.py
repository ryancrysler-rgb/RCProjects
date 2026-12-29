# @teamflogolf carousel: the 2027 Pathways (cover + America, Europe, Asia handout pages), 1080x1350.
# Run: python3 make_pathways.py -> out/pathways/01..04 *.png + caption.txt
import html, json, os, subprocess
from PIL import Image
from build_ig import CSS, FIT, HERE
OUT = os.path.join(HERE, 'out', 'pathways'); os.makedirs(OUT, exist_ok=True); e = html.escape
PDFS = os.path.join(HERE, '..', '..', '..', 'pathways')
PATHS = [('America', 'Earn PGA Tour Americas status. Play for a 2028 Korn Ferry or Challenger Series spot.'),
         ('Europe', 'Summer in Europe. Reach DP World Tour Q-School ready for it.'),
         ('Asia', 'Train in Thailand with CH3. Win a 2028 card.')]

body = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap">'
        f'<div class="top"><img src="file://{HERE}/mark.png"><div class="wm">TEAM<b>FLO</b></div></div>'
        '<div class="eb">Player handouts · 2027</div>'
        '<h1>Three<span>Pathways</span></h1><div class="rule"></div>'
        + ''.join(f'<div class="row"><div class="l">{e(n)}</div><div class="t">{e(t)}</div></div>' for n, t in PATHS)
        + '<div class="row one"><div class="l">Jan 5</div><div class="t">Every pathway starts with TeamFLO.</div></div>'
        '<div class="bot"><div class="bar"><i style="width:0%"></i></div>'
        '<div class="bl"><span>Swipe · <b>your year, mapped</b></span><span>TeamCH3.com · @teamflogolf</span></div></div>'
        f'</div>{FIT}</body></html>')
h = os.path.join(OUT, 'cover.html'); open(h, 'w').write(body)
cover = os.path.join(OUT, '01 Three Pathways cover.png')
js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});"
      f"await p.goto('file://'+{json.dumps(h)});await p.waitForTimeout(300);"
      "if(await p.evaluate(()=>document.body.hasAttribute('data-overflow')))console.log('OVERFLOW');"
      f"await p.screenshot({{path:{json.dumps(cover)}}});await b.close()}})()")
subprocess.run(['node', '-e', js], check=True)

# Handout slides: full page at 300 dpi, scaled to 1350 tall, centred on navy.
for i, (name, _) in enumerate(PATHS, 2):
    own = os.path.join(PDFS, f'{name.lower()}-instagram.png')  # slide designed in the handout artifact, if there is one
    if os.path.exists(own):
        Image.open(own).convert('RGB').save(os.path.join(OUT, f'0{i} {name} Pathway.png')); continue
    pdf = os.path.join(PDFS, f'TeamFLO {name} Pathway Handout 2027.pdf'); tmp = os.path.join(OUT, f'.{name}')
    subprocess.run(['pdftoppm', '-r', '300', '-png', '-singlefile', pdf, tmp], check=True)
    im = Image.open(tmp + '.png').convert('RGB'); im = im.resize((round(im.width * 1350 / im.height), 1350), Image.LANCZOS)
    c = Image.new('RGB', (1080, 1350), (0x1d, 0x2b, 0x38)); c.paste(im, ((1080 - im.width) // 2, 0))
    c.save(os.path.join(OUT, f'0{i} {name} Pathway.png')); os.remove(tmp + '.png')

caption = """Three pathways. One starting line.

Our 2027 player handouts map out a full year: the qualifiers, the tours, the dates and what to train for.

America: earn PGA Tour Americas status and play for a 2028 Korn Ferry Tour or Challenger Series spot.
Europe: spend the summer in Europe and reach DP World Tour Q-School ready for it.
Asia: train in Thailand with CH3 and win a 2028 card.

Every pathway starts the same way: TeamFLO, January 5.

Swipe for the full handouts, plus the new 2027 Asian Development Tour schedule. Tour dates are from each tour and some are still from 2026, so confirm before you enter.

TeamFLO at the Butch Harmon Floridian · Train with us: TeamCH3.com

#TeamFLO #TeamCH3 #1PercentBetter #ButchHarmonFloridian #golftraining #QSchool #roadtothetour"""
open(os.path.join(OUT, 'caption.txt'), 'w').write(caption)
print(sorted(os.listdir(OUT)))
