/* PROTOTYPE — the course-first game plan: the course (our own measures from OpenStreetMap) + the player's data
 * (his shots) + the house rules decide every hole. Not the website builder. Usage: node plan.js <course.json> <player.json>
 * Rules applied, in the order of work:
 *   NN1 Lay back and you hit the fairway — a lay-back club is only offered when it finds more fairways than the driver.
 *   NN3 Never leave 40–74 yards — a tee club that leaves 40–74 is out.
 *   NN4 Carry by 15, or lay back by 15 — a landing between (reach − 15) and (carry + 15) of a hazard in play is out.
 *       Measured with the club's TOTAL (his file has no carry): a "carried" hazard is marked "on totals".
 *   Band-match — the leave's greens % from his own ladder decides between clean options; ties go to the shorter leave.
 *   Par 5 go — automation/par5-go.js (both tests = the go is the plan); the lay-up targets his 101–120 band. */
/* plan(course, player, fields, P5) — one function for node and the browser test page (Elite Gameplan Generator). */
(function (root) {
function plan(course, player, fields, P5, resolve) {
  const me = JSON.parse(JSON.stringify(player));
  const DIST = resolve(me.clubs, fields); me.clubs = DIST.clubs;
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
    const irons = me.clubs.filter(c => !c.tee || /i$|Iron/.test(c.name)).sort((a, b) => a.total - b.total);
    const c = irons.find(x => x.total >= h.yards - 3) || irons[irons.length - 1];
    r.play = `${c.name} (${c.total})`; r.gir = gir(h.yards);
    const g = h.hazards.filter(z => z.carry >= h.yards - 30);
    r.why.push(`${r.gir}% greens from ${band(h.yards).band}`);
    if (g.length) r.why.push('around the green: ' + g.map(zs).join(', ') + ' — miss to the open side');
    out.push(r); continue;
  }
  const opts = teeOptions(h, n, h.par);
  const drv = opts.find(o => /^Driver/.test(o.club));
  // NN1: a lay-back club must find more fairways than the driver to be offered as a lay-back
  /* owner 2026-12-15 ("if there is a hazard like water off the tee, we need to layback and the builder can suggest that"):
     a club with no fairway record (a typed 3W / Hybrid) is offered only when the driver is out (dead zone or a hazard
     in play), marked "fairways not on file"; while the driver is clean it never replaces it (NN1 needs its fairways). */
  const drvOut = drv && (drv.dead || drv.flirt.length > 0);
  const ok = opts.filter(o => !o.dead && !o.flirt.length && o.leave > 0 && (o === drv || o.fw > drv.fw || (o.fw == null && drvOut)));
  if (h.par === 4) {
    const pick = ok.sort((a, b) => (mgir(b.leave) - mgir(a.leave)) || (a.leave - b.leave) || ((b.fw == null ? -1 : b.fw) - (a.fw == null ? -1 : a.fw)))[0];
    if (pick) {
      r.play = `${pick.club} → ${pick.leave}`; r.gir = pick.gir; r.tee = pick;
      r.why.push(`${pick.gir}% greens from ${band(pick.leave).band}`);
      if (pick !== drv) /* worded as avoidance (2026-12-16): the website's dead-zone gate (raw-facts prescribesDeadZone) reads "leaves 51 (dead zone)" as a prescription */
      r.why.push(`${drv.dead ? 'avoids the dead zone (Driver would leave ' + drv.leave + ')' : drv.flirt.length ? 'Driver flirts with the ' + drv.flirt.map(zs).join(', ') : 'Driver is not better'}; ${pick.club} ` + (pick.fw == null ? 'lays back short of it (fairways not on file)' : `finds ${pick.fw}% fairways vs ${drv.fw}%`));
      if (pick.carried.length) r.why.push(`carries ${pick.carried.map(zs).join(', ')} by 15` + (pick.onTotals ? ' on total yards — no carry on file' : ` (carry ${pick.carry})`));
      const alt = ok.filter(o => o !== pick).sort((a, b) => (mgir(b.leave) - mgir(a.leave)) || (a.leave - b.leave) || ((b.fw == null ? -1 : b.fw) - (a.fw == null ? -1 : a.fw)))[0];
      if (alt) r.alt = `${alt.club} → ${alt.leave} (${alt.gir}%)` + (alt.fw == null && alt !== drv ? ', fairways not on file' : '');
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
  return { deck, holes: out, distances: DIST.log };
}
if (typeof module !== 'undefined') module.exports = { plan }; else root.EGG_plan = plan;
})(this);
