# TeamFLO 2027 season content: Tuesday to Friday, Jan 5 to May 28 2027 (21 weeks, 84 sessions).
# Phases: weeks 1-7 Foundation, 8-14 Build, 15-21 Compete. Every task lists one pass standard per phase.
# Courses: Harmon Course = the short par 3 course; Championship Course = the full course.

PHASES = ['Foundation', 'Build', 'Compete']

# No-equipment workouts, about 2 minutes each
WORKOUTS = [
    ('Wake-up', ['20 jumping jacks', '10 bodyweight squats', '10 push-ups', '20 mountain climbers']),
    ('Legs', ['10 reverse lunges each leg', '15 squat jumps', '30-second plank']),
    ('Burner', ['10 burpees', '20 high knees', '10 push-ups']),
    ('Finisher', ['20 mountain climbers', '10 squat jumps', '30-second squat hold']),
    ('Core', ['30-second plank', '20 bicycle crunches', '10 superman holds']),
    ('Sprint', ['4 x 20-yard sprints', '10 push-ups', '20 jumping jacks']),
    ('Skater', ['20 skater hops', '10 lateral lunges each leg', '20 high knees']),
    ('Ladder', ['5 burpees', '10 squats', '15 jumping jacks', '20 mountain climbers']),
    ('Power', ['10 squat jumps', '10 push-ups', '10 tuck jumps']),
    ('Balance', ['30-second single-leg balance each leg', '10 single-leg hops each leg', '10 squats']),
    ('Bear', ['30-second bear crawl', '10 push-ups', '20 jumping jacks']),
    ('Rotation', ['20 standing trunk rotations', '10 lunge twists each side', '15 squat jumps']),
    ('Hill', ['10 burpees', '30-second plank', '10 squat jumps']),
    ('Pulse', ['40 high knees', '10 push-ups', '10 reverse lunges each leg']),
    ('Grinder', ['15 squats', '15 push-ups', '15 sit-ups']),
    ('Plank Walk', ['30-second plank', '10 shoulder taps each side', '5 inchworms']),
    ('Jump', ['20 jumping jacks', '10 tuck jumps', '10 split-squat jumps']),
    ('Hustle', ['4 x 20-yard shuttle runs', '10 burpees']),
    ('Glute', ['15 glute bridges', '10 single-leg bridges each leg', '30-second squat hold']),
    ('Athlete', ['10 broad jumps', '10 push-ups', '20 mountain climbers']),
    ('Heater', ['30 seconds fast feet', '10 burpees', '30 seconds fast feet']),
    ('Coil', ['5 inchworms', '20 trunk rotations', '10 squat jumps']),
    ('Engine', ['20 jumping jacks', '20 mountain climbers', '20 high knees', '10 burpees']),
    ('Lunge Line', ['20 walking lunges', '10 push-ups', '30-second plank']),
]

AGAIN = 'Repeat the workout and go again.'

def T(name, text, wins, fail=AGAIN):
    return dict(task=name, text=text, wins=wins, fail=fail)

# ---------- TUESDAY: long game ----------
# Gate rule: 5 balls, 5 of 5. Any miss starts the task over. Phases tighten the target, never the count.
TUE_FAIL = 'Any miss starts it over: repeat the workout, then go again from ball 1.'
TUE = [
  ('Driving', [
    T('Load Up the Cannon', 'Pick a fairway window between two flags. Full routine on every ball. Hit 5 drivers.',
      ['5 of 5 in a 35-yard window.', '5 of 5 in a 30-yard window.', '5 of 5 in a 25-yard window.']),
    T('High Bombs + Low Bullets', 'Five drivers: high, low, high, low, high. Call the shot before you hit it.',
      ['5 of 5 match the call, in a 40-yard window.', '5 of 5 match the call, in a 35-yard window.', '5 of 5 match the call, in a 30-yard window.']),
    T('Fairway Finder', 'Play the tee shots of 5 Championship Course holes on the range. A teammate calls the hole; you pick the club and the target.',
      ['5 of 5 in play.', '5 of 5 in a 35-yard window.', '5 of 5 in a 30-yard window.']),
    T('Shape Shifter', 'Five drivers. A teammate calls fade or draw before each one. Every ball starts at the same flag.',
      ['5 of 5 curve the called way.', '5 of 5 curve the called way, in a 40-yard window.', '5 of 5 curve the called way, in a 30-yard window.']),
    T('Pressure Tee', 'One ball at a time at a fairway window. Five in a row to pass.',
      ['5 in a row in a 35-yard window.', '5 in a row in a 30-yard window.', '5 in a row in a 25-yard window.']),
    T('Driver or Not', 'Five balls at one window: driver, 3-wood or hybrid, driver, 3-wood or hybrid, driver.',
      ['5 of 5 in a 35-yard window.', '5 of 5 in a 30-yard window.', '5 of 5 in a 25-yard window.']),
    T('Last Tee Shot', "It's the 18th and you need the fairway. Full routine, 5 balls, one at a time.",
      ['5 of 5 in a 30-yard window.', '5 of 5 in a 25-yard window.', '5 of 5 in a 20-yard window.']),
  ]),
  ('Approach', [
    T('Green Light', 'Five irons at a green-sized target. Full routine on every ball.',
      ['5 of 5 on the green from 150.', '5 of 5 on the green from 165.', '5 of 5 on the green from 175.']),
    T('Money Makers', 'Five balls alternating 110 and 125 yards, full routine on each.',
      ['5 of 5 inside 35 feet.', '5 of 5 inside 30 feet.', '5 of 5 inside 25 feet.']),
    T('The Ladder', 'One ball each to 130, 140, 150, 160 and 170 yards.',
      ['5 of 5 within 10 yards of the number.', '5 of 5 within 8 yards.', '5 of 5 within 6 yards.']),
    T('Call the Shot', 'Five shots at one target: low draw, high fade, stock, low fade, high draw. Call every one.',
      ['5 of 5 match the call.', '5 of 5 match the call and hit the green.', '5 of 5 match the call, inside 40 feet.']),
    T('Par-3 Simulator', 'Play 5 Championship Course par 3s from the range: right club, right target, one ball each.',
      ['5 of 5 on the green or fringe.', '5 of 5 on the green.', '5 of 5 on the green, inside 40 feet.']),
    T('Center of the Green', 'Ignore the flag. Five irons at the middle of a green 160 yards away.',
      ['5 of 5 inside 12 paces of center.', '5 of 5 inside 10 paces.', '5 of 5 inside 8 paces.']),
    T('Long Iron Test', 'Five balls with your longest iron or hybrid at a target 180 yards or more away.',
      ['5 of 5 within 20 yards of the target.', '5 of 5 within 15 yards.', '5 of 5 within 10 yards.']),
  ]),
  ('Wedges', [
    T('Wedge Matrix', 'One wedge each to 50, 75, 100, 75 and 50 yards.',
      ['5 of 5 inside 25 feet.', '5 of 5 inside 20 feet.', '5 of 5 inside 15 feet.']),
    T('Wedge Clock', "Five wedges: 9 o'clock, 10 o'clock, full, 10 o'clock, 9 o'clock. Know your carry for each before you start.",
      ['5 of 5 within 6 yards of your number.', '5 of 5 within 5 yards.', '5 of 5 within 3 yards.']),
    T('Up the Ladder', 'One wedge each to 40, 50, 60, 70 and 80 yards.',
      ['5 of 5 inside 25 feet.', '5 of 5 inside 20 feet.', '5 of 5 inside 15 feet.']),
    T('Partner Call', 'A teammate calls a number between 40 and 110 yards. One ball per call, 5 calls.',
      ['5 of 5 inside 25 feet.', '5 of 5 inside 20 feet.', '5 of 5 inside 15 feet.']),
    T('Low Spinner', 'Five low, checking wedges from 60 yards.',
      ['5 of 5 inside 25 feet.', '5 of 5 inside 20 feet.', '5 of 5 inside 15 feet.']),
    T('Front Edge', 'A front pin from 70 yards: carry the front edge and stop it near the flag. 5 balls.',
      ['5 of 5 on the green, inside 30 feet.', '5 of 5 inside 25 feet.', '5 of 5 inside 20 feet.']),
    T('Five Numbers', 'One wedge each to 50, 80, 75, 60 and 90 yards.',
      ['5 of 5 inside 25 feet.', '5 of 5 inside 20 feet.', '5 of 5 inside 15 feet.']),
  ]),
  ('Course game', [
    T('Close It Out', 'Play the closing hole on the Harmon Course with your full routine. One ball. No mulligans.',
      ['Par or better.', 'Par or better, two times in a row.', 'Birdie.'], 'Do the workout again and replay the hole.'),
    T('Two-Hole Match', 'Play holes 1 and 2 on the Harmon Course against a teammate, match play.',
      ['Win or halve the match.', 'Win the match.', 'Win the match 2 up.'], 'The loser does the workout again.'),
    T('Par-3 Pressure', 'Play 3 holes on the Harmon Course, one ball each.',
      ['1 over or better.', 'Even par or better.', '1 under or better.'], 'Do the workout again and replay all 3.'),
    T('Fairways and Greens', 'Play the first 2 holes of the Championship Course. Count fairways and greens.',
      ['4 of 4.', '4 of 4, par on both.', '4 of 4, one birdie.'], 'Do the workout again and replay both holes.'),
    T('Strike 5', 'Run to Harmon #5 and play it with one ball.',
      ['Par or better.', 'Par or better, one putt.', 'Birdie.'], 'Do the workout again and replay it.'),
    T('Worst Ball', 'Play 2 holes on the Harmon Course worst-ball: hit two of every shot and play the worse one.',
      ['Bogey or better on both.', 'Par on one of the two.', 'Par on both.'], 'Do the workout again and replay both holes.'),
    T('Score to Beat', 'Play 3 Harmon holes. Beat the score your coach posts before you start.',
      ['Tie or beat the score.', 'Beat the score.', 'Beat it by 2.'], 'Do the workout again and replay all 3.'),
  ]),
]

# ---------- THURSDAY: short game ----------
# Gate rule: 10 balls, 9 of 10. One miss allowed; a second miss starts the task over.
THU_FAIL = 'One miss is allowed. A second miss starts it over: repeat the workout, then go again from ball 1.'
THU = [
  ('Chipping', [
    T('Chip-Off', 'Chip from 10 spots around a green, one ball each.',
      ['9 of 10 inside 6 feet.', '9 of 10 inside 5 feet.', '9 of 10 inside 4 feet.']),
    T('Up and Down', 'Ten balls off the green. Chip and putt every one out.',
      ['9 of 10 up and down from the fringe.', '9 of 10 up and down from the rough.', '9 of 10 up and down from a tough spot your coach picks.']),
    T('Three Clubs', 'Same spot, same flag, 10 balls. Rotate a 7-iron, a 9-iron and a sand wedge.',
      ['9 of 10 inside 6 feet.', '9 of 10 inside 5 feet.', '9 of 10 inside 4 feet.']),
    T('Landing Spot', 'Lay a towel 3 feet onto the green. Land every chip on the towel. 10 balls.',
      ['9 of 10 land on the towel.', '9 of 10 land on it and finish inside 6 feet.', '9 of 10 land on it and finish inside 4 feet.']),
    T('Around the World', 'Chip from 10 spots in a circle around one hole.',
      ['9 of 10 inside 6 feet.', '9 of 10 inside 5 feet.', '9 of 10 inside 4 feet.']),
    T('Chip-In Hunt', 'Ten chips from 5 different lies around one hole, two from each.',
      ['9 of 10 inside 6 feet.', '9 of 10 inside 5 feet, and hole one.', '9 of 10 inside 4 feet, and hole one.']),
    T('Bad Lies', 'Ten chips from bad lies: sitting down, downhill, tight and into the grain.',
      ['9 of 10 inside 8 feet.', '9 of 10 inside 6 feet.', '9 of 10 inside 5 feet.']),
  ]),
  ('Bunker + pitching', [
    T('Sand Save', 'Ten balls from a greenside bunker.',
      ['9 of 10 out and inside 15 feet.', '9 of 10 inside 10 feet.', '9 of 10 inside 8 feet.']),
    T('Out First Time', 'Ten bunker shots from 10 different lies.',
      ['9 of 10 out and on the green.', '9 of 10 inside 12 feet.', '9 of 10 inside 8 feet.']),
    T('Pitch Ladder', 'Pitch to 20, 30, 40, 30 and 20 yards, then do it again. 10 balls.',
      ['9 of 10 inside 12 feet.', '9 of 10 inside 10 feet.', '9 of 10 inside 8 feet.']),
    T('Flop and Run', 'Ten balls to one flag, alternating a high flop and a low runner.',
      ['9 of 10 inside 10 feet.', '9 of 10 inside 8 feet.', '9 of 10 inside 6 feet.']),
    T('Long Bunker', 'Ten balls from a bunker 30 to 50 yards from the flag.',
      ['9 of 10 on the green.', '9 of 10 inside 30 feet.', '9 of 10 inside 20 feet.']),
    T('Line in the Sand', 'Draw a line in the sand. Ten swings: the club must enter just behind the line.',
      ['9 of 10 enter within 2 inches behind the line.', '9 of 10 within 1 inch.', '9 of 10 within 1 inch, with a ball on the line.']),
    T('Short-Sided', 'Ten balls just off the green to a tight pin with little green to work with.',
      ['9 of 10 inside 8 feet.', '9 of 10 inside 6 feet.', '9 of 10 inside 5 feet.']),
  ]),
  ('Putting', [
    T('The Hyped 4-Footer', 'Ten putts around the clock at one hole.',
      ['9 of 10 from 4 feet.', '9 of 10 from 5 feet.', '9 of 10 from 6 feet.']),
    T('Lag Zone', 'Ten putts from 30 to 50 feet, a new distance every putt.',
      ['9 of 10 inside 3 feet.', '9 of 10 inside 30 inches.', '9 of 10 inside 2 feet.']),
    T('Ladder Putts', 'Ten putts up the ladder, two from each of 5 rungs a foot apart.',
      ['9 of 10 made, rungs 3 to 7 feet.', '9 of 10 made, rungs 4 to 8 feet.', '9 of 10 made, rungs 5 to 9 feet.']),
    T('Make 10', 'Ten putts, a new spot around the hole every putt.',
      ['9 of 10 from 5 feet.', '9 of 10 from 6 feet.', '9 of 10 from 7 feet.']),
    T('Two-Putt Test', 'Play 10 holes on the putting green, a new hole every time.',
      ['9 of 10 two-putts or better from 20 to 30 feet.', '9 of 10 from 30 to 40 feet.', '9 of 10 from 40 to 50 feet.']),
    T('The Gate', 'Two tees as a gate a foot in front of the ball. Ten putts through the gate.',
      ['9 of 10 through the gate and in from 5 feet.', '9 of 10 from 6 feet.', '9 of 10 from 7 feet.']),
    T('Pressure Circle', 'Ten balls in a circle around the hole. Make 9 to clear the circle.',
      ['9 of 10 from 4 feet.', '9 of 10 from 5 feet.', '9 of 10 from 6 feet.']),
  ]),
  ('Course game', [
    T('Up-and-Down Tour', 'Play 3 Harmon holes. Miss each green on purpose, then get up and down.',
      ['2 of 3.', '2 of 3, no 3-putts.', '3 of 3.'], 'Do the workout again and replay all 3.'),
    T('Scramble Score', 'Play 3 Harmon holes. Drop off the green after every tee shot and play in.',
      ['1 over or better.', 'Even par or better.', '1 under or better.'], 'Do the workout again and replay all 3.'),
    T('Wedge and Putter', 'Play 3 Harmon holes with only a wedge and a putter.',
      ['2 over or better.', '1 over or better.', 'Even par or better.'], 'Do the workout again and replay all 3.'),
    T('Two-Club Challenge', 'Play 2 Harmon holes with any 2 clubs you choose.',
      ['Bogey or better on both.', 'Par on one.', 'Par on both.'], 'Do the workout again and replay both holes.'),
    T('Bunker Start', 'Play one Harmon hole three times, starting each ball from the greenside bunker.',
      ['2 pars.', '2 pars, no bogeys.', '3 pars.'], 'Do the workout again and play all 3 again.'),
    T('Last Putt Wins', 'A 6-hole match on the putting green against a teammate.',
      ['Win or halve.', 'Win the match.', 'Win by 2.'], 'The loser does the workout again.'),
    T('Hole-Out Challenge', 'From 20 yards off a Harmon green, play until you hole out. Three balls, count every stroke.',
      ['9 strokes or fewer.', '8 strokes or fewer.', '7 strokes or fewer.'], 'Do the workout again and play 3 more.'),
  ]),
]

# Apply the gate rule's Miss line to every range task (course games keep their own).
for _lib, _fail in ((TUE, TUE_FAIL), (THU, THU_FAIL)):
    for _slot, _tasks in _lib:
        if _slot != 'Course game':
            for _t in _tasks:
                _t['fail'] = _fail

# ---------- WEDNESDAY: workout + 4 games ----------
def G(name, text, wins):
    return dict(game=name, text=text, wins=wins)

HARMON = [  # Harmon Course: the short par 3 course
  G('Par-3 Pressure', 'Play 6 holes, one ball, full routine on every shot.', ['2 over or better.', '1 over or better.', 'Even par or better.']),
  G('Pin Hunter', 'Play 5 holes, one ball, full routine. Hit every green.', ['5 of 5 greens.', '5 of 5 greens, inside 30 feet.', '5 of 5 greens, inside 20 feet.']),
  G('Worst Ball', 'Play 6 holes hitting two balls every shot. Play the worse one.', ['6 over or better.', '4 over or better.', '3 over or better.']),
  G('One Club', 'Play 6 holes with one club and your putter.', ['4 over or better.', '3 over or better.', '2 over or better.']),
  G('Match Play', 'A 6-hole match against a teammate.', ['Win or halve.', 'Win the match.', 'Win 2 up or better.']),
  G('Up-and-Down Only', 'Play 5 holes. Miss every green on purpose, then get up and down.', ['5 of 5 from the fringe.', '5 of 5 from the rough.', '5 of 5 short-sided.']),
  G('Bogey Out', 'Start with 6 points. Lose 1 for every bogey or worse, gain 1 for every birdie. 9 holes.', ['Finish on 3 or more.', 'Finish on 4 or more.', 'Finish on 6 or more.']),
  G('Partner Picks', 'Play 6 holes. Your partner picks your tee and your club on every hole.', ['3 over or better.', '2 over or better.', '1 over or better.']),
]
CHAMP = [  # Championship Course
  G('Fairways and Greens', 'Play 5 holes, one ball, full routine. Count fairways and greens.', ['5 of 5 tee shots in play.', '5 of 5 fairways.', '5 of 5 fairways and 5 of 5 greens.']),
  G('Par-5 Attack', 'Play every par 5 on the course, one ball, a full plan for each.', ['Even par or better.', '1 under or better.', '2 under or better.']),
  G('Stableford 9', 'Play 9 holes. Bogey 1 point, par 2, birdie 3, eagle 4.', ['14 points.', '16 points.', '18 points.']),
  G('No Driver', 'Play 6 holes without your driver.', ['3 over or better.', '2 over or better.', '1 over or better.']),
  G('Finish Strong', 'Play the last 3 holes as if you are 1 up in a tournament.', ['1 over or better.', 'Even par or better.', 'Even par, no bogeys.']),
  G('Better Ball', 'Two against two, 6 holes, better-ball match play.', ['Win or halve.', 'Win the match.', 'Win 2 up or better.']),
  G('Recovery Game', 'Play 6 holes. Every tee shot, drop the ball in the rough or behind a tree and play on.', ['5 over or better.', '4 over or better.', '3 over or better.']),
  G('Beat Your Nine', 'Play 9 holes and beat your last 9-hole score on the Championship Course.', ['Tie it.', 'Beat it by 1.', 'Beat it by 2.']),
]

# ---------- FRIDAY ----------
DEFENSE_Q = [
  'Where did you lose the most shots, and why?',
  'Walk us through your worst hole. What was the decision that started it?',
  'How many tee shots found the fairway, and where did the misses go?',
  'Which approach shots missed the green, and on which side?',
  'Every up-and-down chance: which ones did you convert, and what happened on the rest?',
  'How many 3-putts? Show us the first putt on each.',
  'What was your plan on the par 5s, and did you stick to it?',
  'Name the 3 shots you would play differently. What would you hit instead?',
  'When did your score turn? What were you thinking on the next tee?',
  'How did you handle the first 3 holes and the last 3 holes?',
  'Penalty shots and doubles: where did they come from?',
  'Which club cost you the most shots? Prove it with your stats.',
  'Wedges inside 100 yards: how close did you finish on average?',
  'Where did you play too aggressive, and where too safe?',
  'What did your pre-shot routine look like under pressure?',
  'Putts inside 6 feet: how many did you make?',
  'Defend your target on every tee shot on the back nine.',
  'Your best hole: what did you do right that you can repeat?',
  'Compare this round to your last one. What changed?',
  'If you replayed this round tomorrow, what would your score be and why?',
  'Season review: what is the biggest change in your scoring since January?',
]
PLAN = [
  ('Your scoring baseline', ['Set your 9 and 18-hole scoring targets for the season.', 'Pick the stat you most need to improve.']),
  ('Tee-shot strategy', ['Choose a club and a target line for every tee on your next course.', 'Mark the trouble you must avoid.']),
  ('Par-3 plan', ['Pick the safe side of every par-3 green.', 'Set your rule for when to aim at the flag.']),
  ('Par-5 plan', ['Decide which par 5s you go for in two.', 'Set your favorite lay-up number.']),
  ('Your miss', ["Know your miss with driver and irons.", 'Plan every hole around it.']),
  ('Wedge numbers', ['Fill in your carry yardages from 40 to 120 yards.', 'Choose your stock shot for each number.']),
  ('First tee plan', ['Write the routine you will use on the first tee.', 'Pick your opening club and target.']),
  ('Recovery rules', ['Set your rules for getting out of trouble.', 'When to take your medicine and chip out.']),
  ('Green reading', ['Read the slopes on your home greens.', 'Mark where you never want to leave the ball.']),
  ('Tournament week', ['Build your practice plan for a tournament week.', 'Plan your practice round notes.']),
  ('Wind and weather', ['Adjust your clubbing for wind and cold.', 'Pick your knock-down number.']),
  ('Closing holes', ['Plan the last 3 holes of your next course.', 'Choose the shots you trust under pressure.']),
  ('Course notes', ['Build a yardage-book page for your 3 hardest holes.', 'Note pin positions to attack and avoid.']),
  ('Scoring zones', ['Plan how to make more birdies inside 120 yards.', 'Pick the holes you can attack.']),
  ('Bogey avoidance', ['Find the holes that produce your doubles.', 'Plan a bogey-proof strategy for each.']),
  ('Mental plan', ['Write your reset routine after a bad shot.', 'Choose one thought for every swing.']),
  ('Match-play plan', ['Plan when to attack and when to make your opponent play.', 'Set your rules for conceding putts.']),
  ('Travel and new courses', ['Build a plan for a course you have never seen.', 'Your practice-round checklist.']),
  ('Peak week', ['Plan your practice for the week before a big event.', 'Set your rest and recovery days.']),
  ('Summer schedule', ['Map out your tournaments for the summer.', 'Set a scoring goal for each one.']),
  ('Season wrap-up', ['Compare your stats now with January.', 'Set your goals for the summer.']),
]
TOUCH = [
  ('Setup and alignment', 'Grip, posture and aim checked by the coaches.'),
  ('Driver contact', 'Strike location and launch with the driver.'),
  ('Iron contact', 'Ball-first contact and divot pattern.'),
  ('Wedge distance control', 'Swing length and carry numbers with every wedge.'),
  ('Putting start line', 'Face angle and start line inside 10 feet.'),
  ('Tempo', 'Rhythm from the first tee to the last.'),
  ('Shot shaping', 'Fades and draws on demand.'),
  ('Bunker play', 'Entry point and speed from the sand.'),
  ('Chipping technique', 'Low-point control and landing spots.'),
  ('Speed on the greens', 'Lag putting from 30 feet and beyond.'),
  ('Trouble shots', 'Punches, knock-downs and shots from bad lies.'),
  ('Pre-shot routine', 'One routine for every shot, timed.'),
  ('Driver dispersion', 'Tightening your driver pattern.'),
  ('Long irons and hybrids', 'Contact and height with your longest clubs.'),
  ('Pitching', 'Trajectory control from 20 to 50 yards.'),
  ('Short putts', 'Holing out under pressure from 3 to 6 feet.'),
  ('Wind shots', 'Flighting the ball down.'),
  ('Your miss', 'Fixing the shot that cost you the most this month.'),
  ('Scoring clubs', 'Wedges and putter, the clubs that score.'),
  ('Tournament prep', 'Sharpening everything for summer events.'),
  ('Season check', 'Everything the coaches have seen since January.'),
]

ADVICE = [
  'Scoring well with an elevated heart rate is a skill. Train it, and the last holes of a tournament feel normal.',
  'Every ball gets your full routine. Practice the way you want to play.',
  'Miss in the right place. Good players manage their misses.',
  'Know your numbers. Guessing costs shots.',
  'Pick a small target on every shot. Aim small, miss small.',
  'Get up and down and you never fall out of a round.',
  'The scorecard does not ask how. It asks how many.',
  'Commit to the shot you chose. Doubt is the miss.',
  'Hit the middle of the green and you will make more birdies than you think.',
  'When your heart is pounding, slow down your routine, not your swing.',
  'Practice your weaknesses. Play with your strengths.',
  'Every short putt matters as much as your best drive.',
  'Distance control wins more than distance.',
  'Bogeys happen. Doubles are choices.',
  'Win the next shot. That is the only one you can play.',
  'Competition shows you the truth about your game.',
  'Your routine is the one thing you control under pressure.',
  'Great wedge players get more out of bad days.',
  'A plan only works if you stick to it for 18 holes.',
  'Speed first on the greens. Line second.',
  'Finish the season stronger than you started it.',
]
