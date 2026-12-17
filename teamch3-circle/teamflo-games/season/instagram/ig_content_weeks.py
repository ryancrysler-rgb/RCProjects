# @teamflogolf posts for Weeks 3-21 (Days 9-84). Same rules as ig_content.py:
# the goal for the day, the mindset and the 1% - never the drills, games or tasks.
# Each week is (theme, [Tue, Wed, Thu, Fri]); each day is (headline, mindset, one_percent).
WEEKS = [
  ('Foundation · Routine', [
    ('Same Routine | Every Time', 'Big shot, small shot, first tee, last hole. The routine does not change, so neither does the swing.', 'One more full routine.'),
    ('Slow Down | to Score', 'Rushed shots cost the most. Breathe, see it, then go.', 'One more breath before the big ones.'),
    ('Earn the | Easy Ones', 'Tap-ins are built on the boring stuff nobody films.', 'One more putt inside three feet.'),
    ('Know Your | Numbers', 'Your round already told you the truth. Today we listen to it.', 'One more stat you actually know.'),
  ]),
  ('Foundation · Balance', [
    ('Hold Your | Finish', 'Balance is the tell. Hold the finish until the ball lands.', 'One more finish held to the end.'),
    ('Smart Is | Aggressive', 'Fat side of the green is not playing scared. It is playing to win.', 'One more ball on the fat side.'),
    ('Soft Hands | Strong Mind', 'Tension kills touch. Grip it light, think it clear.', 'One more soft landing.'),
    ('Honest | Scorecard', 'Write down what happened, not what almost happened.', 'One more honest answer.'),
  ]),
  ('Foundation · Patience', [
    ('Patience | Pays', 'The swing you want shows up after the reps you skip. Do not skip them.', 'One more rep done right.'),
    ('Take Your | Par', 'Not every hole is a birdie hole. Know which ones are.', 'One less forced shot.'),
    ('Make the | Next One', 'Missed the last one. So what. This one is the only one that counts.', 'One more putt hit with conviction.'),
    ('Learn From | Every Miss', 'A miss is information. A repeated miss is a choice.', 'One less repeated mistake.'),
  ]),
  ('Foundation · Precision', [
    ('Aim Small | Miss Small', 'A target the size of a flag, not the size of a fairway.', 'One tighter target.'),
    ('Pick a | Spot', 'Every shot on the course gets a landing spot before it gets a swing.', 'One more spot picked on purpose.'),
    ('Land It on | the Dime', 'The short game is about one thing: where the ball lands first.', 'One more chip on its spot.'),
    ('Every Shot Has | a Reason', 'Club, line, target. If you can explain it, you can defend it.', 'One more shot you can explain.'),
  ]),
  ('Foundation · Phase One Complete', [
    ('Built From | the Ground Up', 'Seven weeks of foundation. The base is poured. Now we stand on it.', 'One more swing you trust.'),
    ('Play | Your Game', 'Not your partner\'s game. Not the tour player\'s game. Yours.', 'One more shot that fits your game.'),
    ('The Little Things | Are Big', 'Scoring happens inside 50 yards. Every week. No exceptions.', 'One more ball inside the circle.'),
    ('Foundation | Laid', 'Phase one is done. We know who we are. Now we build.', 'One step closer to the next level.'),
  ]),
  ('Build · Pressure', [
    ('Pressure Is | a Privilege', 'If it feels big, it means you are in the right place.', 'One more shot under a real heartbeat.'),
    ('Feel It | Hit It', 'Nerves are not the enemy. Freezing is. Feel it and go anyway.', 'One more swing through the nerves.'),
    ('Pressure | Putts', 'The putt that matters is the one in front of you.', 'One more must-make made.'),
    ('Handle | the Moment', 'We look at the moments that got big last round. Then we shrink them.', 'One calmer moment next round.'),
  ]),
  ('Build · Speed', [
    ('Swing | Free', 'Speed comes from freedom, not force. Let it go.', 'One more ball hit at full speed.'),
    ('Speed With | a Plan', 'Hit it far when the hole says so. Not when your ego does.', 'One more driver used wisely.'),
    ('Quick Feet | Soft Hands', 'Athletic around the greens. Ready, light, reactive.', 'One more crisp contact.'),
    ('Distance Is | a Weapon', 'Length is only an advantage if you know where it is going.', 'One more wedge into a par 4.'),
  ]),
  ('Build · Distance Control', [
    ('Know Your | Yardages', 'Not roughly. Exactly. Carry numbers win tournaments.', 'One more number dialed in.'),
    ('Pin High | Every Time', 'Most misses are short. Fix the number, fix the score.', 'One more ball pin high.'),
    ('Control the | Controllables', 'Pace, landing spot, commitment. The rest is out of your hands.', 'One more pace-perfect putt.'),
    ('Numbers | Do Not Lie', 'Your round has the data. We read it together.', 'One more gap closed.'),
  ]),
  ('Build · Scrambling', [
    ('Recover | Fast', 'Bad swing, next swing. The best players forget quickly.', 'One faster reset.'),
    ('Find a | Way', 'Trees, bunkers, bad lies. Golf is not fair. Score anyway.', 'One more par from nowhere.'),
    ('Scramblers | Score', 'Every great round has three saves nobody remembers. You will.', 'One more scramble converted.'),
    ('Save | the Round', 'We look at where it slipped and how to grab it back next time.', 'One less blow-up hole.'),
  ]),
  ('Build · Course Management', [
    ('Play the | Percentages', 'Hit the shot you can hit nine out of ten times.', 'One more high-percentage play.'),
    ('Think | Like a Pro', 'Every hole has a plan. Tee to green, before you tee it up.', 'One more hole played to a plan.'),
    ('Leave It | Below the Hole', 'Uphill putts are free putts. Plan your miss before you chip.', 'One more uphill putt.'),
    ('Strategy | Wins', 'Better decisions beat better swings. Every time.', 'One less bad decision.'),
  ]),
  ('Build · Resilience', [
    ('Bounce | Back', 'Bogey is not the problem. The next hole is the answer.', 'One more bounce-back birdie.'),
    ('Next | Shot', 'The only shot that matters is the next one. Make it great.', 'One more next shot played clean.'),
    ('Stay | in It', 'Rounds turn on one chip. Be ready when it comes.', 'One more momentum save.'),
    ('Tough | Rounds Teach', 'A tough round is not wasted if you learn from it.', 'One lesson taken from a bad day.'),
  ]),
  ('Build · Phase Two Complete', [
    ('Iron | Sharpens Iron', 'Train next to people better than you. Then catch them.', 'One more rep with the group.'),
    ('Team | Over Me', 'We push each other on the course. We pick each other up off it.', 'One more teammate pushed.'),
    ('Built for | Big Moments', 'Fourteen weeks in. The short game is ready for it.', 'One more clutch save.'),
    ('Built. | Now Compete.', 'Phase two is done. The foundation holds. Time to go win.', 'One step from the next level.'),
  ]),
  ('Compete · Start Fast', [
    ('Start | Fast', 'First three holes set the tone. Be ready from the first swing.', 'One better opening hole.'),
    ('Win the | Day', 'Every game has a winner today. Be it.', 'One more match won.'),
    ('Sharp | From the Start', 'No warm-up rounds. Every chip counts from the first one.', 'One more first-try save.'),
    ('Fast | Starts Win', 'We look at how the round started and why.', 'One better first three holes.'),
  ]),
  ('Compete · Finish Strong', [
    ('Finish | Strong', 'The last swing of the day matters as much as the first.', 'One more strong finish.'),
    ('Close | It Out', 'Hold the lead. Make them chase. Do not give it back.', 'One more lead protected.'),
    ('Closers | Make Putts', 'Late in the round, the hole gets smaller for some. Not for us.', 'One more late putt holed.'),
    ('Last Three | Holes', 'We look at the finish of every round. That is where trophies live.', 'One better closing stretch.'),
  ]),
  ('Compete · Trust', [
    ('Trust | It', 'The work is done. Stop fixing. Start playing.', 'One more swing with no thoughts.'),
    ('Play | Free', 'Results come when you stop guarding against them.', 'One more aggressive line taken.'),
    ('See It | Roll It', 'Read it once. See it go in. Roll it.', 'One more putt with total trust.'),
    ('Trust the | Process', 'The process built this. Results are coming.', 'One more good process round.'),
  ]),
  ('Compete · Momentum', [
    ('Ride the | Wave', 'Good stretches come in waves. When one starts, keep it rolling.', 'One more birdie in a row.'),
    ('Make | Them Feel It', 'Pressure is a two-way street. Put some on the other side.', 'One more shot that wins a hole.'),
    ('Momentum | Saves', 'One great up-and-down can turn a whole round around.', 'One more turning-point save.'),
    ('Keep | Climbing', 'Every round is data. Every week the line goes up.', 'One better round average.'),
  ]),
  ('Compete · Clutch', [
    ('Clutch | Is Trained', 'Nobody is born clutch. They repped it until it was normal.', 'One more clutch swing.'),
    ('Want the | Ball', 'When the match is on the line, ask for the shot.', 'One more big moment wanted.'),
    ('Ice | in the Veins', 'Slow heart, clear eyes, firm stroke.', 'One more pressure putt holed.'),
    ('Prove | It', 'We defend the shots that mattered most.', 'One more big shot proven.'),
  ]),
  ('Compete · Peak', [
    ('Peak | Week', 'Twenty weeks in. Strongest, fastest, sharpest yet.', 'One more personal best.'),
    ('Play to | Win', 'Not to finish top ten. To win.', 'One more round played to win.'),
    ('Sharpest | Yet', 'The short game we built is the edge. Use it.', 'One more save to win.'),
    ('Ready | for More', 'One week left. We look at how far the game has come.', 'One more reason to believe.'),
  ]),
  ('Compete · The Summit', [
    ('Final | Week', 'The last Tuesday of the season. Leave nothing on the range.', 'One more best effort.'),
    ('Last | Games', 'The final course games of the season. Winners and losers, one more time.', 'One more win to end on.'),
    ('Finish | the Climb', 'Every chip, every putt, every rep for 21 weeks. One more day.', 'One more save for the season.'),
    ('84 Days | 1% Better', 'Eighty-four sessions. One percent at a time. Look how far it goes.', 'Eighty-four days better.'),
  ]),
]
