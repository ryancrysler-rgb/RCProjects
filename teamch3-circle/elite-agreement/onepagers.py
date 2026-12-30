# Two branded one-pagers (US Letter): Elite agreement at a glance + attorney notes.
# python3 onepagers.py && node ../teamflo-onepagers/render.js "<out>.pdf" glance.html   (and notes.html)
A, B = '../teamflo-games/assets', '../brand'
css = f"""
@font-face{{font-family:Anton;src:url({A}/Anton.ttf)}}@font-face{{font-family:B;font-weight:600;src:url({A}/Barlow600.ttf)}}@font-face{{font-family:B;font-weight:700;src:url({A}/Barlow700.ttf)}}
@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:B;font-weight:600;color:#253746;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:8.5in;height:11in;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.hd{{background:#253746;height:.72in;display:flex;align-items:center;justify-content:space-between;padding:0 .5in;border-bottom:6px solid #E04E39;flex:none}}
.hd img{{height:46px}}.hd span{{font:400 22px/1 Anton;color:#fff;text-transform:uppercase;letter-spacing:.03em}}
.hero{{height:1.95in;flex:none;position:relative;background:#253746;color:#fff;padding:.38in .5in}}.hero i{{position:absolute;right:0;top:0;bottom:0;width:3in;background:linear-gradient(90deg,#253746 0,rgba(37,55,70,0) 38%),url(claude.jpg) 50% 12%/cover}}
.in{{flex:1;padding:.2in .5in .14in;display:flex;flex-direction:column;min-height:0}}
.eb{{font:700 13px/1.2 B;letter-spacing:.18em;color:#C9432F;text-transform:uppercase}}.hero .eb{{color:#F47C67}}
h1{{font:400 46px/1 Anton;text-transform:uppercase;margin:7px 0 8px}}h1 span,h2 span{{color:#E04E39}}.hero p{{margin:0;font-size:15px;line-height:1.35;color:#CDD4DA;max-width:3.6in}}
h2{{font:400 23px/1 Anton;text-transform:uppercase;margin:.17in 0 8px}}h2:first-child{{margin-top:0}}
.g3{{display:grid;grid-template-columns:repeat(3,1fr);gap:11px}}.g2{{display:grid;grid-template-columns:1fr 1fr;gap:11px}}
.k{{background:#F2F4F6;border-top:4px solid #E04E39;padding:10px 13px;font-size:13.5px;line-height:1.36;color:#33475A}}.k b{{display:block;font:400 17px/1.1 Anton;text-transform:uppercase;color:#253746;margin-bottom:5px}}
.k strong{{display:block;font:400 40px/1 Anton;color:#C9432F;margin-bottom:3px}}
.pay{{background:#253746;color:#CDD4DA;padding:13px 16px;font-size:13.5px;line-height:1.35}}.pay b{{display:block;font:400 28px/1.1 Anton;color:#fff;margin-bottom:3px}}
.src{{margin-top:auto;font-size:11.5px;line-height:1.38;color:#5A6B7A;border-top:2px solid #E6EAEE;padding-top:7px}}
table{{width:100%;border-collapse:collapse;font-size:12.8px;line-height:1.3}}td{{border-bottom:1px solid #D5DCE2;padding:5.5px 8px 5.5px 0;vertical-align:top;color:#33475A}}td:first-child{{font:400 15px/1.2 Anton;color:#C9432F;width:.28in}}td:nth-child(2){{font-weight:700;color:#253746;width:2.35in}}
.q{{font-size:12.6px;line-height:1.34;color:#33475A;background:#F2F4F6;padding:7px 12px}}.q b{{display:block;font-weight:700;font-size:13.5px;color:#253746;margin-bottom:2px}}
.lead{{font-size:14.5px;line-height:1.38;color:#33475A;margin:0}}
.ft{{background:#253746;color:#C9D2DA;font:700 11.5px/1 B;letter-spacing:.18em;padding:13px .5in;display:flex;justify-content:space-between;text-transform:uppercase;flex:none}}.ft b{{color:#F47C67}}
"""
def page(title, tag, top, body, foot):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body><div class="pg"><div class="hd"><img src="{A}/mark.png" alt="CH3"><span>{tag}</span></div>{top}'
            f'<div class="in">{body}</div><div class="ft"><span>{foot}</span><span><b>TEAMCH3</b> · www.teamch3.com</span></div></div></body></html>')
k = lambda t, d: f'<div class="k"><b>{t}</b>{d}</div>'
n = lambda x, t, d: f'<div class="k"><strong>{x}</strong><b>{t}</b>{d}</div>'
q = lambda t, d: f'<div class="q"><b>{t}</b>{d}</div>'

glance = page('TeamCH3 Elite agreement at a glance', 'TeamCH3 Elite',
 '<div class="hero"><div class="eb">Adults 18 and over · By application</div><h1>Your Elite <span>agreement</span></h1><p>The main terms of the 12-month Elite membership, on one page.</p><i></i></div>',
 '<h2>What you <span>get</span></h2><div class="g3">'
 + n('2', 'Video conferences a month', 'Private coaching with Claude Harmon III and Ryan Crysler. 24 over the year.')
 + n('2', 'Days a year in Florida', 'Come on your own, or coordinate your visit with other Elite Basecamp members.')
 + n('8', 'Members in the group', 'The Elite Basecamp, RC Greenlight Data Services and everything in Premier.')
 + '</div><h2>What you <span>pay</span></h2><div class="g2"><div class="pay"><b>12 payments of $999</b>One a month, $11,988 in total.</div><div class="pay"><b>One payment of $9,990</b>The full year, paid at the start.</div></div>'
 '<h2>What you <span>agree to</span></h2><div class="g2">'
 + k('A binding 12 months', 'There’s no free trial, and you can’t cancel just because you change your mind after the first 3 business days.')
 + k('If you stop early', 'Payments stay due on their normal dates and a yearly payment isn’t refunded, except for any time a new member pays for your place.')
 + k('Your ways out', 'Cancel within 3 business days of signing for a full refund. You can also leave if a doctor certifies you can’t take part, or if we break the agreement and don’t fix it.')
 + k('Travel is yours to cover', 'Flights, hotels, meals and personal costs aren’t included. Coaching and the course access we arrange on the day are.')
 + k('Scheduling', 'Give 24 hours’ notice to move a conference. Agree visit dates 30 days ahead. Missed conferences count as used. If we cancel, we make it up or refund it.')
 + k('After 12 months', 'The agreement ends and nothing renews by itself. Renew without a break and you keep your founding rate.')
 + '</div><div class="src">Golf carries a risk of injury, and the full agreement includes a release of claims, so read it before you sign. This page is a summary and not the contract. If they differ, the signed TeamCH3 Elite Membership Agreement controls. Prices in US dollars. Terms are in draft until a Florida attorney has approved them.</div>',
 'Draft · Private handout')

D = [('Who signs and gets paid', 'Blank. It should match the business on the Stripe account.'), ('Who pays for travel', 'The member. We cover coaching and course access on the day.'),
 ('Conference length and format', 'About 45 minutes, with Claude and/or Ryan, alone or with other Elite members.'), ('If someone quits', 'Payments stay due, but stop for any time a new member pays for that place.'),
 ('Injury or illness', 'Pause up to 3 months, or end with a refund for unused time.'), ('After 12 months', 'It ends. Renewal is a new agreement at the founding rate.'),
 ('Minimum age', '18, and not a Junior Basecamp member (juniors run to 19).'), ('Where disputes are heard', 'Martin County, Florida. Each side pays its own legal fees.')]
notes = page('Elite agreement: attorney notes', 'TeamCH3 Elite', '',
 '<div class="eb">For Ryan and TeamCH3’s attorney</div><h1>Attorney <span>notes</span></h1>'
 '<p class="lead"><b style="color:#253746">Already decided:</b> 12 payments of $999 or one of $9,990. 2 video conferences a month and 2 Florida days a year, alone or with other Elite members. Adults only, 8 members, by application. Binding 12 months, no free trial, founding rate kept while they stay.</p>'
 '<h2>Decisions <span>still needed</span></h2><table>' + ''.join(f'<tr><td>{i}</td><td>{a}</td><td>{b}</td></tr>' for i, (a, b) in enumerate(D, 1)) + '</table>'
 '<h2>Questions for <span>the attorney</span></h2><div class="g2">'
 + q('Early exit (Section 4.2)', 'Payments stay due on schedule, with a credit if the place is refilled. Does that hold up as damages and not a penalty?')
 + q('Health studio law (ss. 501.012–501.019)', 'Does Elite count, given the fitness work and gym access? The draft adds a 3-day cancellation and medical exit as a precaution, but not every term s. 501.017 requires. Registration and security rules may apply.')
 + q('Automatic renewal (s. 501.165)', 'Contracts of 12 months or more that renew for over a month need notice 30 to 60 days before the cancellation deadline. Ours doesn’t renew. Is that enough?')
 + q('Release of claims (Section 7.2)', 'Is it clear enough to release negligence under Florida law, and are the right parties named?')
 + q('Members outside Florida (Section 9.2)', 'Local consumer rights are kept. Which cancellation and subscription rules apply in the places we sell to first?')
 + q('Claude, the Floridian and insurance', 'Is there a written agreement for Claude’s time and use of the club? Does insurance cover the visits?')
 + q('Online checkout', 'Does the checkout wording meet the federal online subscription law (ROSCA) and state rules?')
 + q('Pod, Junior and Premier', 'These rely on Circle’s membership policies. Are a few lines at checkout enough for refunds and trials?')
 + '</div><h2>Before taking <span>a payment</span></h2><p class="lead">Both sides sign first, then the checkout link goes out. Add the 3-day and medical exits to the checkout once approved.</p>'
 '<div class="src">Working draft prepared December 30, 2026. Not legal advice. Statutes read on the Florida Senate website the same day; the ROSCA point comes from secondary articles. Read with the full draft agreement.</div>',
 'Confidential · For attorney review')
open('glance.html', 'w').write(glance); open('notes.html', 'w').write(notes)
