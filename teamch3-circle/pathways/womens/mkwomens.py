"""Women's pathway handouts and Instagram slides: LPGA, LET, Asia. Reuses build() from ../china/mkchina.py. Needs brand fonts in ./f/. Then: node r.js"""
code=open('../china/mkchina.py').read(); g={}
src=code[:code.index("build('../asia/Asia.html'")].replace('assert "Japan" not in s and','assert')  # the Asia sheet mentions Japan on purpose
exec(src,g)
P={}
P['LPGA']=dict(sub="Three stages of qualifying. Last year you could play the first two in Florida. Aim for the 2028 season.",
stats=[("Top 25","and ties earned LPGA status at the 2026 final stage"),("15","LPGA cards a year through the Epson Tour"),("4","Epson Tour events in Florida this March")],
rows=[("Jan 5 – May 28","TeamFLO","Build the game: 21 weeks, 84 sessions."),
("March","See the standard up close","The Epson Tour plays Atlantic Beach Mar 4–6, Melbourne Mar 11–13, Longwood <span style='white-space:nowrap'>Mar 19–21</span> and Lakeland Mar 25–27."),
("Apr 12 – May 17","Option: U.S. Women’s Open qualifying","Entries close March 31. Handicap 2.4 or better."),
("June – Aug","Compete all summer","Play every week you can, and enter Q-Series. Late entries are not accepted."),
("Sept – Oct","Q-Series, stages one and two","Last year: 54 holes in late September, with Daytona Beach one of three sites, then 72 holes at Venice, Florida. Finish all 72 to earn Epson Tour status."),
("Nov, then 2028","Final stage, then the tour","90 holes in Mobile, Alabama last year. The top 25 and ties earned LPGA status.")],
train=[("Fast start.","Shoot 16 over in either of the first two rounds and you’re out."),("Long weeks.","Practice 54, 72 and 90 holes."),("Fitness.","You walk stages two and three.")],
budget=[("Stage one:","$3,000."),("Stage two:","$3,500 more. The final adds nothing."),("U.S. Women’s Open qualifying:","$215."),("Who can enter:","age 17, handicap 2.0 or a world or college ranking. For the final, be 18 and a pro.")],
note="<strong>No data yet:</strong> 2027 Q-Series dates, sites and fees. Everything shown for Q-Series is from 2026, when stage two moved to November after bad weather. College players: ask your compliance office before you enter. Confirm with the tour. Travel is extra.")
P['LET']=dict(sub="Qualify for the Ladies European Tour in December, with CH3 Dubai as your fall base.",
stats=[("22","players earned full cards in December 2026"),("Top 7","on the Access Series move up to the LET"),("27+","LET events planned for 2027")],
rows=[("Jan 5 – May 28","TeamFLO","Build the game: 21 weeks, 84 sessions."),
("June – Aug","Compete all summer","Play every week you can, at home or in Europe."),
("Sept – Nov","Base at CH3 Dubai","Train with Mike Bolt and the CH3 Dubai team. Entries closed in October for Bangkok and November 9 for Morocco last time."),
("Nov or Dec","LET pre-qualifier","54 holes, no cut. Last time you could play in Bangkok (Nov 18–20) or Marrakech, Morocco (Dec 10–12)."),
("December","LET final qualifier, Marrakech","90 holes. The top 20 and ties earn full cards, and more players earn a lower category."),
("2028","Play the LET or the Access Series","The LET Access Series had 19 events in 2026. Its top 7 earned LET cards for 2027.")],
train=[("Three rounds.","No cut in the pre-qualifier, so every shot counts."),("Stay in it.","36 over after two rounds and you’re out."),("Fitness.","You walk. No carts."),("The road.","Solo practice rounds, your own notes.")],
budget=[("Pre-qualifier:","€1,500 in 2025."),("Final qualifier:","€1,500 in 2025."),("Who can enter:","age 18 by January 1. Amateurs can play both stages with a handicap of 2.0 or better."),("Visas:","check each country’s rules before you book.")],
note="<strong>No data yet:</strong> 2027 Q-School dates, sites and fees. We also couldn’t find the 2026 fee. Dates shown are from 2026; fees, format and entry rules are from 2025. College players: ask your compliance office before you enter. Confirm with the tour. Travel is extra.")
P['Asia']=dict(title="The Women’s<br>Asia pathway",sub="Four ways onto a tour, three of them in Thailand last year, with CH3 Thailand as your base.",
stats=[("40","Thai LPGA cards at the 2026 <span style='white-space:nowrap'>Q-School</span>"),("30","China LPGA cards at the January 2026 Q-School"),("No. 1","at Korea’s Bangkok qualifier earns a full KLPGA card")],
rows=[("Jan 5 – May 28","TeamFLO","Build the game: 21 weeks, 84 sessions."),
("June – Aug","Base at CH3 Thailand","Train with Joe Marshall and the CH3 Thailand team at Robinswood, near Bangkok."),
("August","Korea’s international qualifier, Bangkok","72 holes, for players from outside Korea. In 2026, places 2 to 10 earned spots on the Dream Tour, Korea’s second tour."),
("November","LET pre-qualifier, Bangkok","54 holes at Lotus Valley, Nov 18–20 in 2026. A route to the Ladies European Tour."),
("January 2028","China LPGA Q-School, Hainan","72 holes. This season’s is January 13–18. The top 30 earned cards in 2026."),
("March 2028","Thai LPGA Q-School","36 holes at Hua Hin in 2026, for professionals only. About 18 events a season.")],
train=[("Fast start.","An 89 in round one in Thailand, or an 88 in any round in China, and you’re out."),("Heat.","Build up to walking 18 in it. Plan your water."),("The road.","Solo practice rounds, your own notes.")],
budget=[("Thailand:","2,500 baht. Professionals, age 15 or older."),("Korea:","$50. Age 18 or older."),("China:","6,000 yuan for foreign players. Age 16 or older. Passing ends amateur status."),("Japan:","you must pass Japan’s pro test first.")],
note="<strong>No data yet:</strong> the next Korea, LET, China and Thai dates and fees, and Japan’s pro test dates. What’s shown is from 2026; China’s fee and entry rules are from 2025. College players: ask your compliance office before you enter. Visas: check each country’s rules. Confirm with each tour before you enter or book. Travel is extra.")
for k,d in P.items():
    g.update(ROWS=d['rows'],STATS=d['stats'],TRAIN=d['train'],BUDGET=d['budget'],NOTE=d['note'],SUB=d['sub'])
    for a,o in(('Asia.html',k+'.html'),('AsiaInstagram.html',k+'Instagram.html')):
        s=g['build']('../asia/'+a,o) or open(o).read()
        t=d.get('title','The %s<br>pathway'%k)
        s=s.replace('The China<br>pathway',t).replace('The China<br>Pathway',t).replace('TeamFLO China Pathway','TeamFLO Women’s %s Pathway'%k).replace('TeamFLO player handout, 2027','TeamFLO women’s pathways, 2027')
        assert t in s,(k,a); open(o,'w').write(s)
