# How we pull tour data — the one-page runbook (2026-12-15)

Owner 2026-12-15: "As long as we can pull our shots for now, we are good. So save everything we are doing."
Everything here is in house (Parse.bot goes offline 15 Jan 2027 and is no longer used). The data is private and
internal only; the owner is arranging the licence. Every pull is saved to `data/` and pushed THE SAME DAY.

## PGA TOUR (and Q-School, Korn Ferry where the site tracks it) — `pgatour/inhouse/`
1. `python3 -I pgatour/inhouse/pull.py <dir> <tournament id e.g. R2026088> <rounds e.g. 1,2,3,4> [ids | top=N]`
   → leaderboard, course stats (the field) per round, every shot of each player-round, in the folder layout
   the recipes read. Whole field (~650 rounds) ≈ 12 s.
2. `node pgatour/qschool-2026/conv.js <dir> <id> <R> <out.csv>` → the shot file; it REFUSES unless every hole = the card.
3. Build the Raw (the gold standard): `pgatour/qschool-2026/raw.js` + its README "THE FORMAT".
4. Tar the pull into `data/<event>/`, add a line to `data/README.md`, commit, push.
- Other data (schedule, tee times, scorecards, stats): `python3 -I pgatour/inhouse/capture.py <function> key=value`.
- Health check after any change: `cd pgatour/inhouse && python3 -I check_qschool.py <extracted Parse reference pull>`
  → DIFFERENCES: 0, and with `PLANT=1` → 4. Quick: `python3 -I smoke.py` (every function once).
- If it stops answering: the public key may have changed — read `"apiKey":"…"` from https://www.pgatour.com/leaderboard
  into `gql.py`; if a query errors, re-run `introspect.py` to see the field names now.

## DP World Tour shots — `europeantour/`
- One player: `python3 europeantour/auto_capture.py --url <leaderboard URL ?round=N> --player <Surname> --rounds 1,2`
  (~2.5 min a round). It ends with the CARD CHECK: exit 2 "CHECK FAILED" = a hole missing or differing from the site's
  card → re-capture (`--holes 7,8`) or stop and ask the owner. Never report on a failed check.
- Whole field: `python3 europeantour/field_capture.py --event <slug> --event-id <tracker id> --teams 1-<field size> --rounds 1-4 --workers 4 --out <dir>`
  then copy `europeantour/*.py` into <dir> and run `python3 build_shots.py` there (it reads the `captured/` beside itself).
- Leaderboard + a player's scorecard (no browser): `europeantour/fetch_event.py` (the tour site's own JSON API).
- Health check: `python3 europeantour/check_capture.py` (offline) · `--live` (re-captures Abu Dhabi R4) · `PLANT=1` → red.
- Needs Python Playwright (`pip install -r europeantour/requirements.txt`); a cloud session uses its preinstalled Chromium.
- No shot tracker that week (e.g. Mauritius) = card-only reports.

## Methods looked at and NOT taken (2026-12-15)
- DP World without a browser: the tracker's live feed is a websocket whose subscription requests are not readable
  text (only the connection hello is), so a direct client would mean reverse-engineering a private protocol. The
  browser capture gets the same data, checks itself against the card, and takes ~2.5 min a round: kept.
- PGA TOUR: the site's own data service IS the direct method (no browser); nothing faster to set up.
- The better method long term is a LICENSED feed (the owner's licence work). When it arrives, point pull.py / the
  capture at it and keep the same output shapes so every recipe runs unchanged.

## Retired (for the record)
- Parse.bot: every contract we used is in `pgatour/inhouse/parse-contracts/README.md` (PGA TOUR's in `pgatour/IN-HOUSE.md`).
- LIV: closed (owner 2026-11-19). The Open: rebuild from its own page feeds with `europeantour/capture_api.py` in Open week.
