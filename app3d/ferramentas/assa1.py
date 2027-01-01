# assa.py nome... : forma bruta -> malha leve + pintura (frente, costas, espelho) + extremidades; salva pronto/<nome>.npz e .png
import sys,os,time,numpy as np; from PIL import Image; from scipy import ndimage as nd; from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra,connected_components
from pinta import S,rot,camera,limpa
import fast_simplification as fs, xatlas
TX=1024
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
        a=im[...,3]>200; d=nd.distance_transform_edt(np.pad(a,1))[1:-1,1:-1]; c=im[...,:3].astype(np.float32)/255; lum=c@[.3,.6,.1]; e=D*.011; ol=(d<e)&(lum<np.median(lum[a])*.62); mg=(np.minimum(c[...,0],c[...,2])-c[...,1]>.035)&(d<D*.022); mg&=(nd.uniform_filter((np.minimum(c[...,0],c[...,2])-c[...,1]>.035)*(d>D*.022)*1.,int(D*.06))/(nd.uniform_filter((d>D*.022)*1.,int(D*.06))+1e-6)<.35); bom=a&(d>2)&~ol&~nd.binary_dilation(mg,iterations=1); L,I=nd.distance_transform_edt(~bom,return_indices=True); s.cor=c[I[0],I[1]]; s.cor=np.where((L>0)[...,None],nd.uniform_filter(s.cor,(5,5,1)),s.cor); s.fora=nd.distance_transform_edt(~a)
    def ve(s,P,N):
        x,y,z,k=proj(P,s.cam,s.box,s.W,s.H); G=s.G; h,w=s.Z.shape; i,j=np.clip(y/G,0,h-1).astype(int),np.clip(x/G,0,w-1).astype(int); nz=(N@rot(*s.cam).T)[:,2]
        v=(z>s.Z[i,j]-.022)&(nz>.06); borda=np.clip(1-(s.Zd[i,j]-z-.05)/.1,.04,1); X,Y=np.clip(x-.5,0,s.W-1),np.clip(y-.5,0,s.H-1); c=np.stack([nd.map_coordinates(s.cor[...,q],[Y,X],order=1) for q in range(3)],1); f=s.fora[Y.astype(int),X.astype(int)]; w=np.where(v&(f<.04*max(s.W,s.H)),np.clip(nz,0,1)**2*borda*np.exp(-f/(.012*max(s.W,s.H))),0); return c,w
def melhor(v,im,azs,pri):
    # várias sugestões; a silhueta manda e, no empate, vence a pose mais comum das folhas
    import pinta; N=96; sub=v[::max(1,len(v)//20000)]; A=pinta.alvo(im,N); f=lambda q:-pinta.iou(pinta.masc(sub@rot(*q).T,N),A)+.0011*max(0,abs(q[0]-pri)-15)+.0015*abs(q[1]-5)+.002*abs(q[2])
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
    d=np.load(S+f'bruto/{nome}_mini1.npz'); V,F=limpa(d['v'].astype(np.float64),d['f']); c=(V.min(0)+V.max(0))/2; V=V-c; V/=np.abs(V).max(); NV=normais(V,F)
    A=[np.asarray(Image.open(S+f'arte/{nome}_{l}.png')) for l in 'fc']; cf,i1=melhor(V,A[0],range(-45,76,15),30); ck,i2=melhor(V,A[1],range(int(cf[0])+135,int(cf[0])+226,15),cf[0]+180); ve=[Vista(V,F,A[0],cf),Vista(V,F,A[1],ck)]
    v,f=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_count=9000,agg=5); v=v.astype(np.float64); arv=cKDTree(V); vm,idx,uv=xatlas.parametrize(v.astype(np.float32),f.astype(np.uint32)); P=v[vm]; n0=normais(v,f); N=NV[arv.query(v)[1]]; N=np.where((N*n0).sum(1,keepdims=True)>.2,N,n0)[vm]
    # rasteriza o atlas
    U=uv*(TX-2)+1; pi=np.full((TX,TX),-1,np.int32); B=np.zeros((TX,TX,2),np.float32)
    for k,t in enumerate(idx):
        a,b,c=U[t]; x0,y0=np.floor(np.minimum(np.minimum(a,b),c)-.5).astype(int); x1,y1=np.ceil(np.maximum(np.maximum(a,b),c)+.5).astype(int); X,Y=np.meshgrid(np.arange(max(x0,0),min(x1+1,TX)),np.arange(max(y0,0),min(y1+1,TX))); D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(D)<1e-9: continue
        px,py=X+.5-a[0],Y+.5-a[1]; u=(px*(c[1]-a[1])-(c[0]-a[0])*py)/D; w=((b[0]-a[0])*py-px*(b[1]-a[1]))/D; m=(u>=-.02)&(w>=-.02)&(u+w<=1.02); pi[Y[m],X[m]]=k; B[Y[m],X[m]]=np.stack([u[m],w[m]],1)
    M=pi>=0; T=idx[pi[M]]; u=B[M]; W3=np.stack([1-u.sum(1),u[:,0],u[:,1]],1)[...,None]; X=(P[T]*W3).sum(1); Nn=(N[T]*W3).sum(1); Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9
    R=[z.ve(X,Nn) for z in ve]; w=np.stack([r[1] for r in R],1); w=w**3; s=w.sum(1,keepdims=True); cor=sum(r[0]*w[:,[i]] for i,r in enumerate(R))/np.maximum(s,1e-9); forte=np.stack([r[1] for r in R],1).max(1)
    # lado escondido: o mesmo ponto do outro lado do corpo
    me=X*[-1,1,1]; ss=slice(None,None,7); dm,im=cKDTree(V[::3]).query(me,workers=3); XM=V[::3][im]; NM=Nn*[-1,1,1]; ok=dm<.05; R2=[z.ve(XM,NM) for z in ve]; w2=np.stack([r[1] for r in R2],1)*(ok*np.exp(-(dm/.025)**2))[:,None]; f2=w2.max(1); w2=w2**3; c2=sum(r[0]*w2[:,[i]] for i,r in enumerate(R2))/np.maximum(w2.sum(1,keepdims=True),1e-12)
    a=np.clip((forte-.03)/.12,0,1); b=np.clip((f2-.03)/.12,0,1)*(1-a); tem=a+b>.35; C=(cor*a[:,None]+c2*b[:,None])/np.maximum(a+b,1e-6)[:,None]
    # resto: vizinhança na superfície (várias amostras, sem riscos)
    if (~tem).any():
        t=np.where(tem)[0][::3]; X6=np.hstack([X,Nn*.12]); dd,ii=cKDTree(X6[t]).query(X6[~tem],k=24,workers=3); ww=1/(dd+.01)**2; cc=C[t][ii]; C[~tem]=(np.median(cc,1)*.5+(cc*ww[...,None]).sum(1)/ww.sum(1,keepdims=True)*.5)
    im=np.zeros((TX,TX,3),np.float32); im[M]=C; I=nd.distance_transform_edt(~M,return_distances=False,return_indices=True); im=im[I[0],I[1]]; Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).save(q+'.png')
    g,ex=extrem(v,f,np.linalg.norm(v.max(0)-v.min(0)))
    np.savez(q+'.npz',v=P,n=N,uv=uv,f=idx,vm=vm,sv=v,sf=f,geo=g,ponta=np.array([e[0] for e in ex],int),raiz=np.array([e[1] for e in ex],int),t=np.array([e[3] for e in ex]),memb=np.array([e[2] for e in ex]+[None],object),cf=cf,ck=ck,iou=[i1,i2])
    print(nome,'iou %.2f %.2f'%(i1,i2),'cam',cf.round().tolist(),ck.round().tolist(),'visto %.0f%% espelho %.0f%% resto %.0f%%'%(100*(a>.35).mean(),100*((a<=.35)&tem).mean(),100*(~tem).mean()),'faces',len(idx),'ramos',len(ex),round(time.time()-t0,1),'s',flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]:
        if os.path.exists(S+f'pronto/{n}.npz') and not os.environ.get('REFAZ'): continue
        try: um(n)
        except Exception as e: import traceback; print(n,'ERRO',repr(e)[:200],traceback.format_exc()[-300:],flush=True)
