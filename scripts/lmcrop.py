import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
a=load('pan/f5961.bmp')
x0,y0,x1,y1=1100,1150,2050,1950
c=a[y0:y1,x0:x1].astype(np.float64)
for gx in range(1200,x1,100): c[:,gx-x0]=[255,0,0]
for gy in range(1200,y1,100): c[gy-y0,:]=[255,0,0]
save_png(c,'pan/lm.png'); print(c.shape,'grid every 100 full px from 1200,1200')
