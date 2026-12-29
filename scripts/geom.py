import numpy as np, sys, json
sys.path.insert(0, 'scripts')
from load import *
k=4400/1339
def Yof(a):
    L=lin(a); return 0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
def reseau_center(Y):
    # the central cross is larger; find column/row of darkest thin line near the frame middle
    best=None
    for cy0 in range(1900,2800,10):
        pass
    # search: vertical arm = narrow dark column over ~120 px; use matched filter around expected center
    sub=Y[1700:3000,1500:2700]
    sm=np.array([np.convolve(r,np.ones(41)/41,'same') for r in sub]); d=sub-sm      # dark thin vertical structures negative
    colscore=np.array([[d[y:y+140,x].mean() for x in range(20,sub.shape[1]-20,1)] for y in range(0,sub.shape[0]-140,10)])
    yi,xi=np.unravel_index(np.argmin(colscore),colscore.shape); cx=1500+20+xi; ytop=1700+yi*10
    sm2=np.array([np.convolve(c,np.ones(41)/41,'same') for c in Y[ytop-40:ytop+200,cx-150:cx+150].T]).T
    d2=Y[ytop-40:ytop+200,cx-150:cx+150]-sm2
    cy=ytop-40+np.argmin(d2.mean(1))
    return cx,cy
out={}
for n in range(5954,5962):
    a=load(f'pan/f{n}.bmp'); Y=Yof(a)
    cx,cy=reseau_center(Y)
    hp=[]
    for X in range(300,4100,200):
        col=Y[300:2600,X-10:X+10].mean(1); s=np.convolve(col,np.ones(15)/15,'same'); g=np.diff(s)
        # first strong dark->bright transition from the top that stays bright
        thr=0.5*(np.percentile(s,5)+np.percentile(s[1200:],60))
        idx=np.where((s[:-40]<thr)&(s[40:]>thr))[0]
        if len(idx): hp.append((X,300+idx[0]+20))
    hp=np.array(hp)
    out[n]={'cx':int(cx),'cy':int(cy),'h':hp.tolist()}
    print(n,'center',cx,cy,'skyline (preview px):',[(int(x/k),int(y/k)) for x,y in hp[::3]])
    # gridded preview
    step=3; c=a[::step,::step].astype(np.float64).copy()
    for g in range(100,1339,100):
        p=int(g*k/step); c[:,p]=[255,0,0]; c[p,:]=[255,0,0]
    px,py=cx//step,cy//step; c[py-12:py+12,px-1:px+2]=[0,255,0]; c[py-1:py+2,px-12:px+12]=[0,255,0]
    save_png(c,f'pan/g{n}.png')
json.dump(out,open('pan/geom.json','w'))
