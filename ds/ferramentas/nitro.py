# nitro.py: lê e grava os formatos gráficos do DS usados nas telas (NARC, RGCN, RLCN, RCSN)
import struct,numpy as np
from PIL import Image
class Narc:
    def __init__(s,p):
        s.p=p; d=s.d=bytearray(open(p,'rb').read()); n=struct.unpack_from('<I',d,0x18)[0]; g=d.find(b'GMIF')+8; s.g=g
        s.f=[(g+a,g+b) for a,b in (struct.unpack_from('<II',d,0x1c+i*8) for i in range(n))]
    def __getitem__(s,i): a,b=s.f[i]; return bytes(s.d[a:b])
    def __setitem__(s,i,x): a,b=s.f[i]; assert len(x)==b-a,(i,len(x),b-a); s.d[a:b]=x      # troca sem mudar o tamanho
    def __len__(s): return len(s.f)
    def salva(s): open(s.p,'wb').write(s.d)
def tiles(b,bpp=4): 
    d=np.frombuffer(b[0x30:],'u1')
    if bpp==4: d=np.stack([d&15,d>>4],1).ravel()
    n=len(d)//64; return d[:n*64].reshape(n,8,8).copy()
def poe_tiles(b,t,bpp=4):
    d=t.reshape(-1).astype('u1'); d=(d[0::2]|d[1::2]<<4) if bpp==4 else d; d=d.tobytes(); return b[:0x30]+d+b[0x30+len(d):]
def paleta(b): return np.array([[(v>>s&31)*8 for s in (0,5,10)] for v in struct.unpack(f'<{(len(b)-0x28)//2}H',b[0x28:])])
def poe_paleta(b,ini,cores):
    b=bytearray(b)
    for i,(r,g,a) in enumerate(cores): struct.pack_into('<H',b,0x28+(ini+i)*2,int(r)>>3|(int(g)>>3)<<5|(int(a)>>3)<<10)
    return bytes(b)
def mapa(b): w,h=struct.unpack_from('<HH',b,0x18); m=np.frombuffer(b[0x24:],'<u2')[:w*h//64]; return m.reshape(h//8,w//8)
def desenha(t,m,pal=None):
    H,W=m.shape; z=np.zeros((H*8,W*8),'u1')
    for y in range(H):
        for x in range(W):
            v=int(m[y,x]); k=v&1023
            if k<len(t):
                q=t[k]; q=q[:,::-1] if v>>10&1 else q; q=q[::-1] if v>>11&1 else q; z[y*8:y*8+8,x*8:x*8+8]=q
    return z
def pinta(z,p): return Image.fromarray(np.asarray(p,'u1')[z])
