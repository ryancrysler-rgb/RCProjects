# Julian Perico · State of the Game · Danish Golf Championship 2026 (one tournament)

Built 2026-12-16. Owner: "it's only one tournament create a state of the game style report for that tournament in simple english".
Coach-ready edition (plain.py, no decimals), house RC Pine, racing look (race.js), graded against the 2027 House Rules (internal
stamp house-rules-v20.4) literally. Scoped to ONE week, four rounds: 69-66-74-70 = 279 (−9), T13, Great Northern (par 72).

20 slides: Cover · The week in three lines · How we read the week · Non-negotiables explained · House rules explained · Clutch Factor
explained · The week at a glance · The floor · Off the tee · Approach map · Around the green · Putting · Where the strokes came from ·
The non-negotiables graded · The house rules ranked · Clutch Factor (incl. Clutch Putting Rating) · The order of work · The practice
plan · Close · The Game Plan.

Data: the same files as the four Raws and the summary (../build: graded-r1..4, rd-r1..4, holestats, card, bag-perico). `src/facts.js`
runs the website's own tournament-summary.assemble + summary-rules.page() over the four graded rounds (→ src/week.json, which carries
work-order v2). Field = the tracker's average on every hole, each round. Clubs estimated from distance (PW 155 bag, an estimate).
Not measured: house rule 11 (no pin positions), Clutch Factor Closing (no leaderboard after R1–R3). Place after R1–R3 and back of
leader not on file.

Rebuild: `python3 src/build_perico.py` (race.js runs at the end; asserts the published words against house-rules.js and no_decimals)
→ `node src/fit.js <html> <pdf> [pngdir]` (20/20 clean) → Handcraft Gate (`reports/rickie-fowler/2026-state-of-the-game/src/gate.js
<html>`): geometry = the racing kit's lap bars only; consistency/math clean; claim blocks = the rules' own measures ("inside 6 feet",
"inside 40 feet"), the 160-and-in scoring zone, and "Clutch Factor" as the umbrella name (owner 2026-11-19).
