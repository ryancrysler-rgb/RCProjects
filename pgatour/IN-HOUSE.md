# PGA TOUR data, in house (replacing Parse.bot)

Owner 2026-12-14: Parse is shutting down (platform offline 15 Jan 2027). "We need to figure out a way to copy
everything we do with Parse bot and save to our method to keep it in House."

## What Parse gave us (scraper 7f7abae7-47ab-46b0-a568-ad8117732086, "pgatour.com API", all GET, 1 credit each)
| Endpoint | Inputs | What we use it for |
|---|---|---|
| get_leaderboard_compact | tournament_id | field, positions, round scores (leader reports, winner posts) |
| get_course_stats | tournament_id, round? | hole averages per course per round = THE FIELD for Rule Plus/Minus, won/lost |
| get_player_shots_compact | tournament_id, player_id, round | shot by shot (from/to lie codes, distance, remaining, text) = the Raw |
| get_player_shots | same | full version with coordinates (not used in recipes) |
| get_player_scorecard | player_id, tournament_id | hole-by-hole card |
| get_tournament_leaderboard | tournament_id | full leaderboard with courses, winner |
| get_tournament_details | tournament_ids | location, dates, courses |
| get_schedule | year | tournament ids |
| get_stat_categories / get_stat_leaderboard / get_player_stats | year, stat_id, player_id … | season stats (Fowler deck, studies) |
| get_fedexcup_standings | — | not used |

Recipes that call it: pgatour/qschool-2026 (README step 1 + extract.py), data/pga-2026*, data/tour-pulls-2026,
data/players-2026, reports/rickie-fowler (build_fowler.py). Output shapes we depend on = the saved pulls in data/
(the in-house tool must write the SAME shapes so extract.py / conv.js / grade.js / raw.js run unchanged).

## The in-house route (to build)
pgatour.com's own pages load their data from the site's public data service using a public key printed in the page
(found 2026-12-14 in https://www.pgatour.com/leaderboard). Plan: `pgatour/capture.py` = one function per endpoint above,
writing Parse's output shapes; checked against a saved Parse pull (Q-School R2026088) hole by hole and shot by shot;
every round still refused unless it reconciles to the card (conv.js). Terms of use: on the owner's lawyer-review list;
data stays private (internal use only).

## Before 15 Jan (while Parse still answers)
Pull and save to data/ what later studies need (2026 season winners' weeks not yet pulled; tour players' rounds).

## 2026-12-14 test: the site's data service ANSWERS (owner-approved call)
POST https://orchestrator.pgatour.com/graphql with the page's public key (header x-api-key) + x-pgat-platform: web.
Schema lists 171 queries. The ones that replace Parse:
leaderboardV3 / leaderboardCompressedV3 (get_leaderboard_compact, get_tournament_leaderboard) · courseStats / courseHolesStats /
courseStatsDetails (get_course_stats) · shotDetailsV3 / shotDetailsV4Compressed (get_player_shots[_compact]) · scorecardV3
(get_player_scorecard) · schedule / completeSchedule (get_schedule) · tournaments (get_tournament_details) · statDetails /
statOverview (get_stat_leaderboard, get_stat_categories) · playerProfileStats (get_player_stats) · teeTimesV2 (tee times, a bonus).
Next: read each query's arguments + return type, write capture.py, compare with the saved Q-School Parse pull.

## 2026-12-14 BUILT AND PROVEN — pgatour/inhouse/ (README there)
capture.py (all 12 Parse endpoints + tee times) + pull.py (Parse's folder layout). Q-School check: shots 20/20, course stats
R1–R4 both courses, leaderboard 161/161 all IDENTICAL to Parse; end to end the R4 shot file is byte-identical. From now on
recipes use `python3 -I pgatour/inhouse/pull.py` instead of Parse (qschool-2026 README step 1 updated).

## 2026-12-15 FASTER + THE OTHER CONTRACTS SAVED
pull.py batches 8 rounds a request, one course-stats request for all rounds, 3 in flight: whole field 644 rounds in 11.7 s
(83 requests, was ~650). Every other Parse scraper we used (europeantour cards/stats, livgolf, theopen, datagolf) is written
down in `inhouse/parse-contracts/README.md` with how to rebuild it.
