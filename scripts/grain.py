import numpy as np, sys
sys.path.insert(0, 'scripts')
from rawload import rawload
a,_,_=rawload()
regions={'ground near':(3000,10000,11000,12500),'ground far':(3000,7250,8000,8200),'Aldrin torso':(8450,6700,9050,7900),'Aldrin legs':(8850,8000,9350,9300),
         'Aldrin backpack':(9250,6100,9800,7500),'flag':(4900,5900,6350,6900),'lander':(1800,3300,2700,7200),'film edge (unexposed)':(900,2000,1300,12000)}
edges=[250,500,1000,2000,4000,8000,16000,32000,65000]
def blocks(g,B=32):
    H,W=(g.shape[0]//B)*B,(g.shape[1]//B)*B; g=g[:H,:W]
    d=g[:,1:-1]-0.5*(g[:,:-2]+g[:,2:]); d=np.pad(d,((0,0),(1,1)))
    gb=g.reshape(H//B,B,W//B,B).swapaxes(1,2).reshape(-1,B*B); db=d.reshape(H//B,B,W//B,B).swapaxes(1,2).reshape(-1,B*B)
    m=gb.mean(1); s=1.4826*np.median(np.abs(db-np.median(db,1,keepdims=True)),1)
    # reject blocks with strong scene structure: large range of 8x8 sub-means relative to mean
    sub=gb.reshape(-1,B//8,8,B//8,8).mean((2,4)).reshape(len(m),-1); flat=(sub.max(1)-sub.min(1))<0.35*np.maximum(m,50)
    return m[flat],s[flat]
res={}
for name,(x0,y0,x1,y1) in regions.items():
    g=np.asarray(a[y0:y1,x0:x1,1],dtype=np.float32)
    m1,s1=blocks(g)
    g4=g[:g.shape[0]//4*4,:g.shape[1]//4*4].reshape(g.shape[0]//4,4,g.shape[1]//4,4).mean((1,3)); m4,s4=blocks(g4,16)
    res[name]=(m1,s1,m4,s4)
for scale,(im,isd) in (('finest scale, 5 micron pixels',(0,1)),('4x4 averaged, 20 micron',(2,3))):
    print(scale,'- grain as a percent of brightness (blocks counted)')
    print('%-24s'%'brightness bin'+''.join('%14s'%('%d-%d'%(edges[i],edges[i+1])) for i in range(len(edges)-1)))
    for name,r in res.items():
        m,s=r[im],r[isd]; row=''
        for i in range(len(edges)-1):
            k=(m>=edges[i])&(m<edges[i+1])
            row+='%14s'%('%.2f (%d)'%(100*np.median(s[k]/m[k]),k.sum()) if k.sum()>=15 else '-')
        print('%-24s'%name+row)
