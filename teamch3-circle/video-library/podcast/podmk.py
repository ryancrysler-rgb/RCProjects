import json,base64,re,html
R='/home/user/RCProjects/teamch3-circle/';A=R+'teamflo-games/assets/'
d=lambda p,m:'data:%s;base64,'%m+base64.b64encode(open(p,'rb').read()).decode()
exec(open('pod.py').read().split('C=collections')[0])
txt={p['id']:json.dumps(p['tiptap_body']['body'],ensure_ascii=False) for p in r}
bg=d('vthumbs/up/0aSWHev7mTU.jpg','image/jpeg')
f=''.join("@font-face{font-family:%s;font-weight:%s;src:url(%s)}"%(n,w,d(A+p,'font/ttf')) for n,w,p in(('Anton',400,'Anton.ttf'),('B',700,'Barlow700.ttf'),('B',600,'Barlow600.ttf')))
css=f+"*{box-sizing:border-box;margin:0}body{width:1280px;height:720px;overflow:hidden;position:relative;color:#fff;background:#1d4a4b}.l{position:absolute;inset:0;background:url(%s) 0 0/1280px 720px}.r{position:absolute;left:470px;right:0;top:0;bottom:0;background:linear-gradient(90deg,rgba(32,78,78,0),#245556 9%%,#143536)}.c{position:absolute;left:560px;right:56px;top:84px;bottom:84px;display:flex;flex-direction:column;justify-content:center}.e{font:700 32px/1.2 B;letter-spacing:.12em;text-transform:uppercase;color:#FFD51F}h1{font:400 104px/1.08 Anton;text-transform:uppercase;margin:18px 0 0;overflow-wrap:break-word}"%bg
out=[];
for x in json.load(open('pod.json')):
    if not x['omny']:continue
    t=re.sub(r'\s+',' ',x['name'].split(' – ',1)[1]);m=re.search(r'Episode (\d+)',txt[x['id']])
    x['ep']=m and m[1]
    out.append((x['id'],f'<div class=l></div><div class=r></div><div class=c><div class=e>{"Episode "+m[1] if m else "Son of a Butch"}</div><h1>{html.escape(t)}</h1></div>'))
print(len(out),'no ep:',[i for i,h in out if 'Episode' not in h][:9]);json.dump([css,out],open('podh.json','w'))
