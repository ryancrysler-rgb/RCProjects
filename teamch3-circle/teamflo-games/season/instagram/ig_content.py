# @teamflogolf daily posts: the goal for the day, without the how.
# Each post: headline (the words after | turn orange), mindset, training (what kind, never the drills), one_percent.
# The cards themselves stay in house (TeamCH3 members + TeamFLO players).

TRAINING = {
    'Tue': 'Long game with the heart rate up',
    'Wed': 'Course games. Winners and losers.',
    'Thu': 'Short game under pressure',
    'Fri': 'Round Defense, filmed live',
}

POSTS = {
  # Week 1 · Foundation · Opening week
  '2027-01-05': dict(headline='Opening | Day',
      mindset='Every ball gets the full routine. Even the first one. Especially the first one.',
      one_percent='One more fairway than yesterday.'),
  '2027-01-06': dict(headline='Compete | Every Shot',
      mindset="There's a score on every swing today. Practice ends where the scorecard starts.",
      one_percent='One less wasted shot.'),
  '2027-01-07': dict(headline='Scores Are Made | Here',
      mindset='Nobody sees the up-and-down. Everybody sees the number it saves.',
      one_percent='One more up-and-down.'),
  '2027-01-08': dict(headline='Own Your | Score',
      mindset="No excuses, no stories. Every number on the card has a reason. Find it.",
      one_percent='One better decision next round.'),
  # Week 2 · Foundation · Commitment
  '2027-01-12': dict(headline='Commit or | Step Off',
      mindset='Pick it, trust it, hit it. Doubt is the only real miss.',
      one_percent='One more committed swing.'),
  '2027-01-13': dict(headline='Play the Shot | You Chose',
      mindset='The plan is made before the club comes out of the bag. Then you go.',
      one_percent='One less second-guess.'),
  '2027-01-14': dict(headline='Touch Is | Trained',
      mindset="Feel isn't luck. It's reps with a heartbeat behind them.",
      one_percent='One foot closer on every chip.'),
  '2027-01-15': dict(headline='Defend It or | Fix It',
      mindset="Stand behind every decision you made. If you can't, it's the first thing we fix.",
      one_percent='One less double bogey.'),
}

# Weeks 3-21 live in ig_content_weeks.py; map them onto the Tue-Fri dates.
import datetime as _dt
from ig_content_weeks import WEEKS
for _w, (_theme, _days) in enumerate(WEEKS, start=3):
    _tue = _dt.date(2027, 1, 5) + _dt.timedelta(weeks=_w - 1)
    for _i, (_h, _m, _o) in enumerate(_days):
        POSTS[(_tue + _dt.timedelta(days=_i)).isoformat()] = dict(headline=_h, mindset=_m, one_percent=_o, theme=_theme)

HASHTAGS = '#TeamFLO #TeamCH3 #1PercentBetter #ButchHarmonFloridian #golftraining #juniorgolf'

def caption(day_no, dayname, p, training):
    head = p['headline'].replace('|', '').replace('  ', ' ').strip().rstrip('.')
    return (f"Day {day_no} of 84. {head}.\n\n"
            f"Today: {training.rstrip('.')}.\n"
            f"Mindset: {p['mindset']}\n"
            f"1% better: {p['one_percent']}\n\n"
            "The work stays in house. The results won't.\n\n"
            "TeamFLO at the Butch Harmon Floridian · Train with us: TeamCH3.com\n\n"
            + HASHTAGS)
