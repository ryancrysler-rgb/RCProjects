# Eagle Trace pocket book — Reid Korody (draft, not sent)

22 pages, 3.5 × 7 in: a cover table (his plan · what we sent · course-first, with greens each plan expects), 18 hole pages (aerial strip, line of play, bunker / water / OB yardages, the three plans, his numbers, elevation), then What to fix · Possible changes · How it was measured.

- `eagle-trace-pocket-book.pdf` / `.html` — the book (built 15 Dec 2026).
- `src/` — geo2.py (OSM holes + hazards → et2.json), sand.py (bunkers traced from NAIP), crop.py (rotated hole strips), plan3.js (course-first planner, house rules), bookdata.py (the three plans → holes.json), book.py + pages.py (the HTML), render.js (PDF + fit check).
- `data/` — et2.json, naip-bunkers.json, plan3.json, holes.json.

Our error: H12 printed "5i → 123" (the Driver's leave); corrected "5i → 188 (58%)". Builder fix = Rev 428.

Credits: hole lines, water, course edge © OpenStreetMap contributors (ODbL). Aerial: USDA NAIP 2023 (public domain). Elevation: USGS 3DEP 1 m (public domain). No GolfKit data is stored here (its terms forbid it). Test carries Dr 290 · 2W 275 · 5W 260 are the owner's, for testing.
