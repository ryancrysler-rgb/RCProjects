# Eagle Trace yardage book — Reid Korody's game plan (built 2026-12-15)
Owner: "Build one for Eagle Trace with his game plan?"
- Plan: `plan.json` = report 07c74a11 (request 669a42fc, Delivered) report_data.plan, copied as sent.
- Map: OpenStreetMap via Overpass (maps.mail.ru mirror), `eagle-trace-osm-20261215.json`, ODbL, credited on every page.
  At Eagle Trace OSM has the 18 hole lines + water ONLY (no greens, fairways, bunkers, tees): the light band is the
  hole line, not a fairway; water reach–carry is measured by us along the line from the day's tee (card yards back).
- OSM tags hole 10 par 4 (line 499 yd); the plan's card says par 5, 525 — the plan's par is used.
- Plan numbers that disagree with each other (printed as sent, flagged to the owner): teeYds vs yards − leave on
  H12 (5i 200 but leave 123), H13, H14, H16, H18; so the book prints the plan's LEAVE, not teeYds.
- Rebuild: `python3 -I build_plan.py eagle-trace-osm-20261215.json plan.json ../forest-oaks-yardage-book/build.py out.html`
  then `node shot.js $PWD/out.html $PWD/out.pdf`.
