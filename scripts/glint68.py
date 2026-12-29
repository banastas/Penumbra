import numpy as np, sys
sys.path.insert(0, 'scripts')
from rawload import rawload
from load import save_png
a,_,_=rawload('raw5868/AS11-40-5868.tif')
def avg(g,k): return g[:g.shape[0]//k*k,:g.shape[1]//k*k].reshape(g.shape[0]//k,k,g.shape[1]//k,k).mean((1,3))
gr=avg(np.asarray(a[9700:11700,2000:5800,1],dtype=np.float32),8)
print('sunlit ground, 8x8 averaged, green: median %d, 99th %d, 99.9th %d, max %d'%(np.median(gr),*np.percentile(gr,[99,99.9]),gr.max()))
T=float(np.percentile(gr,99.9)); print('threshold (brightest matte sunlit ground):',int(T),' scan ceiling 65520')
for name,(x0,y0,x1,y1) in {'lander shadowed face':(8400,2200,12500,10000),'Aldrin':(6000,6200,8800,10900)}.items():
    g=avg(np.asarray(a[y0:y1,x0:x1,1],dtype=np.float32),4); hot=g>T
    print('%-22s share of area above threshold: %.3f%%; at ceiling (>64000): %.3f%%'%(name,100*hot.mean(),100*(g>64000).mean()))
    # label connected hot spots (4x4-averaged pixels)
    lab=np.zeros(g.shape,np.int32); n=0; sizes=[]
    ys,xs=np.where(hot)
    for y,x in zip(ys,xs):
        if lab[y,x]: continue
        n+=1; st=[(y,x)]; lab[y,x]=n; c=0; ymin=ymax=y; xmin=xmax=x; pk=0
        while st:
            yy,xx=st.pop(); c+=1; pk=max(pk,g[yy,xx]); ymin=min(ymin,yy);ymax=max(ymax,yy);xmin=min(xmin,xx);xmax=max(xmax,xx)
            for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
                y2,x2=yy+dy,xx+dx
                if 0<=y2<g.shape[0] and 0<=x2<g.shape[1] and hot[y2,x2] and not lab[y2,x2]: lab[y2,x2]=n; st.append((y2,x2))
        sizes.append((c,max(ymax-ymin,xmax-xmin)+1,x0+4*(xmin+xmax)//2,y0+4*(ymin+ymax)//2,pk))
    S=np.array(sizes) if sizes else np.zeros((0,5))
    comp=S[(S[:,1]*4<=40)&(S[:,0]>=2)] if len(S) else S
    print('   spots above threshold: %d; compact (2+ cells, under 40 px across): %d; of those at ceiling: %d; large patches (over 40 px): %d'%(len(S),len(comp),(comp[:,4]>64000).sum() if len(comp) else 0,(S[:,1]*4>40).sum() if len(S) else 0))
    if len(S):
        big=S[np.argsort(-S[:,0])][:8]; print('   largest patches (cells, extent px, x, y, peak):',[(int(r[0]),int(r[1]*4),int(r[2]),int(r[3]),int(r[4])) for r in big])
    np.save('work/spots_%s.npy'%name.split()[0],S)
c=a[6100:11000:4,5900:8900:4].astype(np.float64); p=(c/c.max())**0.45*255
for gx in range(6000,8900,500): p[:,(gx-5900)//4]=[255,0,0]
for gy in range(6500,11000,500): p[(gy-6100)//4,:]=[255,0,0]
save_png(p,'work/aldrin68.png'); print('crop',p.shape,'origin 5900,6100 quarter res, lines every 500 raw px from x=6000, y=6500')
