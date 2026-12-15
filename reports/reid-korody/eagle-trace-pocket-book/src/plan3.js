/* PROTOTYPE — the course-first game plan: the course (our own measures from OpenStreetMap) + the player's data
 * (his shots) + the house rules decide every hole. Not the website builder. Usage: node plan.js <course.json> <player.json>
 * Rules applied, in the order of work:
 *   NN1 Lay back and you hit the fairway — a lay-back club is only offered when it finds more fairways than the driver.
 *   NN3 Never leave 40–74 yards — a tee club that leaves 40–74 is out.
 *   NN4 Carry by 15, or lay back by 15 — a landing between (reach − 15) and (carry + 15) of a hazard in play is out.
 *       Measured with the club's TOTAL (his file has no carry): a "carried" hazard is marked "on totals".
 *   Band-match — the leave's greens % from his own ladder decides between clean options; ties go to the shorter leave.
 *   Par 5 go — automation/par5-go.js (both tests = the go is the plan); the lay-up targets his 101–120 band. */
const P5 = require('/home/user/rc-greenlight/automation/par5-go.js');
const course = require(process.argv[2]), me = require(process.argv[3]);
const band = (y) => me.bands.find(b => y >= b.lo && y <= b.hi);
const gir = (y) => { const b = band(y); return b && b.gir != null ? b.gir : null; };
/* the decision reads the monotone view (a longer leave never outranks a shorter one: owner option b, 2026-07-22);
   the printed % stays his raw band, as the builder does */
const mono = (() => { let run = Infinity; return me.bands.slice().sort((a, b) => a.lo - b.lo).map(b => { run = Math.min(run, b.gir); return Object.assign({}, b, { gir: run }); }); })();
const mgir = (y) => { const b = mono.find(x => y >= x.lo && y <= x.hi); return b ? b.gir : null; };
const dead = (y) => y >= 40 && y <= 74;
const deck = P5.deckClub({ clubs: me.clubs.filter(c => c.deck !== false).map(c => ({ name: c.name, total: c.total })) });

/* NN4 with CARRY where the player gave one (owner 2026-12-15, for testing: Driver 290, 2W 275, 5W 260 carry):
   clean = the ball finishes 15+ short of the hazard (total ≤ reach − 15) OR it carries 15+ past it (carry ≥ hazard carry + 15).
   No carry on file: the total stands in, marked "on totals". */
function nn4(h, T, C) {
  const flirt = [], carried = [], c = C || T;
  for (const z of h.hazards) {
    if (T <= z.reach - 15) continue;
    if (c >= z.carry + 15) { if (z.side === 'C') carried.push(z); continue; }
    flirt.push(z);
  }
  return { flirt, carried, onTotals: !C };
}
const zs = (z) => `${z.side === 'C' ? 'across' : z.side} ${z.kind} ${z.reach}–${z.carry}`;
function teeOptions(h, n, par) {
  return me.clubs.filter(c => c.tee).map(c => {
    const T = (me.perHole[n] && me.perHole[n][c.name]) || c.total;
    const leave = Math.max(0, h.yards - T);
    const m = nn4(h, T, c.carry);
    return { club: c.name, T, src: (me.perHole[n] && me.perHole[n][c.name]) ? 'his plan, this hole' : c.src, fw: c.fw, leave,
      gir: par === 4 ? gir(leave) : null, dead: par === 4 && dead(leave), flirt: m.flirt, carried: m.carried, onTotals: m.onTotals, carry: c.carry };
  });
}
const out = [];
for (const [n, h] of Object.entries(course.holes)) {
  const r = { n: +n, par: h.par, yards: h.yards, why: [] };
  if (h.par === 3) {
    const irons = me.clubs.filter(c => !c.tee).sort((a, b) => a.total - b.total);
    const c = irons.slice().sort((a, b) => Math.abs(a.total - h.yards) - Math.abs(b.total - h.yards))[0];
    r.play = `${c.name} (${c.total})`; r.gir = gir(h.yards);
    const g = h.hazards.filter(z => z.carry >= h.yards - 30);
    r.why.push(`${r.gir}% greens from ${band(h.yards).band}`);
    if (g.length) r.why.push('around the green: ' + g.map(zs).join(', ') + ' — miss to the open side');
    out.push(r); continue;
  }
  const opts = teeOptions(h, n, h.par);
  const drv = opts.find(o => /^Driver/.test(o.club));
  // NN1: a lay-back club must find more fairways than the driver to be offered as a lay-back
  const ok = opts.filter(o => !o.dead && !o.flirt.length && o.leave > 0 && (o === drv || o.fw > drv.fw));
  if (h.par === 4) {
    const pick = ok.sort((a, b) => (mgir(b.leave) - mgir(a.leave)) || (a.leave - b.leave))[0];
    if (pick) {
      r.play = `${pick.club} → ${pick.leave}`; r.gir = pick.gir; r.tee = pick;
      r.why.push(`${pick.gir}% greens from ${band(pick.leave).band}`);
      if (pick !== drv) r.why.push(`Driver ${drv.dead ? 'leaves ' + drv.leave + ' (dead zone)' : drv.flirt.length ? 'flirts with the ' + drv.flirt.map(zs).join(', ') : 'is not better'}; ${pick.club} finds ${pick.fw}% fairways vs ${drv.fw}%`);
      if (pick.carried.length) r.why.push(`carries ${pick.carried.map(zs).join(', ')} by 15` + (pick.onTotals ? ' on total yards — no carry on file' : ` (carry ${pick.carry})`));
      const alt = ok.filter(o => o !== pick).sort((a, b) => (mgir(b.leave) - mgir(a.leave)) || (a.leave - b.leave))[0];
      if (alt) r.alt = `${alt.club} → ${alt.leave} (${alt.gir}%)`;
    } else if ((() => { const irons = me.clubs.filter(c => !c.tee && c.total < drv.T && !me.clubs.some(t => t.tee && t.name === c.name.replace(' Iron', 'i'))).map(c => { const T = c.total, leave = h.yards - T, m = nn4(h, T, null);
        return { club: c.name, T, src: c.src, fw: null, leave, gir: gir(leave), dead: dead(leave), flirt: m.flirt, carried: m.carried, onTotals: true }; })
        .filter(o => !o.dead && !o.flirt.length && o.leave > 0).sort((a, b) => (mgir(b.leave) - mgir(a.leave)) || (a.leave - b.leave));
      if (!irons.length) return false; const pick = irons[0];
      r.play = `${pick.club} → ${pick.leave}`; r.gir = pick.gir; r.tee = pick; r.ironTee = true;
      r.why.push(`${pick.gir}% greens from ${band(pick.leave).band}`);
      r.why.push('no wood is clean: ' + opts.filter(o => o.flirt.length).map(o => `${o.club} flirts with the ${o.flirt.map(zs).join(', ')}`).join('; '));
      const best = opts.filter(o => !o.dead && o.leave > 0).sort((a, b) => (a.flirt.length - b.flirt.length) || (b.gir - a.gir))[0];
      r.alt = `${best.club} → ${best.leave} (${best.gir}%) — flirts, coach call`;
      return true; })()) {
    } else {
      const best = opts.filter(o => !o.dead && o.leave > 0).sort((a, b) => (a.flirt.length - b.flirt.length) || (b.gir - a.gir))[0];
      r.play = `${best.club} → ${best.leave}`; r.gir = best.gir; r.flag = 'no tee club is clean: ' + best.flirt.map(zs).join(', ');
      r.why.push(`${best.gir}% greens from ${band(best.leave).band}`);
    }
  } else {     // par 5
    const tee = ok.sort((a, b) => b.T - a.T)[0] || opts.sort((a, b) => a.flirt.length - b.flirt.length)[0];
    const goLeave = h.yards - tee.T, goGir = gir(goLeave);
    const a = P5.assess({ goLeave, goGir, reachable: deck && goLeave <= deck.yards, deck, units: 'yd' });
    // the lay-up: his 101–120 band, the first clean spot from 110 outward, else 75–100
    let lay = null;
    for (const L of [110, 105, 115, 101, 120, 100, 95, 90, 85, 80, 75]) {
      if (!nn4(h, h.yards - L, null).flirt.length) { lay = L; break; }
    }
    r.tee = tee; r.goLeave = goLeave; r.goGir = goGir; r.lay = lay;
    const layTxt = lay ? `lay up to ${lay} (${gir(lay)}%)` : 'no clean lay-up spot — coach call';
    r.play = a.plan ? `${tee.club} → go from ${goLeave}` : `${tee.club} → ${layTxt}`;
    r.gir = a.plan ? goGir : (lay ? gir(lay) : null);
    r.alt = a.plan ? layTxt : (a.viable ? `go from ${goLeave} (${goGir}%) — his call` : `go from ${goLeave}: ${goGir == null ? 'no band' : goGir + '%'}, not a legitimate go`);
    if (band(goLeave) && /220/.test(band(goLeave).band)) r.why.push('the go % is his 220+ band: 2 of 4, a reading');
    r.why.push(a.plan ? 'the go clears both tests: ' + P5.why(a, goGir) : a.viable ? 'the go clears one test (' + P5.why(a, goGir) + '), so the lay-up leads' : 'the go clears neither test');
    if (tee.flirt.length) r.flag = 'tee shot flirts with ' + tee.flirt.map(zs).join(', ');
    if (tee.carried.length) r.why.push(`tee shot carries ${tee.carried.map(zs).join(', ')} by 15` + (tee.onTotals ? ' on total yards — no carry on file' : ` (carry ${tee.carry})`));
  }
  if (r.tee && r.tee.src && !/shots/.test(r.tee.src)) r.why.push(`${r.tee.club} ${r.tee.T} from ${r.tee.src}`);
  out.push(r);
}
console.log(JSON.stringify({ deck, holes: out }, null, 1));
