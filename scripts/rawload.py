import numpy as np, struct
def rawload(path='raw5875/AS11-40-5875.tif'):
    f=open(path,'rb'); b=f.read(8); off=struct.unpack('<I',b[4:8])[0]; f.seek(off); n=struct.unpack('<H',f.read(2))[0]; tags={}
    for i in range(n):
        tag,typ,cnt,val=struct.unpack('<HHII',f.read(12)); tags[tag]=(typ,cnt,val)
    W=tags[256][2]; H=tags[257][2]
    typ,cnt,val=tags[273]; f.seek(val); so=np.frombuffer(f.read(4*cnt),'<u4')
    typ,cnt,val=tags[258]; f.seek(val); bits=struct.unpack('<3H',f.read(6))
    assert np.all(np.diff(so.astype(np.int64))==W*6), 'strips not contiguous'
    return np.memmap(path,dtype='<u2',mode='r',offset=int(so[0]),shape=(H,W,3)),tags,bits
if __name__=='__main__':
    import sys; sys.path.insert(0, 'scripts')
    from load import save_png
    a,tags,bits=rawload(); print(a.shape,'bits',bits,'photometric',tags.get(262),'orientation',tags.get(274))
    s=a[::12,::12].astype(np.float64); print('value range by channel:',[(int(s[...,c].min()),int(np.percentile(s[...,c],50)),int(s[...,c].max())) for c in range(3)])
    p=(s/s.max())**0.5*255
    for g in range(1000,a.shape[1],1000): p[:,g//12]=[255,0,0]
    for g in range(1000,a.shape[0],1000): p[g//12,:]=[255,0,0]
    save_png(p,'raw5875/preview.png'); print('preview',p.shape,'grid every 1000 raw px')
