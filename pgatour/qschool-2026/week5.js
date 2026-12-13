// Q-School final stage 2026 (R2026088): the five card earners' weeks on the 2027 House Rules (summary-rules.page over all four rounds),
// as the Albany winner's week (data/tour-pulls-2026/hero-2026-final.tgz week.js). Field = the tour's hole averages for the course the player
// played that round (Dye's Valley 922 or Sawgrass CC 927, matched by the shot file's own par on every hole; refuses if neither or both match).
// Holes in PLAYING ORDER (the shot file's order, e.g. starting on the 10th). Clubs: tour-average bag (ESTIMATE), so the club rules are not posted.
// Usage: node week5.js <W>   (reads <W>/<pid>-r<R>.csv from conv.js and <W>/pull/cs<R>.json; writes <W>/week-<pid>.json + <W>/week5.json)
'use strict';
const path = require('path'), fs = require('fs'); const A = (f) => require(path.join('/home/user/rc-greenlight/automation', f));
const SC = A('shot-csv.js'), SR = A('summary-rules.js'), BC = A('bag-clubs.js');
const W = process.argv[2]; const BAG = JSON.parse(fs.readFileSync(__dirname + '/bag-tour-average.json', 'utf8'));
const PIDS = ['51696', '50497', '65955', '63541', '51890'];
const out = {};
for (const pid of PIDS) {
  const rounds = [1, 2, 3, 4].map((n) => {
    const H = SC.parse(fs.readFileSync(`${W}/${pid}-r${n}.csv`, 'utf8')).holes;
    H._bag = BC.apply(H, BAG.bag);
    const raw = JSON.parse(fs.readFileSync(`${W}/pull/raw/${pid}-${n}.json`, 'utf8')).data;
    const order = raw.holes.map((h) => h.holeNumber);
    const cs = JSON.parse(fs.readFileSync(`${W}/pull/cs${n}.json`, 'utf8')); const d = cs.data && cs.data.courses ? cs.data : cs.data.data;
    const fits = d.courses.filter((c) => raw.holes.every((rh) => { const ch = c.holes.find((x) => x.holeNumber === rh.holeNumber); return ch && +ch.par === +rh.par; }));
    if (fits.length !== 1) throw new Error(pid + ' R' + n + ': ' + fits.length + ' courses match the shot file pars');
    const c = fits[0];
    for (const h of H) { const fh = c.holes.find((x) => x.holeNumber === h.hole); if (fh && +fh.par === h.par) h.vfld = String(Math.round((fh.scoringAverage - h.score) * 1000) / 1000); }
    return { n, holes: H, source: 'files', order, course: c.courseName, start: order[0] };
  });
  const P = SR.page(rounds, { units: 'yd', wedgeMaxYd: BAG.wedgeMaxYd });
  P._courses = rounds.map((r) => r.course + ' from the ' + r.start);
  fs.writeFileSync(`${W}/week-${pid}.json`, JSON.stringify(P, null, 1));
  out[pid] = P;
  console.log('=====', pid, P._courses.join(' · '));
  for (const g of P.groups) for (const r of g.rules) { console.log('##', r.key || '', r.name || r.label || ''); for (const row of r.rows || []) console.log('   ', row.label, '|', JSON.stringify(row.cells), '|', row.weekText || ''); }
}
fs.writeFileSync(`${W}/week5.json`, JSON.stringify(out, null, 1));
