"""India Pathway handout, Instagram slides and Story. Reuses build() from ../china/mkchina.py. Needs brand fonts in ./f/. Then: node r.js"""
import re
code=open('../china/mkchina.py').read(); g={}
exec(code[:code.index("build('../asia/Asia.html'")],g)
g['ROWS']=[("Jan 5 – May 28","TeamFLO","Build the game: 21 weeks, 84 sessions."),
("June – Aug","Compete all summer","Play every week you can. Q-School entries closed September 12 last time, so sign up early."),
("September","Base at CH3 Dubai","Train with Mike Bolt and the CH3 Dubai team. India is a short flight away."),
("October","PGTI Q-School, India","36 holes, then a 72-hole final. Last time, 48 full cards were on offer. Miss out and you may still get some starts."),
("Nov – March","Play the winter season","Fly in from Dubai. This season has five events before New Year and seven more by March."),
("To Oct 2028","Play for No. 1","The 2026 No. 1 earned a DP World Tour card, and that tour leads on to the PGA Tour.")]
g['STATS']=[("48","full cards on offer at the last <span style=\"white-space:nowrap\">Q-School</span>"),("No. 1","in 2026 earned a DP World Tour card"),("12","events from November to March this season")]
g['TRAIN']=[("Fast start.","Shoot 16 over in round one and you’re out."),("Two stages.","Practice 36 holes, then 72."),("Heat.","Build up to walking 18 in it. Plan your water."),("The road.","Solo practice rounds, your own notes.")]
g['BUDGET']=[("Q-School:","30,000 rupees. Late entries pay double."),("Membership:","15,000 rupees a year."),("Visa.","Check the rules for India and the UAE before you book. Playing for money may need a different visa. Ask first.")]
g['NOTE']="PGTI is the Professional Golf Tour of India. Q-School dates, format, fees and cards are from past seasons, and the next season’s dates and rewards are not announced. Confirm with the tour before you enter or book. Travel is extra."
SUB=g['SUB']="A full year of golf in India, from November to October. Aim for Q-School this fall."
for a,b in(('Asia.html','India.html'),('AsiaInstagram.html','IndiaInstagram.html')):
    s=g['build']('../asia/'+a,b).replace("The China<br>","The India<br>").replace("TeamFLO China Pathway","TeamFLO India Pathway"); assert "China" not in s; open(b,'w').write(s)
ig=s
L=[("Jan 12 – 15","Shashi Ruia Memorial","Mumbai",0),("Jan 19 – 22","Chhattisgarh Open","Naya Raipur",0),("Feb 16 – 19","Asian Development Tour event","Clover Greens, Tamil Nadu",0),("Feb 23 – 26","Asian Development Tour event","Zion Hills, near Bengaluru",0),("Mar 4 – 7","Indorama Ventures Open*","Ahmedabad",0),("Mar 11 – 14","DP World PGTI Open*","Gurugram, near Delhi",0),("Mar 18 – 21","Hero Indian Open**","Gurugram, near Delhi",0)]
R=[("April","3 events last year","Andhra Pradesh, Hyderabad, Gurugram",0),("May – July","No events last year","Time to train and compete",0),("August","4 events last year","Kashmir, Kolkata, Bengaluru, Telangana",0),("September","4 events last year","Hyderabad, Chennai, Raipur, Bengaluru",0),("October","PGTI Q-School","Dates to be announced",1),("Oct 14 – 17","DP World India Championship**","Delhi",0),("Nov – Dec","The next season begins","5 events before New Year last time",0)]
def col(t,ev): return f'<div><div style="background:#253746;color:#fff;padding:9px 14px;font:700 25px/1.2 \'Barlow Condensed\'">{t}</div>'+''.join(f'<div style="padding:11px 14px;border-bottom:1.3px solid #B9C3CB;{"background:#FBE9E5;" if h else ""}"><div style="font:700 25px/1.15 \'Barlow Condensed\';color:#C9432F">{d}</div><div style="font:700 31px/1.2 \'Barlow Condensed\';color:#253746">{n}</div><div style="font-size:21px;line-height:1.3">{p}</div></div>' for d,n,p,h in ev)+'</div>'
b=ig.index('<div style="flex: 1; display: flex; flex-direction: column; justify-content: space-between')
h=ig[:b].replace("The India<br>pathway","India golf,<br>all year"); assert "all year" in h
h=h.replace(SUB,"Seven events by March, a big finish in October, then the next season starts in November.")
open('Schedule.html','w').write(h+f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;padding:22px 48px 24px"><div style="display:grid;grid-template-columns:1fr 1fr;gap:30px">{col("January to March 2027",L)}{col("April to December 2027",R)}</div><p style="margin:0 14px;font-size:18px;line-height:1.4;color:#44535F">*Also on the HotelPlanner Tour. **Also on the DP World Tour. From the PGTI and DP World websites on Jan 2, 2027. “Last year” and “last time” mean 2026, as a guide only: those 2027 dates are not announced. Dates and venues can change.</p></div></div></body></html>')
head=ig[:ig.index('<body>')+6]; logo=re.search(r'<div style="position: relative; width: 286\.3px.*?TeamCH3\.com</div>\n</div>',ig,re.S).group(0)
steps=[("Jan – May","Build the game at TeamFLO"),("Jun – Aug","Compete all summer"),("September","Base at CH3 Dubai"),("October","PGTI Q-School, India"),("Nov – Oct","Play the full season")]
rows=''.join(f'<div style="display:grid;grid-template-columns:290px 1fr;align-items:center;gap:20px;padding:20px 0;border-top:2px solid #4A5D6C"><div style="font:700 50px/1.1 \'Barlow Condensed\';color:#F47C67">{a}</div><div style="font:700 50px/1.1 \'Barlow Condensed\'">{b}</div></div>' for a,b in steps)
open('Story.html','w').write(head+f'''<div style="width:1080px;height:1920px;box-sizing:border-box;overflow:hidden;background:#1C2A36;color:#fff;font-family:Barlow;padding:250px 80px 340px;display:flex;flex-direction:column;justify-content:space-between;position:relative">
<div style="position:absolute;left:0;top:0;width:100%;height:16px;background:#E04E39"></div><div style="position:absolute;left:0;bottom:0;width:100%;height:16px;background:#E04E39"></div>
<div style="display:flex;justify-content:space-between;align-items:center"><div style="font:600 42px/1.15 'Barlow Condensed';color:#F47C67">TeamFLO<br>2027 pathways</div>{logo}</div>
<div><h1 style="margin:0;font:400 142px/1.04 Anton;text-transform:uppercase">The India<br>pathway</h1>
<p style="margin:18px 0 0;font-size:40px;line-height:1.35">A full year of golf. The 2026 No. 1<br>earned a DP World Tour card.</p></div>
<div>{rows}</div>
<div style="background:#E04E39;padding:20px 30px;text-align:center;font:700 48px/1.15 'Barlow Condensed'">Full handout in our latest post</div>
</div></body></html>''')
