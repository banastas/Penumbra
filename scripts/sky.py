import numpy as np, sys, json
sys.path.insert(0, 'scripts')
from load import *
def Yof(a):
    L=lin(a); return 0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
geom=json.load(open('pan/geom.json'))
out={}
for n in range(5956,5962):
    a=load(f'pan/f{n}.bmp'); Y=Yof(a)
    pts=[]
    for X in range(250,4050,20):
        col=Y[600:2400,X-4:X+5].mean(1); s=np.convolve(col,np.ones(9)/9,'same')
        idx=np.where((s[:-12]<0.09)&(s[12:]>0.16))[0]
        if len(idx): pts.append((X,600+idx[0]+6))
    p=np.array(pts,float); keep=np.ones(len(p),bool)
    for it in range(6):
        b,a0=np.polyfit(p[keep,0],p[keep,1],1); r=p[:,1]-(a0+b*p[:,0]); sd=max(6,np.std(r[keep])); keep=np.abs(r)<2.0*sd
    cx,cy=geom[str(n)]['cx'],geom[str(n)]['cy']
    out[n]={'a':a0,'b':b,'cx':cx,'cy':cy,'n':int(keep.sum()),'rms':float(np.std(r[keep]))}
    print(n,'skyline y=%.1f%+.4f x'%(a0,b),'kept',keep.sum(),'of',len(p),'rms px %.1f'%np.std(r[keep]),'center',cx,cy)
    # far-field band crop, half res, contrast stretched
    ytop=int(min(a0+b*250,a0+b*4050))-80; y0,y1=ytop,ytop+1100
    c=a[y0:y1:2,200:4200:2].astype(np.float64)
    g=c.mean(2); lo,hi=np.percentile(g[60:],[2,99.5]); c=np.clip((c-lo)/(hi-lo),0,1)**0.8*255
    for gx in range(400,4200,200):
        xx=(gx-200)//2; c[::(1 if gx%1000==0 else 3),xx]=[255,0,0]
    for gy in range((y0//200+1)*200,y1,200):
        yy=(gy-y0)//2; c[yy,::3]=[255,0,0]
    out[n]['band_y0']=y0
    save_png(c,f'pan/band{n}.png'); print('  band y0',y0,'first horizontal line at y=',(y0//200+1)*200)
json.dump(out,open('pan/sky.json','w'))
