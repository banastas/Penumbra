import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
def Yof(a):
    L=lin(a); return 0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]
a=load('ppl/AS11-40-5875.bmp'); Y=Yof(a)
def edge(name,xa,xb,y0,y1,side):
    W=[];prof=[];XS=[]
    for y in range(y0,y1,6):
        row=Y[y:y+6,xa:xb].mean(0)
        if side<0: row=row[::-1]
        g=np.diff(np.convolve(row,np.ones(3)/3,'same'))
        if len(g)<80: continue
        i=int(np.argmin(g[30:-35]))+30
        hi=np.median(row[i-25:i-8]); lo=np.median(row[i+10:i+30])
        if hi-lo<0.06: continue
        t=(row-lo)/(hi-lo); j=i
        while j>0 and t[j]<0.9: j-=1
        k=i
        while k<len(t)-1 and t[k]>0.1: k+=1
        if k-j>25: continue
        W.append(k-j); XS.append(xa+i if side>0 else xb-1-i); prof.append(t[i-20:i+25])
    if not W: print(name,'no edge found'); return
    p=np.mean(prof,0)
    print('%-32s rows %3d at x~%d  10-90 width median %.1f px (quartiles %.1f, %.1f) | sky just outside vs far sky: min %+.3f | inside vs far inside: max %+.3f'%(name,len(W),np.median(XS),np.median(W),*np.percentile(W,[25,75]),p[26:36].min(),p[5:16].max()-1))
edge('Aldrin backpack right edge',2850,3150,1500,1840,+1)
edge('Aldrin helmet left edge',2380,2620,1500,1640,-1)
edge('flagpole right edge',1780,1980,1420,1840,+1)
edge('flag left edge',1200,1420,1460,1760,-1)
