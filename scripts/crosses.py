import numpy as np, sys, math
sys.path.insert(0, 'scripts')
from load import *
def Yof(a):
    L=lin(a); return 0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
S=752.25
def run(path,cx,cy,label):
    Y=Yof(load(path)); rows=[]
    # refine centre and grid using crosses on mid-bright ground
    def refine(x,y,r=14):
        best=(0,x,y)
        for dy in range(-r,r+1,1):
            for dx in range(-r,r+1,1):
                X,Yc=int(x+dx),int(y+dy)
                if Yc<60 or Yc>Y.shape[0]-60 or X<60 or X>Y.shape[1]-60: return None
                h=Y[Yc-1:Yc+2,X-30:X+31].mean(); v=Y[Yc-30:Yc+31,X-1:X+2].mean()
                bgv=(Y[Yc-9:Yc-5,X-30:X+31].mean()+Y[Yc+6:Yc+10,X-30:X+31].mean()+Y[Yc-30:Yc+31,X-9:X-5].mean()+Y[Yc-30:Yc+31,X+6:X+10].mean())/4
                sc=1-(h+v)/2/max(bgv,1e-3)
                if sc>best[0]: best=(sc,X,Yc)
        return best
    out=[]
    for j in range(-2,3):
        for i in range(-2,3):
            r=refine(cx+i*S,cy+j*S)
            if r is None: continue
            sc,X,Yc=r; arms=[]
            for (ax,ay) in ((1,0),(-1,0),(0,1),(0,-1)):
                line=[];bg=[]
                for t in range(8,30):
                    px,py=X+ax*t,Yc+ay*t
                    line.append(Y[py-1:py+2,px-1:px+2].min() if True else 0)
                    if ax: bg.append((Y[py-8:py-4,px].mean()+Y[py+5:py+9,px].mean())/2)
                    else: bg.append((Y[py,px-8:px-4].mean()+Y[py,px+5:px+9].mean())/2)
                # use mean along the arm's centre row/column instead of min
                if ax: lv=np.mean([Y[Yc,X+ax*t] for t in range(8,30)])
                else: lv=np.mean([Y[Yc+ay*t,X] for t in range(8,30)])
                arms.append((float(np.mean(bg)),float(1-lv/max(np.mean(bg),1e-3))))
            out.append((i,j,X,Yc,arms))
    print(label)
    for i,j,X,Yc,arms in out:
        print('  cross(%+d,%+d) at %4d,%4d  '%(i,j,X,Yc)+'  '.join('bg %.2f c %.2f'%a for a in arms))
    return out
run('pan/f5958.bmp',2111,2225,'reference frame with no person (5958)')
run('ppl/AS11-40-5875.bmp',2124,2288,'flag frame (5875)')
