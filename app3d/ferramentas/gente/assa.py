# assa.py nome... : forma bruta -> malha leve + pintura (frente, costas, espelho) + extremidades; salva pronto/<nome>.npz e .png
import json,sys,os,time,json,numpy as np; from PIL import Image; from scipy import ndimage as nd; from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra,connected_components
from pinta import S,rot,camera,limpa
import fast_simplification as fs, xatlas
TX=1024; PRI=json.load(open(S+'angulos.json')) if os.path.exists(S+'angulos.json') else {}
def bloco(im):
    """tamanho do pixelão da arte (1 se a arte já é lisa)"""
    c=im[...,:3].astype(int); a=im[...,3]>200; r=[]
    for e in (0,1):
        d=np.abs(np.diff(c,axis=e)).sum(-1)*(np.minimum(a[1:],a[:-1]) if e==0 else np.minimum(a[:,1:],a[:,:-1])); p=(d>24).sum(1-e).astype(float); p-=nd.uniform_filter1d(p,15); q=p/(np.std(p)+1e-6); n=len(q); best=(0,1,0)
        for k in np.arange(3,11.01,.02):
            z=np.exp(-2j*np.pi*np.arange(n)/k)@q/n; b=abs(z); best=max(best,(b,k,(np.angle(z)*-1/(2*np.pi)*k)%k))
        r.append(best)
    return r
def lisa(im,alfa=False):
    (by,ky,fy),(bx,kx,fx)=bloco(im)
    if min(by,bx)<.28 or abs(ky-kx)>.35: return im
    H,W=im.shape[:2]; cy=np.arange(fy+1+ky/2-ky*2,H+ky,ky); cx=np.arange(fx+1+kx/2-kx*2,W+kx,kx); A=im.astype(np.float32)
    a=nd.uniform_filter(A,(3,3,1)); g=a[np.clip(cy.round().astype(int),0,H-1)][:,np.clip(cx.round().astype(int),0,W-1)]
    def dobra(p):
        h,w=p.shape[:2]; P=np.pad(p,((1,1),(1,1),(0,0)),'edge'); b,d,f_,h_=P[:-2,1:-1],P[1:-1,:-2],P[1:-1,2:],P[2:,1:-1]; ig=lambda x,y:np.abs(x-y).sum(-1)<42; v=~ig(b,h_)&~ig(d,f_); o=np.repeat(np.repeat(p,2,0),2,1)
        for (i,j,m,q) in ((0,0,ig(d,b),d),(0,1,ig(b,f_),f_),(1,0,ig(d,h_),d),(1,1,ig(h_,f_),f_)): o[i::2,j::2]=np.where((v&m)[...,None],q,p)
        return o
    g=dobra(dobra(g)); g=nd.gaussian_filter(g,(.9,.9,0)); Y=(np.arange(H)-cy[0])/ky*4+1.5; X=(np.arange(W)-cx[0])/kx*4+1.5; YY,XX=np.meshgrid(Y,X,indexing='ij'); o=np.stack([nd.map_coordinates(g[...,q],[YY,XX],order=1,mode='nearest') for q in range(4)],-1); o[...,3]=np.where(alfa,np.clip((nd.gaussian_filter(o[...,3],ky*.22)-128)*max(1.3,6/ky)+128,0,255),im[...,3]); return np.clip(o,0,255).astype(np.uint8)
def plano(P,arv,ini=(0,0,0)):
    """melhor plano de simetria das amostras P: (normal, desvio, erro)"""
    from scipy.optimize import minimize
    P=P[np.linspace(0,len(P)-1,min(len(P),900)).astype(int)]; c=P.mean(0); t=np.linalg.norm(np.ptp(P,axis=0))
    def nn(q): a,b=q[0],q[1]; return np.array([np.cos(a)*np.cos(b),np.sin(b),np.sin(a)*np.cos(b)])
    def refl(q,X): n=nn(q); return X-2*((X-c)@n-q[2])[:,None]*n
    f=lambda q:np.minimum(arv.query(refl(q,P))[0],.12*t).mean()/t+.01*abs(q[1])
    R=[minimize(f,(y,0,0),method='Nelder-Mead',options=dict(initial_simplex=[(y,0,0),(y+.2,0,0),(y,.12,0),(y,0,.06*t)],maxiter=45)) for y in (ini[0]-.45,ini[0],ini[0]+.45)]; r=min(R,key=lambda r:r.fun+.004*abs(r.x[0]-ini[0])); return r.x,c,r.fun,refl
def normais(v,f):
    T=v[f]; n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); N=np.zeros_like(v)
    for k in range(3):
        for c in range(3): N[:,c]+=np.bincount(f[:,k],n[:,c],len(v))
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def proj(v,cam,box,W,H):
    p=v@rot(*cam).T; lo,hi=box; k=max(W,H)/(hi-lo).max(); return (p[:,0]-(lo[0]+hi[0])/2)*k+W/2,H/2-(p[:,1]-(lo[1]+hi[1])/2)*k,p[:,2],k
class Vista:
    def __init__(s,V,F,im,cam):
        s.cam=cam; s.im=im; s.H,s.W=im.shape[:2]; p=V@rot(*cam).T; s.box=(p[:,:2].min(0),p[:,:2].max(0)); D=max(s.H,s.W); G=s.G=max(1.5,D/380.)
        T=V[F]; A=np.vstack([T.mean(1),T.reshape(-1,3),(T[:,0]+T[:,1])/2,(T[:,1]+T[:,2])/2]); x,y,z,k=proj(A,cam,s.box,s.W,s.H); h,w=int(s.H/G)+3,int(s.W/G)+3; Z=np.full((h,w),-9.,np.float32); np.maximum.at(Z,(np.clip(y/G,0,h-1).astype(int),np.clip(x/G,0,w-1).astype(int)),z); s.Z=nd.grey_closing(Z,3); s.Zd=nd.maximum_filter(s.Z,5)
        # tira o contorno escuro de fora: cor vem do miolo mais próximo
        a=im[...,3]>200; d=nd.distance_transform_edt(np.pad(a,1))[1:-1,1:-1]; c=im[...,:3].astype(np.float32)/255; lum=c@[.3,.6,.1]; e=D*(.011 if D>290 else .03); ol=(d<e)&(lum<np.median(lum[a])*.62); mg=(np.minimum(c[...,0],c[...,2])-c[...,1]>.035)&(d<D*.022); mg&=(nd.uniform_filter((np.minimum(c[...,0],c[...,2])-c[...,1]>.035)*(d>D*.022)*1.,int(D*.06))/(nd.uniform_filter((d>D*.022)*1.,int(D*.06))+1e-6)<.35); bom=a&(d>2)&~ol&~nd.binary_dilation(mg,iterations=1); j_=nd.distance_transform_edt(~a,return_indices=True)[1]; lf=lum[j_[0],j_[1]]; jan=int(D*0.0165)|1; hi_=nd.percentile_filter(lf,72,size=jan); esc=a&(d<D*0.0120)&(lum<hi_*.55)   # traço preto
        j_=nd.distance_transform_edt(~(a&~esc),return_indices=True)[1]; lm=nd.median_filter(lum[j_[0],j_[1]],size=jan); halo=bom&(d<D*0.0090)&(lum>lm+.13); dens=lambda m:nd.uniform_filter(m*1.,jan); b1=bom&~esc; b2=b1&~halo; bom=np.where(dens(b2)>.05,b2,np.where(dens(b1)>.04,b1,bom))   # filete claro do realce
        bd=nd.distance_transform_edt(bom); mi=bd>max(2.2,D*0.0026); L,I=nd.distance_transform_edt(~bom,return_indices=True); Lm,Im=nd.distance_transform_edt(~mi,return_indices=True); perto=Lm<L+D*0.0105   # cor de borda vem do miolo limpo, não do meio-tom do contorno
        cm=nd.uniform_filter(c,(3,3,1)); s.cor=np.where(perto[...,None],cm[Im[0],Im[1]],c[I[0],I[1]]); s.cor=np.where((bom&(bd>1.2)&((d>e+2.5)|mi))[...,None],c,s.cor); s.cor=np.where((L>0)[...,None],nd.uniform_filter(s.cor,(5,5,1)),s.cor); s.fora=nd.distance_transform_edt(~a)
    def ve(s,P,N):
        x,y,z,k=proj(P,s.cam,s.box,s.W,s.H); G=s.G; h,w=s.Z.shape; i,j=np.clip(y/G,0,h-1).astype(int),np.clip(x/G,0,w-1).astype(int); nz=(N@rot(*s.cam).T)[:,2]
        v=(z>s.Z[i,j]-.022)&(nz>.06); borda=np.clip(1-(s.Zd[i,j]-z-.05)/.1,.04,1); X,Y=np.clip(x-.5,0,s.W-1),np.clip(y-.5,0,s.H-1); c=np.stack([nd.map_coordinates(s.cor[...,q],[Y,X],order=1) for q in range(3)],1); f=s.fora[Y.astype(int),X.astype(int)]; w=np.where(v&(f<.04*max(s.W,s.H)),np.clip(nz,0,1)**2*borda*np.exp(-f/(.012*max(s.W,s.H))),0); return c,w
def melhor(v,im,azs,pri):
    # várias sugestões; a silhueta manda e, no empate, vence a pose mais comum das folhas
    import pinta; N=96; sub=v[::max(1,len(v)//20000)]; A=pinta.alvo(im,N); f=lambda q:-pinta.iou(pinta.masc(sub@rot(*q).T,N),A)+.0035*max(0,abs(q[0]-pri)-(12 if pri<11 else 15))+.0015*abs(q[1]-5)+.002*abs(q[2])
    from scipy.optimize import minimize
    c=sorted((f((a,e,0)),a,e) for a in azs for e in (0,12))[:3]; R=[minimize(f,(a,e,0),method='Nelder-Mead',options=dict(initial_simplex=[(a,e,0),(a+7,e,0),(a,e+7,0),(a,e,4)],maxiter=60)) for _,a,e in c]; r=min(R,key=lambda r:r.fun); return r.x,pinta.iou(pinta.masc(sub@rot(*r.x).T,N),A)
def extrem(v,f,tam):
    """ramos do corpo por distância geodésica: [(ponta, raiz, {vértices}, d)]"""
    n=len(v); e=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); w=np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1)+1e-9; A=coo_matrix((w,(e[:,0],e[:,1])),(n,n)).tocsr(); k,l=connected_components(A,False)
    if k>1:   # liga pedaços soltos ao vizinho mais próximo
        o=np.argsort(-np.bincount(l)); base=np.where(l==o[0])[0]; ex=[]
        for q in o[1:]:
            m=np.where(l==q)[0]; d,i=cKDTree(v[base]).query(v[m]); a=np.argsort(d)[:3]; ex+=[(m[b],base[i[b]],d[b]+1e-6) for b in a]; base=np.r_[base,m]
        ex=np.array(ex); A=(A+coo_matrix((ex[:,2],(ex[:,0].astype(int),ex[:,1].astype(int))),(n,n))).tocsr()
    A=A.maximum(A.T); c=v.mean(0); s=np.argsort(np.linalg.norm(v-c,axis=1))[:40]; d=dijkstra(A,indices=s,min_only=True); d[~np.isfinite(d)]=0
    pai=np.arange(n); nasc=np.zeros(n); memb={}; corpo={}; R=[]
    def ach(a):
        while pai[a]!=a: pai[a]=pai[pai[a]]; a=pai[a]
        return a
    vis=np.zeros(n,bool); lim=.1*tam
    for a in np.argsort(-d):
        vis[a]=1; memb[a]=[a]; nasc[a]=d[a]; corpo[a]=False; r=a; viz=A.indices[A.indptr[a]:A.indptr[a+1]]; rs={ach(b) for b in viz if vis[b]}-{a}
        if not rs: continue
        g=[q for q in rs if nasc[q]-d[a]>lim]
        if len(g)>1:
            for q in g:
                if not corpo[q]: R.append((memb[q][0],a,np.array(memb[q]),d[a])); corpo[q]=True
        m=max(rs,key=lambda q:len(memb[q])); cb=any(corpo[q] for q in rs); nb=max(nasc[q] for q in rs)
        for q in rs|{a}:
            if q!=m: memb[m]+=memb.pop(q); pai[q]=m
        # a ponta (maior d) fica sempre em primeiro
        i=max(range(min(len(memb[m]),1)),key=lambda i:0); nasc[m]=nb; corpo[m]=cb
    return d,[(max(M,key=lambda i:d[i]),r,M,t) for p,r,M,t in R]
def um(nome):
    t0=time.time(); q=S+f'pronto/{nome}'
    d=np.load(S+f'bruto/{nome}_mini1.npz'); V,F=limpa(d['v'].astype(np.float64),d['f'],.003 if nome in ('psychic_m','leader_flannery','ninja_boy','youngster','parasol_lady','elite_four_phoebe') else .03); c=(V.min(0)+V.max(0))/2; V=V-c; V/=np.abs(V).max(); NV=normais(V,F)
    A=[np.asarray(Image.open(S+f'arte/{nome}_{l}.png')) for l in 'fc']; cf,i1=melhor(V,A[0],range(-45,46,15),PRI.get(nome,0))
    if nome in ('menino','menina'): ck,i2=melhor(V,A[1],range(int(cf[0])+105,int(cf[0])+256,15),cf[0]+180)
    else: ck,i2=np.array([cf[0]+180,-cf[1],-cf[2]]),i1
    ve=[Vista(V,F,lisa(A[0]),cf),Vista(V,F,lisa(A[1]),ck)]
    v,f=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_count=9000,agg=5); v=v.astype(np.float64); arv=cKDTree(V); vm,idx,uv=xatlas.parametrize(v.astype(np.float32),f.astype(np.uint32)); P=v[vm]; n0=normais(v,f); N=NV[arv.query(v)[1]]; N=np.where((N*n0).sum(1,keepdims=True)>.2,N,n0)[vm]
    g_,ex=extrem(v,f,np.linalg.norm(v.max(0)-v.min(0))); reg=np.zeros(len(v),int); arvF=cKDTree(V[::2]); dup=[plano(v,arvF)]
    for e in ex:
        m=e[2]; y=(v[m][:,1].mean()-v[:,1].min())/np.ptp(v[:,1])
        if len(m)>.07*len(v) and y>.45: reg[m]=len(dup); dup.append(plano(v[m],cKDTree(v[m]),(dup[0][0][0],0,0)))
    import exporta_g as eg; CAB=None
    try: OLHO=json.load(open(S+'ajustes.json')).get(nome,{}).get('olho',0)
    except Exception: OLHO=0
    try: BOCA=json.load(open(S+'ajustes.json')).get(nome,{}).get('boca',.5)
    except Exception: BOCA=.5
    if not eg.RO: eg.rostos()
    if nome in eg.RO and len(eg.RO[nome])==1 and OLHO!=9:   # cabeça tem plano de simetria próprio (o rosto manda, não o chapéu)
        hy=(v[:,1]-v[:,1].min())/np.ptp(v[:,1]); x0_,x1_,c_,d_=eg.RO[nome][0]; Rc=rot(*cf); qf=v@Rc.T; l_,h_=qf[:,:2].min(0),qf[:,:2].max(0); Ha,Wa=A[0].shape[:2]; k_=max(Wa,Ha)/(h_-l_).max(); xc=((x0_+x1_)/2*Wa-Wa/2)/k_+(l_[0]+h_[0])/2; yq=1-d_; ra=(d_-c_)*Ha/k_*.62
        pf=(np.abs(qf[:,0]-xc)<ra*.5)&(hy>yq)&(hy<1-c_); zf=qf[pf,2].max(); cen=np.array([xc,(qf[pf,1].max()+qf[pf,1].min())/2,zf-ra*.95])@Rc
        cb=(hy>yq-.015)&(np.linalg.norm(v[:,[0,2]]-cen[[0,2]],axis=1)<ra*2.6); ro=np.where(cb&(hy<1-c_+.01)&(np.linalg.norm(v-cen,axis=1)<ra*1.35))[0]; kr=cKDTree(V); mel=None
        for th in range(-52,53,4):   # normal do plano = (cos th,0,sin th); frente do rosto = (-sin th,0,cos th)
            nn=np.array([np.cos(np.radians(th)),0,np.sin(np.radians(th))]); fr_=np.array([-nn[2],0,nn[0]]); pts=v[ro]; pts=pts[((pts-cen)@fr_)>-ra*.15]
            if len(pts)<40: continue
            pts=pts[::max(1,len(pts)//350)]
            for of in np.linspace(-.3,.3,13)*ra:
                t_=(pts-cen)@nn-of; dd_=np.sort(kr.query(pts-2*t_[:,None]*nn,workers=3)[0]); e_=dd_[:int(len(dd_)*.85)].mean()/ra+.0004*abs(th-cf[0]*-.0); 
                if mel is None or e_<mel[0]: mel=(e_,th,of)
        e_,th,of=mel; th_=np.radians(th); nn=np.array([np.cos(th_),0,np.sin(th_)]); cc=cen+nn*of; print(nome,'cabeça',th,'erro %.3f'%e_,flush=True)
        if e_<.11 or OLHO: CF=np.array([-nn[2],0,nn[0]]); HC=(cc,nn,ra,cen); CAB=len(dup); reg[cb]=CAB; dup.append(((th_*1.0,0.,0.),cc,0.,lambda qs,x,nn=nn,cc=cc:x-2*((x-cc)@nn)[:,None]*nn))
    regV=cKDTree(v)
    # rasteriza o atlas
    U=uv*(TX-2)+1; pi=np.full((TX,TX),-1,np.int32); B=np.zeros((TX,TX,2),np.float32)
    for k,t in enumerate(idx):
        a,b,c=U[t]; x0,y0=np.floor(np.minimum(np.minimum(a,b),c)-.5).astype(int); x1,y1=np.ceil(np.maximum(np.maximum(a,b),c)+.5).astype(int); X,Y=np.meshgrid(np.arange(max(x0,0),min(x1+1,TX)),np.arange(max(y0,0),min(y1+1,TX))); D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(D)<1e-9: continue
        px,py=X+.5-a[0],Y+.5-a[1]; u=(px*(c[1]-a[1])-(c[0]-a[0])*py)/D; w=((b[0]-a[0])*py-px*(b[1]-a[1]))/D; m=(u>=-.02)&(w>=-.02)&(u+w<=1.02); pi[Y[m],X[m]]=k; B[Y[m],X[m]]=np.stack([u[m],w[m]],1)
    M=pi>=0; T=idx[pi[M]]; u=B[M]; W3=np.stack([1-u.sum(1),u[:,0],u[:,1]],1)[...,None]; X=(P[T]*W3).sum(1); Nn=(N[T]*W3).sum(1); Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9
    R=[z.ve(X,Nn) for z in ve]; w=np.stack([r[1] for r in R],1); w=w**3; s=w.sum(1,keepdims=True); cor=sum(r[0]*w[:,[i]] for i,r in enumerate(R))/np.maximum(s,1e-9); forte=np.stack([r[1] for r in R],1).max(1)
    # lado escondido: o mesmo ponto do outro lado do corpo
    rx=reg[regV.query(X,workers=3)[1]]; me=np.zeros_like(X); NM=np.zeros_like(X); conf=np.zeros(len(X))
    for k,(qs,c,er,refl) in enumerate(dup):
        m=rx==k; me[m]=refl(qs,X[m]); nn=np.array([np.cos(qs[0])*np.cos(qs[1]),np.sin(qs[1]),np.sin(qs[0])*np.cos(qs[1])]); NM[m]=Nn[m]-2*(Nn[m]@nn)[:,None]*nn; conf[m]=er<.03
    dk,ik=arvF.query(me,k=6,workers=3); dm,im=dk[:,0],ik[:,0]; wk=np.exp(-(dk/(dk[:,[0]]+.004))**2); XM=(V[::2][ik]*wk[...,None]).sum(1)/wk.sum(1,keepdims=True); fe=(NV[::2][im]*NM).sum(1); R2=[z.ve(XM,NM) for z in ve]; w2=np.stack([r[1] for r in R2],1)*(conf*(dm<.05)*np.exp(-(dm/.028)**2)*np.clip(fe*2,0,1))[:,None]; f2=w2.max(1); w2=w2**3; c2=sum(r[0]*w2[:,[i]] for i,r in enumerate(R2))/np.maximum(w2.sum(1,keepdims=True),1e-12)
    a=np.clip((forte-.05)/.13,0,1); a*=np.clip(3.2-f2/(forte+.02),0,1)
    if CAB:   # no rosto, a arte manda em tudo o que ela mostra; o espelho só entra onde ela não vê
        h_=rx==CAB; fr0=R[0][1]; a=np.where(h_,np.where(Nn@CF>0,np.clip((fr0-.05)/.07,0,1),a),a)
    limpa_=np.zeros(len(X),bool)
    if CAB:
        cc_,nn_,ra_,cen_=HC; fc_=np.array([-nn_[2],0,nn_[0]]); olho=np.array([0,0,1.])@rot(*cf); sg=OLHO or -np.sign(olho@nn_); lat=((X-cc_)@nn_)*sg/ra_; alt_=(X[:,1]-cen_[1])/ra_; gir=np.degrees(np.arcsin(abs(olho@nn_)/np.linalg.norm(olho[[0,2]])))
        fr_=h_&(Nn@fc_>-.05)&(((X-cen_)@fc_)>0)
        if gir>26 or OLHO:   # arte muito de lado: olho, orelha e cabelo do lado escondido vêm do lado bom; a boca fica a da arte
            k_=np.clip((lat+.03)/.05,0,1)*np.clip((alt_+.10)/.05,0,1)*(f2>.1); a=np.where(h_,a*(1-k_),a); bo=fr_&(alt_<-.06)&(lat>-.1)&(lat<.8); pv=np.clip((fr0-.02)/.04,0,1)*np.clip((.30-lat)/.12,0,1)*np.clip((-.06-alt_)/.05,0,1); q_=fr_&(fr0>.45)&(alt_<.1)&(alt_>-.5); pel=cor[q_]; lq_=pel.sum(1); pel=np.median(pel[lq_>=np.percentile(lq_,45)],0) if len(pel) else np.array([.6,.4,.3]); bm=np.clip((BOCA-lat)/.12,0,1)*np.clip((-.06-alt_)/.05,0,1)*np.clip((alt_+.62)/.1,0,1); nb=np.where(fr_&(f2>.25)&(alt_<.0)&(alt_>-.62)&(lat>BOCA-.06)&(lat<BOCA+.4))[0]; pel=pel*np.ones((len(X),1)); u_=np.where(bo&(bm>0))[0];
            if len(nb)>150 and len(u_):   # bochecha: cor da vizinha espelhada, não um bloco liso
                nb=nb[np.linspace(0,len(nb)-1,min(len(nb),20000)).astype(int)]; dd,ii=cKDTree(X[nb]).query(X[u_],k=min(150,len(nb)),workers=3); viz=np.median(c2[nb][ii],1); pel[u_]=.7*viz+.3*pel[u_]
            mi_=np.clip((f2-.05)/.13,0,1)[:,None]*(1-bm[:,None]); fundo=pel*(1-mi_)+c2*mi_; cor=np.where(bo[:,None],cor*pv[:,None]+fundo*(1-pv[:,None]),cor); a=np.where(bo,1,a)
        vd=fr_&(alt_<-.35)&(alt_>-1.5)&(cor[:,1]>cor[:,0]*.95); a[vd]=0; f2=np.where(vd,0,f2)
    b=np.clip((f2-.05)/.13,0,1)*(1-a);
    t=np.where(a>.6)[0]   # corpo: o espelho só entra se combinar com o que a arte mostra ali perto (mochila não vira camisa)
    if len(t)>200:
        t=t[np.linspace(0,len(t)-1,min(len(t),50000)).astype(int)]; h0=(rx==CAB) if CAB else np.zeros(len(X),bool); u=np.where((b>.02)&~h0)[0]
        if len(u): dd,ii=cKDTree(np.hstack([X[t],Nn[t]*.05])).query(np.hstack([X[u],Nn[u]*.05]),k=32,workers=3); ok=np.clip((.30-np.percentile(np.abs(cor[t][ii]-c2[u][:,None]).max(2),35,axis=1))/.08,0,1); b[u]*=ok; f2[u]*=ok
    import exporta_g as eg
    if not eg.RO: eg.rostos()
    if nome in eg.RO:   # bochecha que a arte não mostra: pele lisa dos vizinhos, nunca um segundo rosto espelhado
        hy=(X[:,1]-V[:,1].min())/np.ptp(V[:,1]); c_,d_=min(r[2] for r in eg.RO[nome]),max(r[3] for r in eg.RO[nome]); fr=Nn@rot(*(cf*np.array([.5,0,0])))[2]; z_=(hy>1-d_-.005)&(hy<1-c_-.01)&(fr>-.1)&(R[0][1]<.12); z_&=(f2<.1) if CAB else True; a[z_]=0; b[z_]=0
    tem=a+b>.35; C=(cor*a[:,None]+c2*b[:,None])/np.maximum(a+b,1e-6)[:,None]
    # resto: vizinhança na superfície (várias amostras, sem riscos)
    if (~tem).any():
        t=np.where((a+b>.7))[0]; t=t[np.linspace(0,len(t)-1,min(len(t),60000)).astype(int)]; X6=np.hstack([X,Nn*.1,((rx==CAB)*.3 if CAB else np.zeros(len(X)))[:,None]]); kd=cKDTree(X6[t]); _,ii=kd.query(X6[t],k=40,workers=3); base=np.median(C[t][ii],1); u=np.where(~tem)[0]; dd,ii=kd.query(X6[u],k=48,workers=3); s_=np.maximum(dd[:,[0]]*1.3,.02); ww=np.exp(-((dd-dd[:,[0]])/s_)**2); F_=(base[ii]*ww[...,None]).sum(1)/ww.sum(1,keepdims=True); k_=np.clip((a+b)[u]/.35,0,1)[:,None]; C[u]=F_*(1-k_)+np.where(k_>0,C[u],0)*k_
    try: TI=json.load(open(S+'ajustes.json')).get(nome,{}).get('tinta',[])
    except Exception: TI=[]
    Xn=(X-V.min(0))/np.ptp(V,0)   # retoque por região: [x0,x1,y0,y1,z0,z1,quem,cor] em frações da caixa
    for x0_,x1_,y0_,y1_,z0_,z1_,quem,hx in TI:
        m=(Xn[:,0]>=x0_)&(Xn[:,0]<=x1_)&(Xn[:,1]>=y0_)&(Xn[:,1]<=y1_)&(Xn[:,2]>=z0_)&(Xn[:,2]<=z1_); r_,g__,b_=C.T; h=np.array([int(hx[i:i+2],16)/255 for i in(0,2,4)]); lu=C@[.3,.59,.11]
        m&={'claro':(lu>.5)&(np.ptp(C,1)<.25),'pele':(r_>g__*1.02)&(g__>=b_*.85)&(r_-b_>.03),'tudo':lu>-1,'azul':(b_>r_*1.15)&(b_>g__*1.02)}[quem]; C[m]=h*(.82+.36*np.clip(lu[m,None]/max(.05,np.median(lu[m]) if m.any() else 1),.5,1.5)-.0)*.98 if m.any() else h
    im=np.zeros((TX,TX,3),np.float32); im[M]=C; I=nd.distance_transform_edt(~M,return_distances=False,return_indices=True); im=im[I[0],I[1]]; Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).save(q+'.png')
    g=g_
    np.savez(q+'.npz',v=P,n=N,uv=uv,f=idx,vm=vm,sv=v,sf=f,geo=g,ponta=np.array([e[0] for e in ex],int),raiz=np.array([e[1] for e in ex],int),t=np.array([e[3] for e in ex]),memb=np.array([e[2] for e in ex]+[None],object),cf=cf,ck=ck,iou=[i1,i2],sim=np.degrees([d[0][0] for d in dup]),sime=[d[2] for d in dup])
    print(nome,'iou %.2f %.2f'%(i1,i2),'cam',cf.round().tolist(),ck.round().tolist(),'visto %.0f%% espelho %.0f%% resto %.0f%%'%(100*(a>.35).mean(),100*((a<=.35)&tem).mean(),100*(~tem).mean()),'faces',len(idx),'ramos',len(ex),'simetria',[(int(np.degrees(d[0][0])),round(d[2],3)) for d in dup],'pixel',[round(b[1],2) if b[0]>.28 else 0 for b in bloco(A[0])],round(time.time()-t0,1),'s',flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]:
        if os.path.exists(S+f'pronto/{n}.npz') and not os.environ.get('REFAZ'): continue
        try: um(n)
        except Exception as e: import traceback; print(n,'ERRO',repr(e)[:200],traceback.format_exc()[-300:],flush=True)
