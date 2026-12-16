# Julian Perico · Danish Golf Championship 2026 (Great Northern, par 72) · 69-66-74-70 = 279 (−9), T13

Built 2026-12-16 at the owner's request ("do a 4 round raw with a tournament summary for the Danish").

- Data: DP World Tour shot tracker, captured with `europeantour/auto_capture.py --event-id 1431 --team 143` (event 2026131),
  all 72 holes checked against the site's own scorecard (RCProjects commit e883010). Field = the tracker's `getGolfHoleStats`
  average on each hole, each round. Clubs: the tracker names none, so they are read from the tour-average bag (an estimate).
- Raws: the website builder's Raw (`raw-report.template.html` + `raw-report-builder.js`) + page 2 (`summary-rules.page`);
  the coaching cites code-written facts through `raw-facts.js` (Rev 431). Summary: `tournament-summary.js` assemble +
  template, coaching through `coach-only.js`, prose checks passed (`checkWords`: nothing blocking).
- Finish T13: the published result, and the tour commentary has him T13 on the 18th tee (he parred it). Place after R1–R3
  and shots back of the lead are left off: the past event's leaderboard no longer renders, so there is no tour source.
- Handcraft adjustments (output only; the site templates are unchanged): the Raw header line shortened to
  "Danish Golf Championship · R<n>" (course in the footnote); tee-shot distance copied from each stroke's own measured
  Shot Distance; summary page 2 rows tightened to fit four rounds; summary footnote names the real sources.
- Rebuild: `cd build && node conv.js && for R in 1 2 3 4; do node raw.js $R $PWD/raw-perico-r$R.html; done && node sum.js $PWD/summary-perico-danish.html`

## Rebuilt 2026-12-16 (evening): PW 155 bag, Rev 437 builder code, Clutch Putting Rating
- Bag (owner: "i would also assume he hits PW 155 so anything inside 155 is most likely a wedge"): `build/bag-perico.json`,
  Driver 282 · 3W 249 · 4i 222 · 5i 212 · 6i 201 · 7i 189 · 8i 177 · 9i 165 · PW 155, wedge ceiling 155 (an estimate).
- Built on the Rev 437 code (rc-greenlight branch claude/exciting-bardeen-faa85u): the tee distance, the header tiles and
  summary page 2 fit are now the builder's own fixes, so the handcraft adjustments above are no longer needed (raw.js still
  shortens the event line). Header: "Danish Golf Championship · Great Northern · R<n>"; R4 Place T13 · 279 (−9) thru R4.
- CLUTCH PUTTING RATING (owner: "Let's call it Clutch Putting Rating" · "put it in the builder and the Perico report"):
  feet of putts holed ÷ feet putted, printed like a batting average. R1 .220 · R2 .243 · R3 .130 · R4 .423 · week .236
  (332 of 1,408 feet holed). Tour .222, winners .257. (The .237 said earlier in the session was from per-round feet rounded
  to the foot; these are exact.)
- Tee penalties: R2 1 (H7), R4 1 (H9) — the tour file's drop row after the tee shot, counted since Rev 437 (it printed 0).
