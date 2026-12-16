"""Feet made vs feet missed (owner 2026-12-16). Putt = a stroke from the green (OGR); fringe strokes are not putts.
Putt length = distance remaining after the stroke before it. First putt source: after GIR (on the green in par-2 strokes,
penalties count, drops don't) / after a shot from inside 40 yd off the green (chip, pitch, bunker) / other."""
import json, os, re, sys, collections
def ft(s):
    s=(s or '').strip()
    if not s: return None
    m=re.match(r'^([\d,.]+) yds?$',s)
    if m: return float(m.group(1).replace(',',''))*3
    a=re.search(r'([\d.]+) ft',s); b=re.search(r'([\d.]+) in',s)
    if a or b: return (float(a.group(1)) if a else 0)+(float(b.group(1)) if b else 0)/12
    return None
out=[]; skipped=0
for D in sys.argv[2:]:
  for ev in sorted(os.listdir(D)):
    p=os.path.join(D,ev); pos={}
    lbs=[f for f in os.listdir(p) if f.startswith('leaderboard')] if os.path.isdir(p) else []
    for lb in lbs:
        try:
            for pl in json.load(open(os.path.join(p,lb)))['data']['players']: pos[pl['id']]=pl.get('position')
        except Exception: pass
    rd=os.path.join(p,'raw')
    if not os.path.isdir(rd): continue
    for f in os.listdir(rd):
        pid,rnd=f[:-5].split('-')
        try: d=json.load(open(os.path.join(rd,f)))['data']
        except Exception: continue
        holes=d.get('holes') or []
        if len(holes)!=18 or any(s['strokeType']=='STROKE' and not s.get('finalStroke') and not s.get('toLocation') for h in holes for s in h['strokes']):
            skipped+=1; continue
        R=dict(ev=ev,pid=pid,rnd=rnd,pos=pos.get(pid),putts=[],score=0,bad=False)
        for h in holes:
            par=int(h['par']); st=[s for s in h['strokes'] if s['strokeType']!='DROP']
            R['score']+=len([s for s in st])
            prev=float(h['yardage'])*3; count=0; first=True; prevshot=None
            for s in st:
                if s['strokeType']=='PENALTY': count+=1; continue
                frm=s.get('fromLocationCode') or ''
                if frm=='OGR':
                    L=prev
                    if L is None: R['bad']=True; break
                    src=None
                    if first:
                        if count<=par-2: src='gir'
                        elif prevshot is not None and prevshot[1]<=40*3 and prevshot[0]!='OGR': src='chip'
                        else: src='other'
                    R['putts'].append(dict(L=L,made=bool(s.get('finalStroke')),first=first,src=src,par=par))
                    first=False
                rem=ft(s.get('distanceRemaining'))
                prevshot=(frm,prev)
                prev=rem if rem is not None else (0 if s.get('finalStroke') else None)
                count+=1
        if R['bad']: skipped+=1; continue
        out.append(R)
json.dump(out,open(sys.argv[1],'w')); print(sys.argv[1],'rounds',len(out),'skipped',skipped)
