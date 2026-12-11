/* RSM Classic 2026 (R2026493): a pgatour.com get_player_shots_compact file -> our shot-by-shot CSV, the same conversion as the
 * Austin winner (scratchpad tour-2026-11/pga/ramey/conv.js, convert2 rules): surface lies, PENALTY = a stroke, DROP is not;
 * every hole's strokes = its score; the round = the card (leaderboard rounds[]). Par per hole comes from the file itself
 * (two courses in rounds 1-2: Seaside par 70, Plantation par 72).
 * Usage: node conv.js <pull dir> <playerId> <round> <out.csv>     (refuses, exit 1, on any mismatch) */
'use strict';
const fs = require('fs'); const E = '/home/user/rc-greenlight/automation/';
const PGA = require(E + 'pgatour-adapter.js'), LIV = require(E + 'liv-adapter.js');
const [dir, pid, rnd, outCsv] = process.argv.slice(2);
function surface(name, code) { const n = String(name || ''), c = String(code || '').toUpperCase();
  if (c === 'OTB' || /^tee box$/i.test(n)) return 'Tee'; if (/bunker/i.test(n)) return 'Bunker'; if (/fairway/i.test(n)) return 'Fairway';
  if (/green/i.test(n)) return 'Green'; if (/rough/i.test(n)) return 'Rough'; if (!n && !c) return ''; return 'Other'; }
const fmt = (yd, onGreen) => (yd == null ? '' : onGreen ? (Math.round(yd * 3 * 10) / 10) + ' ft' : (Math.round(yd * 10) / 10) + ' yds');
const COLS = ['Hole','Par','Score','Shot','Category','Club','Start Lie','End Lie','Start Distance','Putt Distance','Shot Distance','Proximity','Penalty','Hole Yardage'];
const raw = JSON.parse(fs.readFileSync(dir + '/raw/' + pid + '-' + rnd + '.json', 'utf8')).data;
const lbf = fs.readdirSync(dir).filter((f) => /^leaderboard-/.test(f)).sort().pop();
const lb = JSON.parse(fs.readFileSync(dir + '/' + lbf, 'utf8')).data.players.find((p) => p.id === pid);
const card = lb ? +lb.rounds[rnd - 1] : NaN;
const holes = raw.holes; const out = [COLS.join(',')], problems = []; let total = 0, par = 0;
for (const h of holes) {
  const score = +h.score, hp = +h.par; total += score; par += hp;
  let prevLie = 'Tee', prevRem = +h.yardage, n = 0;
  for (const s of h.strokes) {
    if (s.strokeType === 'DROP') { prevLie = surface(s.toLocation, s.toLocationCode) || prevLie; prevRem = PGA.toYards(s.distanceRemaining); continue; }
    n++;
    if (s.strokeType === 'PENALTY') { out.push([h.holeNumber, hp, score, n, 'Penalty', '', prevLie, 'Drop', '', '', '', '', 'yes', h.yardage + ' yds'].join(',')); continue; }
    const start = surface(s.fromLocation, s.fromLocationCode) || prevLie;
    const holed = !!s.finalStroke && !s.distanceRemaining;
    const end = holed ? 'In The Hole' : surface(s.toLocation, s.toLocationCode);
    const onGreen = start === 'Green';
    const startYd = n === 1 && start === 'Tee' ? +h.yardage : prevRem;
    const rem = holed ? 0 : PGA.toYards(s.distanceRemaining);
    const cat = LIV.categoryOf(start, n, hp, startYd);
    out.push([h.holeNumber, hp, score, n, cat, '', start, end || 'Other', fmt(startYd, onGreen), onGreen ? fmt(startYd, true) : '', fmt(PGA.toYards(s.distance), onGreen), holed ? '' : fmt(rem, end === 'Green'), 'no', h.yardage + ' yds'].join(','));
    prevLie = end || prevLie; prevRem = rem;
  }
  if (n !== score) problems.push('H' + h.holeNumber + ': ' + n + ' strokes, score ' + score);
}
if (holes.length !== 18) problems.push(holes.length + ' holes');
if (total !== card) problems.push('sum ' + total + ' card ' + card);
fs.writeFileSync(outCsv, out.join('\n') + '\n');
console.log((lb && lb.displayName) || pid, 'R' + rnd, 'start H' + holes[0].holeNumber, 'par', par, 'sum', total, 'card', card, 'problems', problems.length ? problems : 'none');
if (problems.length) process.exit(1);
