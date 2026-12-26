"""ps_equipe.py: 'HP' -> 'PS' nos botões da equipe durante a luta e nas outras telas com o mesmo desenho (9x4)"""
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nitro import *
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; os.chdir(D)
B=lambda s:np.array([[c=='1' for c in r] for r in s.split()])
HP=B('110101111 110101101 111101111 110101100'); PS=B('111101111 110101100 111100011 110001111')
def troca(z):
    n=[]
    for y in range(z.shape[0]-3):
        for x in np.where((z[y,:-8]==z[y,1:-7])&(z[y,:-8]!=z[y,2:-6]))[0]:
            q=z[y:y+4,x:x+9]; c=q[:,:1]
            if ((q==c)==HP).all() and q[0,0]==q[3,0] and q[1,0]==q[2,0]: f=q[:,4:5].copy(); q[:]=np.where(PS,c.copy(),f); n.append((x,y))
    return n
for p in glob.glob('res/prebuilt/**/*.narc',recursive=True):
    N=Narc(p) if open(p,'rb').read(4)==b'NARC' else []; m=0
    for i in range(len(N)):
        if N[i][:4]!=b'RGCN' or len(N[i])<0x230 : continue
        t=tiles(N[i])
        if len(t)<32: continue
        k=len(t)//32*32; z=t[:k].reshape(-1,32,8,8).swapaxes(1,2).reshape(-1,256).copy(); r=troca(z)
        if r: t[:k]=z.reshape(-1,8,32,8).swapaxes(1,2).reshape(-1,8,8); N[i]=poe_tiles(N[i],t); m=1; print(p,i,r)
    if m: N.salva()
for p in glob.glob('res/graphics/**/*.png',recursive=True):
    i=Image.open(p)
    if i.mode in 'PL' and i.width<400:
        r=troca(np.array(i))
        if r: print('PNG',p,r)
