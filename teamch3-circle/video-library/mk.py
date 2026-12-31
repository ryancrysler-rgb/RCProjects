import json,base64
R='/home/user/RCProjects/teamch3-circle/'
A=R+'teamflo-games/assets/'
d=lambda p,m:'data:%s;base64,'%m+base64.b64encode(open(p,'rb').read()).decode()
photo=d(R+'brand/Cam Smith Titleist 2000x1125.jpg','image/jpeg');claude=d(R+'elite-agreement/claude.jpg','image/jpeg');mark=d(A+'mark.png','image/png')
f=''.join("@font-face{font-family:%s;font-weight:%s;src:url(%s)}"%(n,w,d(A+p,'font/ttf')) for n,w,p in(('Anton',400,'Anton.ttf'),('B',700,'Barlow700.ttf')))
out=[]
for o in json.load(open('v.json')):
    n=o['name']
    if n.startswith('Cam Smith'):
        t=n.split('– ')[1];eb='Cam Smith x Claude Harmon III';im=photo;pos='30% 20%';foot='Short game session'
        if 'Full' in t:t='Short Game Session';foot='Full length'
    elif n.startswith('Through'):
        k=n.split('Eyes ')[1];num,t=k.split(' – ');t=t.split(': ')[0] if num!='1' else 'Clutch Factor & Front Pins';eb="Through Claude's Eyes · Part "+num;im=claude;pos='50% 12%';foot='Ralph Baxley x Claude Harmon III'
    else: continue
    out.append((o['v'],f'<!doctype html><meta charset=utf-8><style>{f}*{{box-sizing:border-box;margin:0}}body{{width:1280px;height:720px;background:#253746;overflow:hidden;position:relative;color:#fff}}i{{position:absolute;right:0;top:0;width:640px;height:720px;background:linear-gradient(90deg,#253746 0,rgba(37,55,70,0) 45%),url({im}) {pos}/cover}}b{{position:absolute;left:0;top:0;bottom:0;width:14px;background:#E04E39}}.c{{position:absolute;left:70px;top:84px;bottom:84px;width:690px;display:flex;flex-direction:column}}.e{{font:700 30px/1.2 B;letter-spacing:.1em;text-transform:uppercase;color:#F47C67}}h1{{font:400 104px/1.06 Anton;text-transform:uppercase;margin:24px 0 0;text-shadow:0 2px 14px rgba(20,30,40,.6)}}.f{{margin-top:auto;display:flex;align-items:center;gap:24px;font:700 28px/1 B;text-transform:uppercase;letter-spacing:.06em}}.f img{{height:74px}}</style><i></i><b></b><div class=c><div class=e>{eb}</div><h1>{t}</h1><div class=f><img src="{mark}">{foot}</div></div>'))
json.dump(out,open('new.json','w'))
