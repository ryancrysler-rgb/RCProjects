# TeamFLO one-pager PDFs (US Letter). python3 build.py && node ../gift-cards/render.js ... (see README)
import html, sys
e = html.escape
A = '../teamflo-games/assets'
B = '../brand'

DATA = ('Clippd + RC Greenlight', 'Your rounds tracked in Clippd and turned into a plan with RC Greenlight.')

FEATURES = [
    ('TeamFLO Basecamp', 'Ryan, the coaches and the daily 2027 season sessions.'),
    ('Global Basecamp', "Claude's sessions, range work and updates from tour."),
    ('Son Of A Butch Podcast', 'Every episode first, plus live recordings with Claude.'),
    ('Live events', 'Webinars with the CH3 coaches and Basecamp Spotlights.'),
    ('Premier Sessions', 'On-demand sessions from Claude and the CH3 coaches.'),
    ('Ask CH3 and the coaches', 'The AI coach, plus round reports and stats for the coaches.'),
]

FACILITY = ['Private coaching area', 'Brand new chipping green', 'Brand new putting green', 'Two swing studios',
            'Putting studio', 'Private gym', '<b>Simulators</b> · hundreds of courses for gameplanning and precision practice', '<b>Harmon Short Course</b> · practice facility and proving ground']

def page(p):
    css = f"""
@font-face{{font-family:Anton;src:url({A}/Anton.ttf)}}
@font-face{{font-family:B;font-weight:600;src:url({A}/Barlow600.ttf)}}
@font-face{{font-family:B;font-weight:700;src:url({A}/Barlow700.ttf)}}
@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:B;font-weight:600;color:#253746;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:8.5in;height:11in;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.hd{{background:#253746;height:0.72in;display:flex;align-items:center;justify-content:space-between;padding:0 0.55in;border-bottom:6px solid #E04E39;flex:none}}
.hd .m{{height:46px}}.hd .f{{height:34px}}
.in{{flex:1;padding:0.26in 0.55in 0.16in;display:flex;flex-direction:column;min-height:0}}
.top{{display:grid;grid-template-columns:2.55in 1fr;gap:0.32in}}
.ph{{height:2.2in;border-radius:4px;background:url("{B}/TeamFLO fairway.jpg") center 60%/cover;position:relative}}
.ph span{{position:absolute;left:0;bottom:0;right:0;padding:8px 10px;background:linear-gradient(transparent,rgba(37,55,70,.9));color:#fff;font:700 10.5px/1.2 B;letter-spacing:.2em;text-transform:uppercase;border-radius:0 0 4px 4px}}
.eb{{font:700 13px/1.2 B;letter-spacing:.2em;color:#C9432F;text-transform:uppercase}}
h1{{font:400 52px/.92 Anton;text-transform:uppercase;margin:8px 0 0}}h1 span{{color:#E04E39}}
.rule{{width:90px;height:5px;background:#E04E39;margin:12px 0 10px}}
.intro{{font-size:15px;line-height:1.42;color:#33475A}}.intro b{{color:#253746}}
.od{{margin-top:12px;background:#253746;color:#fff;border-radius:4px;padding:12px 14px;display:flex;align-items:center;gap:14px}}
.od .d{{font:400 34px/1 Anton;color:#E04E39;white-space:nowrap}}.od .t{{font-size:13px;line-height:1.3;color:#C9D2DA}}.od .t b{{display:block;color:#fff;font:700 12px/1.2 B;letter-spacing:.2em;text-transform:uppercase;margin-bottom:3px}}
.stats{{margin-top:0.2in;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:10px}}
.stats>div{{background:#F2F4F6;border-top:5px solid #E04E39;border-radius:0 0 4px 4px;padding:9px 12px 10px}}
.stats .v{{font:400 30px/1 Anton;color:#253746}}.stats .l{{margin-top:6px;font:700 11px/1.3 B;letter-spacing:.16em;text-transform:uppercase;color:#5A6B7A}}
h2{{font:400 25px/1 Anton;text-transform:uppercase;margin:0.13in 0 7px;color:#253746}}h2 span{{color:#E04E39}}
.wk{{display:grid;grid-template-columns:1fr 1.9fr 1fr 1fr;gap:10px}}
.wk>div{{border:1.5px solid #D5DCE2;border-radius:4px;padding:10px 11px;min-height:0.5in;font-size:13.5px;line-height:1.35;color:#33475A}}
.wk div b{{display:block;font:400 22px/1 Anton;text-transform:uppercase;color:#253746;margin-bottom:6px}}
.wk .hi{{background:#253746;border-color:#253746;color:#C9D2DA}}.wk .hi b{{color:#E04E39}}.wk .hi i{{font-style:normal;color:#fff}}
.notes{{margin-top:10px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}}
.notes>div{{background:#F2F4F6;border-left:4px solid #253746;padding:7px 12px;font-size:13.5px;line-height:1.35;color:#33475A;border-radius:0 4px 4px 0}}
.lab{{font:700 11px/1 B;letter-spacing:.2em;text-transform:uppercase;color:#C9432F;display:block;margin-bottom:5px}}
.dc{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}}
.dc>div{{background:#F2F4F6;border-top:4px solid #E04E39;border-radius:0 0 4px 4px;padding:8px 12px;font-size:13px;line-height:1.32;color:#33475A}}
.dc b{{display:block;font:400 16px/1 Anton;text-transform:uppercase;color:#253746;margin-bottom:5px}}
.fa{{display:flex;flex-wrap:wrap;gap:6px}}
.fa>div{{background:#253746;color:#fff;border-left:4px solid #E04E39;border-radius:0 4px 4px 0;padding:6px 11px;font:700 12.5px/1.25 B;letter-spacing:.02em;white-space:nowrap;flex:1 0 auto}}
.fa b{{color:#F47C67;text-transform:uppercase;letter-spacing:.08em}}
.ct{{margin-top:auto;border-top:2px solid #E6EAEE;padding-top:8px;display:flex;justify-content:space-between;align-items:center;font-size:14px;line-height:1.35;color:#33475A}}
.ct b{{color:#253746}}.ct .r{{text-align:right}}
.ft{{background:#253746;color:#A6B1BA;font:700 11.5px/1 B;letter-spacing:.2em;padding:13px 0.55in;display:flex;justify-content:space-between;text-transform:uppercase;flex:none}}.ft b{{color:#F47C67}}
"""
    stats = ''.join(f'<div><div class="v">{e(v)}</div><div class="l">{e(l)}</div></div>' for v, l in p['stats'])
    wk = ''.join(f'<div class="{c}"><b>{e(d)}</b>{t}</div>' for d, t, c in p['week'])
    fa = ''.join(f'<div class="{"w" if "<b>" in x else ""}">{x if "<b>" in x else e(x)}</div>' for x in p.get('facility', FACILITY))
    dc = ''.join(f'<div><b>{e(h)}</b>{e(t)}</div>' for h, t in FEATURES)
    notes = ''.join(f'<div><span class="lab">{e(h)}</span>{e(t)}</div>' for h, t in p['notes'] + p.get('data', [DATA]))
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="pg">
<div class="hd"><img class="m" src="{A}/mark.png"><img class="f" src="{A}/flor-white.png"></div>
<div class="in">
<div class="top"><div class="ph">{f'<span>{e(p["caption"])}</span>' if p.get('caption') else ''}</div><div>
<div class="eb">{e(p['eyebrow'])}</div><h1>{p['title']}</h1><div class="rule"></div>
<div class="intro">{p['intro']}</div>
<div class="od"><div class="d">{p.get('when','JAN 5')}</div><div class="t"><b>{p.get('when_label','Opening Day · 2027')}</b>{e(p['opening'])}</div></div>
</div></div>
<div class="stats" style="--n:{len(p['stats'])}">{stats}</div>
<h2>The <span>week</span></h2><div class="wk"{p.get('wk_style','')}>{wk}</div>
<div class="notes">{notes}</div>
<h2>The TeamFLO <span>facility</span></h2><div class="fa">{fa}</div>
{p.get('extra') or f'<h2>TeamFLO digital community · <span>included</span></h2><div class="dc">{dc}</div>'}
<div class="ct"><div><b>Ryan Crysler</b>, TeamFLO Head Coach · rcrysler@floridian.cc</div><div class="r">{e(p['cta'])}</div></div>
</div><div class="ft"><span>TeamFLO · The Floridian</span><span><b>TEAMCH3</b> · {e(p['footer'])}</span></div></div></body></html>'''

ALUMNI = dict(
    caption='',
    eyebrow='TeamFLO Alumni · Limited to 4 players',
    title='TeamFLO <span>Alumni</span>',
    intro='A small, competitive group for TeamFLO alumni. <b>Four players, four days a week</b>, training together at The Floridian and playing with members whenever we can.',
    opening='The Alumni group starts with the full TeamFLO season on Tuesday, January 5.',
    stats=[('4', 'Players maximum'), ('Tue–Fri', 'Practice days'), ('Wed', 'TeamFLO Challenge Day'), ('$2,000', 'Per month')],
    week=[('Tuesday', 'Practice', ''),
          ('Wednesday', '<i>TeamFLO Challenge Day</i><br>Course challenge on the Harmon Course and the Championship Course. Tee times 10am–12pm.', 'hi'),
          ('Thursday', 'Practice', ''),
          ('Friday', 'Practice', '')],
    notes=[('Rounds with members', 'Ideally, rounds are played with Floridian members when possible.'),
           ('Limited places', 'The Alumni group is limited to 4 players, so every session stays small.')],
    cta='Reserve your place before Opening Day.',
    footer='Alumni programme',
)

ELITE = dict(
    caption='',
    eyebrow='TeamFLO Elite Team · Limited to 4 players',
    title='TeamFLO <span>Elite</span>',
    intro='<b>Four players, HIGT (High Intensity Golf Training) Scripted Practice Tuesday to Friday</b>, and a direct line to the CH3 Elite Teams in Dubai and Thailand.',
    opening='Starts with the full TeamFLO season on Tuesday, January 5.',
    stats=[('4', 'Players maximum'), ('Tue–Fri', 'HIGT Scripted Practice'), ('Wed', 'Challenge Day'), ('Fri', 'Round Defense'), ('$2,500', 'Per month')],
    week=[('Tuesday', 'HIGT Scripted Practice', ''),
          ('Wednesday', '<i>TeamFLO Challenge Day</i><br>Course challenge on the Harmon Course and the Championship Course. Tee times 10am–12pm.', 'hi'),
          ('Thursday', 'HIGT Scripted Practice', ''),
          ('Friday', '<i>Round Defense</i><br>HIGT Scripted Practice', 'hi')],
    notes=[('CH3 Elite Team · Dubai', 'Interaction with the CH3 Elite Team in Dubai: 30+ players.'),
           ('CH3 Elite Team · Thailand', 'Interaction with the CH3 Elite Team in Thailand: 13+ players.')],
    cta='Reserve your place before Opening Day.',
    footer='Elite Team',
)

def cards(title, items, cols=3):
    return (f'<h2>{title}</h2><div class="dc" style="grid-template-columns:repeat({cols},1fr)">'
            + ''.join(f'<div><b>{e(h)}</b>{t}</div>' for h, t in items) + '</div>')

COLLEGIATE = dict(
    eyebrow='College Golf Prep Program · Limited to 6 players',
    title='TeamFLO <span>Collegiate</span>',
    intro='<b>Full-time golf training for players ages 17 to 19</b> who want to play college golf. Train, compete and prepare with the TeamFLO coaches at The Floridian.',
    when='OCT – MAY', when_label='The season', opening='Eight months, five days a week. Sunday and Monday off.',
    stats=[('6', 'Players maximum'), ('17–19', 'Ages'), ('Tue–Sat', 'Training days'), ('Oct–May', '8 months'), ('$10,000', 'Per month')],
    facility=FACILITY[:6] + ['<b>Simulators</b> · hundreds of courses', '<b>Harmon Short Course</b> · proving ground'],
    wk_style=' style="grid-template-columns:1fr 1.35fr 1fr 1fr 1.1fr;gap:8px"',
    week=[('Tuesday', 'HIGT practice<br>Short game<br>Gym', ''),
          ('Wednesday', '<i>TeamFLO Challenge Day</i><br>Harmon Course and Championship Course. Tee times 10am–12pm.', 'hi'),
          ('Thursday', 'HIGT practice<br>Wedges and putting<br>Gym', ''),
          ('Friday', '<i>Round Defense</i><br>HIGT practice<br>On-course tactics', 'hi'),
          ('Saturday', 'Tournament or coached qualifying round', '')],
    notes=[('HIGT', 'High Intensity Golf Training: scripted practice with a purpose.'),
           ('Preferred housing partner', 'Mason Veranda: apartments nearby in Port St. Lucie.'),
           ('Preferred school partner', 'ICL Academy: full-time online school that fits around training.')],
    data=[],
    extra=cards('The college golf <span>plan</span>', [
            ('Target schools', 'A list that fits your scores, grades and goals.'),
            ('Tournament schedule', 'Events that build your record.'),
            ('Coach outreach', 'A golf résumé and help reaching coaches.')])
        + cards('What tuition <span>covers</span>', [
            ('Included', 'TeamFLO coaching and facility, Clippd and RC Greenlight, the college golf plan and the TeamFLO digital community.'),
            ('Arranged by the family', 'Housing (a relative or Mason Veranda), meals, ICL or other school tuition, transportation, tournament entry and travel.')], 2),
    cta='Ask about a place for next season.',
    footer='Collegiate',
)

if __name__ == '__main__':
    open('collegiate.html', 'w').write(page(COLLEGIATE))
    open('alumni.html', 'w').write(page(ALUMNI))
    open('elite.html', 'w').write(page(ELITE))
