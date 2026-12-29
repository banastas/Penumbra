import numpy as np, struct
def load(path='work/full.bmp'):
    b=open(path,'rb').read(54)
    off=struct.unpack('<I',b[10:14])[0]; w,h=struct.unpack('<ii',b[18:26]); bpp=struct.unpack('<H',b[28:30])[0]
    ch=bpp//8; row=(w*ch+3)//4*4
    m=np.memmap(path,dtype=np.uint8,mode='r',offset=off,shape=(abs(h),row))
    a=m[:,:w*ch].reshape(abs(h),w,ch)[:,:,:3][:,:,::-1]
    if h>0: a=a[::-1]
    return np.asarray(a)
def lin(a):
    x=a.astype(np.float64)/255
    return np.where(x<=0.04045,x/12.92,((x+0.055)/1.055)**2.4)
def save_png(a,path):
    import zlib
    a=np.ascontiguousarray(a.astype(np.uint8)); h,w=a.shape[:2]
    raw=b''.join(b'\x00'+a[y].tobytes() for y in range(h))
    def ck(t,d): 
        c=struct.pack('>I',len(d))+t+d; return c+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ck(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ck(b'IDAT',zlib.compress(raw,6))+ck(b'IEND',b''))
