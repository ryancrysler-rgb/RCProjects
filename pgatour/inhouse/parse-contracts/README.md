# The Parse.bot contracts we used (saved 2026-12-15, before Parse goes offline 15 Jan 2027)

Saved so every pull can be rebuilt in house. The PGA TOUR contract (scraper 7f7abae7, 12 endpoints) and its
in-house replacement are in `../../IN-HOUSE.md` + `../` (capture.py / pull.py, proven identical on Q-School).
The DP World shot capture never used Parse (europeantour/auto_capture.py, our own tool).

## europeantour.com — scraper b226e0d8-38aa-4356-b4ab-c40b24dd7564 (task 18015095), built 2026-07-28
Card + stats only (no shots). Every input is a string.
| endpoint | inputs | what it returned |
|---|---|---|
| get_scorecard | event_id, player_id | every round hole by hole: strokes + class (eagle/birdie/par/bogey), out/in/total, to par |
| get_round_stats | event_id, player_id, round_number | driving acc/dist, GIR, putts, scrambles + field ranks |
| list_events | season? | schedule: event_id, dates, venue, country, prize, R2D points, winner, completed |
| find_player | name | player_id, names, country, DOB, profile URL (max 20) |
| get_event_field | event_id | entry list by category, above_cut_off |
| get_event_results | event_id | leaderboard: position/position_desc, per-round strokes, to par, status codes, cut_value (2 requests) |
| list_player_events | player_id, season? | a player's season results, per-round strokes with par |
| get_player_event_stats | event_id, player_id | scorecard + round stats per round; score-class codes ea/bi/pa/bo/db |
In house: these are the same europeantour.com JSON feeds `fetch_event.py` already reads (leaderboard,
scorecard) — see europeantour/README.md. Sample ids: event 2026126 (Scottish Open), player 34024.

## livgolf.com — scraper 05a471b1-eb9b-4065-bc9d-9214861c63c6 (task 77122c24), built 2026-07-20
LIV CODE IS CLOSED (owner 2026-11-19). Kept for history only.
| get_player_shots | event_slug, player_slug, season='2026', round_number='1' | every shot: hole_par, club_used, distance_travelled + distance_to_pin (raw source units; Parse said divide by 36 for yards), wind, stroke_position, zone_desc, in_the_hole, hole_score, hole_yardage |

## theopen.com — scraper 9a09d4d8-9223-43a6-b649-27d01a1becbf (tasks 5028589a built, 6bf859e2 fork), 2026-07-16
Live during The Open only (no event parameter: "the current Open").
| get_leaderboard | — | players, positions, r1–r4, cut line/round/score |
| get_player_scorecard | player_id or player_name, round? | per hole par/strokes/vs par, tee time |
| get_player_shots | player_id, round?, hole?, team_no? (auto from the field) | per shot: shot_number, distance_yards, start_lie, distance_to_pin, outcome ("Ball Holed", "Fairway", "Green") |
To rebuild: record theopen.com/leaderboard's own XHR feeds with europeantour/capture_api.py (it ranks every JSON
response by shot content) during Open week 2027.

## datagolf.com — scraper 76f5bdfc-d1e4-44fa-aad2-27bab371f2a7 (task 49c76105, subscribed, pinned v5)
| get_top_players | — | DG rank list: dg_id, rank, name, country (~500) |
| get_player_sg_data | dg_id | per tournament (newest first) per round: score, SG ott/app/arg/putt/total, driving acc/dist |
Data Golf sells its own API (datagolf.com/api-access); that is the licensed route if we need SG again.

Each scraper's full OpenAPI document is at https://api.parse.bot/v1/apis/<scraper_id>/openapi.json (X-API-Key) until 15 Jan 2027.
