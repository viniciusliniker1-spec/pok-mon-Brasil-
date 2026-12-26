"""arte80.py: sprites 80x80 dos Pokémon brasileiros (frente e costas) a partir das artes originais em alta.
uso: python3 arte80.py PASTA_FERRAMENTAS_GBA SAIDA [parte total]"""
import sys,os,json,numpy as np
from PIL import Image
T,O=sys.argv[1:3]; pt,tt=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,1); sys.argv=['x']; sys.path.insert(0,T)
import recorte as r, arte5 as a5, arte6 as a6, mega6 as m6
s=r.s; G=s.G; nd=r.nd; tam=lambda h:max(48,min(80,round(h*1.28)))
def poe(P,op,p,mi):
    ix=((P[...,None,:]-p[None,None,1:].astype(float))**2).sum(-1).argmin(-1)+1; ix=np.where(op,ix,0).astype('u1'); h,w=ix.shape; o=np.zeros((80,80),'u1'); x=(80-w)//2; o[80-h:,x:x+w]=ix
    L,k=nd.label(o>0,np.ones((3,3))); q=nd.sum(o>0,L,range(1,k+1)); o[np.isin(L,[i+1 for i in range(k) if q[i]<mi])]=0; return o
def faz(n,H,f,b,mi=8):
    d=G+n.replace('_mega','/mega'); p=r.pal(d+'/normal.pal'); q=[]
    for c,h in ((f,tam(H)),(b,min(80,tam(H)+4))): P,op=r.reduz(*c,h); q.append(poe(P,op,p,mi))
    np.savez_compressed(f'{O}/{n}.npz',f=q[0],b=q[1]); print(n,flush=True)
J=[]
for f,b,v in r.FOLHAS:
    if f: J.append(('r',f,b,v))
J.append(('r','canva/f21.png',None,[('redengo',62)]))
for f,b,v in a5.N: J.append(('5',f,b,v))
for k,v in a6.F.items(): J.append(('6',k,0,v))
for k,v in m6.FO.items(): J.append(('m',k,0,v))
for i,(t,f,b,v) in enumerate(J):
    if i%tt!=pt: continue
    if t in 'r5':
        if b is None: x=r.separa(f,2); faz('redengo',62,x[0],x[1]); continue
        fr,bk=r.separa(f,len(v)),r.separa(b,len(v))
        for j,z in enumerate(v):
            if not z: continue
            c,e=fr[j],bk[j]
            if z[0]=='tuiuvento': c,e=a5.limpa(*c),a5.limpa(*e)
            faz(z[0],z[1],c,e,r.MI.get(z[0],8))
    elif t=='6':
        fr,bk=a6.corta(s.S+f'flow/{f:02d}.jpg',len(v))
        for j,z in enumerate(v): faz(z[0],z[1],a6.ajusta(z[0],fr[j],0),a6.ajusta(z[0],bk[j],1),5)
    else:
        fr,bk=a6.corta(s.S+f'flow/m{f}.png',3)
        for j,n in enumerate(v):
            cs=[(a,m&~(m&(a[...,0]>a[...,1]+45)&(a[...,2]>a[...,1]+35))) for a,m in (fr[j],bk[j])]; faz(n.lower()+'_mega',62,*cs,5)
