# Feet made vs feet missed (owner 2026-12-16, name to come: a Clutch Factor putting stat)
Putt = a stroke from the green (fringe is not a putt). Putt length = distance remaining before it.
Ratio = feet of putts holed / (feet holed + feet missed). First putt split: after a green in regulation;
after a chip/pitch/bunker shot from inside 40 yd that missed regulation; other.
Data: RCProjects data/pga-2026 + pga-2026-winners-field (3,065 made-cut rounds, 2 zero-putt rounds dropped in the quartile cut),
data/qschool-2026 full-field-inhouse (644 rounds). Run: python3 count.py tour.json <dirs>; python3 sum.py tour.json. results.txt = output.

## Our players (2026-12-16, owner "Count our players")
players.py reads RCProjects data/players-2026 house shot tables (Cameron Smith 40 rounds, metres for distances, putts in feet; Laurie Canter 38 of 39 — one round has a putt with no length; Dustin Johnson 12) and the graded shot tables on sent reports (report_inputs kind 'shots': Carson Klawonn 6, Reid Korody 2, Alanna Tee 2). players.json = every putt.

## Second pass (owner "There should be a ton of shot by shot rounds … Reid mostly in builder")
clippd.py reads every Clippd shot file (builder report_inputs bodies + rc-greenlight uploads CSV/XLSX), de-duplicated by every shot distance.
Reid Korody 29 rounds (28 Clippd + Jonathan's Landing graded table; JL PDF text not a table), Carson Klawonn 11 (a Reid file uploaded on
his account dropped), Alanna Tee 8 tournament rounds (3 practice rounds left out). Cam/Laurie/Dustin unchanged: every 2026 shot file on
record is already in their season tables (Drive checked; Australian events and Mauritius are card-only). players-all.json + players-summary.json.
- Third pass: rc-greenlight uploads (the Claude Design uploads) add Alanna Tee's Keppel R1–R3 and AJGA Ninja R1–R2 (13 tournament rounds). clippd_shots-1784460732083.csv (72, H1 par 4 454) names no player: left out until the owner says whose it is. Dustin Johnson: no shot file beyond the 12 LIV feed rounds (research/dj-sotg-clippd.json is a 20-round Clippd aggregate, no rounds).
- Owner 2026-12-16: the unlabeled 72 (clippd_shots-1784460732083.csv) is counted as 'Unnamed player' (1 round).
- OWNER 2026-12-16: print the ratio like a batting average: .260 (three decimals, no leading zero, no %).
