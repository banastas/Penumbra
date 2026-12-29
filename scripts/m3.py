import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
a=load('work2/full.bmp'); k=4400/1339
L=lin(a); Y=0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
# --- scale from reseau crosses (10 mm apart): find cross columns along a row band between crosses rows
def cross_cols(y0,y1):
    band=Y[int(y0*k):int(y1*k), :].mean(0)   # horizontal arm rows averaged -> vertical arms show as dips? use narrow band at cross row
    return band
# locate crosses near preview row 708: vertical arms are dark thin lines ~ +-15 preview px tall
rows=slice(int(700*k),int(716*k))
prof=Y[rows,:].mean(0); sm=np.convolve(prof,np.ones(301)/301,'same'); d=prof-sm
xs=[]
for gx in (185,413,641,869,1097):
    lo,hi=int((gx-12)*k),int((gx+12)*k); xs.append(lo+np.argmin(d[lo:hi]))
xs=np.array(xs); sp=np.diff(xs); print('reseau columns (full px):',xs,'spacing',sp,'mean',sp.mean())
pxmm=sp.mean()/10; f=61.1*pxmm; print('px/mm %.2f  focal length in px (61.1 mm lens): %.0f'%(pxmm,f))
cx=xs[2]
cols=slice(int(633*k),int(649*k)); prow=Y[:,cols].mean(1); smr=np.convolve(prow,np.ones(301)/301,'same'); dr=prow-smr
lo,hi=int(696*k),int(720*k); cy=lo+np.argmin(dr[lo:hi]); print('principal point (full px):',cx,cy)
# --- horizon: for several columns find the sky->ground transition row
hp=[]
for px in (60,150,250,330,700,800,900,1000,1100,1200):
    X=int(px*k); col=Y[int(430*k):int(560*k), X-8:X+8].mean(1)
    g=np.diff(np.convolve(col,np.ones(9)/9,'same')); r=int(430*k)+np.argmax(g); hp.append((X,r))
hp=np.array(hp); print('horizon points (preview px):',np.round(hp/k).astype(int).tolist())
A=np.c_[hp[:,0],np.ones(len(hp))]; (m,b),res,_,_=np.linalg.lstsq(A,hp[:,1],rcond=None)
print('horizon line slope %.4f (%.2f deg), rms residual %.1f full px'%(m,np.degrees(np.arctan(m)),np.sqrt(np.mean((A@[m,b]-hp[:,1])**2))))
def elev(px,py,roll=True):
    d=np.array([px*k-cx,py*k-cy,f]); d/=np.linalg.norm(d)
    if roll:
        h1=np.array([0-cx,b-cy,f]); h2=np.array([4400-cx,m*4400+b-cy,f])
    else:
        yh=m*cx+b; h1=np.array([0-cx,yh-cy,f]); h2=np.array([4400-cx,yh-cy,f])
    n=np.cross(h1,h2); n/=np.linalg.norm(n)
    return np.degrees(np.arcsin(abs(d@n)))
for name,(px,py) in {'top of head':(215,868),'middle of head':(215,892),'notch beside head':(254,913),'middle of chest':(220,962)}.items():
    print(f'{name:20s} below horizon: {elev(px,py):.1f} deg (horizon tilt as camera roll)  {elev(px,py,False):.1f} deg (camera level, ground sloping)')
# --- edge softness: horizontal profiles across near-vertical shadow edges
def disc_factor():
    x=np.linspace(-1,1,4001); # fraction of disc (radius 1) exposed vs edge position
    fr=(np.arccos(-x)+x*np.sqrt(1-x*x))/np.pi
    return (np.interp(0.9,fr,x)-np.interp(0.1,fr,x))/2  # 10-90 width as fraction of diameter
fac=disc_factor(); print('10-90%% width of a disc penumbra = %.3f of its diameter'%fac)
def edge(name,py,x0,x1,half=6):
    r=Y[int((py-half)*k):int((py+half)*k), int(x0*k):int(x1*k)].mean(0)
    r=np.convolve(r,np.ones(5)/5,'valid')
    lo,hi=np.percentile(r,3),np.percentile(r,97); n=(r-lo)/(hi-lo)
    if n[0]>n[-1]: n=n[::-1]
    i10=np.argmax(n>0.1); i90=np.argmax(n>0.9); w=i90-i10
    ang=np.degrees(w/f)
    print(f'{name:34s} 10-90 width {w:4d} full px = {ang:.2f} deg -> source diameter {ang/fac:.2f} deg')
edge('head, left edge (y 895)',895,150,200)
edge('head, right edge (y 880)',880,235,285)
edge('shoulder, left edge (y 975)',975,125,170)
edge('torso, right edge (y 1000)',1000,275,320)
edge('left leg, outer edge (y 1150)',1150,95,150)
edge('right leg, outer edge (y 1150)',1150,280,335)
edge('left leg, outer edge (y 1270)',1270,75,135)
edge('right leg, outer edge (y 1270)',1270,300,360)
