import json, sys, urllib.request
import time
def call(tool, **args):
    for _ in range(5):
        r = _call(tool, **args)
        e = r.get('error') or {}
        if e.get('code') != 'rate_limited': return r
        time.sleep((e.get('retryAfterSeconds') or 10) + 1)   # 60 calls a minute per key
    return r
def _call(tool, **args):
    req = urllib.request.Request('https://api.golfkit.dev/v1/tools/' + tool, json.dumps(args).encode(),
          {'content-type': 'application/json', 'authorization': 'Bearer gk_live_placeholder'})
    try: r = json.load(urllib.request.urlopen(req, timeout=40))
    except urllib.error.HTTPError as e: r = json.load(e)
    return r
