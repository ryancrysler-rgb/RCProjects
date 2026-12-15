import json, sys
D = sys.argv[1]; OUT = sys.argv[2]
rd = lambda p: open(p).read()
mod = lambda src, name: "var %s=(function(){var module={exports:{}};%s\nreturn module.exports;})();" % (name, src)
p5 = rd('/home/user/rc-greenlight/automation/par5-go.js')
data = {
  'player': json.load(open(D + '/reid.json')),
  'courses': {
    'et': {'name': 'Eagle Trace', 'course': json.load(open(D + '/et.json')), 'card': json.load(open(D + '/card-et.json')), 'note': 'Mapped with water only (no bunkers).'},
    'fo': {'name': 'Forest Oaks', 'course': json.load(open(D + '/fo.json')), 'card': json.load(open(D + '/card-fo.json')), 'note': 'Mapped with bunkers and water.'},
  }}
js = json.dumps(data).replace('<', '\\u003c')
html = open('/tmp/claude-0/s/393309832847/scratchpad/egg/page.html').read()
html = html.replace('@@DATA@@', js).replace('@@P5@@', mod(p5, 'P5M')).replace('@@DIST@@', mod(rd(D + '/distances.js'), 'DISTM')).replace('@@CORE@@', mod(rd(D + '/plan-core.js'), 'COREM'))
open(OUT, 'w').write(html)
