# PGA TOUR Q-School final stage 2026 (R2026088) · round leader reports
Owner 2026-12-10: "pull the leader for q school round 1 and email to me, Claude and Matt Gallant. Do it for each round this week around 9:45 pm."
Courses: Dye's Valley (922) + Sawgrass CC (927), both par 70, R1–R2 split. Field average = pgatour.com course stats for the leader's course that round.
1. In the session (Parse.bot 7f7abae7-47ab-46b0-a568-ad8117732086, GET, 1 credit each): get_leaderboard_compact {tournament_id:"R2026088"};
   get_course_stats {tournament_id, round}; get_player_shots_compact {tournament_id, player_id, round} for each leader (ties = every co-leader).
2. W=/tmp/claude-0/s/393309832847/scratchpad/qschool; python3 -I extract.py $W/pull
   node conv.js pull <id> <R> <id>-r<R>.csv   (refuses unless every hole = the card)
   node grade.js <id>-r<R>.csv <startHole> bag-tour-average.json 0 pull/cs<R>.json <courseId> > g-<id>-r<R>.json
   python3 build.py $W <R> $W/qschool-r<R>-leaders.html <id,id,...>; race.js; pdf.js; fit.js; gate.js (on a class="sheet" copy)
3. Save: data/qschool-2026/r<R>-<time>.tgz (pull + derived), reports/qschool-2026/r<R>/; commit + push the same day.
Bag: no published stock yardages found for the leaders -> TrackMan tour-average bag, labelled an ESTIMATE.
Gate note: "Clutch Factor Dominance" trips claim-rules term.clutch (the rule's list predates Dominance); it is the engine's published name.
