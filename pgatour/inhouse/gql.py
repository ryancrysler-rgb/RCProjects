"""PGA TOUR site data service: one POST helper (in house, replaces Parse.bot). Key = the public key printed in pgatour.com pages."""
import json, sys, time, urllib.request
URL = 'https://orchestrator.pgatour.com/graphql'
KEY = 'BKrpJZLdoy9K3TX34e3Gz2GqPJXpKcCq5iffbyE3'
def q(query, variables=None, tries=3):
    body = json.dumps({'query': query, 'variables': variables or {}}).encode()
    for i in range(tries):
        try:
            req = urllib.request.Request(URL, body, {'x-api-key': KEY, 'content-type': 'application/json', 'x-pgat-platform': 'web'})
            d = json.load(urllib.request.urlopen(req, timeout=40))
            if d.get('errors'): raise RuntimeError(json.dumps(d['errors'])[:600])
            return d['data']
        except Exception as e:
            if i == tries - 1: raise
            time.sleep(2 * (i + 1))
