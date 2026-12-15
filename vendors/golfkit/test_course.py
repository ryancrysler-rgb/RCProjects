"""One-course GolfKit test (2026-12-15). The key is added by the proxy (a Network secret for api.golfkit.dev),
so this script sends a placeholder Bearer. Writes nothing to disk except the printed summary (their terms: no storing).
  python3 -I test_course.py "Eagle Trace Coral Springs FL" [hole]"""
import json, sys, urllib.request
def call(tool, **args):
    req = urllib.request.Request('https://api.golfkit.dev/v1/tools/' + tool, json.dumps(args).encode(),
          {'content-type': 'application/json', 'authorization': 'Bearer gk_live_placeholder'})
    try: return json.load(urllib.request.urlopen(req, timeout=40))
    except urllib.error.HTTPError as e: return json.load(e)
name = sys.argv[1]; hole = int(sys.argv[2]) if len(sys.argv) > 2 else 1
r = call('search_courses', query=name); print('search:', json.dumps(r)[:900])
