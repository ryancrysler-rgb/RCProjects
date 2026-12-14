import json, sys; sys.path.insert(0, '.'); import capture as C
T = 'R2026088'
tests = [('get_player_scorecard', dict(player_id='51696', tournament_id=T)), ('get_tournament_details', dict(tournament_ids=T)),
         ('get_schedule', dict(year='2026')), ('get_stat_categories', dict(year='2026')), ('get_stat_leaderboard', dict(stat_id='02675', year='2026')),
         ('get_player_stats', dict(player_id='51696')), ('get_tee_times', dict(tournament_id=T)), ('get_tournament_leaderboard', dict(tournament_id=T)),
         ('get_player_shots', dict(tournament_id=T, player_id='51696', round=4))]
for n, kw in tests:
    try:
        d = getattr(C, n)(**kw)['data']; s = json.dumps(d)
        print('OK ', n, len(s), 'bytes |', s[:150])
    except Exception as e:
        print('ERR', n, str(e)[:400])
