import json, re, sys, time, os
sys.path.insert(0, '/tmp/claude-0/s/393309832847/scratchpad/courses')
sys.argv = ['x', 'cp']; import tilepull as T
C = [  # key, label, name regex, lat, lon, group
 ('greystone','GreyStone Golf Club (Dickson, TN)','grey ?stone',36.0885,-87.337,'reid'),
 ('forest-oaks','Forest Oaks CC (Greensboro, NC)','forest oaks',35.9922,-79.7074,'reid'),
 ('kingsmill-river','Kingsmill Resort, River Course (Williamsburg, VA)','river',37.218,-76.66,'reid'),
 ('kingsmill-plantation','Kingsmill Resort, Plantation Course (Williamsburg, VA)','plantation',37.2251,-76.667,'reid'),
 ('west-pines','West Pines Golf Club (Douglasville, GA)','west pines',33.7322,-84.7537,'reid'),
 ('laurel-valley','Laurel Valley Golf Club (Ligonier, PA)','laurel valley',40.2431,-79.2375,'reid'),
 ('raven','Raven Golf Club, Sandestin (Miramar Beach, FL)','raven',30.3935,-86.3143,'reid'),
 ('stonebridge','Stonebridge Golf Club (Rome, GA)','stone ?bridge',34.3389,-85.1927,'reid'),
 ('savannah-harbor','The Club at Savannah Harbor (Savannah, GA)','savannah harbor|westin',32.08,-81.10,'reid'),
 ('savannah-cc','Savannah Country Club (Savannah, GA)','savannah (country|golf)',32.03,-81.09,'reid'),
 ('woodlake','Woodlake Country Club (Vass, NC)','woodlake',35.2408,-79.2006,'reid'),
 ('pine-lakes','Jekyll Island GC, Pine Lakes (Jekyll Island, GA)','pine lakes|jekyll',31.0686,-81.4176,'reid'),
 ('paradise-point','Paradise Point GC, Gold Course (Camp Lejeune, NC)','paradise|gold',34.7144,-77.3893,'reid'),
 ('starmount','Starmount Forest CC (Greensboro, NC)','starmount',36.077,-79.8514,'reid'),
 ('cherokee-run','Cherokee Run Golf Club (Conyers, GA)','cherokee',33.6788,-83.9439,'reid'),
 ('floridian','Floridian National Golf Club (Palm City, FL)','floridian',27.2085,-80.2894,'added'),
 ('yacht-cc-stuart','The Yacht & Country Club (Stuart, FL)','yacht|ycs',27.158,-80.201,'added'),
 ('abu-dhabi-gc','Abu Dhabi Golf Club (Team Cup)','abu dhabi golf|national',24.4203,54.5269,'dp'),
 ('emirates','Emirates GC, Majlis (Hero Dubai Desert Classic)','majlis|emirates',25.0853,55.1598,'dp'),
 ('royal-bahrain','Royal GC, Bahrain (Bahrain Championship)','royal',26.08,50.55,'dp'),
 ('doha','Doha GC (Qatar Masters)','doha',25.355,51.525,'dp'),
 ('muthaiga','Muthaiga GC (Magical Kenya Open)','muthaiga',-1.2572,36.8424,'dp'),
 ('royal-durban','Royal Durban GC (Alfred Dunhill Championship)','durban',-29.845,31.02,'dp'),
]
only = sys.argv[1:] if False else None
res = json.load(open('cp/results.json')) if os.path.exists('cp/results.json') else {}
for key, label, rx, la, lo, grp in C:
    if key in res and res[key].get('pulled'): continue
    R = 0.022
    tile = (la - R, lo - R, la + R, lo + R)
    try:
        els = None
        for i in range(4):
            try: els = T.fetch(*tile); break
            except Exception as e: err = e; time.sleep(30)
        if els is None: raise err
    except Exception as e:
        res[key] = {'label': label, 'group': grp, 'pulled': False, 'error': str(e)[:80]}; print(key, 'ERROR', e, flush=True); json.dump(res, open('cp/results.json', 'w'), indent=1); continue
    json.dump({'elements': els}, open('cp/raw-%s.json' % key, 'w'))
    recs = T.process(els, tile)
    m = [r for r in recs if r['name'] and re.search(rx, r['name'], re.I)]
    m.sort(key=lambda r: (r['status'] != 'ready', -r['holes'], (r['lat'] - la) ** 2 + (r['lon'] - lo) ** 2))
    res[key] = {'label': label, 'group': grp, 'pulled': True, 'match': m[0] if m else None,
                'nearby': [(r['name'], r['status'], r['holes']) for r in recs if r['holes']][:8]}
    print(key, '→', (m[0]['name'], m[0]['status'], m[0]['holes'], m[0].get('par'), m[0].get('yards'), m[0]['bunkers'], m[0]['water']) if m else ('NO NAME MATCH', res[key]['nearby']), flush=True)
    json.dump(res, open('cp/results.json', 'w'), indent=1)
    time.sleep(5)
print('DONE')
