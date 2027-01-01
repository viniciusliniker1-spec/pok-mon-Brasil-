# pinta.py nome... : acha a câmera da ilustração pela silhueta e projeta frente e costas na malha
import sys,numpy as np,time; from PIL import Image; from scipy import ndimage as nd; from scipy.optimize import minimize; from scipy.spatial import cKDTree
S='/tmp/claude-0/s/032453793863/scratchpad/tri/pes/'
from ver import rasp
def rot(az,el,ro=0):
    a,e,r=np.radians([az,el,ro]); return np.array([[np.cos(r),-np.sin(r),0],[np.sin(r),np.cos(r),0],[0,0,1]])@np.array([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]])@np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]])
def masc(p,N):   # silhueta normalizada pela caixa
    lo,hi=p[:,:2].min(0),p[:,:2].max(0); s=(hi-lo).max(); q=((p[:,:2]-(lo+hi)/2)/s*(N-4)+N/2); M=np.zeros((N,N),bool); M[np.clip((N-q[:,1]).astype(int),0,N-1),np.clip(q[:,0].astype(int),0,N-1)]=1; return nd.binary_closing(M,iterations=1)
def alvo(im,N):
    a=im[...,3]>100; H,W=a.shape; k=(N-4)/max(H,W); z=np.asarray(Image.fromarray(a).resize((max(1,round(W*k)),max(1,round(H*k))),0)); M=np.zeros((N,N),bool); y,x=(N-z.shape[0])//2,(N-z.shape[1])//2; M[y:y+z.shape[0],x:x+z.shape[1]]=z; return M
def iou(a,b): return (a&b).sum()/(a|b).sum()
def camera(v,im,azs):
    N=96; sub=v[::max(1,len(v)//25000)]; A=alvo(im,N); f=lambda q:-iou(masc(sub@rot(*q).T,N),A)
    c=sorted((f((a,e)),a,e) for a in azs for e in (-5,8,20))[:3]; R=[minimize(f,(a,e,0),method='Nelder-Mead',options=dict(initial_simplex=[(a,e,0),(a+7,e,0),(a,e+7,0),(a,e,5)],maxiter=70)) for _,a,e in c]; r=min(R,key=lambda r:r.fun); return r.x,-r.fun
def amostra(v,f,n,im,cam):
    """por face: cor da ilustração, peso (0 se escondida)"""
    p=v@rot(*cam).T; lo,hi=p[:,:2].min(0),p[:,:2].max(0); H,W=im.shape[:2]; k=max(W,H)/(hi-lo).max(); c=p[f].mean(1); x=(c[:,0]-(lo[0]+hi[0])/2)*k+W/2; y=H/2-(c[:,1]-(lo[1]+hi[1])/2)*k
    nz=(n@rot(*cam).T)[:,2]; G=3; Zb=np.full((H//G+3,W//G+3),-9.); ix,iy=np.clip(x/G,0,W//G+2).astype(int),np.clip(y/G,0,H//G+2).astype(int); np.maximum.at(Zb,(iy,ix),c[:,2]); Zb=nd.grey_closing(Zb,3); vis=(c[:,2]>Zb[iy,ix]-.03)&(nz>.08)
    X,Y=np.clip(x,0,W-1).astype(int),np.clip(y,0,H-1).astype(int); o=nd.binary_erosion(im[...,3]>200,iterations=2); I=nd.distance_transform_edt(~o,return_distances=False,return_indices=True); d=np.hypot(I[0][Y,X]-Y,I[1][Y,X]-X); cor=im[I[0][Y,X],I[1][Y,X],:3]/255.
    return cor,np.where(vis&(d<.05*max(W,H)),np.clip(nz,0,1)**2,0)
def limpa(v,f,m0=.03):
    import trimesh; m=trimesh.Trimesh(v,f,process=False); p=m.split(only_watertight=False); g=max(len(q.faces) for q in p); m=trimesh.util.concatenate([q for q in p if len(q.faces)>m0*g]); return np.asarray(m.vertices),np.asarray(m.faces)
def tudo(nome,mod='mini1'):
    t=time.time(); d=np.load(S+f'bruto/{nome}_{mod}.npz'); v,f=limpa(d['v'],d['f']); T=v[f]; n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    F,K=[np.asarray(Image.open(S+f'arte/{nome}_{l}.png')) for l in 'fc']; cf,i1=camera(v,F,range(-90,91,15)); ck,i2=camera(v,K,range(90,271,15))
    a,wa=amostra(v,f,n,F,cf); b,wb=amostra(v,f,n,K,ck); w=wa+wb; cor=(a*wa[:,None]+b*wb[:,None])/np.maximum(w,1e-6)[:,None]; c=T.mean(1); q=w>.02; j=cKDTree(c[q]).query(c[~q],workers=4)[1]; cor[~q]=cor[q][j]
    print(nome,'frente',cf.round(),round(i1,3),'costas',ck.round(),round(i2,3),'sem arte %.0f%%'%(100*(~q).mean()),round(time.time()-t,1),'s',flush=True); return v,f,cor,cf,ck,F,K
if __name__=='__main__':
    L=[]; N=460
    def q(im):
        i=Image.fromarray(im); i.thumbnail((N-20,N-20)); o=Image.new('RGB',(N,N),(158,158,158)); o.paste(i,((N-i.width)//2,(N-i.height)//2),i); return np.asarray(o)
    for nm in sys.argv[2:]:
        v,f,cor,cf,ck,F,K=tudo(nm); e=.47/np.linalg.norm(v-(v.min(0)+v.max(0))/2,axis=1).max(); r=lambda a,el:rasp(v,f,a,el,N,cor,e)
        L.append(np.hstack([q(F),r(cf[0],cf[1]),q(K),r(ck[0],ck[1]),r(cf[0]+45,10),r(cf[0]-60,10)]))
    Image.fromarray(np.vstack(L)).save(S+sys.argv[1])
