import re
s=open('pw/Asia.html').read()
s=s.replace('TeamFLO Asia Pathway','TeamFLO Middle East Pathway').replace('The Asia<br>pathway','The Middle<br>East pathway')
s=re.sub(r'Use 2027 to train in Thailand.*?</p>','Earn MENA Golf Tour status in Florida in October, then spend the winter based at CH3 Dubai.</p>',s)
st=[('Top 10','at Q-School got into every event'),('26','players entered the 2026 Florida school'),('No. 1','on the MENA Tour earns HotelPlanner Tour status')]
i=s.index('<div style="display: flex; align-items: center; gap: 12px">');j=s.index('<div style="display: flex; flex-direction: column">\n<h2',i)
blk=lambda a,b:f'<div style="display: flex; align-items: center; gap: 12px"><div style="font-family: Anton, sans-serif; font-size: 34px; line-height: 1; color: #C9432F; white-space: nowrap">{a}</div><div style="font-size: 14px; line-height: 1.25">{b}</div></div>\n'
s=s[:i]+''.join(blk(*x) for x in st)+'</div>\n'+s[j:]
rows=[('Jan 5 – May 28','TeamFLO','21 weeks, 84 sessions. Ask Mike Bolt early about space, housing and rates in Dubai.'),
('Feb 19 – Apr 3','Option: finish the MENA season','Tangier Feb 19–21, Al Ain Mar 23–25 and Mar 27–29, Dubai Apr 1–3. Entries close Feb 1 for Tangier and Feb 28 for the UAE. No status? Ask the tour about a spot first.'),
('June – Sept','Compete at home','Play every week you can. Q-School entries were open by early September in 2026.'),
('Oct 13 – 15','MENA Tour Q-School, St. Augustine, Florida','54 holes at Slammer &amp; Squire. Places 11 to 20 got some starts. PGA Tour First Stage began the next week, so both can fit.'),
('Nov – Dec','Base at CH3 Dubai','Train with Mike Bolt. The season opened with three events in Egypt, Nov 28 – Dec 10.'),
('Early 2028','UAE finish','Leading players also get into the two HotelPlanner Tour events in the UAE.')]
i=s.index('<div style="display: grid; grid-template-columns: 150px');j=s.index('<div style="display: grid; grid-template-columns: repeat(2',i)
one=s[i:s.index('<div style="display: grid; grid-template-columns: 150px',i+10)]
def row(d,h,p):
    x=one.replace('Jan 5 – May 28',d).replace('>TeamFLO</h3>','>'+h+'</h3>');return re.sub(r'(text-wrap: pretty">).*?</p>',lambda m:m[1]+p+'</p>',x)
s=s[:i]+''.join(row(*r) for r in rows)+'</div>\n'+s[j:]
P=lambda b,t:f'<p style="margin: 0; font-size: 14.5px; line-height: 1.34"><strong>{b}</strong> {t}</p>'
def fill(s,head,ps):
    a=s.index(head+'</h2>')+len(head)+5;b=s.index('</div>',a);return s[:a]+''.join(P(*p) for p in ps)+s[b:]
s=fill(s,'Train for it now',[('Three rounds.','Cut after 36 holes. Start fast.'),('Wind.','Flighted wedges and knockdown irons.'),('Heat.','Walk 18 in it. Plan your water.'),('The road.','Solo practice rounds, your own notes.')])
s=fill(s,'Budget and travel',[('MENA Tour:','$995 a year to join, $550 an event.'),('Q-School:','FEELINE'),('Purses:','$100,000 or more at every event.'),('Visas:','check each country’s rules before you book.')])
s=re.sub(r'ADT dates are for 2027\..*?</p>','The Feb – Apr dates are for 2027, from the tour’s schedule on Dec 31. Q-School and Egypt dates, and all fees, are from the 2026/27 season; the next ones are not announced. Confirm with the tour before you enter or book. Travel is extra.</p>',s)
import sys
s=s.replace('FEELINE',sys.argv[1]);open('pw/MiddleEast.html','w').write(s)
