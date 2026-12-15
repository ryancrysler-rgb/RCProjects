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
