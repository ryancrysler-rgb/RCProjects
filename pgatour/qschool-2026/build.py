"""PGA TOUR Q-School final stage 2026 (R2026088, Ponte Vedra Beach: Dye's Valley + Sawgrass CC, both par 70) · the round leader(s),
two pages each: page 1 the card vs the field on his course (pgatour.com course stats = every player's average on each hole that round),
page 2 the 2027 House Rules graded literally from his shots (grade.js -> summary-rules.page). Clubs: the tour-average bag, an ESTIMATE.
usage: build.py WORKDIR ROUND OUT.html PLAYERID[,PLAYERID...]"""
import json, sys, html, datetime, csv, glob
W, RND, OUT, IDS = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4].split(',')
lbf = sorted(glob.glob(f"{W}/pull/leaderboard-*.json"))[-1]
lb = {p['id']: p for p in json.load(open(lbf))['data']['players']}
cs = json.load(open(f"{W}/pull/cs{RND}.json"))['data']
esc = html.escape
def tp(x): return "E" if x == 0 else ("%+d" % x)
def tpf(x): return "E" if abs(x) < 0.05 else ("%+.1f" % x)
def vs(x): return ("+%.2f" % x) if x > 0.004 else ("−%.2f" % -x if x < -0.004 else "0.00")
def cls(n, p): return "eag" if n <= p - 2 else "bir" if n == p - 1 else "par" if n == p else "bog" if n == p + 1 else "dbl"
kept = lambda ok: '<span class="pill ok">Kept</span>' if ok else '<span class="pill no">Not kept</span>'
LOCK = open(__file__.replace('build.py', 'lockup.html')).read()
PILL = {'kept': ('ok', 'Kept'), 'broken': ('no', 'Not kept'), 'attention': ('at', 'Attention'), 'no-opportunity': ('rd', 'Not tested'),
        'LOW': ('ok', 'LOW'), 'MEDIUM': ('rd', 'MEDIUM'), 'HIGH': ('no', 'HIGH')}
SKIP = {'Strokes Above The Cut'}   # Q-School: no cut line on file after one round
def sections(pid):
    p = lb[pid]; g = json.load(open(f"{W}/g-{pid}-r{RND}.json"))
    raw = json.load(open(f"{W}/pull/raw/{pid}-{RND}.json"))['data']
    course = next(c for c in cs['courses'] if c['courseName'] == g['field']['course'])
    fh = {h['holeNumber']: h for h in course['holes']}
    sc = {h['holeNumber']: int(h['score']) for h in raw['holes']}
    PAR = [fh[i]['par'] for i in range(1, 19)]; C = [sc[i] for i in range(1, 19)]
    for i in range(18): assert raw_par(raw, i + 1) == PAR[i], "par disagrees on hole %d" % (i + 1)
    avg = [fh[i]['scoringAverage'] for i in range(1, 19)]
    start = raw['holes'][0]['holeNumber']; order = [((start - 1 + k) % 18) for k in range(18)]
    diff = [avg[i] - C[i] for i in range(18)]
    won = sum(1 for x in diff if x > 1e-9); lost = sum(1 for x in diff if x < -1e-9)
    name = p['displayName']; first = name.split()[0]; to_par = sum(C) - sum(PAR)
    fieldN = sum(fh[1][k] for k in ('eagles', 'birdies', 'pars', 'bogeys', 'doubleBogeysOrWorse'))
    def bytype(t):
        ix = [i for i in range(18) if PAR[i] == t]
        return len(ix), sum(C[i] - PAR[i] for i in ix), sum(avg[i] - PAR[i] for i in ix)
    types = {t: bytype(t) for t in (3, 4, 5)}
    stretches = [(order[k], order[k + 5], sum(C[i] - PAR[i] for i in order[k:k + 6]), sum(avg[i] - PAR[i] for i in order[k:k + 6])) for k in (0, 6, 12)]
    best = sorted(range(18), key=lambda i: diff[i], reverse=True)[:3]; worst = sorted(range(18), key=lambda i: diff[i])[:3]
    def card(rng):
        t = lambda a: sum(a[i] for i in rng)
        return (f"<tr class='hd'><th>Hole</th>" + "".join(f"<th>{i+1}</th>" for i in rng) + "<th>Tot</th></tr>"
          f"<tr><th>Yards</th>" + "".join(f"<td class='y'>{fh[i+1]['yardage']}</td>" for i in rng) + f"<td class='y'>{sum(fh[i+1]['yardage'] for i in rng)}</td></tr>"
          f"<tr><th>Par</th>" + "".join(f"<td>{PAR[i]}</td>" for i in rng) + f"<td><b>{t(PAR)}</b></td></tr>"
          f"<tr class='me'><th>{esc(first)}</th>" + "".join(f'<td><span class="sc {cls(C[i],PAR[i])}">{C[i]}</span></td>' for i in rng) + f"<td><b>{t(C)}</b></td></tr>"
          f"<tr><th>Field avg</th>" + "".join(f"<td>{avg[i]:.2f}</td>" for i in rng) + f"<td><b>{t(avg):.1f}</b></td></tr>"
          f"<tr><th>vs field</th>" + "".join(f'<td class="{"pos" if diff[i]>0.004 else "neg" if diff[i]<-0.004 else ""}">{vs(diff[i])}</td>' for i in rng) + f"<td><b>{vs(sum(diff[i] for i in rng))}</b></td></tr>")
    strong = max(types.items(), key=lambda kv: kv[1][2] - kv[1][1]); nxt = min(types.items(), key=lambda kv: kv[1][2] - kv[1][1])
    P = g['page2']
    rows = []
    for grp in P['groups']:
        if grp['title'].startswith('The purpose'): continue
        rows.append(f"<tr class='gh'><td colspan='3'>{esc(grp['title'])}</td></tr>")
        for r in grp['rules']:
            if r.get('name') in SKIP: continue
            nmn = (f"{r['n']} · " if r.get('n') and not str(r['name'])[:2].strip().isdigit() else "") + r['name']
            grade = ''; facts = []
            for row in r.get('rows', []):
                cell = (row.get('cells') or [None])[0]
                if row.get('kind') in ('state', 'level'):
                    k, t = PILL.get(cell, ('rd', cell or '—')); grade = f'<span class="pill {k}">{esc(t)}</span>'
                else:
                    facts.append(f"{esc(row['label'])}: <b>{esc(str(cell if cell is not None else 'not measured'))}</b>")
            rows.append(f"<tr><td>{esc(nmn)}</td><td>{grade}</td><td>{' · '.join(facts)}</td></tr>")
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%a %d %b %Y, %-I:%M %p ET")
    hd = lambda k, h1: f'<div class="top">{LOCK}<div class="ttl"><div class="k">{k}</div><h1>{esc(h1)}</h1></div></div>'
    s1 = f"""<section>{hd(f"Q-School · Ponte Vedra Beach · Round {RND} · {esc(course['courseName'])}", name)}<div class="body">
<div class="hero">
 <div class="tile"><div class="l">Score</div><div class="v">{sum(C)} <span style="font-size:18px">({tp(to_par)})</span></div><div class="s">{esc(p['position'])} after round {RND} · started on the {start}th</div></div>
 <div class="tile"><div class="l">vs the field</div><div class="v">{vs(sum(diff))}</div><div class="s">strokes vs the {fieldN} who played {esc(course['courseName'])} (avg {course['totals'][-1]['scoringAverage']:.2f})</div></div>
 <div class="tile"><div class="l">Holes won – lost</div><div class="v">{won}–{lost}</div><div class="s">beat / lost to the field's average on the hole</div></div>
 <div class="tile"><div class="l">Fairways · greens · putts</div><div class="v" style="font-size:22px">{g['fairways']} · {g['gir']} · {g['putts']}</div><div class="s">from his shots</div></div>
</div>
<h2>The card against the field</h2>
<table class="card">{card(range(0,9))}</table><table class="card">{card(range(9,18))}</table>
<div class="note">Field average = every player who played {esc(course['courseName'])} in round {RND} ({fieldN} players), from the tour's hole statistics. vs field: + = better than the field's average on that hole (golf sign).</div>
<div class="two">
<div><h2>By par</h2><table class="g"><tr><th>Holes</th><th>{esc(first)}</th><th>Field</th><th>vs field</th></tr>
{"".join(f"<tr><td>Par {t}s ({n})</td><td>{tp(me)}</td><td>{tpf(fl)}</td><td>{vs(fl-me)}</td></tr>" for t,(n,me,fl) in types.items())}</table></div>
<div><h2>Every six holes, in playing order</h2><table class="g"><tr><th>Stretch</th><th>{esc(first)}</th><th>Field</th><th>Level or better</th></tr>
{"".join(f"<tr><td>Holes {a+1}–{b+1}</td><td>{tp(me)}</td><td>{tpf(fl)}</td><td>{kept(me<=0)}</td></tr>" for a,b,me,fl in stretches)}</table></div></div>
<div class="two">
<div><h2>Where he gained on the field</h2><table class="g">{"".join(f"<tr><td>Hole {i+1} (par {PAR[i]})</td><td>{C[i]}</td><td>field {avg[i]:.2f}</td><td>{vs(diff[i])}</td></tr>" for i in best)}</table></div>
<div><h2>Where the field gained on him</h2><table class="g">{"".join(f"<tr><td>Hole {i+1} (par {PAR[i]})</td><td>{C[i]}</td><td>field {avg[i]:.2f}</td><td>{vs(diff[i])}</td></tr>" for i in worst)}</table></div></div>
<div class="call"><p><b>The round in one line.</b> {tp(to_par)}, {vs(sum(diff))} strokes on the field, {won} holes won and {lost} lost. Strongest: the par {strong[0]}s ({vs(strong[1][2]-strong[1][1])} on the field). Next to master: the par {nxt[0]}s ({vs(nxt[1][2]-nxt[1][1])}).</p></div>
</div><div class="foot">Graded from the tour's shot-by-shot data; every hole adds up to the official card. Independent analysis by RC Greenlight. Not affiliated with or endorsed by any tour or tournament · built {now}</div></section>"""
    s2 = f"""<section>{hd(f"Q-School · Round {RND} · Page 2", first + " vs the 2027 House Rules")}<div class="body">
<div class="note" style="margin-bottom:6px">Every rule graded literally from his shots: one miss and the rule is not kept for the round.</div>
<table class="g p2"><tr><th>Rule</th><th>Grade</th><th>The count</th></tr>{"".join(rows)}</table>
</div><div class="foot">Clubs: no stock yardages found for this player, so the tour-average bag (TrackMan PGA TOUR carries) is used, an ESTIMATE; non-negotiables 1 and 2 lean on it. Strokes Above The Cut left out: no cut line after one round. Independent analysis by RC Greenlight.</div></section>"""
    return s1 + s2, dict(name=name, score=sum(C), toPar=tp(to_par), vs=vs(sum(diff)), wl=f"{won}–{lost}", course=course['courseName'],
                         fw=g['fairways'], gir=g['gir'], putts=g['putts'], strong=strong[0], nxt=nxt[0])
def raw_par(raw, n): return next(h['par'] for h in raw['holes'] if h['holeNumber'] == n)
CSS = open(__file__.replace('build.py', 'style.css')).read()
parts = [sections(pid) for pid in IDS]
open(OUT, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Q-School R{RND} Leaders</title>'
  '<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,600;0,800;1,800&family=Hanken+Grotesk:wght@400;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">'
  f'<style>{CSS}</style></head><body>' + ''.join(s for s, _ in parts) + '</body></html>')
json.dump([m for _, m in parts], open(OUT.replace('.html', '.summary.json'), 'w'), indent=1)
for _, m in parts: print(m)
