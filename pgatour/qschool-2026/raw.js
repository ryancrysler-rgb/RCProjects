/* Q-School leader Raw: the WEBSITE BUILDER'S OWN Raw one-pager + page 2 (raw-report.template.html, raw-report-builder.js,
 * summary-rules.page, data-slot.js fill) from the leader's graded shots. The prose the website's model writes (decisions for the
 * top 3 / bottom 3, SWOT, key shots) comes from ai-<id>-r<R>.json, written by hand from the counted data; no read on file -> felt empty.
 * Usage: node raw.js <W> <round> <playerId> <courseId> <startHole> <out.html> [--dry]  (dry prints the data the prose must cite) */
'use strict';
const fs = require('fs'), path = require('path'); const ROOT = '/home/user/rc-greenlight'; const A = (f) => require(path.join(ROOT, 'automation', f));
const SC = A('shot-csv.js'), M = A('metrics.js'), RP = A('round-patterns.js'), RB = A('raw-report-builder.js'), BC = A('bag-clubs.js'), SR = A('summary-rules.js'), DS = A('data-slot.js');
const [W, R, pid, courseId, start, out, dry] = process.argv.slice(2);
const bag = JSON.parse(fs.readFileSync(__dirname + '/bag-tour-average.json', 'utf8'));
const H = SC.parse(fs.readFileSync(`${W}/${pid}-r${R}.csv`, 'utf8')).holes; H._bag = BC.apply(H, bag.bag);
const cs = JSON.parse(fs.readFileSync(`${W}/pull/cs${R}.json`, 'utf8')).data; const c = cs.courses.find((x) => x.courseId === courseId);
const lbf = fs.readdirSync(W + '/pull').filter((f) => /^leaderboard-/.test(f)).sort().pop();
const lp = JSON.parse(fs.readFileSync(W + '/pull/' + lbf, 'utf8')).data.players.find((p) => p.id === pid);
for (const h of H) { const fh = c.holes.find((x) => x.holeNumber === h.hole); if (!fh || fh.par !== h.par) throw new Error('par H' + h.hole);
  const fp = Math.round((fh.scoringAverage - fh.par) * 100) / 100; h.field = (fp > 0 ? '+' : '') + fp.toFixed(2);
  const v = Math.round((fp - (h.score - h.par)) * 100) / 100; h.vfld = v === 0 ? 'E' : (v > 0 ? '+' : '') + v.toFixed(2); }
const par = H.reduce((a, h) => a + h.par, 0), score = H.reduce((a, h) => a + h.score, 0);
const sm = M.summary(H); const p = RP.patterns(H, { startHole: +start });
p.response = M.clutchFactorResponse(H, { order: p.order }); p.closing = M.clutchFactorClosing(H, { behind: 0, order: p.order });
const aiFile = `${W}/ai-${pid}-r${R}.json`; const ai = fs.existsSync(aiFile) ? JSON.parse(fs.readFileSync(aiFile, 'utf8')) : {}; if (dry && !ai.decisions) ai.decisions = Object.fromEntries(Array.from({ length: 18 }, (_, i) => [String(i + 1), 'x']));
const tpS = (x) => x === 0 ? 'E' : (x > 0 ? '+' + x : String(x));
const rd = RB.buildRawReportData({ player: lp.displayName, event: `Q-School · ${c.courseName} · R${R}`, par, yards: c.yardage,
  round: { score, toPar: tpS(score - par), note: '' }, putts: sm.putts.value, birdies: sm.counts.birdies, holes: H, plan: null, facets: null, summary: sm, patterns: p,
  wedgeMaxYd: bag.wedgeMaxYd, totals: { fw: sm.fairways.display, par, yards: H.reduce((a, h) => a + (h.yards || 0), 0) || '', gir: sm.gir.display, putts: sm.putts.value, flags: '' },
  footnote: 'Clubs: no stock yardages found for this player, so every club is read from the tour-average bag (TrackMan PGA TOUR carries), an ESTIMATE · field = every player on ' + c.courseName + ' this round (the tour’s hole averages)',
  identity: 'RC Greenlight · Raw', decisionGained: null, inBand: null, bandsFrom: 0, ai, bag: bag.bag });
rd.roundNumber = +R;
rd.rulesPage = SR.page([{ n: +R, holes: H, source: 'files', order: p.order }], { units: 'yd', wedgeMaxYd: bag.wedgeMaxYd });
if (dry) { console.log(JSON.stringify({ topBottom: rd.topBottom, swotShape: rd.swot, felt: rd.felt, clutch: rd.clutch, keys: Object.keys(rd),
  holes: H.map((h) => [h.hole, h.par, h.yards, h.score, h.vfld, (h.shots || []).map((s) => [s.club, s.startLie, s.startDist || s.startYd, s.endLie, s.proxFt || s.proximity].join(':')).join(' | ')]) }, null, 1)); process.exit(0); }
const tpl = fs.readFileSync(ROOT + '/automation/raw-report.template.html', 'utf8');
fs.writeFileSync(out, DS.fill(tpl, rd, 'raw'));
console.log('built', out, lp.displayName, score, rd.rulesPage.version);
