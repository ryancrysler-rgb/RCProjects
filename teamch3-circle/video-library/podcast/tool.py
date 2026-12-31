"""python3 tool.py inputs A B | collect | updates A B | status"""
import json,glob,subprocess,os,sys
W='/tmp/claude-0/s/110197614718/scratchpad/';B='/root/.claude/projects/-home-user-RCProjects/3a280d91-de74-55d9-8e0b-d8a94f3e7530'
work=json.load(open(W+'pw/work.json'));mode=sys.argv[1]
S=W+'pw/state/';os.makedirs(S,exist_ok=True)
def walk(x):
    if isinstance(x,str):
        if x.startswith('{"id":') and ('"direct_upload"' in x or '"sgid"' in x):
            try: yield json.loads(x)
            except Exception: pass
    elif isinstance(x,dict):
        for y in x.values(): yield from walk(y)
    elif isinstance(x,list):
        for y in x: yield from walk(y)
if mode=='collect':
    byurl={w['embed']:w for w in work if w['embed']}
    for f in [B+'.jsonl']+glob.glob(B+'/subagents/**/*.jsonl',recursive=True):
        for line in open(f):
            if not(('direct_upload' in line and 'pod-' in line) or ('sgid' in line and 'omny.fm' in line)): continue
            for r in walk(json.loads(line)):
                if 'direct_upload' in r and r.get('filename','').startswith('pod-'):
                    i=r['filename'][4:-4];p=S+i+'.cover'
                    if os.path.exists(p): continue
                    a=['curl','-s','-o','/dev/null','-w','%{http_code}','-X','PUT','--data-binary','@'+W+'pthumbs/'+i+'.jpg']
                    for k,h in r['direct_upload']['headers'].items(): a+=['-H',k+': '+h]
                    s=subprocess.run(a+[r['direct_upload']['url']],capture_output=True,text=True).stdout
                    if s=='200': open(p,'w').write(r['signed_id'])
                    else: print('upload failed',i,s)
                elif r.get('url') in byurl and r.get('sgid') and r.get('embed_type')=='rich':
                    p=S+str(byurl[r['url']]['id'])+'.embed'
                    if not os.path.exists(p): open(p,'w').write(r['sgid'])
    mode='status'
if mode=='status':
    c=[i for i,w in enumerate(work) if not os.path.exists(S+f"{w['id']}.cover")];e=[i for i,w in enumerate(work) if w['embed'] and not os.path.exists(S+f"{w['id']}.embed")]
    print('covers missing',len(c),c,'\nembeds missing',len(e),e)
if mode=='inputs':
    for i in range(int(sys.argv[2]),int(sys.argv[3])): print(i,json.dumps(work[i]['blob']),work[i]['embed'])
if mode=='updates':
    O=json.load(open(W+'pw/original_bodies.json'))
    def clean(n):
        n={k:v for k,v in n.items() if k!='circle_ios_fallback_text'}
        if 'content' in n: n['content']=[clean(c) for c in n['content']]
        return n
    for i in range(int(sys.argv[2]),int(sys.argv[3])):
        w=work[i];a=dict(id=str(w['id']),cover_image=open(S+f"{w['id']}.cover").read())
        b=[clean(n) for n in O[str(w['id'])]]
        if b[0]['type']=='image':
            b=b[1:]
            if w['embed']:
                b=[dict(type='embed',attrs=dict(sgid=open(S+f"{w['id']}.embed").read()))]+b
                for n in b:   # the player is in the post now: drop the "Play in your browser" link
                    c=n.get('content',[])
                    for j,t in enumerate(c):
                        if t.get('text')=='Play in your browser': n['content']=c[:j-1]+c[j+1:] if j and c[j-1].get('text','').strip()=='·' else c[:j]+c[j+1:];break
            a['tiptap_body']=dict(body=dict(type='doc',content=b))
        print(json.dumps(a,ensure_ascii=False),'\n')
