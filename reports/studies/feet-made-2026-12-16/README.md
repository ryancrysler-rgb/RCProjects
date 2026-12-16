# Feet made vs feet missed (owner 2026-12-16, name to come: a Clutch Factor putting stat)
Putt = a stroke from the green (fringe is not a putt). Putt length = distance remaining before it.
Ratio = feet of putts holed / (feet holed + feet missed). First putt split: after a green in regulation;
after a chip/pitch/bunker shot from inside 40 yd that missed regulation; other.
Data: RCProjects data/pga-2026 + pga-2026-winners-field (3,065 made-cut rounds, 2 zero-putt rounds dropped in the quartile cut),
data/qschool-2026 full-field-inhouse (644 rounds). Run: python3 count.py tour.json <dirs>; python3 sum.py tour.json. results.txt = output.
