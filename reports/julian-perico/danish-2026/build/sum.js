'use strict';
const fs = require('fs'), A = (f) => require('/home/user/rc-greenlight/automation/' + f);
const TS = A('tournament-summary.js'), CF = A('coach-facts.js'), CO = A('coach-only.js'), SR = A('summary-rules.js'), SC = A('shot-csv.js');
const W = __dirname, out = process.argv[2], dry = process.argv[3];
const rows = [1, 2, 3, 4].map((R) => ({ report_data: JSON.parse(fs.readFileSync(`${W}/rd-r${R}.json`, 'utf8')), link: null }));
const data = TS.assemble(rows, { playerName: 'Julian Perico', event: 'Danish Golf Championship', finish: 'T13' });
const bag = JSON.parse(fs.readFileSync(W + '/bag-tour-average.json', 'utf8'));
data.rulesPage = SR.page([1, 2, 3, 4].map((R) => { const g = JSON.parse(fs.readFileSync(`${W}/graded-r${R}.json`, 'utf8')); return { n: R, holes: g.holes, source: 'files', order: g.order }; }), { units: 'yd', wedgeMaxYd: bag.wedgeMaxYd });
data.sourceNote = 'Built from the 4 Raw round sheets of this event: the tour’s shot tracker, every hole checked against the official card; clubs read from the tour-average bag, an estimate; finish T13 from the published result';
const facts = CF.summaryTable(data);
if (dry) { console.log(CO.promptBlock(facts)); console.log(JSON.stringify({ total: data.total, toPar: data.toPar, finish: data.finish, parTypes: data.parTypes, diff: data.diffPerRound, lb: data.leaderboard, facets: data.facets }, null, 1)); process.exit(0); }
const ai = TS.nameInFull(JSON.parse(fs.readFileSync(W + '/ai-summary.json', 'utf8')));
const r = CO.apply(ai, CF.SUMMARY_SPEC, facts);
console.error(JSON.stringify(r.problems || [], null, 1));
const fin = r.ai || ai, keep = CO.checkOf(facts, CF.SUMMARY_SPEC), cut = (s, n) => CO.trimSafe(s, n, keep.strings);
data.kicker = cut(fin.kicker, 70); data.headline = cut(fin.headline, 84); data.story = cut(fin.story, 330);
data.swot = {}; ['strengths', 'next', 'opportunities', 'threats'].forEach((k) => { data.swot[k] = (fin.swot[k] || []).filter(Boolean).slice(0, 3).map((x) => cut(x, 160)); });
const v = TS.checkWords(TS.proseOf(data), 'handcraft:perico-danish', null);
console.error('checks', v.ok, v.summaryLine || '', JSON.stringify((v.blocking||[]).map(c=>[c.id,c.source,String(c.message).slice(-200)])));
let html = A('data-slot.js').fill(fs.readFileSync('/home/user/rc-greenlight/automation/tournament-summary.template.html', 'utf8'), data, 'tournament summary').replace(/__SITE_URL__/g, 'https://rcgreenlight.com');
try { const RACE = A('racing-report.js'); html = RACE.applyTo(html, { sector: RACE.SECTOR.summary || 4 }); } catch (e) { console.error('race', e.message); }
html = html.split('from each round\\u2019s course-stats panel').join('from the tour shot tracker\\u2019s own average on each hole, each round');
// P2FIT: four rounds overflow page 2 at the template's 17.5px rows; this handcrafted sheet tightens them (output only).
html = html.replace('</head>', '<style>/*P2FIT*/.rt{min-height:15px;font-size:8.2px;}.rt .nm{font-size:8.4px;}.rt .c{font-size:8px;}.rt .w{font-size:8.2px;}.rg{padding:2px 10px;}</style></head>');
fs.writeFileSync(out, html); console.log('built', out);
