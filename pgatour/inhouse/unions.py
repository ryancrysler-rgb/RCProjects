import json, sys; sys.path.insert(0, '.'); from gql import q
T = 'fragment T on __Type { kind name ofType { kind name ofType { kind name ofType { kind name } } } }'
out = {}
for u in ['HoleStat', 'LeaderboardRowV3', 'StatDetailsRow']:
    pt = q('query($n:String!){ __type(name:$n){ possibleTypes { name } } }', {'n': u})['__type']['possibleTypes']
    out[u] = {}
    for p in pt:
        t = q('query($n:String!){ __type(name:$n){ fields { name type { ...T } } } } ' + T, {'n': p['name']})['__type']
        def tn(x):
            while x.get('ofType'): x = x['ofType']
            return x['name']
        out[u][p['name']] = [f['name'] + ':' + tn(f['type']) for f in t['fields']]
json.dump(out, open('unions.json', 'w'), indent=1)
for u, v in out.items():
    for k, f in v.items(): print(u, '>', k, ':', ', '.join(f))
