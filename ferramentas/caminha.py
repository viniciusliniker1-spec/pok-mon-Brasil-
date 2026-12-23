# caminha.py JOGO: folhas de caminhada (32x32, 6 quadros) dos Pokémon brasileiros a partir da nossa arte de frente e de costas
import sys,os,re,numpy as np
from PIL import Image
G=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('JOGO','/home/user/pokemon-brasil')).rstrip('/')+'/'
D={'':set()}
# já olham para a esquerda na arte de frente = não espelhar; os daqui olham para a direita
DIREITA=set(os.environ.get('DIREITA','').split()) or set(''.split())
FLUTUA=set('BOLETREVAS PIPACEROL PIRARUBI FORROBLETA CORDELIRIO PASTELVENTO FRANCALEIA COADORZAO GRALPINHA GRALHUCA PICHOMBO BOTINHO BOTOLABIA BOITACHA BONDIM EQUADIM MANDALOURO JANGADIM IARAPEMA SACIROL AEROARA GRALHUCA_MEGA BOITACHA_MEGA BOTOLABIA_MEGA'.split())
def pal(p): return np.array([list(map(int,l.split())) for l in open(p).read().split('\n')[3:19]],float)
def pasta(s):
    for d in (s.lower().replace('_','/'),s.lower()):
        if os.path.exists(G+f'graphics/pokemon/{d}/front.png'): return G+f'graphics/pokemon/{d}/'
def reduz(a,P,Q,esc):
    m=a>0; y,x=np.where(m); a=a[y.min():y.max()+1,x.min():x.max()+1]; h,w=a.shape
    H,W=max(1,round(h*esc)),max(1,round(w*esc)); c=np.concatenate([P[a],Q[a]],2); al=(a>0).astype(float)
    out=np.zeros((H,W,6)); A=np.zeros((H,W))
    ys=np.linspace(0,h,H+1); xs=np.linspace(0,w,W+1)
    def pesos(b,n):
        M=np.zeros((len(b)-1,n))
        for i in range(len(b)-1):
            for j in range(int(b[i]),min(n,int(np.ceil(b[i+1])))): M[i,j]=min(b[i+1],j+1)-max(b[i],j)
        return M/M.sum(1,keepdims=True)
    My,Mx=pesos(ys,h),pesos(xs,w); A=My@al@Mx.T
    for k in range(6): out[:,:,k]=My@(c[:,:,k]*al)@Mx.T/np.maximum(A,1e-6)
    m=A>=.42
    from scipy.ndimage import label,binary_opening,convolve
    cheio=al>0; fino=cheio&~binary_opening(cheio,np.ones((3,3))); n0=(My@fino.astype(float)@Mx.T>=.2)&~m   # pernas, antenas e cordas de 1 ou 2 pixels
    n0&=convolve(m.astype(int),np.ones((3,3),int),mode='constant')<=3; m=m|n0
    L,n=label(m,np.ones((3,3)))
    for i in range(1,n+1):
        if (L==i).sum()<.06*m.sum(): m[L==i]=False
    # realce: puxa contraste local e escurece o contorno, como nos sprites do jogo
    viz=np.ones_like(m); p=np.pad(m,1)
    viz=p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]
    med=out[m].mean(0); out=med+(out-med)*1.18
    out[m&~viz]*=.5
    return np.clip(out,0,255),m
def quadro(o,m,flut):
    F=np.zeros((32,32,6)); M=np.zeros((32,32),bool); H,W=m.shape; y=(28 if flut else 30)-H; x=16-W//2
    F[y:y+H,x:x+W]=o; M[y:y+H,x:x+W]=m; return F,M
def passo(F,M,flut):
    f,m=F.copy(),M.copy()
    if flut: return np.roll(f,-1,0),np.roll(m,-1,0)
    y,x=np.where(M); b=y.max()+1; meio=(x.min()+x.max()+1)//2; t=max(3,(b-y.min())//4)
    # ergue um pé: as últimas linhas da metade esquerda sobem 1 pixel
    f[b-t:b-1,:meio]=F[b-t+1:b,:meio]; m[b-t:b-1,:meio]=M[b-t+1:b,:meio]; m[b-1,:meio]=False
    return f,m
def quantiza(X,k=15,it=14):
    rs=np.random.RandomState(1); u=np.unique(X.round(),axis=0); C=[X[X.sum(1).argmin()]]
    for _ in range(min(k,len(u))-1):
        d=np.min([((X-c)**2).sum(1) for c in C],0); C.append(X[d.argmax()])
    C=np.array(C)
    for _ in range(it):
        l=((X[:,None]-C[None])**2).sum(2).argmin(1)
        for j in range(len(C)):
            if (l==j).any(): C[j]=X[l==j].mean(0)
    return C,((X[:,None]-C[None])**2).sum(2).argmin(1)
def jasc(p,c): open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in x) for x in c))
def faz(s):
    d=pasta(s); P,Q=pal(d+'normal.pal'),pal(d+'shiny.pal')
    fr=np.array(Image.open(d+'front.png'))[:64]&15; bk=np.array(Image.open(d+'back.png'))[:64]&15
    def esc(a):
        y,x=np.where(a>0); h=y.max()-y.min()+1; w=x.max()-x.min()+1; return min((2+h*.4)/h,30/w)
    fl=s in FLUTUA; q=[]
    ef=esc(fr); y,_=np.where(fr>0); hf=np.ptp(y)+1; y,x=np.where(bk>0); eb=min(ef*hf/(np.ptp(y)+1),30/(np.ptp(x)+1))
    o,m=reduz(fr,P,Q,ef); f=quadro(o,m,fl); q+=[f,passo(*f,fl)]
    b=quadro(*reduz(bk,P,Q,eb),fl); q+=[b,passo(*b,fl)]
    l=fr[:,::-1] if s in DIREITA else fr; l=quadro(*reduz(l,P,Q,ef),fl); q+=[l,passo(*l,fl)]
    X=np.concatenate([a[m] for a,m in q]); C,lb=quantiza(X); im=np.zeros((32,192),np.uint8); k=0
    for i,(a,m) in enumerate(q): n=m.sum(); im[:,i*32:i*32+32][m]=lb[k:k+n]+1; k+=n
    C=np.vstack([C,np.zeros((15-len(C),6))]).round().clip(0,255)
    n=np.vstack([[208,248,184],C[:,:3]]); z=np.vstack([[208,248,184],C[:,3:]])
    I=Image.fromarray(im,'P'); I.putpalette([int(v) for v in n.ravel()]); I.save(d+'overworld.png',bits=4); jasc(d+'overworld_normal.pal',n); jasc(d+'overworld_shiny.pal',z); return I
if __name__=='__main__':
    sp=[]
    for f in ('','2','3','4','5','6','7'): sp+=re.findall(r'\[SPECIES_(\w+)\] *=',open(G+f'src/data/pokemon/species_info/brasil{f}.h').read())
    from multiprocessing import Pool
    with Pool(4) as p: ims=p.map(faz,sp)
    if os.environ.get('PREVIA'):
        W=Image.new('RGB',(5*200,12*34),(120,180,110))
        for i,im in enumerate(ims):
            a=np.array(im); W.paste(im.convert('RGB'),(i%5*200,i//5*34),Image.fromarray(((a>0)*255).astype('uint8')))
        W.resize((2000,816),0).save(os.environ['PREVIA']); print(sp)
    # código
    def add(f,ini,novo):
        t=open(G+f).read(); a,b='// CAMINHA INICIO\n','// CAMINHA FIM\n'
        if a in t: t=t[:t.index(a)]+t[t.index(b)+len(b):]
        i=t.index(ini) if ini else len(t); t=t[:i]+a+novo+b+t[i:]; open(G+f,'w').write(t)
    nm=lambda s:''.join(x.capitalize() for x in s.split('_'))
    rel=lambda s:pasta(s)[len(G):]
    add('src/data/graphics/pokemon_brasil2.h',None,''.join(f'const u32 gObjectEventPic_Br{nm(s)}[] = INCGFX_COMP("{rel(s)}overworld.png", ".4bpp", "-mwidth 4 -mheight 4");\nconst u16 gOverworldPalette_{nm(s)}[] = INCGFX_U16("{rel(s)}overworld_normal.pal", ".gbapal");\nconst u16 gShinyOverworldPalette_{nm(s)}[] = INCGFX_U16("{rel(s)}overworld_shiny.pal", ".gbapal");\n' for s in sp))
    add('src/data/object_events/object_event_pic_tables_followers.h','static const struct SpriteFrameImage sPicTable_Bulbasaur[]',''.join(f'static const struct SpriteFrameImage sPicTable_{nm(s)}[] = {{\n    overworld_ascending_frames(gObjectEventPic_Br{nm(s)}, 4, 4),\n}};\n' for s in sp))
    for f in ('','2','3','4','5','6','7'):
        p=G+f'src/data/pokemon/species_info/brasil{f}.h'; t=open(p).read()
        def r(m):
            s=m[1]; c=re.sub(r'    OVERWORLD\([^\n]*\n','',m[0])
            return re.sub(r'\n\},',f'\n    OVERWORLD(sPicTable_{nm(s)}, SIZE_32x32, SHADOW_SIZE_M, TRACKS_{"NONE" if s in FLUTUA else "FOOT"}, sAnimTable_Following, gOverworldPalette_{nm(s)}, gShinyOverworldPalette_{nm(s)})\n}},',c,count=1)
        t=re.sub(r'\[SPECIES_(\w+)\] *=\s*\{.*?\n\},',r,t,flags=re.S); open(p,'w').write(t)
    print(len(sp),'folhas')
