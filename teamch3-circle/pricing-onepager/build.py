# TeamCH3 price comparison, one page (US Letter, internal). Podcast tier is on its own sheet (../son-of-a-butch).
# python3 build.py && node ../teamflo-onepagers/render.js "<out>.pdf" pricing.html
A, B = '../teamflo-games/assets', '../brand'
T = [
 dict(name='Junior', who='Ages 13 to 19', price='$29', yr='$290 a year', img='Junior Basecamp group.jpg', pos='50% 40%',
  get='The Junior Basecamp, a home basecamp and everything in Premier. Parents join free.',
  rows=[('George Gankas junior plans', '1 to 3 video lessons a week', '$39–$99'), ('Caleb Christensen junior coaching*', 'Online, with 4 video lessons a month', '$99'), ('HomeCourt', 'Youth training app, no coach', '$8')],
  find='$10 below Gankas’s cheapest junior plan, and well above a training app with no coach.',
  watch='Both coaches include personal video lessons. We don’t, so sell the coaches, the community and the daily sessions.'),
 dict(name='Premier', who='Adult players', price='$49', yr='$490 a year', img='CH3 Dubai team.jpg', pos='50% 70%',
  get='A home basecamp with its coaches, live webinars, Basecamp Spotlights and Premier Sessions as they open.',
  rows=[('Athletic Motion Golf', 'Community, feedback, live call', '$97'), ('George Gankas', 'Forum, live Q&amp;A, swing feedback', '$49'),
        ('Golf Starter Club', 'Community, lessons, live Q&amp;A', '$35')],
  find='The same price as Gankas, a Top 100 teacher, and near the $48 average for paid communities of all kinds.',
  watch='Gankas gives weekly swing feedback and we don’t. Premier Sessions is also still empty, so fill it early.'),
 dict(name='Elite', who='8 members, by application', price='$999', yr='$9,990 a year', img='Claude range-side (CH3 cap).jpg', pos='30% 25%',
  get='Private coaching with Claude and Ryan, the Elite Basecamp and RC Greenlight Data Services.',
  rows=[('CTS Platinum', 'Top-level endurance coaching', '$1,295+'), ('Shawn Clement, top plan', 'One hour a week online, one-to-one', '$1,000'), ('CTS Ultimate', 'High-touch endurance coaching', '$735')],
  find='In line with top one-to-one plans in golf and in other sports.',
  watch='At this price people expect set coaching time. Decide how many calls a month each member gets.'),
]
css = f"""
@font-face{{font-family:Anton;src:url({A}/Anton.ttf)}}@font-face{{font-family:B;font-weight:600;src:url({A}/Barlow600.ttf)}}@font-face{{font-family:B;font-weight:700;src:url({A}/Barlow700.ttf)}}
@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:B;font-weight:600;color:#253746;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:8.5in;height:11in;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.hd{{background:#253746;height:.72in;display:flex;align-items:center;justify-content:space-between;padding:0 .5in;border-bottom:6px solid #E04E39;flex:none}}
.hd img{{height:46px}}.hd span{{font:400 22px/1 Anton;color:#fff;text-transform:uppercase;letter-spacing:.03em}}
.in{{flex:1;padding:.2in .5in .14in;display:flex;flex-direction:column;min-height:0}}
.eb{{font:700 13px/1.2 B;letter-spacing:.18em;color:#C9432F;text-transform:uppercase}}
h1{{font:400 46px/1 Anton;text-transform:uppercase;margin:7px 0 9px}}h1 span,h2 span{{color:#E04E39}}
.lead{{font-size:15.5px;line-height:1.4;color:#33475A;max-width:6.9in}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:.17in}}
.c{{border:1.5px solid #D5DCE2;border-radius:5px;overflow:hidden;display:grid;grid-row:span 7;grid-template-rows:subgrid;row-gap:0}}
.ph{{height:.76in;background-size:cover}}
.nm{{background:#253746;color:#fff;padding:11px 13px}}.nm b{{font:400 25px/1 Anton;text-transform:uppercase}}.nm i{{display:block;font:700 12px/1.2 B;color:#CDD4DA;margin-top:5px}}
.pr{{padding:12px 13px 0}}.pr b{{font:400 45px/1 Anton;color:#C9432F}}.pr span{{font-size:14px;color:#5A6B7A}}.pr div{{font-size:13px;color:#33475A;margin-top:3px}}
.ge{{padding:9px 13px 11px;font-size:13px;line-height:1.35;color:#33475A}}
.cm{{background:#F2F4F6;padding:11px 13px}}.lb{{font:700 11px/1 B;letter-spacing:.14em;text-transform:uppercase;color:#C9432F;margin-bottom:5px}}
.r{{display:flex;justify-content:space-between;gap:8px;padding:6px 0;border-top:1px solid #D5DCE2;font-size:12.5px;line-height:1.25}}.r:first-of-type{{border:0}}.r span{{color:#5A6B7A;display:block}}.r b{{font:400 16px/1.1 Anton;white-space:nowrap}}
.t{{padding:11px 13px 0;font-size:13px;line-height:1.35;color:#33475A}}.t.w{{padding-bottom:12px}}.t.w .lb{{color:#253746}}
h2{{font:400 24px/1 Anton;text-transform:uppercase;margin:.14in 0 7px}}
.k{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.k div{{background:#F2F4F6;border-top:4px solid #E04E39;padding:8px 13px;font-size:13px;line-height:1.35;color:#33475A}}.k b{{display:block;font:400 16px/1.1 Anton;text-transform:uppercase;color:#253746;margin-bottom:5px}}
.src{{margin-top:auto;font-size:10.5px;line-height:1.35;color:#5A6B7A;border-top:2px solid #E6EAEE;padding-top:7px}}
.ft{{background:#253746;color:#C9D2DA;font:700 11.5px/1 B;letter-spacing:.18em;padding:13px .5in;display:flex;justify-content:space-between;text-transform:uppercase;flex:none}}.ft b{{color:#F47C67}}
"""
def card(t):
    rows = ''.join(f'<div class="r"><div>{a}<span>{b}</span></div><b>{c}</b></div>' for a, b, c in t['rows'])
    return (f'<div class="c"><div class="ph" style="background-image:url(\'{B}/{t["img"]}\');background-position:{t["pos"]}"></div><div class="nm"><b>{t["name"]}</b><i>{t["who"]}</i></div>'
            f'<div class="pr"><b>{t["price"]}</b> <span>a month</span><div>or {t["yr"]}</div></div><div class="ge">{t["get"]}</div>'
            f'<div class="cm"><div class="lb">What others charge a month</div>{rows}</div><div class="t"><div class="lb">What we found</div>{t["find"]}</div>'
            f'<div class="t w"><div class="lb">Watch out for</div>{t["watch"]}</div></div>')
open('pricing.html', 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>TeamCH3 price comparison</title><style>{css}</style></head><body><div class="pg">
<div class="hd"><img src="{A}/mark.png" alt="CH3"><span>TeamCH3 Membership</span></div><div class="in">
<div class="eb">Pricing research · Founding rates</div><h1>How our prices <span>compare</span></h1>
<div class="lead">The closest matches we found, from online coaching and paid communities in golf and other sports.</div>
<div class="g">{''.join(card(t) for t in T)}</div>
<h2>Across all <span>three</span></h2><div class="k">
<div><b>Room to rise</b>Founding members keep their rate for as long as they stay. Later price rises apply to new members only.</div>
<div><b>A year costs 10 months</b>Members who pay yearly save two months, and we get the cash up front.</div>
<div><b>Easier to join</b>We offer 2 free weeks on Junior and Premier. Gankas asks for 12 months, with no refund once it starts.</div></div>
<div class="src">Checked December 30, 2026, in US dollars, rounded, on each seller’s own page. Gankas’s site has a 2018 footer, so his prices may be old. *Christensen’s price comes from a search listing. Confirm both before quoting them. Top 100: GOLF Magazine’s 2024–25 list, which also names Shaun Webb (Athletic Motion Golf), Brech Spradley (Golf Starter Club) and Claude Harmon III.</div>
</div><div class="ft"><span>Internal · Not for public use</span><span><b>TEAMCH3</b> · www.teamch3.com</span></div></div></body></html>''')
