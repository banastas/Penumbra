import numpy as np, sys, json, math
sys.path.insert(0, 'scripts')
from load import *
def Yof(a):
    L=lin(a); return 0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
F=4596.0; sky=json.load(open('ppl/sky.json'))['5875']; cx,cy=2124.,2288.
rho=math.atan(sky['b']); th=math.atan((cy-(sky['a']+sky['b']*cx))*math.cos(rho)/F)
print('camera roll %.2f deg, pitched down %.2f deg'%(math.degrees(rho),math.degrees(th)))
def ground(X,Y):   # flat ground coords in camera heights: (right, forward)
    dx,dy=X-cx,Y-cy; u=dx*math.cos(rho)+dy*math.sin(rho); v=-dx*math.sin(rho)+dy*math.cos(rho)
    D=v*math.cos(th)+F*math.sin(th); Fw=F*math.cos(th)-v*math.sin(th); return np.array([u/D,Fw/D])
a=load('ppl/AS11-40-5875.bmp'); Y=Yof(a)
edges={'person leg 1 top':((3100,2826),(4000,2840),-1),'person leg 1 bottom':((3100,2874),(4000,2880),1),
       'person leg 2 top':((3300,2905),(4000,2894),-1),'person leg 2 bottom':((3300,2945),(4000,2930),1),
       'rock top':((3520,3392),(4060,3425),-1),'rock bottom':((3520,3660),(4060,3666),1)}
foot={'person':ground(2950,2860),'rock':ground(3420,3530)}
res={}
for name,((xa,ya),(xb,yb),sg) in edges.items():
    P=[];W=[]
    for X in range(xa,xb+1,25):
        yc=ya+(yb-ya)*(X-xa)/(xb-xa); y0=int(yc)-45
        prof=Y[y0:y0+90,X-12:X+13].mean(1); s=np.convolve(prof,np.ones(3)/3,'same')
        g=np.gradient(s)*sg; i=int(np.argmax(g[5:-5]))+5
        lo=np.percentile(s,8); hi=np.percentile(s,92)
        if hi-lo<0.05: continue
        t=(s-lo)/(hi-lo) if sg>0 else (hi-s)/(hi-lo)   # rising 0->1 across the edge
        j=i
        while j>1 and t[j]>0.1: j-=1
        k=i
        while k<len(t)-2 and t[k]<0.9: k+=1
        # sub-pixel 10/50/90 crossings
        def cross(level,lo_i,hi_i):
            for q in range(lo_i,hi_i):
                if (t[q]-level)*(t[q+1]-level)<=0 and t[q+1]!=t[q]: return q+(level-t[q])/(t[q+1]-t[q])
            return None
        c10=cross(0.1,max(j-1,0),i+1); c50=cross(0.5,max(j-1,0),min(k+1,len(t)-1)); c90=cross(0.9,i-1,min(k+1,len(t)-1))
        if None in (c10,c50,c90) or c90-c10>30: continue
        P.append((X,y0+c50)); W.append((X,y0+c10,y0+c90))
    P=np.array(P); G=np.array([ground(x,y) for x,y in P])
    # robust line fit on ground: forward as a function of right
    k=np.ones(len(G),bool)
    for it in range(4):
        b,c=np.polyfit(G[k,0],G[k,1],1); r=G[:,1]-(c+b*G[:,0]); k=np.abs(r)<2.5*max(r[k].std(),1e-4)
    az=math.degrees(math.atan2(1.0,b)) if False else math.degrees(math.atan(b))
    who='person' if 'person' in name else 'rock'
    th_src=[]
    nrm=np.array([-b,1])/math.hypot(b,1)
    for (X,y1,y2) in np.array(W)[k]:
        g1=ground(X,y1); g2=ground(X,y2); w=abs(np.dot(g2-g1,nrm)); d=np.linalg.norm(ground(X,(y1+y2)/2)-foot[who])
        th_src.append((d,math.degrees(w/(d/math.cos(math.radians(15)))/0.687)))
    th_src=np.array(th_src)
    res[name]=(az,th_src)
    print('%-20s points %2d  shadow runs %.2f deg off the camera\'s left-right line | caster distance %.2f to %.2f camera heights | light width from blur: median %.2f deg (quartiles %.2f, %.2f) | image blur median %.1f px'%(name,k.sum(),az,th_src[:,0].min(),th_src[:,0].max(),np.median(th_src[:,1]),*np.percentile(th_src[:,1],[25,75]),np.median([w[2]-w[1] for w in np.array(W)[k]])))
