import numpy as np, sys
sys.path.insert(0, 'scripts')
from rawload import rawload
a,_,_=rawload('raw5868/AS11-40-5868.tif')
def avg(g,k): return g[:g.shape[0]//k*k,:g.shape[1]//k*k].reshape(g.shape[0]//k,k,g.shape[1]//k,k).mean((1,3))
def box(x0,y0,x1,y1): return avg(np.asarray(a[y0:y1,x0:x1,1],dtype=np.float32),8)
faces={'helmet upper half':(8080,6860,8440,7080),'helmet lower half':(8160,7160,8460,7380),'backpack top face (by the flag patch)':(7740,6340,8140,6620),
       'backpack upper slope':(6700,6660,7500,6980),'backpack back face':(6380,7180,7180,7820),'backpack bottom edge':(6180,7920,7100,8100),
       'sunlit ground':(2000,9700,5800,11700),'sky':(3000,4000,5000,6000),'unexposed film edge':(900,3000,1300,9000)}
for n,b in faces.items():
    g=box(*b); print('%-40s median %6d  (quartiles %6d, %6d)'%(n,np.median(g),*np.percentile(g,[25,75])))
gr=box(2000,9700,5800,11700); gmax=float(gr.max()); print('ground: 99.9th %d, max %d (8x8 averaged)'%(np.percentile(gr,99.9),gmax))
for n,(x0,y0,x1,y1) in {'lander shadowed face':(8400,2200,12500,9400),'Aldrin above the ground line':(6000,6200,8800,9300)}.items():
    g=box(x0,y0,x1,y1); print('%-30s cells %d | above ground 99.9th: %d (%.3f%%; ground itself 0.100%%) | above ground max: %d | at ceiling (>64000): %d | region max %d'%(n,g.size,(g>np.percentile(gr,99.9)).sum(),100*(g>np.percentile(gr,99.9)).mean(),(g>gmax).sum(),(g>64000).sum(),g.max()))
    ys,xs=np.where(g>gmax)
    if len(ys): print('    cells above ground max at (raw x,y,value):',[(x0+8*int(x),y0+8*int(y),int(g[y,x])) for y,x in list(zip(ys,xs))[:14]])
