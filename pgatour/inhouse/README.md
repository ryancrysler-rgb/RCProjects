# PGA TOUR pull, in house (replaces Parse.bot, which goes offline 15 Jan 2027)

Owner 2026-12-14: "We need to figure out a way to copy everything we do with Parse bot and save to our method to keep it in House."
"Figure out a way and I'll work on license to use data." Data stays private, internal use only, until the licence is settled.

Source: pgatour.com's own site data service (`gql.py`: POST https://orchestrator.pgatour.com/graphql, header x-api-key =
the public key printed in pgatour.com pages, x-pgat-platform: web). If the site changes the key, read it again from
https://www.pgatour.com/leaderboard (`"apiKey":"…"`).

## Files
- `capture.py` — one function per Parse endpoint, returning Parse's OWN output shape ({"status":"success","data":…}):
  get_leaderboard_compact · get_course_stats · get_player_shots_compact · get_player_shots · get_player_scorecard ·
  get_tournament_leaderboard · get_tournament_details · get_schedule · get_stat_categories · get_stat_leaderboard ·
  get_player_stats · get_tee_times (new: Parse never had tee times). CLI: `python3 -I capture.py <fn> key=value …`
- `pull.py` — a tournament pull in the Parse pull folder layout: `python3 -I pull.py <dir> R2026088 1,2,3,4 [ids|top=N]`
  (players default to the leader(s) through the last round given, every co-leader on a tie). Then qschool-2026's
  `node conv.js <dir> <id> <R> <csv>` etc. run unchanged.
- `check_qschool.py` — the proof: compares capture.py with the saved Parse pulls of the Q-School final stage
  (data/qschool-2026/final-card-earners-*.tgz). `PLANT=1` plants an error (must print DIFFERENCES: 4).
- `smoke.py` — calls every endpoint once. `introspect.py`, `unions.py`, `schema-slice.json`, `unions.json` — the service's
  query list and field types (re-run when a query starts failing).

## Proof (2026-12-14)
- Shots: all 20 card-earner rounds IDENTICAL to Parse, field for field.
- Course stats: every hole and OUT/IN/TOTAL row, R1–R4, both courses, IDENTICAL (see the note below).
- Leaderboard: 161 players IDENTICAL, winner the same.
- End to end: pull.py → conv.js → 51696-r4.csv byte-identical to the shot file behind the sent R4 report
  (reports/qschool-2026/r4/raw/51696-r4.csv).
- Control: PLANT=1 → DIFFERENCES: 4.

## One thing to know: triple bogey or worse
The site's per-round hole stats count doubles only, with no triple-or-worse count. capture.py does what Parse did:
the course's field that round = the most scores counted on any of its holes; triple or worse = field − counted.
Matches Parse on all 144 holes tested. Hole AVERAGES (what grading reads) come straight from the site.
