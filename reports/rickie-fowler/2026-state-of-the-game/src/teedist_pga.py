# The PGA TOUR feed's own tee-shot length (stroke 1 "distance", yards) into the converted table's Shot Distance, as teedist.py does
# for the DP World tracker. Only shot 1, only where the feed gives it in yards.
import csv, json, os, re
cfg = json.load(open('fowler-abs.json')); n = miss = 0
for r in cfg['rounds']:
    if r.get('kind') != 'shotlink': continue
    fn = os.path.join('csv', re.sub(r'[^\w-]+', '-', r['ev'] + '-R' + str(r['r']), flags=re.ASCII) + '.csv')
    if not os.path.exists(fn): continue
    feed = {}
    for h in json.load(open(r['file']))['data']['holes']:
        s = next(x for x in h['strokes'] if x['strokeNumber'] == 1 and x['strokeType'] == 'STROKE')
        m = re.match(r'^(\d+) yds$', s['distance'])
        if m: feed[h['holeNumber']] = float(m.group(1))
    rows = list(csv.DictReader(open(fn)))
    for row in rows:
        if row['Shot'] == '1':
            d = feed.get(int(row['Hole']))
            if d is None: miss += 1
            else: row['Shot Distance'] = f'{d:.1f} yds'; n += 1
    w = csv.DictWriter(open(fn, 'w', newline=''), fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('PGA tee shots with their length', n, 'without', miss)
