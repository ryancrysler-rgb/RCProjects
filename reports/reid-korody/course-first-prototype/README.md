# Course-first game plan — prototype (2026-12-15)
Owner: "the player could select a course and the builder would produce the gameplan … The Check would actually be decided by
the builder, house rules, and the players data" · "Prototype for Reid" · "rely on his plan for club distances if it's not listed in actual shots".
- `geo.py` — our own course facts from OpenStreetMap (ODbL): per hole, every bunker/water on the line ('C') or within 20 yd ('L'/'R')
  as reach–carry from the day's tee (card yards back from the green). → `fo.json`, `et.json`.
- `reid.json` — his clubs: median TOTAL yards from 14 shot files in report_inputs (Driver 288 / 69% fairways, 2W 270 / 73%,
  5W 230 / 85%, 4i 223 / 84% off the tee; irons from approaches); 3W from his Eagle Trace plan (260; 265 on H5) because it is not
  in his shots. Greens % by leave = the 13-round ladder (report 07c74a11 _onFileBlock).
- `plan.js` — the rules: NN3 (no 40–74 leave), NN4 (no landing within 15 of a hazard in play, on TOTAL yards), NN1 (a lay-back
  club must find more fairways than the driver), band-match on the monotone view (owner option b), par 5 = automation/par5-go.js.
- `compare.py` → the PDF: Eagle Trace (his plan · sent 13 Dec · course-first) and Forest Oaks (what he played · course-first).
Rebuild: `python3 -I geo.py …` (see its docstring) then `node plan.js $PWD/et.json $PWD/reid.json > et-plan.json`, compare.py, pdf.js.
Findings: totals-not-carry makes NN4 blunt (Forest Oaks 1/2 lay back to 5W → 201 for a bunker 279–283); Eagle Trace has no
bunkers mapped; the par-5 go rests on his 220+ band (2 of 4, a reading).

## v2 (2026-12-15) — with his carries
Owner: "for testing purposes...Reid carries driver 290. 2w 275, 5W 260" · "rebuild plan based on that concept".
NN4 now reads CARRY: clean = finishes 15+ short of the hazard (total ≤ reach − 15) or carries 15+ past it (carry ≥ hazard
carry + 15); a club with no carry (3W, 4i) uses its total, marked. Total = his shot median, or the carry where longer.

## Pocket cards (2026-12-15)
Owner: "put the prototype in to an 18 3.5X7 pocket card look". `cards.py` → a cover + one 3.5 × 7 card per hole (map, the plan in
lime with yards to the green, the play + its greens %, the option, the reasons, the hazards in play) for Eagle Trace and Forest Oaks.
`python3 -I cards.py <osm> <plan-out.json> <course.json> <lat0> <lon0> <box|-> "<name>" "<tees>" out.html`, then shot.js.

## Pocket card vs sent (2026-12-15)
Owner: "send me a pocket card that has improved changes from what we sent". `pocket.py` → one 3.5 × 7 card: the course-first play per hole, each with the sent call beside it, what changed, and the greens the plan expects (sum of his band rates: about 12 of 18 vs about 11 sent).

## Pocket card with his own plan (2026-12-15)
Owner: "add his plan to that pdf" · "then highlight our error and potential game plan change". `pocket2.py` → two 3.5 × 7 pages: his plan (GLP-4FNDJ-4P5, coach_plans cd0b362f) · what we sent · course-first per hole, H12 marked as our error (red), holes where course-first changes his tee club marked green; page 2 = our error (H12 + Driver 265 vs his 290) and the changes to talk through. Greens expected from his bands: his plan ~12, sent ~11, course-first ~12.

## v3 — the Elite Gameplan Generator (2026-12-15)
Owner: "Ok let's call it the Elite Gameplan Generator. Let's add fields for the player, Driver Total Distance. 3W Total Distance. 5W or Hybrid total distance we can use for potential layback yardages. The player can override these distances with what they put into the fields, or we can use their club data we have on file." · "Once built as prototype send me a way to test it".
- `distances.js` — the three fields (TOTAL yards, each optional; 100–400 or the file stands, said in the log). A typed total beats the file; a file carry longer than a typed total is dropped (NN4 then reads the total, marked). The 5W-or-Hybrid field picks which club it sets; a club not on file is added with no fairway record, so NN1 never offers it as a lay-back.
- `plan-core.js` — the planner as one function `plan(course, player, fields, P5, resolve)` for node and the browser; `plan.js` is the CLI: `node plan.js <course.json> <player.json> [fields.json]`. No fields = byte-for-byte the v2 plan (checked, 18/18 holes).
- Test page: `python3 -I egg-build.py $PWD "Elite Gameplan Generator - test page.html"` (inlines reid.json, et/fo, par5-go.js, distances.js, plan-core.js into egg-page.html). Yellow rows = changed against the file plan.
- Lay-back with no fairway record (owner 2026-12-15: "if there is a hazard like water off the tee, we need to layback and the builder can suggest that"): a typed 3W/Hybrid (fw null) is offered only when the Driver is out (dead zone or a hazard in play), marked "fairways not on file"; while the Driver is clean it never replaces it. Tie on leave + greens → the club with a fairway record wins. No fields = the v2 plan on both courses (18/18). Forest Oaks with Driver 300 + Hybrid 235: H2 Hybrid → 202 short of the bunker; H6 Hybrid off the tee (carries the water by 15, short of the bunker by 15).

## v4: the yardage book (2026-12-15)
The test page prints a 3.5 × 7 yardage book: a cover, then one card a hole (map, the plan in lime, leaves, the 40–74 bar,
greens %, the option, why, hazards in play). "Download the book" saves an HTML file; open it in a browser and print to PDF
(each card is its own 3.5 × 7 page). Sample: `eagle-trace-yardage-book-sample.pdf` / `.html`.
- `maps/<course>.json`: each hole in its own frame, in yards (tee at 0,0, green straight up), with the fairways, greens,
  tees, bunkers and water near it. Made by `data/course-store-2026-12-15/src/mapgeo.py` from the saved OSM pulls
  (the same 18 hole ways tilepull chose: matched by number, par and mapped length).
- A scorecard course (Eagle Trace, Forest Oaks) puts the tee at card yards back from the green, past the mapped line's start if needed.
- A par 5 with no clean lay-up spot draws the second leg dashed: that shot is the coach's call. No lay-up is invented.
- Eagle Trace has no bunkers or fairways mapped: its cards show the hole corridor and the water only.
- Build: `python3 -I egg-build.py <this folder> <out.html>` (reads egg-page.html and maps/ from this folder).

## The quality check (2026-12-16)
Owner: "apply the new prototyping rules to our elite gameplan generator" (the quality checks made permanent the same day: the
replay, screenshots from real data, a control that goes red, the weekly patrol).
- `node check.js` — THE REPLAY: every course the generator can plan (the 12 in the course store + the Eagle Trace and Forest Oaks
  scorecards) × Reid's file × four field sets (none · long Driver 320 / 3W 290 · short Driver 250 / 3W 230 / Hybrid 205 · the
  owner's test Driver 300 / Hybrid 235) = 56 plans, 1,008 holes, through the same `plan-core.js` the test page inlines. Every hole:
  A a play · B no planned leave in 40–74 (par-4 tee leave, par-5 lay-up) · C no unflagged hazard flirt · D no printed sentence
  prescribes the dead zone (the website's own gate, `rc-greenlight/automation/raw-facts.js` `prescribesDeadZone`, Rev 436) ·
  E a lay-back with a fairway record finds more fairways than the Driver · F no fields = the saved et/fo plans (no drift).
  `PLANT=1 node check.js` switches the dead-zone test off and must exit 1 (the control).
- First run found D on 63 lines: the lay-back reason said "Driver leaves 51 (dead zone)", which the gate reads as a prescription.
  Now worded "avoids the dead zone (Driver would leave 51)". No play changed (F: 36/36 saved holes identical).
- `node page-check.js "<test page.html>" <out.png>` — the page itself: every ready course renders 18 rows, no script error, no
  dead-zone prescription; screenshot = Forest Oaks with Driver 300 + Hybrid 235 (`check-forest-oaks-driver300-hybrid235.png`).
- Run both after any change to plan-core.js, distances.js, a course file or the page, before sending a test page or a book.
