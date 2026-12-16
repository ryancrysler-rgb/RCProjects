"""Reid Korody's Clippd shot files (builder report_inputs bodies + rc-greenlight uploads CSV/XLSX), de-duplicated by the round's
hole scores + every shot distance. Clippd 'Shot Distance' = distance from the hole when the stroke starts. Same rules as count.py."""
import csv, glob, io, json, os, re, sys, openpyxl
sys.path.insert(0, os.path.dirname(__file__))
def tables(path):
    if path.endswith('.xlsx'):
        wb=openpyxl.load_workbook(path,data_only=True)
        for ws in wb.worksheets: yield f'{os.path.basename(path)}:{ws.title}', [[('' if c is None else str(c)) for c in r] for r in ws.iter_rows(values_only=True)]
    else:
        t=open(path,encoding='utf-8-sig',errors='replace').read().replace('\r','')
        delim='\t' if t.count('\t')>t.count(',') else ','
        yield os.path.basename(path), list(csv.reader(io.StringIO(t),delimiter=delim))
def dist(s):
    m=re.match(r'^\s*(-?[\d.]+)\s*(yds?|ft|m)\s*$',s or '')
    return (abs(float(m.group(1))),m.group(2)) if m else (None,None)
def parse(rows):
    hi=None
    for i,r in enumerate(rows):
        c=[x.strip() for x in r]
        if 'Hole' in c and 'Score' in c and 'Start Lie' in c and 'Shot Distance' in c: hi=i; idx={k:c.index(k) for k in ('Hole','Par','Score','Start Lie','Shot Distance')}; break
    if hi is None: return None
    H={}
    for r in rows[hi+1:]:
        for o in (0,1):
            try: h=int(float(r[idx['Hole']+o])); par=int(float(r[idx['Par']+o])); sc=int(float(r[idx['Score']+o])); break
            except Exception: o=None
        if o is None: continue
        r=r[o:]
        H.setdefault(h,dict(par=par,score=sc,s=[]))['s'].append((r[idx['Start Lie']].strip(),'',r[idx['Shot Distance']].strip()))
    return H
seen={}; dup=0; bad=[]
for p in sorted(glob.glob(sys.argv[1]+'/*')):
    for name,rows in tables(p):
        H=parse(rows)
        if not H: continue
        if sorted(H)!=list(range(1,19)): bad.append((name,'holes %d'%len(H))); continue
        sig=json.dumps([[H[h]['score']]+[s[2] for s in H[h]['s']] for h in range(1,19)])
        if sig in seen: dup+=1; continue
        P=[]; ok=True
        for h in range(1,19):
            x=H[h]; rs=x['s']; gi=[i for i,s in enumerate(rs) if s[0]=='Green']
            if not gi: continue
            f=gi[0]; pre=x['score']-(len(rs)-f)
            for k,i in enumerate(gi):
                v,u=dist(rs[i][2])
                if u!='ft': ok=False; break
                src=None
                if k==0:
                    pv,pu=dist(rs[f-1][2]) if f>0 else (None,None)
                    if pre<=x['par']-2: src='gir'
                    elif pv is not None and ((pu in('yd','yds') and pv<=40) or pu=='ft'): src='chip'
                    else: src='other'
                P.append(dict(L=v,made=(i==len(rs)-1),first=k==0,src=src,par=x['par']))
            if not ok: break
        if not ok: bad.append((name,'putt distance')); continue
        seen[sig]=dict(round=name,score=sum(H[h]['score'] for h in H),putts=P)
json.dump(list(seen.values()),open(sys.argv[2],'w'))
print('rounds',len(seen),'duplicates',dup,'left out',bad)
for r in seen.values(): print(r['score'],len(r['putts']),r['round'][:70])
