# Q-School final stage 2026 (R2026088): copy every Parse.bot call_endpoint result for this event out of the session
# transcripts (main + subagents) into a pull folder, byte for byte as the API returned it (no re-typing).
# Usage: python3 -I extract.py <out_dir>      e.g. .../scratchpad/rsm/pull
import json, sys, glob, os
T = 'R2026088'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'pull'
base = '/root/.claude/projects/-home-user/c0cfce94-7d29-53ae-a568-1ec015f2a64a'
files = glob.glob(base + '/subagents/*.jsonl') + glob.glob(base + '*.jsonl')
uses, got = {}, []
os.makedirs(OUT + '/raw', exist_ok=True)
for f in files:
    for line in open(f, errors='replace'):
        try: o = json.loads(line)
        except Exception: continue
        c = (o.get('message') or {}).get('content')
        if not isinstance(c, list): continue
        for it in c:
            if not isinstance(it, dict): continue
            if it.get('type') == 'tool_use' and it.get('name', '').endswith('call_endpoint'):
                uses[it['id']] = it['input']
            elif it.get('type') == 'tool_result' and it.get('tool_use_id') in uses:
                inp = uses[it['tool_use_id']]; p = inp.get('params') or {}
                if p.get('tournament_id') != T: continue
                txt = it['content']
                if isinstance(txt, list): txt = ''.join(x.get('text', '') for x in txt if isinstance(x, dict))
                try: r = json.loads(txt)
                except Exception: continue
                if not r.get('ok'): continue
                data = r['result']['data']; ep = inp['endpoint_name']
                ts = o.get('timestamp', '')
                if ep == 'get_leaderboard_compact':
                    fn = OUT + '/leaderboard-%s.json' % ts.replace(':', '').replace('-', '')[:15]
                elif ep == 'get_course_stats': fn = OUT + '/cs%s.json' % p.get('round', 'all')
                elif ep == 'get_player_shots_compact': fn = OUT + '/raw/%s-%s.json' % (p['player_id'], p['round'])
                else: continue
                json.dump(data, open(fn, 'w')); got.append(os.path.relpath(fn, OUT))
print('saved', len(got)); print('\n'.join(sorted(set(got))))
