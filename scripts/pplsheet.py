import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
for n in (5872,5873,5875):
    a=load(f'ppl/AS11-40-{n}.bmp'); c=a[::4,::4].astype(np.float64).copy()
    for g in range(500,4400,500): c[:,g//4]=[255,0,0]
    for g in range(500,4600,500): c[g//4,:]=[255,0,0]
    save_png(c,f'ppl/g{n}.png'); print(n,a.shape,c.shape,'grid every 500 full px')
