# Prepares every season day for publishing: card JPG, upload sizes/MD5s, Circle title + publish time,
# Instagram caption + Buffer due time. Output: publish/plan.json. Run: python3 prep.py
import base64, datetime as dt, hashlib, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SEASON = os.path.dirname(HERE); ROOT = os.path.dirname(SEASON)
sys.path.insert(0, SEASON); sys.path.insert(0, os.path.join(SEASON, 'instagram'))
from ig_content import POSTS, TRAINING, caption
from build_ig import day_number

def meta(p):
    b = open(p, 'rb').read()
    return dict(path=p, filename=os.path.basename(p), size=len(b), md5=base64.b64encode(hashlib.md5(b).digest()).decode())

def et(d, hh):  # Eastern time with the right offset (DST starts Mar 14, 2027)
    off = '-04:00' if d >= dt.date(2027, 3, 14) else '-05:00'
    return f'{d.isoformat()}T{hh}:00:00{off}'

plan = []
for s in json.load(open(os.path.join(ROOT, 'pdf', 'TeamFLO Season 2027', 'index.json'))):
    d = dt.date.fromisoformat(s['date']); n = day_number(d)
    pdf = os.path.join(ROOT, s['pdf']); jpg = pdf[:-4] + '.jpg'
    if not os.path.exists(jpg) or os.path.getmtime(jpg) < os.path.getmtime(pdf):
        subprocess.run(['pdftoppm', '-r', '200', '-jpeg', '-jpegopt', 'quality=86', '-singlefile', pdf, jpg[:-4]], check=True)
    ig = os.path.join(SEASON, 'instagram', 'out', f'{s["date"]} {s["day"]} - TeamFLO IG.png')
    p = POSTS[s['date']]
    plan.append(dict(date=s['date'], day=s['day'], day_no=n, week=s['week'], title=s['title'],
        circle_name=f'Day {n} of 84 · {d.strftime("%A")} {s["title"]} · {d.strftime("%b")} {d.day}',
        circle_publish_at=et(d, '06'), buffer_due_at=et(d, '07'),
        pdf=meta(pdf), jpg=meta(jpg), ig=meta(ig),
        ig_caption=caption(n, s['day'], p, TRAINING[s['day']]),
        ig_alt=f'TeamFLO Day {n} of 84: {p["headline"].replace("|", "").replace("  ", " ").strip().rstrip(".")}. 1% better: {p["one_percent"]}'))
json.dump(plan, open(os.path.join(HERE, 'plan.json'), 'w'), indent=1)
print(len(plan), 'days')
