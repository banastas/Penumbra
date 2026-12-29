import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
a=load('work2/full.bmp'); k=4400/1339
def crop(name,x0,y0,x1,y1,step=1):
    X0,Y0,X1,Y1=[int(v*k) for v in (x0,y0,x1,y1)]
    c=a[Y0:Y1:step,X0:X1:step].astype(np.float64)
    # draw a grid every 50 preview px for reading coordinates
    for gx in range((x0//50+1)*50,x1,50):
        c[:, int((gx-x0)*k/step)]=[255,0,0]
    for gy in range((y0//50+1)*50,y1,50):
        c[int((gy-y0)*k/step),:]=[255,0,0]
    save_png(c,f'work2/{name}.png'); print(name,c.shape,'grid lines every 50 preview px starting',(x0//50+1)*50,(y0//50+1)*50)
crop('shadow_top',120,840,340,1010,1)
crop('horizon',20,430,1260,560,3)
