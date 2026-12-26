"""voo.py: herói/heroína nas cenas de asa-delta (field_cutin.narc): 10 quadros de 32x32 refeitos com os nossos sprites de campo"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nitro import *
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; F=R+'res/graphics/field_sprites/player/'
N=Narc(R+'res/prebuilt/data/field_cutin.narc'); FIXAS=(2,4,8,9,13,15)     # cores que a asa-delta e o vento usam
for pre,arq,pal in(('player_m',13,3),('player_f',16,4)):
    q=[]
    for s in('','_holding_pokeball'):
        i=Image.open(F+pre+s+'.png'); a=np.array(i); c=np.array(i.convert('RGB')).astype(int); c[a==0]=-1; q.append(c.reshape(-1,32,32,3))
    c,b=q; ab=lambda f,n:np.concatenate([np.full((n,32,3),-1),f[:32-n]]) if n>=0 else np.concatenate([f[-n:],np.full((-n,32,3),-1)])
    Q=[c[0],c[4],ab(c[0],1),ab(c[4],1),ab(c[0],-1),ab(c[4],-1),b[0],b[1],b[2],b[3]]; Z=np.stack(Q); m=Z[...,0]>=0
    P=paleta(N[pal])[:16].astype(int).copy(); px=Z[m]; U,n=np.unique(px,axis=0,return_counts=True)
    d=((U[:,None]-P[list(FIXAS)][None])**2).sum(2).min(1); r=U[d>900]; rn=n[d>900]; im=Image.fromarray(np.repeat(r,rn,0).astype('u1')[None]).quantize(9,method=2,dither=0); nv=np.array(im.getpalette()[:27]).reshape(-1,3); liv=[k for k in range(1,16) if k not in FIXAS]
    for k,v in zip(liv,nv): P[k]=v
    o=np.zeros(m.shape,'u1'); o[m]=1+((px[:,None]-P[1:][None])**2).sum(2).argmin(1)
    N[arq]=poe_tiles(N[arq],o.reshape(10,4,8,4,8).swapaxes(2,3).reshape(-1,8,8)); N[pal]=poe_paleta(N[pal],1,P[1:])
    print(pre,len(U),'cores ->',len(nv))
N.salva()
