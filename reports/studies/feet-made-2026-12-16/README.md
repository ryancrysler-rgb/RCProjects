# Feet made vs feet missed (owner 2026-12-16, name to come: a Clutch Factor putting stat)
Putt = a stroke from the green (fringe is not a putt). Putt length = distance remaining before it.
Ratio = feet of putts holed / (feet holed + feet missed). First putt split: after a green in regulation;
after a chip/pitch/bunker shot from inside 40 yd that missed regulation; other.
Data: RCProjects data/pga-2026 + pga-2026-winners-field (3,065 made-cut rounds, 2 zero-putt rounds dropped in the quartile cut),
data/qschool-2026 full-field-inhouse (644 rounds). Run: python3 count.py tour.json <dirs>; python3 sum.py tour.json. results.txt = output.

## Our players (2026-12-16, owner "Count our players")
players.py reads RCProjects data/players-2026 house shot tables (Cameron Smith 40 rounds, metres for distances, putts in feet; Laurie Canter 38 of 39 — one round has a putt with no length; Dustin Johnson 12) and the graded shot tables on sent reports (report_inputs kind 'shots': Carson Klawonn 6, Reid Korody 2, Alanna Tee 2). players.json = every putt.
