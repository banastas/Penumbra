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
F=json.load(open('pan/feat.json'))['feat']; F['P']=[(F['Pp'][0]+F['Pq'][0])/2,(F['Pp'][1]+F['Pq'][1])/2]
st=json.load(open('pan/station.json')); s=np.array(st['s']); B0=st['B0']; LM=np.array(st['LM'])
H=np.hypot(*(LM-s))*0.25*math.tan(math.radians(F['LM'][1])); print('camera to lander %.1f m; lander footpads %.2f m below the camera'%(np.hypot(*(LM-s))*0.25,H))
tests=[('Gc','d'),('c1','d'),('c2','d'),('c3','d'),('c4','d'),('c5','d'),('P','d'),('ring60','d'),('bA','b'),('bB','b'),('farB','b'),('E','d'),('S','d')]
def strict(s,B0,H,show=False):
    n=0; tot=0
    for k,t in tests:
        az,dep=F[k]; r0=H/math.tan(math.radians(dep))
        if r0<20: continue
        tot+=1; cat=dark if t=='d' else bright; d=cat-s; r=np.hypot(d[:,0],d[:,1])*0.25
        db=((np.degrees(np.arctan2(d[:,0],-d[:,1]))-(B0+az)+180)%360)-180
        ok=(np.abs(db)<=1.0)&(np.abs(r/r0-1)<=0.2); n+=ok.any()
        if show: print('  %-7s predicted %.0f m at bearing %.1f: %s'%(k,r0,(B0+az)%360,'match' if ok.any() else 'no match'))
    return n,tot
n,tot=strict(s,B0,H,True); print('rule as written beforehand: %d of %d features beyond 20 m match'%(n,tot))
rng=np.random.default_rng(11); res=np.array([strict(np.array([rng.uniform(400,3600),rng.uniform(400,2000)]),rng.uniform(0,360),H)[0] for t in range(5000)])
print('chance under the same rule: first 100 mean %.2f, max %d; 5000 placements mean %.2f; share scoring >= real: %.2f'%(res[:100].mean(),res[:100].max(),res.mean(),(res>=n).mean()))
# expected chance of the boulder bearing match
print('bright spots per 100 m2 over whole map: %.2f'%(len(bright)/(2400*4000*0.0625)*100))
# figure
x0,y0,x1,y1,zf=630,620,1010,980,3
c=m[y0:y1,x0:x1]; lo,hi=np.percentile(c,[0.5,99.7]); c=np.clip((c-lo)/(hi-lo),0,1)**0.8*255
c=np.repeat(np.repeat(c,zf,0),zf,1); c=np.stack([c,c,c],2)
def line(a,b,col,dash=1):
    n=int(np.hypot(*(b-a))*zf*2)
    for i in range(n):
        if (i//8)%dash: continue
        p=a+(b-a)*i/n; X=int((p[0]-x0)*zf); Y=int((p[1]-y0)*zf)
        if 1<=X<c.shape[1]-1 and 1<=Y<c.shape[0]-1: c[Y-1:Y+1,X-1:X+1]=col
def ring(p,r,col):
    for a in np.arange(0,360,1.5):
        X=int((p[0]-x0)*zf+r*math.cos(math.radians(a))); Y=int((p[1]-y0)*zf+r*math.sin(math.radians(a)))
        if 1<=X<c.shape[1]-1 and 1<=Y<c.shape[0]-1: c[Y-1:Y+1,X-1:X+1]=col
def ray(az,length,col,dash=1):
    b=math.radians(B0+az); line(s,s+length*4*np.array([math.sin(b),-math.cos(b)]),col,dash)
ray(F['LM'][0],66,[255,200,0]); ray(F['Gb'][0],75,[255,200,0])
for k in ('Gc','E','c2','P'): ray(F[k][0],80 if k!='E' else 9,[0,220,255],2)
ray(F['antisun'][0],14,[255,80,80],2)
ring(s,10,[0,255,0]); ring(np.array([900.,931.]),16,[255,0,255]); ring(LM,22,[255,200,0]); ring(np.array([840.,669.]),12,[255,200,0])
for d in range(0,100,10): c[c.shape[0]-14:c.shape[0]-8, 20+d*4*zf//10*1:20+(d+5)*4*zf//10]=[255,255,255]
save_png(c,'work/terrain_match.png'); print('figure',c.shape,'scale bar: dashes of 5 m, 100 m... check')
