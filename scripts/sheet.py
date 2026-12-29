import numpy as np, sys, subprocess, os
sys.path.insert(0, 'scripts')
from load import *
tiles=[]
for n in range(5954,5962):
    subprocess.run(['sips','-Z','600','-s','format','bmp',f'pan/AS11-40-{n}.jpg','--out',f'pan/s{n}.bmp'],capture_output=True)
    subprocess.run(['sips','-s','format','bmp',f'pan/AS11-40-{n}.jpg','--out',f'pan/f{n}.bmp'],capture_output=True)
    t=load(f'pan/s{n}.bmp'); print(n,t.shape); tiles.append(t[:600,:574])
row1=np.hstack(tiles[:4]); row2=np.hstack(tiles[4:])
save_png(np.vstack([row1,row2]),'pan/sheet.png')
