# tournaments.txt -> events.json, the exact calendar entries (end is the day after the last day)
import json,datetime as d
out=[]
for l in open('tournaments.txt'):
    if l[0]=='#' or not l.strip(): continue
    f=l.rstrip('\n').split('|'); t,a,b,loc,n=f[:5]; w=len(f)>5
    a=d.date.fromisoformat('2027-'+a); b=d.date.fromisoformat('2027-'+b); assert a<=b and (b-a).days<7,t
    if 'Korn' not in t and '(week)' in t: assert a.weekday()==0 and b.weekday()==6,t
    if n.startswith('KFQ '): n='8 open qualifying spots, run by the '+n[4:]+'. Qualifier date not in the tour\'s list yet: https://qualifying.pgatourhq.com/open-qualifying/kft'
    elif n.startswith('PGQ '): n=n[4]+' open qualifying spots, run by '+('the ' if n[6:]!='Golf Canada' else '')+n[6:]+'. Qualifier date not in the tour\'s list yet: https://qualifying.pgatourhq.com/open-qualifying/pga-tour'
    elif n=='AM': n='2027 PGA Tour Americas schedule.'
    elif n=='CT': n='Dates are the tournament week (Mon-Sun).'
    out.append(dict(summary=t,startTime=f'{a}T00:00:00',endTime=f'{b+d.timedelta(1)}T00:00:00',location=loc,description=n or ('Women. Epson Tour, road to the LPGA.' if w else '2027 schedule.'),colorId='3' if w else '9'))
assert len({e['summary'] for e in out})==len(out)
json.dump(out,open('events.json','w'),indent=0,ensure_ascii=False); print(len(out))
for i in range(4):
    json.dump(out[i::4],open(f'/tmp/claude-0/s/110197614718/scratchpad/cal/part{i+1}.json','w'),indent=0,ensure_ascii=False); print(len(out[i::4]))
