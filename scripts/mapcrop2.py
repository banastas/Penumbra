import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
m=load('lro/map.bmp')
def crop(name,x0,y0,x1,y1,z):
    c=m[y0:y1,x0:x1].astype(np.float64); lo,hi=np.percentile(c,[0.5,99.8]); c=np.clip((c-lo)/(hi-lo),0,1)**0.8*255
    c=np.repeat(np.repeat(c,z,0),z,1)
    for gx in range((x0//20+1)*20,x1,20): c[::(1 if gx%100==0 else 4),(gx-x0)*z]=[255,60,60]
    for gy in range((y0//20+1)*20,y1,20): c[(gy-y0)*z,::(1 if gy%100==0 else 4)]=[255,60,60]
    save_png(c,f'lro/{name}.png'); print(name,c.shape,'origin',x0,y0,'zoom',z,'dotted every 20 px (5 m), solid every 100 px (25 m)')
crop('north',760,620,1000,960,4)
