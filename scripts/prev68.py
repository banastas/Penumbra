import numpy as np, sys
sys.path.insert(0, 'scripts')
from rawload import rawload
from load import save_png
a,_,_=rawload('raw5868/AS11-40-5868.tif'); print(a.shape)
s=a[::12,::12].astype(np.float64); p=(s/65520)**0.35*255
for g in range(1000,a.shape[1],1000): p[:,g//12]=[255,0,0]
for g in range(1000,a.shape[0],1000): p[g//12,:]=[255,0,0]
save_png(p,'work/prev5868.png'); print(p.shape,'grid every 1000 raw px; green percentiles',np.percentile(s[...,1],[1,25,50,75,95,99,99.9]).astype(int).tolist())
