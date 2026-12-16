import json,sys,collections
def pn(p):
    p=(p or '').lstrip('T')
    return int(p) if p.isdigit() else None
def load(f):
    seen={};
    for r in json.load(open(f)): seen[(r['ev'],r['pid'],r['rnd'])]=r
    return list(seen.values())
def summ(rs,label):
    n=len(rs); P=[p for r in rs for p in r['putts']]
    made=sum(p['L'] for p in P if p['made']); miss=sum(p['L'] for p in P if not p['made'])
    o=dict(group=label,rounds=n,putts=round(len(P)/n,1),feet_made=round(made/n),feet_missed=round(miss/n),ratio=round(100*made/(made+miss),1))
    for src in ('gir','chip','other'):
        F=[p for p in P if p['first'] and p['src']==src]
        if not F: continue
        fm=sum(p['L'] for p in F if p['made']); fx=sum(p['L'] for p in F if not p['made'])
        # all putts on those holes: count putts after
        o[src]=dict(per_round=round(len(F)/n,1),avg_first=round(sum(p['L'] for p in F)/len(F),1),
                    one_putt=round(100*sum(p['made'] for p in F)/len(F)),feet_made=round(fm/n,1),ratio=round(100*fm/(fm+fx),1),
                    inside6=round(100*sum(p['L']<=6 for p in F)/len(F)))
    for a,b,k in ((0,6,'in6'),(6,24,'6to24'),(24,9e9,'24plus')):
        B=[p for p in P if a<p['L']<=b] if a else [p for p in P if p['L']<=b]
        o['miss_'+k]=dict(feet_missed=round(sum(p['L'] for p in B if not p['made'])/n,1),misses=round(sum(not p['made'] for p in B)/n,2),attempts=round(len(B)/n,1))
    return o
for f in sys.argv[1:]:
    rs=load(f); print('==',f,len(rs))
    G=[('all',rs),('winners',[r for r in rs if pn(r['pos'])==1]),('top10',[r for r in rs if (pn(r['pos']) or 999)<=10]),('11+',[r for r in rs if (pn(r['pos']) or 999)>10])]
    for lab,g in G:
        if g: print(json.dumps(summ(g,lab)))
