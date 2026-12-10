# Builds the @teamflogolf daily post images (1080x1350) and captions from ig_content.py.
# Run: python3 build_ig.py   -> out/<date> <Day> - TeamFLO IG.png + captions.md
import datetime as dt, html, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ig_content import POSTS, TRAINING, caption
ASSETS = os.path.join(HERE, '..', '..', 'assets'); OUT = os.path.join(HERE, 'out'); e = html.escape
START = dt.date(2027, 1, 5)
DAYS = {1: 'Tue', 2: 'Wed', 3: 'Thu', 4: 'Fri'}

def day_number(d):
    n, x = 0, START
    while x <= d:
        if x.weekday() in DAYS: n += 1
        x += dt.timedelta(1)
    return n

CSS = f"""
@font-face{{font-family:Anton;src:url(file://{ASSETS}/Anton.ttf)}}
@font-face{{font-family:B;font-weight:600;src:url(file://{ASSETS}/Barlow600.ttf)}}
@font-face{{font-family:B;font-weight:700;src:url(file://{ASSETS}/Barlow700.ttf)}}
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;background:#1d2b38 url(file://{HERE}/bg.png);color:#fff;font-family:B;font-weight:600;overflow:hidden}}
.wrap{{position:absolute;inset:70px 80px 64px;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.top img{{height:84px}}
.wm{{font:400 46px/1 Anton;letter-spacing:.01em}}.wm b{{font-weight:400;color:#E04E39}}
.eb{{margin-top:64px;font:700 24px/1 B;letter-spacing:.24em;color:#F47C67;text-transform:uppercase}}
h1{{margin-top:22px;font:400 150px/.92 Anton;text-transform:uppercase}}
h1 span{{display:block;color:#E04E39}}
.rule{{width:120px;height:8px;background:#E04E39;margin:40px 0 34px}}
.row{{display:grid;grid-template-columns:230px 1fr;column-gap:24px;padding:20px 0;border-top:1px solid rgba(255,255,255,.14)}}
.row .l{{font:700 20px/1.25 B;letter-spacing:.22em;text-transform:uppercase;color:#A6B1BA;padding-top:6px}}
.row .t{{font:600 32px/1.25 B;color:#fff}}
.row.one .l{{color:#E04E39;font:400 64px/1 Anton;letter-spacing:0;padding-top:0}}
.row.one .l small{{display:block;font:700 18px/1 B;letter-spacing:.22em;margin-top:8px}}
.row.one .t{{font:400 44px/1.1 Anton;text-transform:uppercase;align-self:center}}
.bot{{margin-top:auto}}
.bar{{height:10px;background:rgba(255,255,255,.14);border-radius:5px;overflow:hidden}}.bar i{{display:block;height:100%;background:#E04E39}}
.bl{{display:flex;justify-content:space-between;margin-top:16px;font:700 20px/1 B;letter-spacing:.22em;text-transform:uppercase;color:#A6B1BA}}
.bl b{{color:#fff}}
"""
FIT = ("<script>const h=document.querySelector('h1'),w=document.querySelector('.wrap');let s=150;"
       "while(w.scrollHeight>w.clientHeight+1&&s>96){s-=4;h.style.fontSize=s+'px';}"
       "if(w.scrollHeight>w.clientHeight+1)document.body.setAttribute('data-overflow','1')</script>")

def page(d, p):
    n = day_number(d); day = DAYS[d.weekday()]
    a, b = [x.strip() for x in p['headline'].split('|')]
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap">'
            f'<div class="top"><img src="file://{HERE}/mark.png"><div class="wm">TEAM<b>FLO</b></div></div>'
            f'<div class="eb">Day {n:02d} / 84 · {d.strftime("%A")} · {d.strftime("%b")} {d.day}</div>'
            f'<h1>{e(a)}<span>{e(b)}</span></h1><div class="rule"></div>'
            f'<div class="row"><div class="l">Today\'s training</div><div class="t">{e(TRAINING[day])}</div></div>'
            f'<div class="row"><div class="l">Mindset</div><div class="t">{e(p["mindset"])}</div></div>'
            f'<div class="row one"><div class="l">1%<small>Better</small></div><div class="t">{e(p["one_percent"])}</div></div>'
            f'<div class="bot"><div class="bar"><i style="width:{n / 84 * 100:.1f}%"></i></div>'
            f'<div class="bl"><span>The climb · <b>{n} of 84</b></span><span>TeamCH3.com · @teamflogolf</span></div></div>'
            f'</div>{FIT}</body></html>'), n, day

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); tmp = os.path.join(OUT, '.html'); os.makedirs(tmp, exist_ok=True)
    jobs, caps = [], ['# @teamflogolf captions\n']
    for ds in sorted(POSTS):
        d = dt.date.fromisoformat(ds); body, n, day = page(d, POSTS[ds])
        stem = f'{ds} {day} - TeamFLO IG'; h = os.path.join(tmp, stem + '.html'); open(h, 'w').write(body)
        jobs.append([h, os.path.join(OUT, stem + '.png')])
        caps.append(f'## {ds} {day} · Day {n}\n\n```\n{caption(n, day, POSTS[ds], TRAINING[day])}\n```\n')
    open(os.path.join(OUT, 'captions.md'), 'w').write('\n'.join(caps))
    js = ("const {chromium}=require('playwright');const fs=require('fs');(async()=>{const j=JSON.parse(fs.readFileSync(process.argv[1]));"
          "const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});let bad=[];"
          "for(const [h,o] of j){await p.goto('file://'+h);await p.waitForTimeout(200);"
          "if(await p.evaluate(()=>document.body.hasAttribute('data-overflow')))bad.push(o);await p.screenshot({path:o});}"
          "console.log(j.length,'images');if(bad.length)console.log('OVERFLOW',bad);await b.close()})()")
    jf = os.path.join(tmp, 'jobs.json'); json.dump(jobs, open(jf, 'w'))
    subprocess.run(['node', '-e', js, jf], check=True)
