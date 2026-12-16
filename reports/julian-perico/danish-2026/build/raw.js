/* Perico · Danish Golf Championship 2026 — the WEBSITE BUILDER'S Raw + page 2, from the DP World tracker capture.
 * Field = the tracker's own hole average for that round (getGolfHoleStats). Usage: node raw.js <R> <out.html> [--dry] */
'use strict';
const fs = require('fs'), path = require('path'); const ROOT = '/home/user/rc-greenlight'; const A = (f) => require(path.join(ROOT, 'automation', f));
const RF = A('raw-facts.js'), SC = A('shot-csv.js'), M = A('metrics.js'), RP = A('round-patterns.js'), RB = A('raw-report-builder.js'), BC = A('bag-clubs.js'), SR = A('summary-rules.js'), DS = A('data-slot.js');
const [R, out, dry] = process.argv.slice(2); const W = __dirname;
const bag = JSON.parse(fs.readFileSync(W + '/bag-perico.json', 'utf8'));
const card = JSON.parse(fs.readFileSync(W + '/card.json', 'utf8')), hs = JSON.parse(fs.readFileSync(W + '/holestats.json', 'utf8'));
const H = SC.parse(fs.readFileSync(`${W}/perico-r${R}.csv`, 'utf8')).holes;
// The reader fills a stroke's travel (distYd) only when the file has no start-distance column; the tracker file has one, so the
// tee shot's own measured distance is copied here (the same 'Shot Distance' cell), never estimated.
for (const h of H) for (const s of h.shots || []) if (typeof s.distYd !== 'number') { const m = String(s.shotDistance || '').match(/^([0-9.]+)\s*yds?$/); if (m) s.distYd = Math.round(+m[1]); } H._bag = BC.apply(H, bag.bag);
for (const h of H) { const fh = hs[R][h.hole]; if (!fh || fh.holePar !== h.par) throw new Error('par H' + h.hole);
  const fp = Math.round(fh.averageHoleScore * 100) / 100; h.field = (fp > 0 ? '+' : '') + fp.toFixed(2);
  const v = Math.round((fp - (h.score - h.par)) * 100) / 100; h.vfld = v === 0 ? 'E' : (v > 0 ? '+' : '') + v.toFixed(2); }
const par = H.reduce((a, h) => a + h.par, 0), score = H.reduce((a, h) => a + h.score, 0);
const start = card.cards[R].start;
const sm = M.summary(H); const p = RP.patterns(H, { startHole: +start });
p.response = M.clutchFactorResponse(H, { order: p.order }); p.closing = M.clutchFactorClosing(H, { behind: 0, order: p.order });
const table = RF.build(H, { unit: 'yd' });
const aiFile = `${W}/ai-perico-r${R}.json`; let ai = {};
if (fs.existsSync(aiFile)) { const r = RF.render(JSON.parse(fs.readFileSync(aiFile, 'utf8')), table); ai = r.ai;
  if (r.problems.length) { console.error(JSON.stringify(r.problems, null, 1)); if (!dry) process.exit(3); } } if (dry && !ai.decisions) ai.decisions = Object.fromEntries(Array.from({ length: 18 }, (_, i) => [String(i + 1), 'x']));
const tpS = (x) => x === 0 ? 'E' : (x > 0 ? '+' + x : String(x));
const yards = card.course.reduce((a, c) => a + c[2], 0);
const rd = RB.buildRawReportData({ player: 'Julian Perico', event: `Danish Golf Championship · Great Northern · R${R}`, par, yards,
  round: { score, toPar: tpS(score - par), note: '' }, putts: sm.putts.value, birdies: sm.counts.birdies, holes: H, plan: null, facets: null, summary: sm, patterns: p,
  wedgeMaxYd: bag.wedgeMaxYd, totals: { fw: sm.fairways.display, par, yards, gir: sm.gir.display, putts: sm.putts.value, flags: '' },
  footnote: 'Shots: the tour’s shot tracker, every hole checked against the official card · Clubs: the tracker names none, so every club is read from an estimated bag: PW 155 yd (wedges inside 155), irons at tour-average gaps above it, driver and 3W at TrackMan PGA TOUR average · field = the tracker’s own average on each hole this round',
  identity: 'RC Greenlight · Raw', decisionGained: null, inBand: null, bandsFrom: 0, ai, bag: bag.bag });
rd.roundNumber = +R;
const priors = []; for (let n = 1; n < +R; n++) { const s = Object.values(card.cards[n].holes).reduce((a, v) => a + v[1], 0); priors.push({ score: s, toPar: tpS(s - 72) }); }
rd.eventTotal = RB.eventTotalOf(+R, { score, toPar: tpS(score - par) }, priors, par);
if (+R === 4) rd.positionAfter = 'T13';
rd.rulesPage = SR.page([{ n: +R, holes: H, source: 'files', order: p.order }], { units: 'yd', wedgeMaxYd: bag.wedgeMaxYd });
if (dry) { console.log(JSON.stringify({ facts: table.facts.map(f=>f.id+' ['+f.area+'] '+f.text), bands: table.bands, clubs: table.clubs, score, par, start, eventTotal: rd.eventTotal, topBottom: rd.topBottom, swotShape: rd.swot, clutch: rd.clutch, patterns: rd.patterns,
  holes: H.map((h) => [h.hole, h.par, h.yards, h.score, h.field, h.vfld, (h.shots || []).map((s) => [s.club, s.startLie, s.startDist || s.startYd, s.endLie, s.proxFt || s.proximity].join(':')).join(' | ')]) }, null, 1)); process.exit(0); }
fs.writeFileSync(`${W}/rd-r${R}.json`, JSON.stringify(rd)); fs.writeFileSync(`${W}/graded-r${R}.json`, JSON.stringify({ holes: H, order: p.order }));
const tpl = fs.readFileSync(ROOT + '/automation/raw-report.template.html', 'utf8');
fs.writeFileSync(out, DS.fill(tpl, rd, 'raw'));
console.log('built', out, score, rd.rulesPage.version);
