import json, sys, urllib.request
def call(tool, **args):
    req = urllib.request.Request('https://api.golfkit.dev/v1/tools/' + tool, json.dumps(args).encode(),
          {'content-type': 'application/json', 'authorization': 'Bearer gk_live_placeholder'})
    try: r = json.load(urllib.request.urlopen(req, timeout=40))
    except urllib.error.HTTPError as e: r = json.load(e)
    return r
