import numpy as np, sys
sys.path.insert(0, 'scripts')
from load import *
a=load(); k=4400/1339
L=lin(a); Y=0.2126*L[...,0]+0.7152*L[...,1]+0.0722*L[...,2]-0.041
ux,uy=int(500*k),int(540*k); lx,ly=int(480*k),int(820*k)
def reg(n,ox,oy,x0,y0,x1,y1):
    p=Y[oy+y0:oy+y1,ox+x0:ox+x1]; print(f'{n:44s} {np.median(p):.3f}  (p10 {np.percentile(p,10):.3f}, p90 {np.percentile(p,90):.3f})')
print('linear brightness above film base; sunlit ground = 0.36 to 0.41')
reg('PLSS back face, upper (faces up + camera)',ux,uy,560,260,700,330)
reg('PLSS back face, lower',ux,uy,250,520,440,620)
reg('PLSS lower end (faces down + camera)',ux,uy,90,660,210,760)
reg('PLSS top with flag, plain strip (faces up)',ux,uy,620,100,760,125)
reg('helmet, upper part',ux,uy,860,330,950,380)
reg('helmet, lower part',ux,uy,860,440,930,500)
reg('shoulder/upper back (faces up)',ux,uy,640,520,760,600)
reg('lower back / seat (faces camera)',lx,ly,300,60,520,200)
reg('right thigh, back (faces camera)',lx,ly,520,380,680,520)
reg('left calf',lx,ly,230,430,400,560)
print('profile across right lower leg (left->right), 8 bins:')
row=Y[ly+420:ly+520, lx+500:lx+730].mean(0); print(np.round([b.mean() for b in np.array_split(row,8)],3))
print('profile across left lower leg (left->right), 8 bins:')
row=Y[ly+430:ly+560, lx+200:lx+440].mean(0); print(np.round([b.mean() for b in np.array_split(row,8)],3))
print('ladder rung, top->bottom profile (rung in lower crop near x 760-1000,y 345-375):')
col=Y[ly+335:ly+385, lx+800:lx+980].mean(1); print(np.round([b.mean() for b in np.array_split(col,10)],3))
print('rung 2 (upper crop x 960-1150, y 590-620):')
col=Y[uy+575:uy+625, ux+980:ux+1120].mean(1); print(np.round([b.mean() for b in np.array_split(col,10)],3))
# foreground shadow texture: std in shadowed ground vs film border (noise only)
for n,(x0,y0,x1,y1) in {'film border':(300,10,900,40),'shadowed ground R':(800,1230,1150,1275),'sky':(80,700,300,880)}.items():
    p=Y[int(y0*k):int(y1*k),int(x0*k):int(x1*k)]
    # block means to remove pixel noise
    h,w=p.shape; b=p[:h//16*16,:w//16*16].reshape(h//16,16,w//16,16).mean((1,3))
    print(f'{n:20s} mean {p.mean():.4f}  pixel std {p.std():.4f}  16px-block std {b.std():.4f}')
