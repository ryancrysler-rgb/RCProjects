# Forest Oaks CC yardage book — Reid Korody, Gate City R1 (built 2026-12-15)
Owner: "build a yardage book and overlay his shots on it."
- Course geometry: OpenStreetMap via Overpass (maps.mail.ru mirror), `forest-oaks-osm-20261215.json` — ODbL,
  © OpenStreetMap contributors (credited on every page). NOT GolfKit data (GolfKit's terms forbid keeping theirs).
- Shots: `reid-gatecity-r1.csv` (his submitted file, also in Supabase report_inputs request 264b3903). Travel per
  shot only, no GPS: each shot sits on the hole line at its recorded distance; end-lie colour shows a miss.
- Day's tee = card yards back from the green end of the mapped hole line. Reach–carry = along that line.
- Rebuild: `python3 -I build.py forest-oaks-osm-20261215.json reid-gatecity-r1.csv out.html` then
  `node shot.js $PWD/out.html $PWD/out.pdf` (3.5 x 7 in pages; prints any page whose text overflows).
