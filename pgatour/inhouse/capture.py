"""PGA TOUR data, in house. Replaces Parse.bot (offline 15 Jan 2027). Every function returns Parse's OWN output shape
({"status":"success","data":...}) so extract.py / conv.js / grade.js / raw.js run unchanged.
Source: pgatour.com's site data service (gql.py). Data is private, internal use only (owner: licence being arranged).
CLI: python3 -I capture.py <endpoint> key=value ...   e.g. capture.py get_player_shots_compact tournament_id=R2026088 player_id=51696 round=4"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import q

def ok(d): return {'status': 'success', 'data': d}
def num(x):
    try:
        f = float(x) if x not in (None, '', '-') else None
    except ValueError: return None
    return int(f) if f is not None and f == int(f) else f
def intn(x):
    try: return int(str(x).replace(',', ''))
    except (TypeError, ValueError): return None

STROKE = 'strokeNumber strokeType distance distanceRemaining fromLocation fromLocationCode toLocation toLocationCode playByPlay finalStroke'
SHOTS = 'id tournamentId playerId round holes { holeNumber par yardage score status strokes { ' + STROKE + ' } }'
def get_player_shots_compact(tournament_id, player_id, round):
    d = q('query($t:ID!,$p:ID!,$r:Int!){ shotDetailsV3(tournamentId:$t, playerId:$p, round:$r, includeRadar:false){ ' + SHOTS + ' } }',
          {'t': tournament_id, 'p': str(player_id), 'r': int(round)})
    return ok(d['shotDetailsV3'])

def shots_many(tournament_id, pairs, per_post=8):
    """Many (player, round) shot files in few requests: up to `per_post` rounds ride ONE POST as aliased queries (a0, a1, …).
    Same fields, same output as get_player_shots_compact, one dict per pair in the order given. A batch the service refuses
    falls back to one request per pair, so a bad pair never costs the others."""
    pairs = [(str(p), int(r)) for p, r in pairs]; out = []
    for i in range(0, len(pairs), per_post):
        chunk = pairs[i:i + per_post]
        decl = ','.join(f'$p{j}:ID!,$r{j}:Int!' for j in range(len(chunk)))
        body = ' '.join(f'a{j}: shotDetailsV3(tournamentId:$t, playerId:$p{j}, round:$r{j}, includeRadar:false){{ {SHOTS} }}' for j in range(len(chunk)))
        v = {'t': tournament_id}
        for j, (p, r) in enumerate(chunk): v[f'p{j}'] = p; v[f'r{j}'] = r
        try:
            d = q(f'query($t:ID!,{decl}){{ {body} }}', v)
            out += [ok(d[f'a{j}']) for j in range(len(chunk))]
        except RuntimeError:
            out += [get_player_shots_compact(tournament_id, p, r) for p, r in chunk]
    return out

def get_player_shots(tournament_id, player_id, round):
    """Full version: adds coordinates (overview/green x,y) to each stroke."""
    C = '{ enhancedX enhancedY enhancedZ originalX originalY originalZ }'
    W = '{ fromCoords ' + C + ' toCoords ' + C + ' }'
    try:
        d = q('query($t:ID!,$p:ID!,$r:Int!){ shotDetailsV3(tournamentId:$t, playerId:$p, round:$r, includeRadar:false){ id tournamentId playerId round '
              'holes { holeNumber par yardage score status strokes { ' + STROKE + ' overview ' + W + ' green ' + W + ' } } } }',
              {'t': tournament_id, 'p': str(player_id), 'r': int(round)})
    except RuntimeError:
        return get_player_shots_compact(tournament_id, player_id, round)
    return ok(d['shotDetailsV3'])

HOLE = ('... on CourseHoleStats { courseHoleNum parValue yards scoringAverage scoringAverageDiff scoringDiffTendency eagles birdies pars bogeys doubleBogey rank paceOfPlay { averageHoleTime } } '
        '... on SummaryRow { rowType par yardage scoringAverage scoringAverageDiff scoringDiffTendency eagles birdies pars bogeys doubleBogey averagePaceOfPlay }')
def course_stats_raw(tournament_id):
    """ONE request returns every round's hole stats (roundNum None = all rounds, then 4, 3, 2, 1)."""
    return q('query($t:ID!){ courseStats(tournamentId:$t){ tournamentId courses { courseId courseName courseCode hostCourse par yardage '
             'roundHoleStats { roundHeader roundNum live holeStats { __typename ' + HOLE + ' } } } } }', {'t': tournament_id})['courseStats']

def get_course_stats(tournament_id, round=None, raw=None):
    """Pass raw= (from course_stats_raw) to shape several rounds from one request."""
    d = raw if raw is not None else course_stats_raw(tournament_id)
    want = int(round) if round not in (None, '') else None
    # The site's per-round hole stats count doubles only (no triple-or-worse row). A course's field that round = the most
    # scores counted on any of its holes (a hole where nobody made worse than double); triple or worse = field - counted.
    courses = []
    for c in (d or {}).get('courses') or []:
        rounds = c.get('roundHoleStats') or []
        avail = sorted(r['roundNum'] for r in rounds if r.get('roundNum') and r.get('holeStats'))
        r = next((x for x in rounds if x.get('roundNum') == want), None)
        holes, totals = [], []
        for h in (r or {}).get('holeStats') or []:
            if h['__typename'] == 'CourseHoleStats':
                holes.append({'holeNumber': h['courseHoleNum'], 'par': intn(h['parValue']), 'yardage': h['yards'], 'rank': h['rank'],
                    'scoringAverage': num(h['scoringAverage']), 'scoringAverageDiff': num(h['scoringAverageDiff']),
                    'scoringDiffTendency': h['scoringDiffTendency'], 'eagles': h['eagles'], 'birdies': h['birdies'], 'pars': h['pars'],
                    'bogeys': h['bogeys'], 'doubleBogeysOrWorse': h['doubleBogey'],
                    'averagePaceOfPlay': ((h.get('paceOfPlay') or {}).get('averageHoleTime')) if want else None})
            elif h['__typename'] == 'SummaryRow':
                totals.append({'rowType': h['rowType'], 'par': h['par'], 'yardage': h['yardage'], 'scoringAverage': num(h['scoringAverage']),
                    'scoringAverageDiff': num(h['scoringAverageDiff']), 'scoringDiffTendency': h['scoringDiffTendency'], 'eagles': h['eagles'],
                    'birdies': h['birdies'], 'pars': h['pars'], 'bogeys': h['bogeys'], 'doubleBogeysOrWorse': h['doubleBogey'],
                    'averagePaceOfPlay': h['averagePaceOfPlay'] if want else None})
        sums = [h['eagles'] + h['birdies'] + h['pars'] + h['bogeys'] + h['doubleBogeysOrWorse'] for h in holes]
        n = max(sums) if sums else 0
        if n:
            for h in holes:
                seen = h['eagles'] + h['birdies'] + h['pars'] + h['bogeys'] + h['doubleBogeysOrWorse']
                if n > seen: h['doubleBogeysOrWorse'] += n - seen
            for t in totals:
                pick = {'OUT': range(1, 10), 'IN': range(10, 19)}.get(t['rowType'])
                t['doubleBogeysOrWorse'] = sum(h['doubleBogeysOrWorse'] for h in holes if pick is None or h['holeNumber'] in pick)
        courses.append({'courseId': c['courseId'], 'courseName': c['courseName'], 'courseCode': c['courseCode'], 'hostCourse': c['hostCourse'],
            'par': c['par'], 'yardage': intn(c['yardage']), 'availableRounds': avail, 'roundNum': want,
            'roundHeader': (r or {}).get('roundHeader'), 'live': (r or {}).get('live'), 'holes': holes, 'totals': totals})
    return ok({'tournamentId': tournament_id, 'round': want, 'courses': courses})

def _leaderboard(tournament_id):
    return q('query($t:ID!){ leaderboardV3(id:$t){ tournamentId formatType tournamentStatus winners { id firstName lastName totalStrokes totalScore } '
             'courses { id courseName courseCode hostCourse } players { __typename ... on PlayerRowV3 { id leaderboardSortOrder '
             'player { id displayName firstName lastName country amateur } scoringData { position total totalStrokes rounds playerState thru score currentRound teeTime courseId } } } } }',
             {'t': tournament_id})['leaderboardV3']

def get_leaderboard_compact(tournament_id):
    d = _leaderboard(tournament_id) or {}
    rows = sorted((p for p in d.get('players') or [] if p['__typename'] == 'PlayerRowV3'), key=lambda p: p['leaderboardSortOrder'])
    players = [{'id': p['id'], 'displayName': p['player']['displayName'], 'position': p['scoringData']['position'], 'total': p['scoringData']['total'],
                'totalStrokes': intn(p['scoringData']['totalStrokes']), 'rounds': p['scoringData']['rounds'], 'playerState': p['scoringData']['playerState']}
               for p in rows]
    w = d.get('winners') or []
    return ok({'tournamentId': d.get('tournamentId') or tournament_id, 'formatType': d.get('formatType'),
               'winnerId': w[0]['id'] if w else None, 'playerCount': len(players), 'players': players})

def get_tournament_leaderboard(tournament_id): return ok(_leaderboard(tournament_id))

def get_player_scorecard(player_id, tournament_id):
    H = '{ total parTotal holes { holeNumber par yardage sequenceNumber score status roundScore } }'
    d = q('query($t:ID!,$p:ID!){ scorecardV3(tournamentId:$t, playerId:$p){ tournamentName id currentRound playerState totalStrokes '
          'player { id displayName } roundScores { roundNumber complete parTotal total scoreToPar courseName courseId firstNine ' + H + ' secondNine ' + H + ' } } }',
          {'t': tournament_id, 'p': str(player_id)})
    return ok(d['scorecardV3'])

def get_tournament_details(tournament_ids):
    d = q('query($i:[ID!]){ tournaments(ids:$i){ id tournamentName tournamentLocation tournamentStatus formatType currentRound timezone seasonYear displayDate '
          'country state city scoredLevel courses { id courseName courseCode hostCourse } weather { tempF condition } } }',
          {'i': [x.strip() for x in str(tournament_ids).split(',')]})
    return ok(d['tournaments'])

def get_schedule(year='2026', tour='R'):
    T = '{ month year tournaments { id date startDate tournamentName city state country courseName champion championId purse status { roundStatus } } }'
    d = q('query($y:String,$c:String!){ schedule(tourCode:$c, year:$y){ tour seasonYear completed ' + T + ' upcoming ' + T + ' } }', {'y': str(year), 'c': tour})
    return ok(d['schedule'])

def get_stat_categories(year=None):
    d = q('query($y:Int){ statDetails(tourCode:R, statId:"02675", year:$y){ year statCategories { category displayName subCategories { displayName stats { statId statTitle } } } } }',
          {'y': intn(year)})['statDetails']
    return ok({'year': d['year'], 'categories': d['statCategories']})

def get_stat_leaderboard(stat_id, year=None, tournament_id=None, event_scope='THROUGH_EVENT'):
    v = {'s': str(stat_id), 'y': intn(year)}
    ev = ''
    if tournament_id:
        ev = ', eventQuery:{tournamentId:$t, queryType:' + event_scope + '}'; v['t'] = tournament_id
    d = q('query($s:String!,$y:Int' + (',$t:String!' if tournament_id else '') + '){ statDetails(tourCode:R, statId:$s, year:$y' + ev + '){ year statId statTitle statDescription tourAvg lastProcessed statHeaders '
          'tournamentPills { tournamentId displayName } rows { __typename ... on StatDetailsPlayer { playerId playerName country rank rankDiff stats { statName statValue } } } } }', v)['statDetails']
    return ok(d)

def get_player_stats(player_id):
    d = q('query($p:ID!){ playerProfileStats(playerId:$p){ tour stats { statId title value rank fieldAverage aboveOrBelow '
          'supportingStat { description value } supportingValue { description value } } } }', {'p': str(player_id)})
    return ok(d['playerProfileStats'])

def get_tee_times(tournament_id):
    d = q('query($t:ID!){ teeTimesV2(id:$t){ id timezone rounds { roundInt roundDisplay roundStatus groups { groupNumber teeTime startTee backNine courseId courseName players { id displayName } } } } }',
          {'t': tournament_id})
    return ok(d['teeTimesV2'])

if __name__ == '__main__':
    fn = globals()[sys.argv[1]]
    kw = dict(a.split('=', 1) for a in sys.argv[2:])
    json.dump(fn(**kw), sys.stdout, indent=1)
