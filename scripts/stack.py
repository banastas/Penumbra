import numpy as np, sys, zlib, struct
sys.path.insert(0, 'scripts')
from load import *
import json
sky=json.load(open('pan/sky.json'))
def Yof(a):
    L=lin(a); return 0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
for pair in ((5956,5957),(5958,5959),(5960,5961)):
    rows=[]
    for n in pair:
        a=load(f'pan/f{n}.bmp'); s=sky[str(n)]
        ytop=int(min(s['a']+s['b']*250,s['a']+s['b']*4050))-60; y0,y1=ytop,ytop+960
        c=a[y0:y1:2,200:4200:2].astype(np.float64)
        g=c.mean(2); lo,hi=np.percentile(g[80:],[1,99.7]); c=np.clip((c-lo)/(hi-lo),0,1)**0.75*255
        for gx in range(400,4200,200):
            xx=(gx-200)//2; c[::(1 if gx%1000==0 else 4),xx]=[255,0,0]
        first=(y0//200+1)*200
        for gy in range(first,y1,200):
            yy=(gy-y0)//2; c[yy,::(1 if gy%1000==0 else 4)]=[255,0,0]
        print(n,'x: lines every 200 from 400, solid at 1000s; y0',y0,'first y line',first,'(solid at 1000s)')
        rows.append(c)
    save_png(np.vstack(rows),f'pan/bands_{pair[0]}.png')
