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
