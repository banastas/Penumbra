import sys, math; sys.path.insert(0, 'scripts')
import numpy as np, pl
from rawload import rawload
def prof(a, at, along, half=90, avg=70):
    u = np.array(along, float); u /= np.hypot(*u); nrm = np.array([-u[1], u[0]]); ts = np.arange(-half, half + 1); out = []
    for t in ts:
        pts = np.array(at)[None] + t * nrm[None] + np.arange(-avg, avg + 1, 2)[:, None] * u[None]
        out.append(np.median(a[np.round(pts[:, 1]).astype(int), np.round(pts[:, 0]).astype(int), 1].astype(float)))
    return ts, np.array(out)
def w(ts,p):
    lo, hi = np.median(p[:15]), np.median(p[-15:])
    if lo > hi: p = p[::-1]; lo, hi = hi, lo
    s = np.convolve(p, np.ones(5) / 5, 'same'); f = (s - lo) / (hi - lo); return int(np.where(f > 0.9)[0][0] - np.where(f > 0.1)[0][0]), hi/max(lo,1)
a,_,_=rawload(pl.path(5874))
print('shadow edge, averaged 140 px along it:', w(*prof(a,(11250,11166),(500,130))))
for avg in (5,15,40):
    ws=[w(*prof(a,(11250+dx,11166+dx*0.26),(500,130),avg=avg))[0] for dx in range(-300,301,60)]
    print('shadow edge, averaged %d px along it, at 11 places:'%(2*avg),sorted(ws),'median',np.median(ws))
for name,at,al in (('rock silhouette against its shadow',(10510,11250),(15,100)),('rock silhouette, higher',(10440,10950),(20,100))):
    ws=[w(*prof(a,(at[0]+k*al[0]*0.3,at[1]+k*al[1]*0.3),al,half=70,avg=avg))[0] for k in range(-3,4) for avg in (8,)]
    print(name,sorted(ws),'median',np.median(ws))
