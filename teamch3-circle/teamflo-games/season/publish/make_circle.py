# Builds the Circle post (tiptap JSON) for one season day.
# Usage: python3 make_circle.py <date> <pdf_url> <img_url> <img_signed_id>  -> prints {"name":..., "tiptap_body":...}
import datetime as dt, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SEASON = os.path.dirname(HERE)
sys.path.insert(0, SEASON); sys.path.insert(0, os.path.join(SEASON, 'instagram'))
from content import *
from ig_content import POSTS

def tx(t, bold=False): return {'type': 'text', 'text': t, **({'marks': [{'type': 'bold'}]} if bold else {})}
def para(*parts): return {'type': 'paragraph', 'content': list(parts)}
def h3(t): return {'type': 'heading', 'attrs': {'level': 3}, 'content': [tx(t)]}
def bullets(items): return {'type': 'bulletList', 'content': [{'type': 'listItem', 'content': [para(*it)]} for it in items]}

def body(date, pdf_url, img_url, img_sid):
    plan = {p['date']: p for p in json.load(open(os.path.join(HERE, 'plan.json')))}[date]
    d = dt.date.fromisoformat(date); wk = plan['week']; ph = (wk - 1) // 7; ig = POSTS[date]
    c = [para(tx(f'Day {plan["day_no"]} of 84 · Week {wk} · {PHASES[ph]}', True)),
         para(tx('Today\'s mindset: ', True), tx(ig['mindset'])),
         para(tx('1% better: ', True), tx(ig['one_percent']))]
    wo = lambda w: [tx(f'Workout ({w[0]}): ', True), tx(', '.join(w[1]))]
    if plan['day'] in ('Tue', 'Thu'):
        tue = plan['day'] == 'Tue'
        c.append(para(tx('Four rounds. A 2-minute workout, no equipment, then straight into the task while your heart is pounding. '),
                      tx('The gate is 5 of 5: any miss starts the task over.' if tue else
                         'The gate is 9 of 10: one miss is allowed, a second miss starts the task over.', True)))
        lib = TUE if tue else THU; off = 0 if tue else 12
        for r, (area, tasks) in enumerate(lib):
            t = tasks[(wk - 1) % 7]; w = WORKOUTS[((wk - 1) * 4 + off + r) % 24]
            c += [h3(f'Round {r + 1} · {area}'),
                  bullets([wo(w), [tx(f'Task ({t["task"]}): ', True), tx(f'{t["text"]} Pass: {t["wins"][ph]} Miss: {t["fail"]}')]])]
        adv = ADVICE[(wk - 1) % 21] if tue else ADVICE[(wk + 9) % 21]
    elif plan['day'] == 'Wed':
        w = WORKOUTS[((wk - 1) * 5 + 2) % 24]
        c += [para(tx('Do the workout together, then your coach gives each group one of the four games. Two are on the Harmon Course (9 holes, par 3) and two on the Championship Course (9 or 18 holes). '),
                   tx('Course rule: hit every green and never go over par. Miss a green, go over par or miss the target and you start over.', True)),
              h3('Warm-up'), bullets([wo(w)]), h3('The games')]
        gs = [('Harmon', HARMON[(2 * (wk - 1)) % 8]), ('Harmon', HARMON[(2 * (wk - 1) + 1) % 8]),
              ('Championship', CHAMP[(2 * (wk - 1)) % 8]), ('Championship', CHAMP[(2 * (wk - 1) + 1) % 8])]
        c.append(bullets([[tx(f'{g["game"]} ({course}): ', True), tx(f'{g["text"]} To win: {g["wins"][ph]}')] for course, g in gs]))
        adv = ADVICE[(wk + 4) % 21]
    else:
        pt, pb = PLAN[wk - 1]; tt, tb = TOUCH[wk - 1]
        c += [h3('Round Defense · 9:00 to 11:00 · Filmed live'),
              para(tx('Bring the scorecard from your most recent round, your stats and the 3 decisions that decided your score. Walk the coaches through it hole by hole. Defend it or own it.')),
              para(tx('This week\'s question: ', True), tx(DEFENSE_Q[wk - 1])),
              h3(f'Game Planning · {pt}'), bullets([[tx(x)] for x in pb]),
              h3(f'Swing + Game Touch-ups · {tt}'), para(tx(tb))]
        adv = ADVICE[(wk + 14) % 21]
    c += [{'type': 'blockquote', 'content': [para(tx("Doc's advice: ", True), tx(adv))]},
          para(tx('Download the card: ', True), {'type': 'text', 'text': f'{plan["pdf"]["filename"]}', 'marks': [{'type': 'link', 'attrs': {'href': pdf_url}}]}),
          {'type': 'image', 'attrs': {'alt': f'TeamFLO {plan["circle_name"]} card', 'url': img_url, 'signed_id': img_sid}},
          para(tx('Done the session? Post your results in the comments.' if plan['day'] != 'Fri' else 'Post your round and your plan in the comments.'))]
    return {'name': plan['circle_name'], 'tiptap_body': {'body': {'type': 'doc', 'content': c}}}

if __name__ == '__main__':
    print(json.dumps(body(*sys.argv[1:5]), ensure_ascii=False))
