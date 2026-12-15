import json, sys
D = sys.argv[1]; OUT = sys.argv[2]
rd = lambda p: open(p).read()
mod = lambda src, name: "var %s=(function(){var module={exports:{}};%s\nreturn module.exports;})();" % (name, src)
p5 = rd('/home/user/rc-greenlight/automation/par5-go.js')
STORE = '/home/user/RCProjects/data/course-store-2026-12-15'
cat = json.load(open(STORE + '/catalog.json'))
courses = {}
for c in cat:
    if c['status'] == 'ready':
        courses[c['key']] = json.load(open('%s/courses/%s.json' % (STORE, c['key'])))
        c['note'] = 'Par %s · %s yd on the map · %s bunkers, %s water areas mapped' % (c['par'], format(c['yards'], ','), c['bunkers'], c['water'])
# the two courses with a scorecard: card pars and yards
courses['forest-oaks'] = json.load(open(D + '/fo.json'))
fo = next(c for c in cat if c['key'] == 'forest-oaks'); fo['note'] = 'Scorecard pars and yards · bunkers and water mapped'
courses['eagle-trace'] = json.load(open(D + '/et.json'))
cat.insert(0, {'key': 'eagle-trace', 'label': 'Eagle Trace GC (Coral Springs, FL)', 'group': 'reid', 'status': 'ready', 'note': 'Scorecard pars and yards · water mapped, no bunkers'})
cat.sort(key=lambda c: (c['status'] != 'ready', c['label']))
import os
MAPS = os.path.join(D, 'maps')
maps = {f[:-5]: json.load(open(os.path.join(MAPS, f))) for f in os.listdir(MAPS) if f.endswith('.json')}
data = {'maps': maps, 'player': json.load(open(D + '/reid.json')), 'catalog': cat, 'courses': courses}
js = json.dumps(data).replace('<', '\\u003c')
html = open('/tmp/claude-0/s/393309832847/scratchpad/egg/page.html').read()
html = html.replace('@@DATA@@', js).replace('@@P5@@', mod(p5, 'P5M')).replace('@@DIST@@', mod(rd(D + '/distances.js'), 'DISTM')).replace('@@CORE@@', mod(rd(D + '/plan-core.js'), 'COREM'))
open(OUT, 'w').write(html)
