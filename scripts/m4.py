import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
a=load('work2/full.bmp'); k=4400/1339
L=lin(a); Y=0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
base=np.median(Y[int(60*k):int(300*k), int(300*k):int(900*k)])  # unexposed film above the frame
print('film base %.4f'%base)
cx,cy,f=2110,2327,4596; hc=1.4; yh=lambda X:-0.0551*X+ (521*k+0.0551*60*k)
def dist(px,py):
    X,Yp=px*k,py*k; dep=np.arctan((Yp-yh(X))/np.hypot(f,X-cx)); return hc/np.tan(dep)
R={'ground beside shadow head (2 deg off)':(300,860,360,900),
   'near ground, left of shadow':(60,1000,110,1100),
   'mid ground, center':(560,760,720,800),
   'mid ground, right':(900,760,1150,800),
   'far ground left of lander':(120,560,330,580),
   'far ground beside lander':(640,540,760,556),
   'far ground right':(900,500,1200,520),
   'farthest strip under skyline, right':(900,478,1150,486)}
ref=None
for n,(x0,y0,x1,y1) in R.items():
    p=Y[int(y0*k):int(y1*k), int(x0*k):int(x1*k)]-base
    v=np.median(p); d=dist((x0+x1)/2,(y0+y1)/2)
    if ref is None: ref=v
    print(f'{n:40s} {v:.3f}  ratio to first {v/ref:.2f}  ({np.log2(v/ref):+.2f} stops)  approx distance {d:6.0f} m')
for D in (30,50,100,200,300,500,1000):
    print('lamp %4d m behind camera: ground at 60 m is %.2fx as bright as ground at 6 m (%.2f stops)'%(D,((D+6)/(D+60))**2,2*np.log2((D+6)/(D+60))))
