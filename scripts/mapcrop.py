import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
m=load('lro/map.bmp'); print(m.shape)
def crop(name,x0,y0,x1,y1,z,grid=20):
    c=m[y0:y1,x0:x1].astype(np.float64)
    c=np.clip((c-40)*1.6,0,255)
    c=np.repeat(np.repeat(c,z,0),z,1)
    for gx in range((x0//grid+1)*grid,x1,grid):
        c[::2,(gx-x0)*z]=[255,60,60] if gx%100==0 else c[::2,(gx-x0)*z]
    for gy in range((y0//grid+1)*grid,y1,grid):
        c[(gy-y0)*z,::2]=[255,60,60] if gy%100==0 else c[(gy-y0)*z,::2]
    save_png(c,f'lro/{name}.png'); print(name,c.shape)
crop('site',560,740,1080,1000,3)       # lander to Little West, red dotted lines every 100 map px (25 m)
