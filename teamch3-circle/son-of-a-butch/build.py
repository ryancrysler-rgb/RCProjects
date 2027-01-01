# Son of a Butch Pod Community vs The Nest, one page (US Letter).
# python3 build.py && node ../teamflo-onepagers/render.js "<out>.pdf" compare.html
A = '../teamflo-games/assets'
ROWS = [  # what, The Nest, Pod Community, who leads (n / p / '')
    ('Price', '$90 a year', '$9 a month or $90 a year', ''),
    ('Way in', 'Free account with part of the forum', '2 weeks free, then paid', ''),
    ('Podcasts', '2 members-only episodes a month, about 100 so far', 'Every Son of a Butch episode first', 'n'),
    ('Live recordings', 'Not listed as a benefit', 'Watch live with Claude and special guests, with questions answered on air', 'p'),
    ('Access to a tour coach', 'None listed', "Claude's tour updates and the Global Basecamp, with the CH3 coaches", 'p'),
    ('Community', 'The Refuge message board and a member directory', 'Global Basecamp and the Son of a Butch basecamp', ''),
    ('Video and writing', 'About 30 members-only videos, plus articles', 'Included in the basecamp feeds', 'n'),
    ('Merch and gift', '15% off the shop and a gift every year', 'None yet', 'n'),
    ('Events', '2-day early sign-up, two championships, local clubs', 'Online live recordings', 'n'),
]
css = f"""
@font-face{{font-family:Anton;src:url({A}/Anton.ttf)}}
@font-face{{font-family:B;font-weight:600;src:url({A}/Barlow600.ttf)}}
@font-face{{font-family:B;font-weight:700;src:url({A}/Barlow700.ttf)}}
@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:B;font-weight:600;color:#253746;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:8.5in;height:11in;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.hd{{background:#253746;height:.72in;display:flex;align-items:center;justify-content:space-between;padding:0 .55in;border-bottom:6px solid #E04E39;flex:none}}
.hd img{{height:46px}}.hd span{{font:400 23px/1 Anton;color:#fff;text-transform:uppercase;letter-spacing:.03em}}
.in{{flex:1;padding:.26in .55in .18in;display:flex;flex-direction:column;min-height:0}}
.top{{display:grid;grid-template-columns:2.75in 1fr;gap:.32in}}
.ph{{height:1.95in;border-radius:4px;background:url(studio.jpg) center/cover}}
.eb{{font:700 13px/1.2 B;letter-spacing:.18em;color:#C9432F;text-transform:uppercase}}
h1{{font:400 46px/.96 Anton;text-transform:uppercase;margin:8px 0 0}}h1 span,h2 span{{color:#E04E39}}
.rule{{width:90px;height:5px;background:#E04E39;margin:12px 0 10px}}
.intro{{font-size:15.5px;line-height:1.42;color:#33475A}}.intro b{{color:#253746}}
h2{{font:400 25px/1 Anton;text-transform:uppercase;margin:.16in 0 7px}}
table{{width:100%;border-collapse:collapse;margin-top:.17in;table-layout:fixed}}
th{{font:400 21px/1 Anton;text-transform:uppercase;text-align:left;padding:10px 12px;background:#253746;color:#fff}}
th small{{display:block;font:700 10.5px/1.2 B;letter-spacing:.14em;color:#C9D2DA;margin-top:5px}}th.p{{background:#C9432F}}th.p small{{color:#fff}}
td{{padding:6.5px 12px;font-size:13.5px;line-height:1.3;color:#33475A;border-bottom:1.5px solid #E1E6EA;vertical-align:middle}}
td.k{{font:700 13.5px/1.25 B;color:#253746}}td.w{{background:#F2F4F6;font-weight:700;color:#253746;box-shadow:inset 4px 0 0 #253746}}td.p.w{{background:#FCEBE8;box-shadow:inset 4px 0 0 #E04E39}}
.key{{font-size:11.5px;color:#5A6B7A;margin-top:6px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.two>div{{background:#F2F4F6;border-top:5px solid #253746;border-radius:0 0 4px 4px;padding:10px 14px;font-size:14px;line-height:1.4;color:#33475A}}.two>div.o{{border-color:#E04E39}}
.two b{{display:block;font:400 18px/1 Anton;text-transform:uppercase;color:#253746;margin-bottom:6px}}
ol{{margin:0;padding-left:20px;font-size:14px;line-height:1.4;color:#33475A}}ol b{{color:#253746}}
.src{{margin-top:auto;font-size:11px;line-height:1.35;color:#5A6B7A;border-top:2px solid #E6EAEE;padding-top:8px}}
.ft{{background:#253746;color:#C9D2DA;font:700 11.5px/1 B;letter-spacing:.18em;padding:13px .55in;display:flex;justify-content:space-between;text-transform:uppercase;flex:none}}.ft b{{color:#F47C67}}
"""
rows = ''.join(f'<tr><td class="k">{k}</td><td class="{"w" if w=="n" else ""}">{n}</td><td class="p {"w" if w=="p" else ""}">{p}</td></tr>' for k, n, p, w in ROWS)
open('compare.html', 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Son of a Butch vs The Nest</title><style>{css}</style></head><body><div class="pg">
<div class="hd"><img src="{A}/mark.png" alt="CH3"><span>Son of a Butch Podcast</span></div><div class="in">
<div class="top"><div class="ph"></div><div><div class="eb">Pod Community · How we compare</div>
<h1>Son of a Butch<br><span>vs The Nest</span></h1><div class="rule"></div>
<div class="intro">The Nest is No Laying Up's paid membership. It costs the same as ours for a year, but it's a different product. <b>The Nest is a fan club. The Pod Community puts you in the room with Claude.</b></div></div></div>
<table><colgroup><col style="width:21%"><col style="width:39.5%"><col style="width:39.5%"></colgroup><tr><th></th><th>The Nest<small>NO LAYING UP</small></th><th class="p">Pod Community<small>TEAMCH3 · SON OF A BUTCH</small></th></tr>{rows}</table>
<div class="key">Shaded cells show who has the stronger offer.</div>
<h2>What it <span>means</span></h2><div class="two"><div class="o"><b>Where we win</b>Live access to Claude and his guests, and a feed shared with CH3 coaches and players. The Nest lists no coaching.</div>
<div><b>Where they win</b>A deep back catalogue, merch, a yearly gift and in-person golf events.</div></div>
<h2>Ideas to <span>close the gap</span></h2><ol><li><b>Monthly members-only Q&amp;A episode</b> with Claude.</li><li><b>Two-day early sign-up</b> for TeamCH3 events.</li><li><b>A yearly member gift</b>, if the price goes up later.</li></ol>
<div class="src">The Nest details from nolayingup.com and events.nolayingup.com, checked December 30, 2026. Pod Community prices apply when payments open. The ideas are proposals, not current benefits.</div>
</div><div class="ft"><span>Internal · Not for public use</span><span><b>TEAMCH3</b> · www.teamch3.com</span></div></div></body></html>''')
