import sys,numpy as np; S='/tmp/claude-0/s/032453793863/scratchpad/'; sys.path.insert(0,S)
from PIL import Image; from scipy import ndimage as nd
sys.argv=['x']; import recorte as r
def grava(R,ns):
    for (A,z),n in zip(R,ns):
        ys,xs=np.where(z); Image.fromarray(np.dstack([np.clip(A,0,255),z*255.]).astype('uint8')[ys.min():ys.max()+1,xs.min():xs.max()+1]).save(S+f'tri/arte/{n}.png')
def chave(p,lim):   # fundo liso (cinza ou o que for) ligado à borda
    a=np.array(Image.open(p).convert('RGB')).astype(float); c=np.median(np.concatenate([a[:4].reshape(-1,3),a[-4:].reshape(-1,3)]),0); d=np.abs(a-c).max(-1); L,k=nd.label(d<lim); e=set(np.r_[L[0],L[-1],L[:,0],L[:,-1]])-{0}; ar=nd.sum(d<lim,L,range(1,k+1)); dm=nd.mean(d,L,range(1,k+1)); bg=np.isin(L,list(e|{i+1 for i in range(k) if ar[i]>60 and dm[i]<3})); print(p[-20:],c,a.shape)
    m=nd.binary_erosion(~bg,iterations=1); L,k=nd.label(m,np.ones((3,3))); ar=nd.sum(m,L,range(1,k+1)); g=sorted(np.argsort(ar)[-3:],key=lambda i:nd.center_of_mass(L==i+1)[1]); ds=[nd.distance_transform_edt(L!=i+1) for i in g]; o=np.argmin(ds,0); pq=np.isin(L,np.where(ar>12)[0]+1); return [(a,pq&(o==j)&(np.min(ds,0)<60)) for j in range(3)]
n='filhonca brasonca oncalor'.split()
grava(chave(S+'hi/t/0.png',14),[x+'_c' for x in n]); grava(r.separa(S+'hi/t/43.png',2),['redengo_f','redengo_c'])
p='/home/user/pok-mon-brasil-/arte/iniciais/originais/oncalor.jpg'; im=Image.open(p).convert('RGB'); print(im.size,im.getpixel((3,3)))
grava(chave(p,40) if max(np.ptp(np.array(im.getpixel((3,3)))),0)<40 else r.separa(p,3),[x+'_f' for x in n])
W=Image.new('RGB',(8*300,300),(150,160,150))
for i,x in enumerate([a+b for a in n+['redengo'] for b in('_f','_c')]):
    q=Image.open(S+f'tri/arte/{x}.png'); print(x,q.size); q.thumbnail((290,290)); W.paste(q,(i*300,5),q)
W.save(S+'tri/arte3.png')
