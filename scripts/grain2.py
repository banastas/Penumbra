import numpy as np, sys
sys.path.insert(0, 'scripts')
from rawload import rawload
a,_,_=rawload()
def mad(x): return 1.4826*np.median(np.abs(x-np.median(x)))
def edgebands(name,x0,x1,y0,y1,side):   # side +1: object left of edge, sky right
    g=np.asarray(a[y0:y1,x0:x1,1],dtype=np.float32)
    if side<0: g=g[:,::-1]
    d=np.zeros_like(g); d[:,1:-1]=g[:,1:-1]-0.5*(g[:,:-2]+g[:,2:])
    bands=[(-300,-200),(-120,-60),(-60,-30),(-30,-15),(-15,-6),(6,15),(15,30),(30,60),(60,120),(200,300)]
    acc={b:([],[]) for b in bands}; n=0
    for r in range(g.shape[0]):
        row=np.convolve(g[r],np.ones(31)/31,'same')[20:-20]; row=np.pad(row,20,mode='edge'); hi=np.percentile(row,85); lo=np.percentile(row,15)
        if hi<2.2*max(lo,50): continue
        mid=(hi+lo)/2; idx=np.where((row[:-1]>mid)&(row[1:]<=mid))[0]
        idx=idx[(idx>320)&(idx<g.shape[1]-320)]
        if len(idx)<1 or len(idx)>3: continue
        e=idx[-1]; n+=1
        for b in bands:
            acc[b][0].append(g[r,e+b[0]:e+b[1]]); acc[b][1].append(d[r,e+b[0]:e+b[1]])
    print('%-26s rows used %d'%(name,n))
    if n<20: return
    print('   offset from edge (px):   '+'  '.join('%9s'%('%d..%d'%b) for b in bands))
    print('   mean brightness:         '+'  '.join('%9.0f'%np.mean(np.concatenate(acc[b][0])) for b in bands))
    print('   grain (absolute):        '+'  '.join('%9.1f'%mad(np.concatenate(acc[b][1])) for b in bands))
edgebands('Aldrin backpack | sky',9300,10400,6150,6950,+1)
edgebands('flag | sky (left edge)',4300,5500,5950,6850,-1)
edgebands('Aldrin helmet | sky (left)',7500,8600,6000,6500,-1)
# finer brightness bins at the finest scale
regions={'ground far':(3000,7250,8000,8200),'ground near':(3000,10000,11000,12500),'Aldrin (suit and backpack)':(8350,6100,9850,9300),'flag':(4900,5900,6350,6900),'lander':(1800,3300,2700,7200)}
edges=[700,1000,1400,2000,2800,4000,5600,8000,11000,16000,22000,32000,45000,64000]
print('grain as percent of brightness, 16x16 blocks, finest scale')
print('%-28s'%'bin'+''.join('%12s'%('%d+'%e) for e in edges[:-1]))
for name,(x0,y0,x1,y1) in regions.items():
    g=np.asarray(a[y0:y1,x0:x1,1],dtype=np.float32); B=16; H,W=(g.shape[0]//B)*B,(g.shape[1]//B)*B; g=g[:H,:W]
    d=np.zeros_like(g); d[:,1:-1]=g[:,1:-1]-0.5*(g[:,:-2]+g[:,2:])
    gb=g.reshape(H//B,B,W//B,B).swapaxes(1,2).reshape(-1,B*B); db=d.reshape(H//B,B,W//B,B).swapaxes(1,2).reshape(-1,B*B)
    m=gb.mean(1); s=1.4826*np.median(np.abs(db-np.median(db,1,keepdims=True)),1); row=''
    for i in range(len(edges)-1):
        k=(m>=edges[i])&(m<edges[i+1]); row+='%12s'%('%.2f (%d)'%(100*np.median(s[k]/m[k]),k.sum()) if k.sum()>=40 else '-')
    print('%-28s'%name+row)
