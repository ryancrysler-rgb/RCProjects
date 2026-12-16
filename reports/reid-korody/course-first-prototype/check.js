/* ELITE GAMEPLAN GENERATOR — the quality check (owner 2026-12-16: "apply the new prototyping rules to our elite gameplan
 * generator", after "Make all those ideas permanent. Initiate the quality control checks right now.").
 * THE REPLAY: every course the generator can plan (the 12 in the course store + Eagle Trace) × the player on file, with no
 * fields and with typed distances (long, short, a hybrid lay-back), run through the SAME plan-core.js the test page inlines.
 * Every plan must hold, on every hole:
 *   A  a play is printed (no crash, no empty hole)
 *   B  no planned leave is in 40–74 yd (non-negotiable 3): a par-4 tee leave, a par-5 lay-up
 *   C  no planned tee shot flirts with a hazard unless the hole is FLAGGED for the coach (non-negotiable 4)
 *   D  no printed sentence prescribes the dead zone (the website's own gate, raw-facts.js prescribesDeadZone, Rev 436)
 *   E  a lay-back club with a fairway record finds more fairways than the driver (non-negotiable 1)
 *   F  no fields = the saved plan (et-plan.json, fo-plan.json): the generator has not drifted
 * PLANT=1 plants a defect (the dead-zone test switched off) and the check must go red: the control.
 * Usage: node check.js            → prints every finding, exit 1 on any */
const fs = require('fs'), path = require('path');
const HERE = __dirname, STORE = path.join(HERE, '../../../data/course-store-2026-12-15/courses');
const P5 = require('/home/user/rc-greenlight/automation/par5-go.js');
const RF = require('/home/user/rc-greenlight/automation/raw-facts.js');
const { resolve } = require('./distances.js');
let src = fs.readFileSync(path.join(HERE, 'plan-core.js'), 'utf8');
if (process.env.PLANT) src = src.replace('const dead = (y) => y >= 40 && y <= 74;', 'const dead = (y) => false;');
const m = { exports: {} }; new Function('module', 'exports', src)(m, m.exports);
const { plan } = m.exports;

const player = require('./reid.json');
const courses = [['eagle-trace (scorecard)', require('./et.json')], ['forest-oaks (scorecard)', require('./fo.json')]]
  .concat(fs.readdirSync(STORE).filter(f => f.endsWith('.json')).sort().map(f => [f.replace('.json', ''), require(path.join(STORE, f))]));
const FIELDS = {
  'no fields': null,
  'long (Driver 320, 3W 290)': { driver: 320, threeWood: 290 },
  'short (Driver 250, 3W 230, Hybrid 205)': { driver: 250, threeWood: 230, layback: { club: 'Hybrid', total: 205 } },
  'owner test (Driver 300, Hybrid 235)': { driver: 300, layback: { club: 'Hybrid', total: 235 } },
};
const dead = (y) => y != null && y >= 40 && y <= 74;
const out = []; let plans = 0, holes = 0;
const bad = (c, f, h, code, msg) => out.push(`${code}  ${c} · ${f} · H${h}: ${msg}`);

for (const [cname, course] of courses) for (const [fname, fields] of Object.entries(FIELDS)) {
  let r;
  try { r = plan(course, player, fields, P5, resolve); } catch (e) { out.push(`A  ${cname} · ${fname}: the planner threw: ${e.message}`); continue; }
  plans++;
  for (const h of r.holes) {
    holes++;
    if (!h.play) { bad(cname, fname, h.n, 'A', 'no play printed'); continue; }
    if (h.par === 4 && h.tee && dead(h.tee.leave)) bad(cname, fname, h.n, 'B', `tee leave ${h.tee.leave} is in 40–74 (${h.play})`);
    if (h.par === 5 && !/go from/.test(h.play) && dead(h.lay)) bad(cname, fname, h.n, 'B', `lay-up to ${h.lay} is in 40–74`);
    if (h.tee && h.tee.flirt && h.tee.flirt.length && !h.flag) bad(cname, fname, h.n, 'C', `${h.tee.club} flirts with a hazard and the hole is not flagged`);
    for (const t of [h.play, h.alt].concat(h.why || [])) {
      const d = t && RF.prescribesDeadZone(String(t));
      if (d) bad(cname, fname, h.n, 'D', `"${t}" prescribes ${d}`);
    }
    if (h.par === 4 && h.tee && !/^Driver/.test(h.tee.club) && h.tee.fw != null) {
      const drv = (r.holes && player.clubs.find(c => /^Driver/.test(c.name))) || {};
      if (drv.fw != null && !(h.tee.fw > drv.fw)) bad(cname, fname, h.n, 'E', `${h.tee.club} (${h.tee.fw}% fairways) is not better than the Driver (${drv.fw}%)`);
    }
  }
  const base = { 'eagle-trace (scorecard)': 'et-plan.json', 'forest-oaks (scorecard)': 'fo-plan.json' }[cname];
  if (!fields && base) {
    const saved = require('./' + base).holes;
    for (const h of r.holes) {
      const s = saved.find(x => x.n === h.n);
      if (!s || s.play !== h.play) bad(cname, fname, h.n, 'F', `plays "${h.play}", saved plan "${s && s.play}"`);
    }
  }
}
console.log(`Elite Gameplan Generator check${process.env.PLANT ? ' (PLANT: dead-zone test switched off)' : ''}: ${courses.length} courses × ${Object.keys(FIELDS).length} field sets = ${plans} plans, ${holes} holes`);
console.log(out.length ? out.join('\n') : 'every plan holds: A play · B no 40–74 leave · C no unflagged flirt · D no dead-zone sentence · E lay-backs find more fairways · F no drift');
process.exit(out.length ? 1 : 0);
