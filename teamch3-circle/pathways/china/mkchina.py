"""China Pathway handout + Instagram slides, built from the Asia layout. Needs brand fonts in ./f/. Then: node r.js"""
import re
ROWS=[("Jan 5 – May 28","TeamFLO","Build the game: 21 weeks, 84 sessions."),
("June – Aug","Base at CH3 Thailand","Train with Joe Marshall and the CH3 Thailand team at Robinswood, near Bangkok."),
("Aug 23 – 29","The China Tour comes to Robinswood","The tour’s Thailand event is at CH3 Thailand’s home. Some events hold a Monday qualifier, usually for up to 5 spots."),
("Oct – Dec","China Tour Q-School, First Stage","Two international events in Hainan. Top 40 advance. Last time, entries opened Sept 7 and Oct 26, so sign up early."),
("January 2028","Q-School, Second Stage","90 holes in Hainan. Top 50 earn full cards. 51st to 156th get partial status."),
("2028","Play for a bigger card","The season’s top players choose a DP World Tour, Asian Tour or HotelPlanner Tour card. The DP World Tour leads on to the PGA Tour.")]
STATS=[("Top 50","earn full cards at China Tour Q-School"),("No. 1","gets first pick, with a DP World card on offer"),("18","China Tour events on the 2027 schedule")]
TRAIN=[("Sea wind.","First Stage is on the coast. Flight it down."),("Heat.","Build up to walking 18 in it. Plan your water."),("90 holes.","Practice five rounds in a row."),("The road.","Solo practice rounds, your own notes.")]
BUDGET=[("Monday qualifier:","500 yuan, plus the green fee."),("Membership:","1,000 yuan a year."),("Each event:","500 yuan to enter. No green fees."),("Visa.","Check China’s entry rules before you book. Playing for money may need a different visa. Ask first.")]
NOTE="Aug 23 – 29 is from the 2027 China Tour schedule. Q-School dates, format, fees and cards are from past seasons. Confirm with the tour before you enter or book. Travel is extra."
SUB="Top the China Tour and you can take a DP World Tour card. 2027 Q-School is closed, so aim for 2028."
def build(src,out):
    s=open(src).read()
    s=s.replace("TeamFLO Asia Pathway Handout 2027","TeamFLO China Pathway Handout 2027").replace("The Asia<br>","The China<br>")
    s=re.sub(r"Use 2027 to train in Thailand.*?gone\.",SUB,s)
    i=s.index('<div style="display: grid; grid-template-columns: repeat(3'); j=s.index('<div style="display: flex; flex-direction: column">\n<h2',i)
    st=s[i:j]; one=re.findall(r'<div style="display: flex; align-items: center.*?</div></div>',st,re.S)[0]
    for (b,t),old in zip(STATS,re.findall(r'<div style="display: flex; align-items: center.*?</div></div>',st,re.S)):
        new=re.sub(r'nowrap">.*?<',f'nowrap">{b}<',old); new=re.sub(r'(line-height: 1\.25">).*?<',rf'\g<1>{t}<',new); st=st.replace(old,new)
    s=s[:i]+st+s[j:]
    pat=r'<div style="display: grid; grid-template-columns: [\d.]+px minmax\(0, 1fr\).*?</p>\n</div>\n</div>\n'
    olds=re.findall(pat,s,re.S); t=olds[0]; a=s.index(t); z=s.index(olds[-1])+len(olds[-1]); new=''
    for d,h,p in ROWS:
        x=re.sub(r'(color: #C9432F">).*?<',rf'\g<1>{d}<',t,count=1); x=re.sub(r'(<h3.*?>).*?<',rf'\g<1>{h}<',x,count=1); new+=re.sub(r'(<p.*?>).*?<',rf'\g<1>{p}<',x,count=1)
    s=s[:a]+new+s[z:]
    for head,items in(("Train for it now",TRAIN),("Budget and travel",BUDGET)):
        m=re.search(re.escape(head)+r'</h2>(.*?)</div>',s,re.S); p=re.match(r'<p.*?>',m.group(1)).group(0)
        s=s[:m.start(1)]+''.join(f'{p}<strong>{b}</strong> {x}</p>' for b,x in items)+s[m.end(1):]
    s=re.sub(r"ADT dates are for 2027\..*?extra\.",NOTE,s)
    assert "Japan" not in s and "ADT" not in s
    open(out,'w').write(s); return s
build('../asia/Asia.html','China.html'); ig=build('../asia/AsiaInstagram.html','ChinaInstagram.html')
EV=[("Mar 15 – 21","Guangdong Open","Guangzhou"),("Mar 22 – 28","China Classic*","Haikou"),("Apr 12 – 18","Chongqing Open","Chongqing"),("Apr 19 – 25","China Open*","Shanghai"),("May 10 – 16","Shaoxing Open","Shaoxing"),("May 17 – 23","Nanjing Open","Nanjing"),("May 31 – Jun 6","Fanling Classic","Hong Kong"),("Jun 14 – 20","Beijing Open","Beijing"),("Aug 23 – 29","Thailand Classic","Robinswood, Bangkok"),
("Sep 6 – 12","Shaanxi Open","Xi’an"),("Sep 20 – 26","Wuhan Open","Wuhan"),("Sep 27 – Oct 3","Reignwood event","Beijing"),("Oct 4 – 10","Hainan Open","Sanya"),("Oct 11 – 17","Jiangsu Open","Jiangsu"),("Oct 25 – 31","Shanghai Open","Shanghai"),("Nov 15 – 21","Chengdu Open","Chengdu"),("Nov 22 – 28","Baifu Classic","Chongqing"),("Dec 6 – 12","Tour Championship","Guangzhou")]
def col(ev): return '<div>'+''.join(f'<div style="padding:7px 14px;border-top:1.3px solid #B9C3CB;{"background:#FBE9E5;" if "Robins" in p else ""}"><div style="font:700 24px/1.15 \'Barlow Condensed\';color:#C9432F">{d}</div><div style="font:700 29px/1.2 \'Barlow Condensed\';color:#253746">{n}</div><div style="font-size:20px;line-height:1.25">{p}</div></div>' for d,n,p in ev)+'</div>'
b=ig.index('<div style="flex: 1; display: flex; flex-direction: column; justify-content: space-between')
h=ig[:b].replace("The China<br>pathway","2027 China<br>Tour schedule"); h=h.replace(SUB,"18 events, March to December. One is at Robinswood, home of CH3 Thailand.")
open('Schedule.html','w').write(h+f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;padding:16px 48px 22px"><div style="display:grid;grid-template-columns:1fr 1fr;gap:36px">{col(EV[:9])}{col(EV[9:])}</div><p style="margin:0 14px;font-size:17px;line-height:1.4;color:#44535F">*Also on the DP World Tour. Dates are tournament weeks, from the China Tour schedule on Jan 1, 2027. Some event names are translated. Dates and venues can change.</p></div></div></body></html>')
