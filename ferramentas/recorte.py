# recorte.py: refaz frente, costas e ícone de todos os Pokémon brasileiros separando cada criatura pelo contorno (nada cortado) e com folga na borda
import sys,os,json,re,numpy as np
from PIL import Image
from scipy import ndimage as nd
A_=sys.argv; sys.argv=['x']
import sheets as s
sys.argv=A_
S=s.S; G=s.G; LIM=62
F=dict(s.F); FOLHAS=[]   # (frente, costas, nomes/alturas)
for k,v in F.items(): FOLHAS.append((f'canva/f{k}.png',f'canva/b{k}.png',v))
FOLHAS+=[('canva/f20.png','canva/b20.png',[('assaltomon',62),('noion',58)]),
('mega/f1.png','mega/b1.png',[(n+'_mega',62) for n in 'boitacha bumbrasa botolabia capivaro'.split()]),('mega/f2.png','mega/b2.png',[(n+'_mega',62) for n in 'seringor assaltomon redengo sousauro'.split()]),
(None,'canva/gralhuca.png',[('pinhapio',46),('gralpinha',56),('gralhuca',62)]),(None,'canva/onca.png',[('filhonca',46),('brasonca',56),('oncalor',62)]),(None,'canva/manguebit.png',[('mangueco',46),('parabolejo',56),('manguebit',62)])]
MI=dict(noion=2,roraipo=4,bondacu=2,botolabia_mega=5)
def separa(p,n):
    raw=np.array(Image.open(p if p[0]=='/' else S+p).convert('RGBA')).astype(float); a=raw[...,:3].copy(); al=raw[...,3]
    if al[2,2]<10: bg=al<128
    else:
        c=np.median(np.concatenate([a[:4].reshape(-1,3),a[-4:].reshape(-1,3)]),0); hue=c-c.mean(); nh=np.linalg.norm(hue); hn=hue/nh
        ch=a-a.mean(-1,keepdims=True); t=(ch@hn)/nh; cos=(ch@hn)/np.maximum(np.linalg.norm(ch,axis=-1),1e-6); d=np.sqrt(((a-c)**2).sum(-1))
        forte=(cos>.955)&(t>.42)          # fundo puro ou sombra projetada no fundo
        cand=forte|(d<60); lab,k=nd.label(cand); e=set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])-{0}; bg=np.isin(lab,list(e))
        ar=nd.sum(cand,lab,range(1,k+1)); dm=nd.minimum(d,lab,range(1,k+1))
        bg|=np.isin(lab,[i+1 for i in range(k) if dm[i]<45])   # vãos internos
        perto=nd.binary_dilation(bg,iterations=2)&~bg; u=np.clip(t,0,.8)*(perto|(cos>.9)&(t>.25)&nd.binary_dilation(bg,iterations=4))
        a=np.clip((a-u[...,None]*c)/(1-u[...,None]),0,255); bg|=perto&(t>.55)&(cos>.8)
    m=~bg; m[:1]=m[-1:]=False
    lab,k=nd.label(m,np.ones((3,3))); ar=nd.sum(m,lab,range(1,k+1)); big=np.argsort(ar)[-n:]
    if ar[big].min()<.25*np.median(ar[big]) or k<n:   # criaturas encostadas: abre pelo ponto mais fino
        for it in range(1,8):
            L,q=nd.label(nd.binary_erosion(m,iterations=it),np.ones((3,3))); r=nd.sum(m,L,range(1,q+1)); g=np.argsort(r)[-n:]
            if q>=n and r[g].min()>.2*np.median(r[g]): break
        print('  abriu',p,it); ds=[nd.distance_transform_edt(L!=i+1) for i in g]; own=np.argmin(ds,0); semente=[(own==i)&m for i in range(n)]
        lab=np.zeros_like(lab); 
        for i in range(n): lab[semente[i]]=i+1
        k=n; ar=nd.sum(m,lab,range(1,k+1)); big=np.arange(n)
    fo=nd.find_objects(lab); big=sorted(big,key=lambda q:(fo[q][1].start+fo[q][1].stop)); ds=[nd.distance_transform_edt(lab!=q+1) for q in big]; dm=np.min(ds,0); own=np.argmin(ds,0); o=[]; esc=m.shape[1]/199
    for j in range(n):
        z=np.zeros_like(m)
        for q in range(k):
            M=lab==q+1
            if q in big:
                if q==big[j]: z|=M
                continue
            if ar[q]<5: continue
            i=np.bincount(own[M],minlength=n).argmax()
            if i==j and dm[M].min()<16*esc: z|=M
        if p=='canva/f17.png' and j<2:   # sombra preta no chão
            y=np.where(z.any(1))[0].max(); f=np.zeros_like(z); f[y-2:]=True; z&=~(f&(a.mean(-1)<62))
        o.append((a,z))
    return o
def reduz(a,m,H):
    # como sheets.small, mas sem perder linhas finas (corda, auréola, bigodes, antenas)
    P,op=s.small(a,m,H); ys,xs=np.where(m); q=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)); M=m[q]; R=a[q]; r=max(1,round(M.shape[0]/op.shape[0]))
    fino=M&~nd.binary_opening(M,np.ones((r+1,r+1))); t=op.shape[::-1]
    rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(t,Image.BOX)); A=rz(fino); novo=(A>.27)&~op
    C=np.stack([rz(R[...,k]*fino) for k in range(3)],-1)/np.maximum(A,.05)[...,None]
    # só mantém o que forma linha (3 pixels ou mais, contando o que já existe)
    L,k=nd.label(novo|op,np.ones((3,3))); n=nd.sum(novo|op,L,range(1,k+1)); novo&=np.isin(L,[i+1 for i in range(k) if n[i]>=5])
    viz=nd.convolve(op.astype(int),np.ones((3,3),int),mode='constant'); novo&=viz<=4
    P=P.copy(); P[novo]=C[novo]*.85; return P,op|novo
def pal(p): return np.array([list(map(int,l.split())) for l in open(p).read().split('\n')[3:19]])
def poe(P,op,p,mi=8):
    ix=((P[...,None,:]-p[None,None,1:].astype(float))**2).sum(-1).argmin(-1)+1; ix=np.where(op,ix,0).astype('u1'); h,w=ix.shape; o=np.zeros((64,64),'u1'); x=(64-w)//2; o[63-h:63,x:x+w]=ix
    L,k=nd.label(o>0,np.ones((3,3))); r=nd.sum(o>0,L,range(1,k+1)); o[np.isin(L,[i+1 for i in range(k) if r[i]<mi])]=0   # tira pontinhos
    return o
def icone(P,op,pp):
    ix=np.where(op,((P[...,None,:]-pp[None,None,1:])**2).sum(-1).argmin(-1)+1,0).astype('u1'); h,w=ix.shape; ic=np.zeros((64,32),'u1'); x=(32-w)//2; ic[31-h:31,x:x+w]=ix; ic[63-h:63,x:x+w]=ix; ic[32:64]=np.roll(ic[:32],1,0); return ic
def main():
    ics=json.load(open(S+'icons.json')); ics.update({k.lower()+'_mega':v for k,v in json.load(open(S+'mega/icons.json')).items()})
    for f,b,v in FOLHAS:
        n=len(v); fr=separa(f,n) if f else None; bk=separa(b,n)
        for j,z in enumerate(v):
            if z: refaz(z[0],z[1],fr and fr[j],bk[j],ics)
    U='/root/.claude/uploads/0ac60d7c-06af-56fb-81b8-5ef7540e1d2e/'
    for f,n in ((U+'25a6635b-image.jpg','oncalor'),(S+'art/manguebit.png','manguebit')):
        d=G+n; p=pal(d+'/normal.pal'); P,op=reduz(*separa(f,3)[2],62); s.save(poe(P,op,p),p,d+'/front.png')
    r=separa('canva/f21.png',2); refaz('redengo',62,r[0],r[1],ics)
def refaz(n,H,fr,bk,ics):
    d=G+n.replace('_mega','/mega'); H=min(H,LIM); p=pal(d+'/normal.pal')
    B,bo=reduz(*bk,min(LIM,H+4)); s.save(poe(B,bo,p,MI.get(n,8)),p,d+'/back.png')
    if fr:
        P,op=reduz(*fr,H); s.save(poe(P,op,p,MI.get(n,8)),p,d+'/front.png')
        P,op=s.small(*fr,[25,28,30][min(2,(H-38)//9)]); best=ics.get(n); 
        q=re.search(rf'\[SPECIES_{n.upper()}\] *=.*?iconPalIndex = (\d)',''.join(open('/home/user/pokemon-brasil/src/data/pokemon/species_info/brasil'+x+'.h').read() for x in('','2','3','4')),re.S); best=int(q[1]); s.save(icone(P,op,s.icp[best]),s.icp[best],d+'/icon.png')
if __name__=='__main__': main()
