import numpy as np, sys, json
sys.path.insert(0, 'scripts')
from load import *
def Yof(a):
    L=lin(a); return 0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
sky=json.load(open('pan/sky.json'))
for n in range(5956,5962):
    a=load(f'pan/f{n}.bmp'); Y=Yof(a)
    pts=[]
    for X in range(250,4050,20):
        col=Y[400:2400,X-4:X+5].mean(1); s=np.convolve(col,np.ones(7)/7,'same')
        base=np.median(s[20:300]); up=s>base+0.035
        run=np.convolve(up.astype(float),np.ones(15),'valid')
        idx=np.where(run>=15)[0]
        if len(idx): pts.append((X,400+idx[0]))
    p=np.array(pts,float); best=None; rng=np.random.default_rng(1)
    for t in range(6000):
        i,j=rng.choice(len(p),2,replace=False)
        if abs(p[i,0]-p[j,0])<800: continue
        b=(p[j,1]-p[i,1])/(p[j,0]-p[i,0]); a0=p[i,1]-b*p[i,0]
        inl=np.abs(p[:,1]-(a0+b*p[:,0]))<10
        if best is None or inl.sum()>best[0]: best=(inl.sum(),inl)
    inl=best[1]; b,a0=np.polyfit(p[inl,0],p[inl,1],1); r=p[:,1]-(a0+b*p[:,0])
    print(n,'y=%.1f%+.4f x'%(a0,b),'inliers',inl.sum(),'of',len(p),'rms %.1f'%r[inl].std(),'x',int(p[inl,0].min()),int(p[inl,0].max()),'| resid by x:',[(int(x),int(v)) for x,v in zip(p[::12,0],r[::12])])
    sky[str(n)].update({'a':float(a0),'b':float(b),'n':int(inl.sum()),'rms':float(r[inl].std())})
json.dump(sky,open('pan/sky.json','w'))
