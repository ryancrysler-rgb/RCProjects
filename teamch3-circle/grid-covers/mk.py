"""1280x720 card covers for the basecamp grids (same look as the Video Library). python3 mk.py && node r.js"""
import json,base64
R='/home/user/RCProjects/teamch3-circle/';A=R+'teamflo-games/assets/'
d=lambda p:'data:image/%s;base64,'%('png' if p.endswith('png') else 'jpeg')+base64.b64encode(open(p,'rb').read()).decode()
f=''.join("@font-face{font-family:%s;font-weight:%s;src:url(data:font/ttf;base64,%s)}"%(n,w,base64.b64encode(open(A+p,'rb').read()).decode()) for n,w,p in(('Anton',400,'Anton.ttf'),('B',700,'Barlow700.ttf')))
css=f+"*{box-sizing:border-box;margin:0}body{width:1280px;height:720px;background:#253746;overflow:hidden;position:relative;color:#fff}b{position:absolute;left:0;top:0;bottom:0;width:14px;background:#E04E39;z-index:3}.ph{position:absolute;right:0;top:0;width:760px;height:720px;background-size:cover}.ph:after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#253746 0,rgba(37,55,70,.55) 35%,rgba(37,55,70,0) 75%)}.pg{position:absolute;right:70px;top:70px;width:470px;transform:rotate(3deg);box-shadow:0 18px 50px rgba(0,0,0,.5)}.c{position:absolute;left:70px;top:84px;bottom:84px;width:650px;display:flex;flex-direction:column;z-index:2}.e{font:700 30px/1.2 B;letter-spacing:.1em;text-transform:uppercase;color:#F47C67}h1{font:400 112px/1.08 Anton;text-transform:uppercase;margin:22px 0 0;text-shadow:0 2px 14px rgba(20,30,40,.6)}.f{margin-top:auto;display:flex;align-items:center;gap:24px;font:700 28px/1.15 B;text-transform:uppercase;letter-spacing:.06em}.f img{height:74px}"
P=R+'pathways/';W=P+'womens/';BR=R+'brand/'
pg=lambda p:f'<img class=pg src="{d(p)}">'
ph=lambda p,pos='50% 50%':f'<div class=ph style="background-image:url({d(p)});background-position:{pos}"></div>'
two=lambda a,b:f'<img class=pg style="right:190px;transform:rotate(-4deg);width:420px" src="{d(a)}"><img class=pg style="right:40px;top:110px;width:420px;transform:rotate(4deg)" src="{d(b)}">'
Y='2027 Pathway'
C={'america-europe':(Y+'s','America<br>& Europe','Home base: TeamFLO',two(P+'america.jpg',P+'europe.jpg')),
'asia':(Y,'Asia','Home base: CH3 Thailand',pg(P+'asia.jpg')),
'china':(Y,'China','Home base: CH3 Thailand',pg(P+'china.jpg')),
'india':(Y,'India','Home base: CH3 Dubai',pg(P+'india/india-handout.png')),
'middle-east':(Y,'Middle<br>East','Home base: CH3 Dubai',pg(P+'middle-east.jpg')),
'europe':(Y,'Europe','2027 handout',pg(P+'europe.jpg')),
'womens':("Women’s pathways",'LPGA, LET<br>& Asia','Three roads, 2027',two(W+'LPGA-handout.png',W+'Asia-handout.png')),
'womens-let':("Women’s pathway",'The LET','Fall base: CH3 Dubai',pg(W+'LET-handout.png')),
'womens-asia':("Women’s pathway",'Asia','Home base: CH3 Thailand',pg(W+'Asia-handout.png')),
'welcome-global':('Start here','Welcome<br>to Global','Global Basecamp',ph(R+'elite-agreement/claude.jpg','50% 12%')),
'welcome-junior':('Start here','Welcome<br>juniors','Junior Basecamp',ph(BR+'Junior Basecamp group.jpg','70% 50%')),
'welcome-parents':('Start here','Welcome<br>parents','Parents and guardians',ph(BR+'Junior Basecamp group.jpg','22% 50%')),
'welcome-dubai':('Start here','Welcome<br>to Dubai','CH3 Dubai',ph(BR+'CH3 Dubai team.jpg')),
'welcome-thailand':('Start here','Welcome to<br>Thailand','CH3 Thailand',ph(BR+'CH3 Thailand team.jpg','40% 50%')),
'welcome-coaches':('Start here','Welcome<br>coaches','Coaches’ Basecamp',ph(BR+'CH3 coaching on the green (no logo).jpg','50% 40%')),
'newsletter':('CH3 Dubai','Nov / Dec<br>newsletter','The month in review, 2026',pg(R+'ch3-dubai/newsletter/page-1.jpg')),
'12-days':('CH3 Dubai','12 days of<br>Christmas','The challenge',pg(R+'ch3-dubai/12-days/TeamCH3 CH3 Dubai - 12 Days of Christmas Challenge.jpg')),
'options':('TeamFLO 2027','Alumni &<br>Elite Team','Programme options',ph(BR+'TeamFLO fairway.jpg','50% 75%'))}
m=d(A+'mark.png')
json.dump([css,[(k,f'{im}<b></b><div class=c><div class=e>{e}</div><h1>{t}</h1><div class=f><img src="{m}">{ft}</div></div>') for k,(e,t,ft,im) in C.items()]],open('/tmp/claude-0/s/110197614718/scratchpad/grid/h.json','w'))
