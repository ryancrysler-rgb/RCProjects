"""Compare capture.py with the saved Parse pulls of the Q-School final stage (R2026088)."""
import json, sys, glob, os; sys.path.insert(0, '.'); import capture as C
if os.environ.get('PLANT'):  # control: a planted defect must turn the check red
    _cs = C.get_course_stats
    def _bad(*a, **k):
        d = _cs(*a, **k); d['data']['courses'][0]['holes'][0]['doubleBogeysOrWorse'] += 1; return d
    C.get_course_stats = _bad
REF = sys.argv[1]; T = 'R2026088'; bad = 0
def same(a, b): return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
files = sorted(glob.glob(REF + '/raw/*.json')); pairs = [os.path.basename(f)[:-5].split('-') for f in files]
got = C.shots_many(T, pairs)   # the batched path pull.py uses (2026-12-15)
for f, (p, r), m in zip(files, pairs, got):
    ref = json.load(open(f))['data']; mine = m['data']
    s = same(mine, {k: ref[k] for k in mine}); bad += not s; print('shots', p, 'R' + r, 'OK' if s else 'DIFF')
raw = C.course_stats_raw(T)    # one request for all four rounds, as pull.py does
for r in (1, 2, 3, 4):
    ref = json.load(open(f'{REF}/cs{r}.json'))['data']; mine = C.get_course_stats(T, r, raw=raw)['data']
    for a, b in zip(mine['courses'], ref['courses']):
        hs = same(a['holes'], b['holes']); ts = same(a['totals'], b['totals']); meta = same({k: a[k] for k in a if k not in ('holes', 'totals', 'availableRounds')}, {k: b[k] for k in a if k not in ('holes', 'totals', 'availableRounds')})  # availableRounds = when Parse pulled it
        bad += not (hs and ts and meta)
        print('course stats R%d %s holes %s totals %s meta %s' % (r, a['courseCode'], hs, ts, meta))
        if not ts:
            for x, y in zip(a['totals'], b['totals']):
                if not same(x, y): print('   T', x, '\n   T', y)
        if not hs:
            for x, y in zip(a['holes'], b['holes']):
                if not same(x, y): print('   ', x, '\n   ', y); break
        if not meta: print('   ', {k: (a[k], b.get(k)) for k in a if k not in ('holes', 'totals') and a[k] != b.get(k)})
ref = json.load(open(glob.glob(REF + '/leaderboard-*.json')[0]))['data']; mine = C.get_leaderboard_compact(T)['data']
s = same(mine['players'], ref['players']); bad += not s
print('leaderboard players', len(mine['players']), 'vs', len(ref['players']), 'OK' if s else 'DIFF', '| winner', mine['winnerId'], ref['winnerId'])
if not s:
    for x, y in zip(mine['players'], ref['players']):
        if not same(x, y): print('   ', x, '\n   ', y); break
print('DIFFERENCES:', bad)
