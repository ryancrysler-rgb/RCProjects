import json,re,collections
T='/root/.claude/projects/-home-user-RCProjects/3a280d91-de74-55d9-8e0b-d8a94f3e7530/tool-results/mcp-Circle-list_posts-'
L=lambda fs:{p['id']:p for f in fs for p in json.load(open(T+f+'.txt'))['records']}
old=L(['tazlttzdcfya','cuhkgbxqecsr']);new=L(['olkkhvbvjlek','sbuoocjbekum'])
work={w['id']:w for w in json.load(open('pw/work.json'))}
def txt(n):
    if n['type']=='text':return n.get('text','')+'|'+json.dumps(n.get('marks',[]),sort_keys=True)
    return ''.join(txt(c) for c in n.get('content',[]) or [])
def plain(n):return n.get('text','') if n['type']=='text' else ''.join(plain(c) for c in n.get('content',[])or[])
nodes=lambda p:p['tiptap_body']['body']['content']
norm=lambda s:re.sub(r'\s*·\s*Play in your browser','',s).strip()
bad=[];C=collections.Counter()
print(len(old),len(new),set(old)^set(new))
for i,p in new.items():
    o=old[i]
    for k in('name','published_at','status','is_pinned','user_id','slug','is_truncation_disabled'):
        if o.get(k)!=p.get(k):bad.append((i,k,o.get(k),p.get(k)))
    t=lambda x:sorted(a['id'] if isinstance(a,dict) else a for a in x['topics'])
    if t(o)!=t(p):bad.append((i,'topics'))
    C['cover',bool(p['cover_image_url'])]+=1
    if i in work:
        fn=str(p.get('cover_image_url'));C['fn ok',f'pod-{i}' in fn]+=1
        a=[norm(plain(n)) for n in nodes(o) if n['type'] not in('image','embed')];b=[norm(plain(n)) for n in nodes(p) if n['type'] not in('image','embed')]
        if a!=b:bad.append((i,'text',a[-2:],b[-2:]))
        em=[n['attrs']['sgid'] for n in nodes(p) if n['type']=='embed'];m=p['tiptap_body']['sgids_to_object_map']
        urls=[m.get(s,{}).get('url') for s in em]
        w=work[i]['embed']
        if w and (urls[:1]!=[w] or nodes(p)[0]['type']!='embed'):bad.append((i,'embed',urls,w))
        if any(n['type']=='image' for n in nodes(p)) and i not in(37341677,38216031):bad.append((i,'image still there'))
        C['embeds',len(em)]+=1
print(C);print(len(bad));[print(b) for b in bad[:12]]
w=new[38344781];print(w['cover_image_url'],[n['type'] for n in nodes(w)][:5],w['is_pinned'])
print([p['cover_image_url'] for p in list(new.values())[3:5]])
