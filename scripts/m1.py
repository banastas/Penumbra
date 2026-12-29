import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
a=load(); print(a.shape)
k=4400/1339
L=lin(a); Y=0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
R={ 'film border (left edge)':(8,300,22,900),
    'film border (top)':(300,10,900,40),
    'sky, far from flare':(80,700,300,880),
    'sky, mid':(300,300,600,500),
    'sunlit ground A':(100,1000,450,1090),
    'sunlit ground B (far, near horizon)':(100,965,400,985),
    'sunlit ground C (right of ladder)':(830,1100,1100,1160),
    'shadowed ground (foreground L)':(80,1262,400,1280),
    'shadowed ground (foreground R)':(800,1230,1150,1275),
    'PLSS back face':(570,650,680,740),
    'PLSS top (flag side, plain part)':(700,585,750,605),
    'suit, right thigh':(600,860,660,960),
    'suit, left leg':(545,930,580,1020),
    'suit, upper arm/torso':(720,740,770,800)}
base=None
for n,(x0,y0,x1,y1) in R.items():
    X0,Y0,X1,Y1=[int(v*k) for v in (x0,y0,x1,y1)]
    p=Y[Y0:Y1,X0:X1]; c=a[Y0:Y1,X0:X1].reshape(-1,3)
    print(f'{n:38s} sRGB med {np.median(c,0)}  linY med {np.median(p):.4f}  p5 {np.percentile(p,5):.4f} p95 {np.percentile(p,95):.4f}  clipped {np.mean(c.max(1)>=254):.3f}')
