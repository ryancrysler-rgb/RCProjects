# Navy contour background + white CH3 mark for the TeamFLO Instagram daily posts (1080x1350).
import numpy as np
from PIL import Image
exec(open('/home/user/RCProjects/teamch3-circle/brand/iphone/make-iphone-backgrounds.py.txt').read().split('W,H=1290,2796')[0])
W,H=1080,1350
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
t=np.clip(np.hypot((xx-W*.5)/(W*.8),(yy-H*.45)/(H*.8)),0,1)[...,None]**1.3
b=NAVY*(1-t)+DEEP*t
rng=np.random.default_rng(11); f=np.zeros((H,W),np.float32)
for _ in range(8):
    cx,cy=rng.uniform(0,W),rng.uniform(0,H); s=rng.uniform(250,550); a=rng.uniform(-1,1)
    f+=a*np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*s*s)))
lv=f*12; frac=np.abs(lv-np.round(lv)); gy,gx=np.gradient(lv); d=frac/(np.hypot(gx,gy)+1e-6)
al=np.clip(1.6-d,0,1)*np.where(np.round(lv).astype(int)%5==0,0.14,0.06)
Image.fromarray((b*(1-al[...,None])+np.array([150,175,195.])*al[...,None]).clip(0,255).astype('uint8')).save('bg.png')
mark(160).save('mark.png')
