import json, sys; sys.path.insert(0, '.'); from gql import q
NAMES = ['leaderboardV3','courseStats','shotDetailsV3','scorecardV3','schedule','tournaments','statDetails','statOverview','playerProfileStats','teeTimesV2']
T = '''fragment T on __Type { kind name ofType { kind name ofType { kind name ofType { kind name } } } }'''
d = q('{ __schema { queryType { fields { name args { name type { ...T } } type { ...T } } } } } ' + T)
out = {f['name']: f for f in d['__schema']['queryType']['fields'] if f['name'] in NAMES}
def tn(t):
    while t.get('ofType'): t = t['ofType']
    return t['name']
types = {}
def walk(name, depth=0):
    if name in types or depth > 6: return
    r = q('query($n:String!){ __type(name:$n){ name kind fields { name type { ...T } } enumValues { name } } } ' + T, {'n': name})['__type']
    types[name] = r
    for f in (r or {}).get('fields') or []:
        t = f['type']
        while t.get('ofType'): t = t['ofType']
        if t['kind'] in ('OBJECT', 'INTERFACE', 'UNION'): walk(t['name'], depth + 1)
for n, f in out.items(): walk(tn(f['type']))
json.dump({'queries': out, 'types': types}, open('schema-slice.json', 'w'), indent=1)
for n, f in out.items(): print(n, [(a['name'], tn(a['type'])) for a in f['args']], '->', tn(f['type']))
print(len(types), 'types')
