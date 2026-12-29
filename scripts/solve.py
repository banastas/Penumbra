import numpy as np, sys, json, math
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
    ys,xs=np.where(ok); return np.stack([xs,ys],1).astype(float)
dark=extrema(z,-1,2.0); bright=extrema(z,1,2.5)
ys,xs=np.where(m[870:925,640:700]>=250); LM=np.array([640+xs.mean(),870+ys.mean()])
print('catalog: dark',len(dark),'bright',len(bright),'| lander at map px %.1f %.1f (saturated pixels: %d)'%(LM[0],LM[1],len(xs)))
F=json.load(open('pan/feat.json'))['feat']
F['P']=[(F['Pp'][0]+F['Pq'][0])/2,(F['Pp'][1]+F['Pq'][1])/2]
GB=np.array([840.,669.])
def bearing(a,b):  # from a to b, degrees clockwise from map-up
    return math.degrees(math.atan2(b[0]-a[0],-(b[1]-a[1])))%360
def station(R):
    best=None
    for th in np.arange(60,140,0.01):
        s=LM+R*4*np.array([math.sin(math.radians(th)),-math.cos(math.radians(th))])
        B0=(th+180)-F['LM'][0]
        e=((bearing(s,GB)-(B0+F['Gb'][0])+180)%360)-180
        if best is None or abs(e)<abs(best[0]): best=(e,th,s,B0%360)
    return best
tests=[('Gc','d'),('E','d'),('S','d'),('c1','d'),('c2','d'),('c3','d'),('c4','d'),('c5','d'),('P','d'),('ring60','d'),('bA','b'),('bB','b'),('farB','b')]
def score(s,B0,verbose=False):
    n=0
    for k,t in tests:
        az,dep=F[k]; rho=1/math.tan(math.radians(dep)); cat=dark if t=='d' else bright
        d=cat-s; r=np.hypot(d[:,0],d[:,1])*0.25; b=np.degrees(np.arctan2(d[:,0],-d[:,1]))
        db=((b-(B0+az)+180)%360)-180
        ok=(np.abs(db)<=1.0)&(r>=1.3*rho)&(r<=3.1*rho)
        n+=ok.any()
        if verbose:
            if ok.any():
                j=np.where(ok)[0][np.argmin(np.abs(db[ok]))]
                print('  %-7s %s bearing %6.1f  hit at map (%4d,%4d) off by %+.2f deg, %5.1f m away, ground %.1f m below camera, hits in window: %d'%(k,'crater ' if t=='d' else 'boulder',(B0+az)%360,cat[j,0],cat[j,1],db[j],r[j],r[j]/rho,ok.sum()))
            else: print('  %-7s %s bearing %6.1f  no hit; window %.0f to %.0f m'%(k,'crater ' if t=='d' else 'boulder',(B0+az)%360,1.3*rho,3.1*rho))
    return n
track=np.array([900.,931.]); rim=np.array([905.,908.])
for R in (58,60,62,64,66):
    e,th,s,B0=station(R)
    sun=(B0+F['antisun'][0]+180)%360
    print('lander range %d m -> camera at map (%.1f,%.1f); %.1f m from the track end; frame-5961 axis bearing %.1f; Sun azimuth implied %.1f; rim crater E predicted bearing %.1f vs map %.1f, range on map %.1f m; score %d of %d'%(R,s[0],s[1],np.hypot(*(s-track))*0.25,B0,sun,(B0+F['E'][0])%360,bearing(s,rim),np.hypot(*(s-rim))*0.25,score(s,B0),len(tests)))
e,th,s,B0=station(60); print('detail at 60 m:'); score(s,B0,True)
rng=np.random.default_rng(7); res=[]
for t in range(10000):
    rs=np.array([rng.uniform(400,3600),rng.uniform(400,2000)]); res.append(score(rs,rng.uniform(0,360)))
res=np.array(res); print('chance, first 100 placements: mean %.2f max %d; all 10000: mean %.2f, distribution'%(res[:100].mean(),res[:100].max(),res.mean()),np.bincount(res,minlength=14).tolist())
json.dump({'s':s.tolist(),'B0':B0,'LM':LM.tolist()},open('pan/station.json','w'))
