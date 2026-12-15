"""One tournament pull, in house, in the SAME folder layout the Parse pulls used (pull/leaderboard-<time>.json, pull/cs<R>.json,
pull/raw/<player>-<R>.json), so qschool-2026's conv.js / grade.js / raw.js read it unchanged.
  python3 -I pull.py <out_dir> <tournament_id> <rounds e.g. 1,2,3,4> [player ids e.g. 51696,50497 | top=N]
Players default to the leader(s) after the last round given (every co-leader on a tie)."""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import capture as C
out, T, rounds = sys.argv[1], sys.argv[2], [int(r) for r in sys.argv[3].split(',')]
who = sys.argv[4] if len(sys.argv) > 4 else ''
os.makedirs(out + '/raw', exist_ok=True)
stamp = time.strftime('%Y%m%dT%H%M%S', time.gmtime())
lb = C.get_leaderboard_compact(T); json.dump(lb, open(f'{out}/leaderboard-{stamp}.json', 'w'))
raw = C.course_stats_raw(T)   # one request, every round
for r in rounds: json.dump(C.get_course_stats(T, r, raw=raw), open(f'{out}/cs{r}.json', 'w'))
P = lb['data']['players']
if who.startswith('top='): ids = [p['id'] for p in P[:int(who[4:])]]
elif who: ids = who.split(',')
else:
    def thru(p): return sum(int(x) for x in p['rounds'][:max(rounds)] if x.isdigit()) if all(x.isdigit() for x in p['rounds'][:max(rounds)]) else 9999
    best = min(thru(p) for p in P); ids = [p['id'] for p in P if thru(p) == best]
# Shots: 8 rounds per request (aliased), at most 3 requests in flight at once (polite; measured 2026-12-15).
pairs = [(pid, r) for pid in ids for r in rounds]
chunks = [pairs[i:i + 8] for i in range(0, len(pairs), 8)]
with ThreadPoolExecutor(max_workers=3) as ex:
    for chunk, got in zip(chunks, ex.map(lambda c: C.shots_many(T, c), chunks)):
        for (pid, r), d in zip(chunk, got): json.dump(d, open(f'{out}/raw/{pid}-{r}.json', 'w'))
print('pulled', T, 'rounds', rounds, 'players', ids, '->', out)
