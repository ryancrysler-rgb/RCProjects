# Mingbo Jiang · State of the Game · Fall 2026 (college)

Built 15 Dec 2026 from the player's two provider reports (no shot file): the Fall season report (17 rounds = 12 tournament + 5
qualifying) and the custom report (15 rounds = the 12 tournament rounds + 3 qualifying; 1,105 = 897 + 208). Coach-ready edition
(plain.py, no decimals), RC Pine, racing look, graded against the 2027 House Rules (house-rules-v20.3) literally: provider categories
are readings; non-negotiables 1, 2, 3, 5 and house rules 2, 8, 9, 10 need a shot file with clubs.

Rebuild: `python3 src/build_mingbo.py` (OUT= to set the path) → race.js runs at the end → `node src/fit.js <html> <pdf> <pngdir>` →
Handcraft Gate (`reports/rickie-fowler/2026-state-of-the-game/src/gate.js <html>`). Result 15 Dec: fit 15/15 clean; Gate blocks left
= the game bank's verbatim gate words and the rule's own 6-ft measure.
