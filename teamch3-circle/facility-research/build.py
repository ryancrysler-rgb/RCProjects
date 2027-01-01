# TeamFLO facility search, one page (US Letter, internal). Facts come from golf-course-search-2027-01-01.md
# python3 build.py && node ../teamflo-onepagers/render.js "TeamFLO facility search one-pager.pdf" facility.html
A = '../teamflo-games/assets'
L = [
 ('1', 'Sandpiper', 'Port St. Lucie · about 7 miles', 'Best lead',
  'The old Club Med course, reported shut in 2024. The resort property is 216 acres, owned by a company co-managed by Feenix Venture Partners and Ghost Tree Partners.',
  'Golf land is meant to stay open space and recreation.',
  'No sale listing found. Homes nearby. RPS Academies, a junior golf rival, was in the 2024 plans.'),
 ('2', 'Crane Watch', 'Palm City · formerly Evergreen', 'Partner idea',
  'Sold to Walden Golf Group, effective October 28, 2026. The new owner is still developing its plans.',
  'Closest to home, and several December reviews call the greens poor, so it may need help.',
  'Just sold, so a purchase is unlikely. 299 homes in the community.'),
 ('3', 'Indian Hills', 'Fort Pierce · about 20 miles', 'Lease idea',
  'City-owned since 2002 and open. Short-game area, putting green and a 320-yard range.',
  'One public owner to talk to, with practice areas already in place.',
  'No sign the city wants a deal. The range is 80 yards short.'),
]
css = f"""
@font-face{{font-family:Anton;src:url({A}/Anton.ttf)}}@font-face{{font-family:B;font-weight:600;src:url({A}/Barlow600.ttf)}}@font-face{{font-family:B;font-weight:700;src:url({A}/Barlow700.ttf)}}
@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:B;font-weight:600;color:#253746;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:8.5in;height:11in;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.hd{{background:#253746;height:.72in;display:flex;align-items:center;justify-content:space-between;padding:0 .5in;border-bottom:6px solid #E04E39;flex:none}}
.hd img{{height:46px}}.hd span{{font:400 22px/1 Anton;color:#fff;text-transform:uppercase;letter-spacing:.03em}}
.in{{flex:1;padding:.15in .5in .1in;display:flex;flex-direction:column;min-height:0}}
.eb,.lb{{font:700 13px/1.2 B;letter-spacing:.18em;color:#C9432F;text-transform:uppercase}}
.lb{{font-size:11px;letter-spacing:.14em;margin-bottom:3px}}.lb.n{{color:#253746}}
h1{{font:400 44px/1 Anton;text-transform:uppercase;margin:7px 0 8px}}h1 span,h2 span{{color:#E04E39}}
.lead{{font-size:15px;line-height:1.38;color:#33475A}}.lead b{{color:#253746;font-weight:700}}
h2{{font:400 21px/1 Anton;text-transform:uppercase;margin:.115in 0 6px}}
.l{{flex:none;border:1.5px solid #D5DCE2;border-radius:5px;overflow:hidden;display:grid;grid-template-columns:2.05in 1fr;margin-bottom:7px}}
.nm{{background:#253746;color:#fff;padding:10px 14px}}.nm b{{font:400 25px/1.05 Anton;text-transform:uppercase;display:block}}.nm i{{display:block;font:700 12.5px/1.3 B;color:#CDD4DA;margin:4px 0 7px}}
.nm u{{display:inline-block;text-decoration:none;background:#C9432F;font:700 11px/1 B;letter-spacing:.1em;text-transform:uppercase;padding:5px 8px;border-radius:3px}}
.bd{{padding:10px 14px;font-size:13px;line-height:1.35;color:#33475A}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:6px}}
.k{{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}}.k.t{{grid-template-columns:repeat(3,1fr)}}
.k div{{background:#F2F4F6;border-top:4px solid #E04E39;padding:7px 13px;font-size:13px;line-height:1.35;color:#33475A}}.k b{{display:block;font:400 16px/1.1 Anton;text-transform:uppercase;color:#253746;margin-bottom:5px}}
.src{{margin-top:auto;font-size:10.5px;line-height:1.35;color:#5A6B7A;border-top:2px solid #E6EAEE;padding-top:7px}}
.ft{{background:#253746;color:#C9D2DA;font:700 11.5px/1 B;letter-spacing:.18em;padding:13px .5in;display:flex;justify-content:space-between;text-transform:uppercase;flex:none}}.ft b{{color:#F47C67}}
"""
cards = ''.join(f'<div class="l"><div class="nm"><b>{n}. {a}</b><i>{w}</i><u>{t}</u></div><div class="bd">{d}<div class="two"><div><div class="lb n">For us</div>{p}</div><div><div class="lb">Against us</div>{c}</div></div></div></div>' for n, a, w, t, d, p, c in L)
open('facility.html', 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>TeamFLO facility search</title><style>{css}</style></head><body><div class="pg">
<div class="hd"><img src="{A}/mark.png" alt="CH3"><span>TeamFLO Facility Search</span></div><div class="in">
<div class="eb">18 holes · Within 30 miles of Palm City</div><h1>Finding a <span>home course</span></h1>
<div class="lead"><b>No course is confirmed as both distressed and for sale yet.</b> These are the best leads so far. We need 18 holes, a 100 x 400 yard range and room for a 5,000+ sq ft teaching center. Practice greens and a short course are a plus.</div>
<h2>Top <span>leads</span></h2>{cards}
<h2>If we want <span>no homes</span></h2><div class="k">
<div><b>Oak Leaf, Okeechobee</b>18 holes, listed as closed. It’s about 35 to 40 miles away, outside our range. Owner, acreage and nearby homes are unknown.</div>
<div><b>Buy land and build</b>Small farm parcels sell for about $25,000 to $35,000 an acre, so 150 acres is roughly $3.75M to $5.25M. Building could add about $1M a hole.</div></div>
<h2>Price and <span>size guide</span></h2><div class="k t">
<div><b>Local comparison</b>Gator Trace, Fort Pierce, is marked sold. 128 acres, apparent asking price $4.1M.</div>
<div><b>Renovation</b>A major 18-hole renovation runs roughly $2M to $8M.</div>
<div><b>Land we need</b>The range alone takes 8.3 acres. Look for 150+ acres to fit everything.</div></div>
<h2>Next <span>steps</span></h2><div class="k t">
<div><b>1. Search listings</b>Ryan checks LoopNet for golf courses and for land of 150+ acres.</div>
<div><b>2. Ask the owners</b>Contact Sandpiper’s owners, and ask a golf-course broker about unlisted sales.</div>
<div><b>3. Check before an offer</b>Deed restrictions, liens, zoning, water permits, flood zones and soil.</div></div>
<div class="src">Research from January 1, 2027, using public web pages. Distances, land totals and the 150-acre target are our estimates; building and renovation costs are rough contractor-site figures. Not checked: LoopNet and other main listing sites, and county property, lien and court records. No owner or city has been contacted.</div>
</div><div class="ft"><span>Internal · Not for public use</span><span><b>TEAMFLO</b> · www.teamch3.com</span></div></div></body></html>''')
