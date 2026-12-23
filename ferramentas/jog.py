import numpy as np
from PIL import Image
from scipy import ndimage as nd
S='/tmp/claude-0/s/032453793863/scratchpad/'; R='/home/user/pokemon-brasil/graphics/'
a=np.array(Image.open(S+'canva/jog.png').convert('RGB')).astype(float); key=np.minimum(a[...,0],a[...,2])-a[...,1]; bg=key>95
near=nd.binary_dilation(bg,iterations=2)&~bg; sp=np.clip(key-10,0,None)*near; a[...,0]-=sp; a[...,2]-=sp
lab,k=nd.label(nd.binary_dilation(~bg,iterations=2)); ar=nd.sum(~bg,lab,range(1,k+1)); ids=sorted(np.argsort(ar)[-4:]+1,key=lambda i:nd.center_of_mass(lab==i)[1])
def spr(i,H,cut=None):
    m=(lab==i)&~bg; ys,xs=np.where(m); s=(slice(ys.min(),(ys.min()+cut if cut else ys.max()+1)),slice(xs.min(),xs.max()+1)); M=m[s].astype('f4'); Q=a[s]; h,w=M.shape; f=min(H/h,64/w); t=(round(w*f),round(h*f))
    rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(t,Image.BOX if f<1 else Image.BICUBIC)); A=rz(M); P=np.stack([rz(Q[...,q]*M) for q in range(3)],-1)/np.maximum(A,.05)[...,None]; op=A>.5
    w0=nd.gaussian_filter(op*1.,.8)[...,None]; P=np.clip(P+.9*(P-nd.gaussian_filter(P*op[...,None],(.8,.8,0))/np.maximum(w0,1e-3)),0,255); e=op&~nd.binary_erosion(op)&(P.mean(-1)<190); P[e]*=.6; return P,op
o=Image.new('RGB',(4*266,266),(232,240,224))
for n,(fi,bi) in {'brendan':(0,1),'may':(2,3)}.items():
    f=spr(ids[fi],64); b=spr(ids[bi],62,58)   # costas: da cintura para cima, como nos jogos
    X=np.vstack([f[0][f[1]],b[0][b[1]]]); L=X.mean(1,keepdims=True); F=np.hstack([L,(X-L)*1.6]); C=[F[F[:,0].argmin()]]
    for _ in range(14): C.append(F[np.min([((F-c)**2).sum(1) for c in C],0).argmax()])
    C=np.array(C)
    for _ in range(30): l=((F[:,None]-C[None])**2).sum(2).argmin(1); C=np.array([F[l==j].mean(0) if (l==j).any() else C[j] for j in range(15)])
    pal=np.array([[255,0,255]]+[X[l==j].mean(0) for j in range(15)]).astype(int)//8*8; pal[0]=(115,197,164)
    open(R+f'trainers/palettes/{n}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in pal))
    for q,(P,op) in enumerate((f,b)):
        ix=((P[...,None,:]-pal[None,None,1:])**2).sum(-1).argmin(-1)+1; ix=np.where(op,ix,0).astype('u1'); fr=np.zeros((64,64),'u1'); h,w=ix.shape; fr[64-h:,(64-w)//2:(64-w)//2+w]=ix
        p=R+f'trainers/{"back" if q else "front"}_pics/{n}.png'; H=Image.open(p).height//64; im=Image.fromarray(np.vstack([fr]*H)); im.putpalette([int(v) for c in pal for v in c]); im.save(p,bits=4)
        v=Image.fromarray(fr); v.putpalette([int(z) for c in pal for z in c]); v.info['transparency']=0; v=v.convert('RGBA').resize((256,256),0); o.paste(v,((0 if n=='brendan' else 2)*266+q*266,5),v)
o.save(S+'jogadores.png')
