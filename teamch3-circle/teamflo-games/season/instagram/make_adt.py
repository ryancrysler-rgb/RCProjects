# 2027 Asian Development Tour schedule slide (1080x1350), last slide of the Jan 1 Pathways carousel.
# Source: the ADT's official 2027 schedule graphic, sent by Ryan Dec 28 2026. Run: python3 make_adt.py
import html, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); e = html.escape
OUT = os.path.join(HERE, 'out', 'pathways', '05 Asian Development Tour schedule.png')
EV = [('Jan 14 – 17', 'Bangladesh Open', 'Kurmitola Golf Club, Bangladesh', 140), ('Feb 16 – 19', 'DP World PGTI – Clover Greens', 'Clover Greens Golf & Country Club, India', 150),
      ('Feb 23 – 26', 'DP World PGTI – Zion Hills', 'Zion Hills Golf County, India', 150), ('April', 'PKNS Selangor Masters', 'Saujana Golf & Country Club (Palm Course), Malaysia', 175),
      ('July 6 – 9', 'Ambassador ADT Open', 'Venue to be confirmed, Taiwan', 120), ('July 13 – 16', 'HCT ADT Open', 'Hsin Feng Golf Country Club, Taiwan', 120),
      ('Aug 12 – 15', 'Ever Glory ADT Open', 'Venue to be confirmed, Taiwan', 100), ('Aug 18 – 20', 'The Indonesia Pro-Am', 'Gunung Geulis Country Club (West & East Courses), Indonesia', 125),
      ('Aug 25 – 28', 'Ciputra Golfpreneur Tournament', 'Damai Indah Golf (BSD Course), Indonesia', 150), ('Nov 24 – 27', 'Aramco Invitational Tournament', 'Rolling Hills Golf Club, Saudi Arabia', 275)]
assert len(EV) == 10 and sum(x[3] for x in EV) == 1505
F = [('Anton', 400, 'Anton-Regular'), ('BC', 600, 'BarlowCondensed-SemiBold'), ('BC', 700, 'BarlowCondensed-Bold'), ('Barlow', 400, 'Barlow-Regular'), ('Barlow', 700, 'Barlow-Bold'), ('Mi', 400, 'Michroma-Regular'), ('PG', 400, 'PathwayGothicOne-Regular')]
css = ''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url(file://{HERE}/adt-fonts/{n}.ttf)}}" for a, w, n in F) + """
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;background:#fff;color:#111A22;font-family:Barlow;display:flex;flex-direction:column;overflow:hidden}
.hd{background:#1C2A36;color:#fff;border-bottom:7.67px solid #E04E39;padding:33px 61px 31px;display:flex;justify-content:space-between;align-items:center}
.k{font:600 24px/1 BC;color:#F47C67}h1{font:400 74px/1.02 Anton;text-transform:uppercase;margin:13px 0}.hd p{font-size:20.5px;line-height:1.4;max-width:660px;white-space:nowrap}
.lg{position:relative;width:286px;height:194px;flex-shrink:0}.lg img{position:absolute;left:0;top:0;width:286.3px;height:191.7px}
.a{position:absolute;left:7.7px;top:29.4px;font:400 12.8px/1 Mi;letter-spacing:.06em;font-variant:small-caps;color:#E04E39}.b{position:absolute;left:7.7px;top:163.6px;font:400 23.6px/1 PG;font-variant:small-caps;color:#E04E39}
.m{flex:1;display:flex;flex-direction:column;justify-content:space-between;padding:24px 61px 30px;min-height:0}
.st{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}.st div{display:flex;align-items:center;gap:15px;font-size:18px;line-height:1.25}.st b{font:400 43.5px/1 Anton;color:#C9432F;white-space:nowrap}
.r{display:grid;grid-template-columns:172px 1fr 120px;align-items:center;padding:9px 16px;border-top:1px solid #B9C3CB}.r.s{background:#FCEBE7}
.d{font:700 26px/1.1 BC;color:#C9432F}.n{font:700 26px/1.15 BC;color:#253746}.v{font-size:18.5px;line-height:1.3}.p{font:700 25px/1 BC;color:#253746;text-align:right}
.key{display:flex;align-items:center;gap:10px;font-size:18.5px;font-weight:700}.key i{width:26px;height:18px;background:#FCEBE7;border:1px solid #E9A89C}.ft{font-size:16px;line-height:1.35;color:#4A5A67;margin-top:8px}"""
rows = ''.join(f'<div class="r{" s" if d[:3] in ("Jul","Aug") else ""}"><div class="d">{d}</div><div><div class="n">{e(n)}</div><div class="v">{e(v)}</div></div><div class="p">${p},000</div></div>' for d, n, v, p in EV)
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="hd"><div><div class="k">The Asia Pathway, 2027</div><h1>Asian Development<br>Tour schedule</h1><p>The ADT is a way onto the Asian Tour. Here is the full 2027 season.</p></div>
<div class="lg"><img src="file://{HERE}/ch3-lockup.svg"><div class="a">Team</div><div class="b">TeamCH3.com</div></div></div>
<div class="m"><div class="st"><div><b>10</b><span>events in six<br>countries</span></div><div><b>$1.5M</b><span>total prize money<br>(US dollars)</span></div><div><b>Top 10</b><span>on the ADT earn<br>Asian Tour cards</span></div></div>
<div>{rows}</div><div><div class="key"><i></i>Summer events, while you’re based at CH3 Thailand</div><div class="ft">Schedule and prize money from the Asian Development Tour. Card numbers are from the 2026 season. Dates can change, so confirm with the tour before you enter or book.</div></div></div></body></html>'''
h = OUT + '.html'; open(h, 'w').write(page)
js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});"
      f"await p.goto('file://'+{json.dumps(h)});await p.evaluate(()=>document.fonts.ready);"
      "console.log('overflow',await p.evaluate(()=>{const m=document.querySelector('.m');return [m.scrollHeight-m.clientHeight,document.body.scrollHeight-1350]}));"
      f"await p.screenshot({{path:{json.dumps(OUT)}}});await b.close()}})()")
subprocess.run(['node', '-e', js], check=True); os.remove(h)
