"""Our players: house shot tables (Cam metres, Laurie, Dustin) + the graded rounds on sent reports (db.json). Same rules as count.py."""
import csv, glob, json, os, re, sys
def dist(s):
    s=(s or '').strip(); m=re.match(r'^(-?[\d.]+)\s*(yds?|m|ft)$',s)
    if not m: return None,None
    return abs(float(m.group(1))), m.group(2)
def hole_putts(rows, par, score):
    """rows: list of (startLie, startFt or None, prevStartYdOrM_limit_ok, holed)"""
    gi=[i for i,r in enumerate(rows) if r['lie']=='Green']
    if not gi: return []
    f=gi[0]; pre=score-(len(rows)-f); out=[]
    for k,i in enumerate(gi):
        r=rows[i]
        if r['ft'] is None: return None
        src=None
        if k==0:
            if pre<=par-2: src='gir'
            elif f>0 and rows[f-1]['lie'] not in ('Green',) and rows[f-1]['short']: src='chip'
            else: src='other'
        out.append(dict(L=r['ft'],made=r['holed'],first=k==0,src=src,par=par))
    return out
players={}
for name,d in (('Cameron Smith','cam-smith-2026-metres'),('Laurie Canter','laurie-canter-2026-yards'),('Dustin Johnson','dustin-johnson-2026-yards')):
    for f in sorted(glob.glob(f'{sys.argv[1]}/{d}/csv/*.csv')):
        H={}
        for r in csv.DictReader(open(f)): H.setdefault(int(r['Hole']),[]).append(r)
        P=[]; ok=len(H)==18
        for h,rs in H.items():
            par=int(rs[0]['Par']); sc=int(rs[0]['Score']); rows=[]
            for r in rs:
                v,u=dist(r['Start Distance']); lie=r['Start Lie']
                rows.append(dict(lie=lie, ft=(v if u=='ft' else None) if lie=='Green' else None,
                                 short=(v is not None and ((u in('yd','yds') and v<=40) or (u=='m' and v<=37) or u=='ft')),
                                 holed=r['End Lie']=='In The Hole'))
            hp=hole_putts(rows,par,sc)
            if hp is None: ok=False; break
            P+=hp
        if ok: players.setdefault(name,[]).append(dict(round=os.path.basename(f),putts=P))
for d in json.load(open(sys.argv[2])):
    name={'klawonnc96@gmail.com':'Player A (junior, 6 rounds)','reidgolfer05@gmail.com':'Reid Korody','alannatee@gmail.com':'Alanna Tee'}.get(d['p'],d['p'])
    P=[]
    for h in d['holes']:
        rows=[dict(lie=s[0],ft=s[1],short=(s[2] is not None and abs(s[2])<=40) or (s[3] is not None and abs(s[3])<=37),holed=bool(s[4])) for s in h['s']]
        hp=hole_putts(rows,h['par'],h['score']); P+=hp or []
    players.setdefault(name,[]).append(dict(round=d['c'],putts=P))
json.dump(players,open('players.json','w'))
for k,v in players.items(): print(k,len(v))
