import numpy as np, sys, json
sys.path.insert(0, 'scripts')
from load import *
m=load('lro/map.bmp')[...,0].astype(np.float64)
def blur(a,s):
    fy=np.fft.fftfreq(a.shape[0])[:,None]; fx=np.fft.fftfreq(a.shape[1])[None,:]
    return np.real(np.fft.ifft2(np.fft.fft2(a)*np.exp(-2*np.pi**2*s**2*(fx**2+fy**2))))
s1=blur(m,1.2); bg=blur(m,8.0); sd=np.sqrt(np.maximum(blur((m-bg)**2,16.0),1.0)); z=(s1-bg)/sd
def extrema(z,sign,thr,r=3):
    q=z*sign; ok=q>thr
    for dy in range(-r,r+1):
        for dx in range(-r,r+1):
            if dx or dy: ok&=q>=np.roll(np.roll(q,dy,0),dx,1)
    ys,xs=np.where(ok); keep=(xs>10)&(xs<m.shape[1]-10)&(ys>10)&(ys<m.shape[0]-10)
    return np.stack([xs[keep],ys[keep]],1), q[ys[keep],xs[keep]]
dark,dz=extrema(z,-1,1.5); bright,bz=extrema(z,1,2.5)
print('map',m.shape,'dark blobs',len(dark),'bright spots',len(bright))
area=m.shape[0]*m.shape[1]*0.0625
print('density per 100 m2: dark %.2f bright %.2f'%(len(dark)/area*100,len(bright)/area*100))
# lander: brightest compact blob near (668,897)
sub=s1[870:925,640:700]; yy,xx=np.unravel_index(np.argmax(sub),sub.shape)
w=m[870+yy-6:870+yy+7,640+xx-6:640+xx+7]; w=np.maximum(w-np.percentile(w,60),0)
gy,gx=np.mgrid[-6:7,-6:7]; lm=(640+xx+(w*gx).sum()/w.sum(), 870+yy+(w*gy).sum()/w.sum())
print('lander on map (px): %.1f %.1f'%lm)
def near(cat,x,y,r=8):
    d=np.hypot(cat[:,0]-x,cat[:,1]-y); i=np.argsort(d)[:3]; return [(int(cat[j,0]),int(cat[j,1]),round(float(d[j]),1)) for j in i if d[j]<r]
print('boulder seen by eye at ~(839.5,669.5): bright',near(bright,839.5,669.5),'dark',near(dark,839.5,669.5))
print('rim crater by eye ~(905,909): dark',near(dark,905,909))
print('12 m crater shadow by eye ~(855,745): dark',near(dark,855,745,14))
np.save('lro/dark.npy',dark); np.save('lro/bright.npy',bright); json.dump({'lm':lm},open('lro/lm.json','w'))
