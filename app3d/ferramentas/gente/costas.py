# costas.py [nomes]: arte de costas a partir da frente (espelha, cobre o rosto com cabelo/chapéu, limpa botões e objetos)
import os,sys,glob,cv2,numpy as np; from PIL import Image,ImageDraw; from scipy import ndimage as nd
A='/tmp/claude-0/s/032453793863/scratchpad/tri/pes/arte/'
def pele(c): r,g,b=c[...,0],c[...,1],c[...,2]; return (r>g*1.13)&(g>b*1.05)&(r>70)&(r-b>28)&((r-b)/(r+1)>.22)&((r-b)/(r+1)<.78)
LIS='brendan_rs aqua_grunt_m aqua_admin_m kindler irmao'.split(); SAI='beauty elite_four_phoebe lady twin1 pokemon_breeder_f salon_maiden_anabel pike_queen_lucy picnicker leader_roxanne lass dome_ace_tucker aroma_lady vovo_f'.split()
def ond(n):
    f=A+n+'_f.png'; return f if os.path.exists(f) else A[:-1]+'_sobra/'+n+'_f.png'
LONGO='aqua_admin_f beauty elite_four_phoebe elite_four_glacia hex_maniac interviewer leader_winona pike_queen_lucy sis_and_bro velho_aqua_admin_f champion_wallace psychic_m aroma_lady pokefan_f salon_maiden_anabel aqua_leader_archie lady magma_grunt_f picnicker parasol_lady leader_roxanne'.split()
RO={}
for l in open('/tmp/claude-0/s/032453793863/scratchpad/tri/pes/rostos.txt'):
    p,n,*v,h=l.split(); v=[int(z) for z in v]; q=Image.open(ond(n)); W,H=q.size; hh=int(H*.42); k=min(238/W,255/hh); x=v[0]//245*245+2; y=v[2]//275*275+14; RO.setdefault(n,[]).append(((v[0]-x)/(k*W),(v[1]-x)/(k*W),(v[2]-y)/(k*H),(v[3]-y)/(k*H),np.array([int(h[i:i+2],16) for i in(0,2,4)],float)))
for l in open('/tmp/claude-0/s/032453793863/scratchpad/tri/pes/rostos2.txt'):
    n,*v,h=l.split(); RO[n]=[(*map(float,v),np.array([int(h[i:i+2],16) for i in(0,2,4)],float))]
FX={}
for l in open('/tmp/claude-0/s/032453793863/scratchpad/tri/pes/costas_cor.txt'):
    n,y0,y1,h=l.split(); FX.setdefault(n,[]).append((float(y0),float(y1),[int(h[i:i+2],16) for i in(0,2,4)]))
def faz(n):
    im=np.asarray(Image.open(ond(n))).astype(float); c=im[...,:3]; a=im[...,3]>150; H,W=a.shape; yy,xx=np.mgrid[:H,:W]
    lum=c@[.3,.59,.11]; cont=a&(lum<38)
    # roupa: tira mão, objeto e pele da faixa do tronco e cobre com o próprio tecido ao lado, espelhado (listra e dobra continuam nítidas)
    o=c.copy(); fim=.42 if 'cycling' in n else .97 if n in SAI else .72; R=sorted(RO.get(n,[])); cf=cv2.bilateralFilter(c.astype('uint8'),9,45,7).astype(float); lab=cv2.cvtColor((cf/255).astype('f4'),cv2.COLOR_RGB2LAB); g1=lambda v,q:nd.gaussian_filter1d(v,q)
    med=np.array([np.median(np.where(a[y])[0]) if a[y].any() else np.nan for y in range(H)]); med=np.where(np.isnan(med),np.nanmedian(med),med); med=g1(med,H*.03); pe=pele(cf)
    for x0,x1,y0,y1,_ in R:      # pele pelo tom do próprio rosto (vale para pele escura e clara)
        m=pele(cf)&(yy>(y0+.35*(y1-y0))*H)&(yy<y1*H)&(xx>(x0*.8+x1*.2)*W)&(xx<(x0*.2+x1*.8)*W)&~cont
        if m.sum()>30: pm=np.median(lab[m],0); e=lab-pm; h1=np.arctan2(lab[...,2],lab[...,1]); pe|=(np.abs(h1-np.arctan2(pm[2],pm[1]))<.3)&(np.abs(np.hypot(lab[...,1],lab[...,2])-np.hypot(pm[1],pm[2]))<15)&(e[...,0]<16)&(e[...,0]>-26)
    for x0,x1,y0,y1,_ in R or [(.5-.11,.5+.11,.06,.18,0)]:
        fw=(x1-x0)*W; cx=(x0+x1)/2*W; yq=y1*H+.14*(y1-y0)*H; t=np.clip((np.arange(H)-yq)/(H*.25),0,1); eixo=cx*(1-t)+(cx if len(R)>1 else med)*t; hw=fw*(.95+.35*t); dx=xx-eixo[:,None]; z=a&(yy>yq)&(yy<fim*H); faixa=z&(np.abs(dx)<hw[:,None]); larga=z&(np.abs(dx)<hw[:,None]*1.45)&~cont
        if faixa.sum()<200: continue
        px=lab[larga].astype('f4'); K=min(10,len(px)); _,lb,ct=cv2.kmeans(px[::max(1,len(px)//20000)],K,None,(3,30,.5),3,cv2.KMEANS_PP_CENTERS); cl=np.full((H,W),-1); cl[larga]=((px[:,None]-ct[None])**2).sum(2).argmin(1)
        par=list(range(K)); tam_=np.bincount(cl[cl>=0],minlength=K)
        for q in np.argsort(-tam_):        # junta os tons da mesma peça só ao tom principal dela (sem corrente)
            for w in [w for w in np.argsort(-tam_) if par[w]==w and tam_[w]>tam_[q]]:
                e=np.abs(ct[q]-ct[w])
                if np.hypot(e[1],e[2])<8+.2*np.hypot(*ct[w][1:]) and e[0]<26: par[q]=w; break
        cl=np.where(cl>=0,np.array(par)[cl],-1); jan=max(6,int(H*.03)); soma=lambda m:nd.uniform_filter1d(m.sum(1).astype(float),jan*2+1); tot=soma(larga)+1e-6; roupa=larga&~pe; nu=soma(roupa)/tot; tr=soma(roupa)+1e-6
        sh=np.stack([soma(roupa&(cl==q))/tr for q in range(K)]); pl=nd.binary_opening(pe&faixa,iterations=max(1,H//300)); ruim=pl&(nu[:,None]>.2); pouca=np.zeros((H,W),bool); manda=sh.max(0); liso=(nd.uniform_filter1d(manda,jan*2+1)>.56)[:,None]&(n not in LIS); ruim&=yy<.64*H
        for q in range(K): pouca|=(cl==q)&(sh[q][:,None]<.16)
        pouca&=faixa&liso; perto=nd.binary_dilation(ruim,iterations=max(2,H//80)); L_,nl=nd.label(nd.binary_closing(pouca,iterations=1))
        if nl: tem=np.unique(L_[perto&(L_>0)]); ruim|=np.isin(L_,tem[tem>0])&faixa
        ruim|=pouca&(np.abs(dx)<fw*.42)                      # botão, gravata, escudo no meio
        for u0,u1,h in FX.get(n,[]): ruim|=faixa&(yy>=u0*H)&(yy<u1*H)   # peça definida à mão: cobre a faixa toda
        if not ruim.any(): continue
        r_=max(2,H//110); ruim=nd.binary_closing(np.pad(ruim,30),iterations=r_*3)[30:-30,30:-30]; ruim=nd.binary_dilation(ruim,iterations=r_)&a&(np.abs(dx)<hw[:,None]*1.06)&(yy>yq-r_)&(yy<fim*H+r_)&(nu[:,None]>.2); ruim=(nd.gaussian_filter(ruim*1.,H*.005)>.5)&a
        # cor da peça em cada altura: o grupo que manda na linha; troca de peça = borda nítida
        top=nd.uniform_filter1d(sh,jan*2+1,axis=1).argmax(0); top=nd.median_filter(top,size=max(5,int(H*.03))|1); cor=np.zeros((H,3))
        for q in np.unique(top):
            m=roupa&(cl==q)&~ruim; m=m if m.sum()>50 else roupa&(cl==q); num=np.stack([g1((c[...,k]*m).sum(1),H*.03) for k in range(3)],-1); den=g1(m.sum(1).astype(float),H*.03)[:,None]; gl=c[m].mean(0) if m.any() else np.array([128.]*3); v=(num+gl*.5)/(den+.5); cor[top==q]=v[top==q]
        for u0,u1,h in FX.get(n,[]): cor[int(u0*H):int(u1*H)]=h
        f=np.repeat(cor[:,None],W,1)
        if n in LIS:   # listras de cima a baixo: manda o grupo de cada coluna
            ys=(yy>yq)&(yy<.5*H)&roupa&~ruim; cc=np.stack([nd.uniform_filter1d((ys&(cl==q)).sum(0).astype(float),3) for q in range(K)]); tc=cc.argmax(0); u=cc.max(0)>3; cta=np.array([np.median(c[ys&(cl==q)],0) if (ys&(cl==q)).sum()>20 else [0,0,0] for q in range(K)]); lim=np.where((np.diff(top)!=0)&(np.arange(1,H)>.36*H))[0]; yl=lim[0] if len(lim) else .5*H
            I2=nd.distance_transform_edt(~u,return_indices=True)[1][0]; f=np.where((yy<yl)[...,None],cta[tc[I2]][None],f)
        r=np.random.default_rng(3); pr=nd.gaussian_filter(r.normal(size=(H,W)),(H*.05,W*.02)); pr=pr/pr.std(); f=f*(1-.045*np.clip(pr,0,2)-.1*np.clip(np.abs(dx)/hw[:,None]-.55,0,1))[...,None]; f=f*(1-.22*np.exp(-(dx/max(1.,W*.004))**2)*(0 if n in LIS else 1))[...,None]
        w_=np.clip(nd.gaussian_filter(ruim*1.,1.)*1.3,0,1)[...,None]*a[...,None]; o=o*(1-w_)+f*w_
    for x0,x1,y0,y1,cor in RO.get(n,[]):
        x0,x1=x0*W,x1*W; y0,y1=y0*H,y1*H; alt=y1-y0; cxr,cyr=(x0+x1)/2,(y0+y1)/2; rx,ry=(x1-x0)/2+W*.015,alt/2+H*.008; el=((xx-cxr)/rx)**2+((yy-cyr)/ry)**2; sk=pele(c)&(el<2.6)&(yy<y1+H*.004)&(yy>y0-alt*.1); rosto=a&((el<=1.12)|nd.binary_dilation(sk,iterations=max(1,H//250)))
        r=np.random.default_rng(1); fio=nd.gaussian_filter(r.normal(size=(H,W)),(H*.02,1.1)); fio=fio/fio.std(); tom=(1.12-.25*np.clip((yy-y0)/max(1,alt),0,1)+.07*fio)[...,None]; cab=np.clip(np.maximum(cor,26)*tom,0,255); 
        if n not in LONGO:   # nuca: pele abaixo do cabelo
            mm=sk&(el<.7); pl=np.median(c[mm],0) if mm.sum()>20 else np.array([170,110,75.]); nu=np.clip((yy-y0-alt*(.6+.05*np.cos((xx-cxr)/max(rx,1)*3)))/(alt*.07),0,1)[...,None]; so2=(1.02-.28*np.clip((yy-y0-alt*.6)/(alt*.25),0,1)*0-.22*np.clip(1-(yy-y0-alt*.62)/(alt*.2),0,1))[...,None]; cab=cab*(1-nu)+np.clip(pl*.9*so2,0,255)*nu
        so=np.clip(nd.gaussian_filter(rosto*1.,1.3)*1.3,0,1)[...,None]; o=o*(1-so)+cab*so
    o=np.dstack([o.clip(0,255),im[...,3]])[:,::-1].astype('uint8'); Image.fromarray(o).save(ond(n).replace('_f.png','_c.png'))
if __name__=='__main__':
    N=sys.argv[1:] or sorted(RO)+['pokemaniac'][:0]; N=[n for n in N if n not in('menino','menina')]
    from multiprocessing import Pool
    with Pool(2) as P: P.map(faz,N)
    k=16; Z=Image.new('RGB',(k*118,-(-len(N)//k)*190),(140,165,150)); D=ImageDraw.Draw(Z)
    for j,n in enumerate(N): q=Image.open(ond(n).replace('_f.png','_c.png')); q.thumbnail((114,176)); Z.paste(q,(j%k*118+2,j//k*190+12),q); D.text((j%k*118+2,j//k*190),n[:18],fill='black')
    Z.save('/tmp/claude-0/s/032453793863/scratchpad/tri/gentec.png')
