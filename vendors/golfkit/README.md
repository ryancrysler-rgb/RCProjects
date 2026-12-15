# GolfKit (by Grassy) — looked at 2026-12-15, NOT set up

Source: https://api.golfkit.dev/llms.txt (copy: llms-20261215.txt). Terms version 2026-12-11. Owner asked "check out this set up".
Nothing called, no account, no key.

What it is: course data per call (~33,000 courses): scorecards/tees/slope, mapped hole geometry (tee, green front/centre/back,
fairway, bunkers, water with penalty colour), hazard reach/carry yards from a point, layup landing spot + hazards near it,
lidar elevation + plays-like, green slope / putt read, hourly wind per hole for a tee time, swing video analysis, tee times.
REST POST https://api.golfkit.dev/v1/tools/<tool> or MCP https://api.golfkit.dev/mcp; ~$0.001–0.005 a call, billed only on data.
NO tour data, no shot-by-shot: not a Parse replacement.

Where it would help us (course side of a game plan, which we do not have today):
- Non-negotiable 4 "carry by 15, or lay back by 15": real carry yards to every mapped bunker/water from the tee (today rule 4 uses
  penalty strokes as its named stand-in because we cannot measure carries).
- Non-negotiable 3 / the lay-up: get_layup = where a club finishes + hazards within 15 yd + yards left (the dead-zone leave).
- Long side / open side: green depth + front/back + bunker side. Plays-like (elevation) and the wind for the tee time per hole.
- Plan Builder / pre-round plans / /grade: par + yardage + stroke index from the card instead of typed by hand.
Rough cost of one 18-hole plan: ~60–90 calls ≈ $0.10–0.20.

THE BLOCKER = the terms: almost every answer is "real-time display to your end user only … do not store, save, cache (beyond
24 hours) … log … or redistribute". Our game plans and reports are STORED documents (PDF/HTML, report_data) — numbers from GolfKit
printed in a saved plan would be storing it. Also OSM geometry is ODbL (attribution on every display), map images Mapbox (30-day cache).
Before any build: ask Grassy (developers@grassy.golf) whether printing hole yardages/carries in a coach's stored plan is allowed,
or what their data licence costs. Coverage is per course ("verified hole geometry available" flag) — check our players' courses first.
Not for the public site: never name or compare other platforms in public copy (owner rule).

## TEST 2026-12-15 (owner: "Key added, run the Eagle Trace test using Reid Korody's data")
Key = a Network secret for api.golfkit.dev (the proxy adds it; scripts send a placeholder Bearer). Account credit $0.999 → $0.916
(test cost ≈ $0.08). Wind tools are OFF on this key (features.wind false).
- EAGLE TRACE (TPC at Eagle Trace, id 40047): NOT MAPPED — no tee sets, no scorecard, no hole geometry (free misses).
- Reid's other courses: Forest Oaks CC NC (id 83) mapped (18 holes, bunkers, water, lidar elevation; 13 tee sets);
  BallenIsles East (32791) mapped; Floridian (35610) mapped; West Pines FL / Rivermont GA not found; Jonathan's Landing Old Trail
  courses: Match/Medal not mapped.
- Forest Oaks with Reid's 265-yd driver (the Eagle Trace plan's tee number): get_hole + get_hazard_distances (reach/carry/side from
  the tee) + get_layup (landing point, hazards within 15 yd, yards left) for the 14 par 4s/5s worked; non-negotiable 4 (carry by 15,
  or lay back by 15) flagged 10 of 14 holes with a mapped hazard inside the 15-yd margin. CAVEATS: 265 is a bag TOTAL, the rule needs
  CARRY; long lateral water reads as one huge "carry" (needs side + line logic, not a carry test); landing is along the centre line,
  no dispersion, wind or roll. No GolfKit numbers are kept here (their terms: no storing); re-run `gk.py` calls to see them again.

## CROSS-CHECK 2026-12-15 — Reid Korody, Gate City R1, Forest Oaks (course 83, Championship Tees M)

Owner: "cross check shot by shot we submitted with Golfkits map … see how we can use this system."
Only ONE shot round is on file at Forest Oaks (Gate City R1, 72; report_inputs request 264b3903, the 4 sent
Raws are rebuilds of it). Scripts: `xcheck.py` (tee shot laid on the mapped centerline: landing lie, yards
left vs his next shot, hazards near the landing) and `nn4check.py` (NN4 15-yd margin per tee shot, the mapped
hazards moved by the day's tee shift). GolfKit's numbers were shown on screen only, not saved (terms).

What it showed (counts, no GolfKit yardages kept):
- Card: the mapped Championship Tees total = his card total exactly; single holes differ up to 24 yd (tee of the day).
- Distances: yards left after the tee shot agree with his recorded next shot within ~10 yd on 6 of the 15
  par 4/5 holes; 5 holes disagree a lot (2nd shot played short/wide, a chip-out, or a data error) — a cross-check flag.
- Lies: a centerline landing cannot see a miss left/right: 5 tee shots he recorded Rough/Recovery land on mapped
  fairway on the line. Grading lies needs GPS end points, which his CSV does not carry.
- Par 3s: his file labels some approach/fringe finishes "Fairway" where the map says green or short of it.
- NN4: 10 of 18 tee shots finished inside a mapped hazard's reach–carry span (2 of them lateral water that
  runs along the hole), 4 more within 15 yd of one; 6 clear. Not a grade: his distances are totals (not carry),
  with no side — a literal NN4 grade needs carry + side (GPS).
Uses: (a) pre-round plans (hazard carry per tee club, lay-up leave, plays-like) — the best fit;
(b) literal NN4 + lie grading for shot files with GPS; (c) a data-error flag on submitted rounds.
All three are blocked for anything we keep (plans, reports) by the no-storage terms until Grassy answers.
Spend: ~$0.20 of the $0.999 credit.
