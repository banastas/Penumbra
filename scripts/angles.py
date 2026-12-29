import numpy as np, json, math
sky=json.load(open('pan/sky.json')); F=4596.0
def ang(n,X,Y):
    s=sky[str(n)]; rho=math.atan(s['b']); cx,cy=s['cx'],s['cy']
    dist=(cy-(s['a']+s['b']*cx))*math.cos(rho); th=math.atan(dist/F)
    dx,dy=X-cx,Y-cy
    u=dx*math.cos(rho)+dy*math.sin(rho); v=-dx*math.sin(rho)+dy*math.cos(rho)
    D=v*math.cos(th)+F*math.sin(th); Fw=F*math.cos(th)-v*math.sin(th)
    return math.degrees(math.atan2(u,Fw)), math.degrees(math.atan2(D,math.hypot(u,Fw)))
P={5961:{'LM':(1547,1826),'TV':(2460,1629),'antisun':(720,2955),'rb1':(3440,2169),'dk1':(3700,1835)},
   5960:{'TV':(330,1584),'rb1':(1280,2084),'dk1':(1600,1774),'R60':(3220,1544),'S1':(3320,1904),'S2':(3690,1914),'ring60':(3480,1924)},
   5959:{'R60':(600,1400),'S1':(780,1740),'S2':(1080,1750),'Gc':(2440,1380),'Gb':(2390,1270),'rK':(2130,1490),'rM':(3470,1226),'c1':(3290,1530),'c2':(2480,1670)},
   5958:{'Gc':(1480,1288),'Gb':(1450,1184),'rK':(1220,1414),'rM':(2500,1098),'bA':(3820,1034),'Pp':(1920,1154),'c3':(3880,1174),'S':(3300,1770),'E':(2370,2370)},
   5957:{'rM':(910,1082),'bA':(2180,1052),'bB':(2850,992),'dbl':(2770,1282),'Pq':(320,1122),'c3':(2250,1192),'S':(1920,1770),'E':(1290,2280)},
   5956:{'bA':(650,1272),'bB':(1320,1212),'dbl':(1260,1512),'farB':(3400,1088),'c4':(2280,1162),'c5':(1670,1146),'LWtip':(1920,1832)}}
A={n:{k:ang(n,*v) for k,v in d.items()} for n,d in P.items()}
ties={(5961,5960):['TV','rb1','dk1'],(5960,5959):['R60','S1','S2'],(5959,5958):['Gb','rK','rM','Gc'],(5958,5957):['rM','bA','c3','S'],(5957,5956):['bA','bB','dbl']}
yaw={5961:0.0}
for (a,b),ks in ties.items():
    d=[A[a][k][0]-A[b][k][0] for k in ks]
    print(a,'->',b,'yaw steps from each tie:',' '.join('%s %.2f'%(k,x) for k,x in zip(ks,d)),'| depression pairs:',' '.join('%s %.2f/%.2f'%(k,A[a][k][1],A[b][k][1]) for k in ks))
    use=[x for k,x in zip(ks,d) if k not in('S','E','c3')] or d
    yaw[b]=yaw[a]+float(np.median(use))
print('frame yaw relative to 5961 (deg, clockwise positive):',{k:round(v,2) for k,v in yaw.items()})
feat={}
for n,d in A.items():
    for k,(az,dep) in d.items(): feat.setdefault(k,[]).append((n,az+yaw[n],dep))
out={}
for k,v in feat.items():
    az=np.mean([x[1] for x in v]); dep=np.mean([x[2] for x in v])
    out[k]=(float(az),float(dep)); print('%-8s az %7.2f  dep %5.2f  flat-ground range per metre of camera height %6.1f  frames %s'%(k,az,dep,1/math.tan(math.radians(dep)),[x[0] for x in v]))
json.dump({'feat':out,'yaw':yaw},open('pan/feat.json','w'))
