import numpy as np, sys, json
sys.path.insert(0, 'scripts')
from load import *
def Yof(a):
    L=lin(a); return 0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
out={}
for n in (5873,5875):
    a=load(f'ppl/AS11-40-{n}.bmp'); Y=Yof(a)
    # reseau crosses: thin dark lines; locate all crosses in a band by matched filter on a coarse grid guess
    pts=[]
    for X in range(250,4050,20):
        col=Y[400:2600,X-4:X+5].mean(1); s=np.convolve(col,np.ones(7)/7,'same')
        base=np.median(s[20:300]); up=s>base+0.035
        run=np.convolve(up.astype(float),np.ones(15),'valid'); idx=np.where(run>=15)[0]
        if len(idx): pts.append((X,400+idx[0]))
    p=np.array(pts,float); best=None; rng=np.random.default_rng(1)
    for t in range(8000):
        i,j=rng.choice(len(p),2,replace=False)
        if abs(p[i,0]-p[j,0])<600: continue
        b=(p[j,1]-p[i,1])/(p[j,0]-p[i,0]); a0=p[i,1]-b*p[i,0]
        if abs(b)>0.2: continue
        inl=np.abs(p[:,1]-(a0+b*p[:,0]))<10
        if best is None or inl.sum()>best[0]: best=(inl.sum(),inl)
    inl=best[1]; b,a0=np.polyfit(p[inl,0],p[inl,1],1)
    print(n,'skyline y=%.1f%+.4f x'%(a0,b),'inliers',inl.sum(),'of',len(p),'x',int(p[inl,0].min()),int(p[inl,0].max()))
    out[n]={'a':float(a0),'b':float(b)}
json.dump(out,open('ppl/sky.json','w'))
def crop(n,x0,y0,x1,y1,name,gam=0.6):
    a=load(f'ppl/AS11-40-{n}.bmp'); c=a[y0:y1:2,x0:x1:2].astype(np.float64)
    g=c.mean(2); lo,hi=np.percentile(g,[1,99.5]); c=np.clip((c-lo)/(hi-lo),0,1)**gam*255
    for gx in range((x0//100+1)*100,x1,100): c[::(1 if gx%500==0 else 4),(gx-x0)//2]=[255,0,0]
    for gy in range((y0//100+1)*100,y1,100): c[(gy-y0)//2,::(1 if gy%500==0 else 4)]=[255,0,0]
    save_png(c,f'ppl/{name}.png'); print(name,c.shape,'origin',x0,y0,'half res; dotted 100, solid 500')
crop(5875,1700,2450,4200,3850,'c5875')
crop(5873,1450,2300,4200,3700,'c5873')
