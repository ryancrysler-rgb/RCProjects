/* ELITE GAMEPLAN GENERATOR — the player's distance fields (owner 2026-12-15: "Let's add fields for the player, Driver Total
 * Distance. 3W Total Distance. 5W or Hybrid total distance we can use for potential layback yardages. The player can override
 * these distances with what they put into the fields, or we can use their club data we have on file.")
 * fields = { driver: <yd>, threeWood: <yd>, layback: { club: '5W' | 'Hybrid', total: <yd> } } — every field optional, TOTAL yards.
 * A typed field beats the file; a blank field keeps the club on file. A file carry longer than a typed total is dropped
 * (the total stands in for NN4, marked "on totals"), never kept against the player's own number. */
const NUM = (v) => { const n = Math.round(+v); return Number.isFinite(n) && n >= 100 && n <= 400 ? n : null; };
function resolve(fileClubs, fields) {
  const f = fields || {}, clubs = fileClubs.map(c => Object.assign({}, c)), log = [];
  const set = (name, total, label) => {
    const t = NUM(total); if (t == null) { if (total != null && total !== '') log.push(`${label}: "${total}" is not a distance (100–400 yd), the file stands`); return; }
    let c = clubs.find(x => x.name === name);
    if (!c) { c = { name, tee: true, fw: null }; clubs.splice(1, 0, c); }
    const was = c.total;
    c.total = t; c.src = "player's field"; c.tee = true;
    if (c.carry && c.carry > t) { delete c.carry; delete c.totalNote; }
    log.push(`${label} ${t}` + (was != null ? ` (on file ${was})` : ' (not on file)'));
  };
  set('Driver', f.driver, 'Driver total');
  set('3W', f.threeWood, '3W total');
  if (f.layback && f.layback.total != null) {
    const club = /hyb/i.test(f.layback.club || '') ? 'Hybrid' : '5W';
    set(club, f.layback.total, club + ' total');
  }
  for (const c of clubs) if (c.tee && c.src !== "player's field" && /^(Driver|3W|5W|Hybrid)$/.test(c.name)) log.push(`${c.name} ${c.total} from the file (${c.src})`);
  return { clubs, log };
}
module.exports = { resolve, NUM };
