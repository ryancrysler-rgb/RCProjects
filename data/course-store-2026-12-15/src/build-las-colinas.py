import json, math, sys
sys.path.insert(0, '/home/user/RCProjects/data/course-store-2026-12-15/src'); sys.argv=['x','.']
import tilepull as T
IDS=[1020861451,1020862778,1020864493,1020866682,1020872992,1020873001,1020873640,1020585104,1020582508,
     1020579531,1020577716,1020574642,1020571534,1020569689,1020566679,1020564188,1020562761,1020054482]
els=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'raw-las-colinas.json'))['elements']
byid={e['id']:e for e in els if e['type']=='way'}
hs=[byid[i] for i in IDS]
assert [T.iref(h['tags']) for h in hs]==list(range(1,19))
cy,cx=T.cen([p for h in hs for p in h['geometry']])
xy=lambda p: ((p['lon']-cx)*math.cos(math.radians(cy))*111320/T.YD,(p['lat']-cy)*110574/T.YD)
feats=[]
for e in els:
    t=e.get('tags',{}); g=t.get('golf')
    k='bk' if g=='bunker' else 'wa' if (g in ('water_hazard','lateral_water_hazard') or t.get('natural')=='water') else None
    if k:
        for gm in T.geoms(e):
            if len(gm)>=3 and abs(gm[0]['lat']-cy)<0.03 and abs(gm[0]['lon']-cx)<0.04: feats.append((k,[xy(p) for p in gm]))
course={'holes':{}}
for n,h in enumerate(hs,1):
    L=[xy(p) for p in h['geometry']]; y=round(T.line_len(L))
    course['holes'][str(n)]={'par':T.ipar(h['tags']),'yards':y,'mappedYards':y,'hazards':T.hazards(L,y,feats),'mapped':sorted({k for k,_ in feats})}
par=sum(v['par'] for v in course['holes'].values()); yd=sum(v['yards'] for v in course['holes'].values())
print(par, yd, sum(1 for k,_ in feats if k=='bk'), sum(1 for k,_ in feats if k=='wa'), round(cy,4), round(cx,4))
for n,v in course['holes'].items(): print(n, v['par'], v['yards'], len(v['hazards']), [(z['kind'][0],z['side'],z['reach'],z['carry']) for z in v['hazards'] if z['kind']=='water'][:3])
json.dump(course, open('las-colinas.json','w'), separators=(',',':'))
json.dump({'par':par,'yards':yd,'bunkers':sum(1 for k,_ in feats if k=='bk'),'water':sum(1 for k,_ in feats if k=='wa'),'osm':'o-%.4f_%.4f'%(cy,cx)}, open('meta.json','w'))
