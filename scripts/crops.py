import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
a=load(); k=4400/1339
def crop(name,x0,y0,x1,y1,step=1,stretch=None):
    X0,Y0,X1,Y1=[int(v*k) for v in (x0,y0,x1,y1)]
    c=a[Y0:Y1:step,X0:X1:step].astype(np.float64)
    if stretch: lo,hi=stretch; c=np.clip((c-lo)/(hi-lo),0,1)*255
    save_png(c,f'work/{name}.png'); print(name,c.shape)
crop('upper',500,540,860,820,1)          # PLSS, helmet, ladder top
crop('lower',480,820,860,1130,1)         # legs, boots, ladder foot
crop('shadow_stretch',30,1150,1260,1290,3,stretch=(20,110))  # foreground shadow, levels stretched
