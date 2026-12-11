/* RSM Classic 2026: grade one leader round on the engine itself, the way the Austin winner was graded
 * (scratchpad tour-2026-11/pga/ramey/build.js + p2gen.js): summary-rules.page (page 2, the house rules literal, v20.1 engine),
 * metrics.summary, round-patterns (with the real start hole), Clutch Factor Response / Closing, and the Raw's rule rows.
 * Nothing here re-grades. Usage: node grade.js <round.csv> <startHole> [bag.json|-] [behindAtStart] [cs<round>.json courseId]  -> JSON on stdout
 * With the course stats file, each hole gets vfld = the field's scoring average on it that round − the player's score
 * (raw-report-builder's sign: + = better than the field), which Rule Plus/Minus and the top 3 / bottom 3 read. */
'use strict';
const fs = require('fs'), path = require('path'); const ROOT = '/home/user/rc-greenlight'; const A = (f) => require(path.join(ROOT, 'automation', f));
const SC = A('shot-csv.js'), M = A('metrics.js'), RP = A('round-patterns.js'), RB = A('raw-report-builder.js'), BC = A('bag-clubs.js'), SR = A('summary-rules.js');
const [csv, start, bagFile, behind, csFile, courseId] = process.argv.slice(2);
const bag = bagFile && bagFile !== '-' ? JSON.parse(fs.readFileSync(bagFile, 'utf8')) : null;
const H = SC.parse(fs.readFileSync(csv, 'utf8')).holes; if (bag) H._bag = BC.apply(H, bag.bag);
let field = null;
if (csFile) { const cs = JSON.parse(fs.readFileSync(csFile, 'utf8')).data; const c = cs.courses.find((x) => x.courseId === courseId) || cs.courses[0];
  field = { course: c.courseName, par: c.par, avg: c.totals.find((t) => t.rowType === 'TOTAL').scoringAverage };
  for (const h of H) { const fh = c.holes.find((x) => x.holeNumber === h.hole); if (fh && fh.par === h.par) h.vfld = String(Math.round((fh.scoringAverage - h.score) * 1000) / 1000); } }
const par = H.reduce((a, h) => a + h.par, 0), score = H.reduce((a, h) => a + h.score, 0);
const sm = M.summary(H);
const p = RP.patterns(H, { startHole: +start || 1 });
p.response = M.clutchFactorResponse(H, { order: p.order });
p.closing = M.clutchFactorClosing(H, { behind: +behind || 0, order: p.order });
const P = SR.page([{ n: 1, holes: H, source: 'files', order: p.order }], { units: 'yd', wedgeMaxYd: bag ? bag.wedgeMaxYd : null });
const ai = { decisions: Object.fromEntries(Array.from({ length: 18 }, (_, i) => [String(i + 1), 'x'])), footnote: 'x' };
const rd = RB.buildRawReportData({ player: 'Leader', event: 'R1', par, round: { score, toPar: String(score - par), note: '' }, putts: sm.putts.value,
  birdies: sm.counts.birdies, holes: H, plan: null, facets: null, summary: sm, patterns: p, wedgeMaxYd: bag ? bag.wedgeMaxYd : null,
  totals: { fw: sm.fairways.display, par, yards: H.reduce((a, h) => a + (h.yards || 0), 0) || '', gir: sm.gir.display, putts: sm.putts.value, flags: '' },
  footnote: 'x', identity: 'RC Greenlight · Raw', decisionGained: null, inBand: null, bandsFrom: null, ai, bag: bag ? bag.bag : null });
console.log(JSON.stringify({ field, vsField: field ? Math.round((field.avg - score) * 1000) / 1000 : null, holesVsField: H.map((h) => [h.hole, h.par, h.score, h.vfld]), par, score, fairways: sm.fairways.display, gir: sm.gir.display, putts: sm.putts.value, counts: sm.counts,
  topBottom: rd.topBottom, rawRules: rd.rules && rd.rules.map((r) => [r.n, r.state, r.detail]), clutch: rd.clutch, page2: P }, null, 1));
