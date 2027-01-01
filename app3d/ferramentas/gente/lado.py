# lado.py saida nomes: arte | 3D frente | arte costas | 3D costas | lados  (rasterizador próprio)
import sys,numpy as np; from PIL import Image,ImageDraw; from scipy import ndimage as nd
S='/tmp/claude-0/s/032453793863/scratchpad/tri/pes/'; sys.path.insert(0,S); from pinta import rot
def ras(z,tx,az,L=230):
    v=z['v']@rot(az,0,0).T; n=z['n']@rot(az,0,0).T; f=z['f']; uv=z['uv']; s=(L-20)/max(np.ptp(z['v'][:,1]),np.hypot(np.ptp(z['v'][:,0]),0)); c=(z['v'].min(0)+z['v'].max(0))/2; c=c@rot(az,0,0).T; k=2; x=(v[:,0]-c[0])*s*k+L*k/2; y=L*k/2-(v[:,1]-c[1])*s*k; D=L*k; Z=np.full((D,D),-9.); I=np.zeros((D,D,3))+[157,183,165]
    m=18; T=f; w=np.array([(i/m,j/m,1-i/m-j/m) for i in range(m+1) for j in range(m+1-i)])
    px=np.einsum('kj,fj->fk',w,x[T]).ravel(); py=np.einsum('kj,fj->fk',w,y[T]).ravel(); pz=np.einsum('kj,fj->fk',w,v[:,2][T]).ravel(); U=np.einsum('kj,fjc->fkc',w,uv[T]).reshape(-1,2); nz=np.einsum('kj,fjc->fkc',w,n[T]).reshape(-1,3)
    o=np.argsort(pz); i,j=np.clip(py[o],0,D-1).astype(int),np.clip(px[o],0,D-1).astype(int); H=tx.shape[0]; C=tx[np.clip(U[o,1]*H,0,H-1).astype(int),np.clip(U[o,0]*H,0,H-1).astype(int)].astype(float)*(.72+.33*np.clip(nz[o]@[.3,.5,.8],0,1))[:,None]; I[i,j]=C
    return Image.fromarray(I.clip(0,255).astype('uint8')).resize((L,L),Image.BOX)
o,ns=sys.argv[1],sys.argv[2:]; L=230; C=2 if len(ns)>4 else 1; W=Image.new('RGB',(6*L*C,L*-(-len(ns)//C)),(157,183,165)); D=ImageDraw.Draw(W)
for k,n in enumerate(ns):
    X,Y=k%C*6*L,k//C*L; z=np.load(S+f'pronto/{n}.npz',allow_pickle=True); tx=np.asarray(Image.open(S+f'pronto/{n}.png').convert('RGB')); cf=float(z['cf'][0])
    for j,l in((0,'f'),(2,'c')): a=Image.open(S+f'arte/{n}_{l}.png'); a.thumbnail((L-20,L-20)); W.paste(a,(X+j*L+(L-a.width)//2,Y+(L-a.height)//2),a)
    for j,az in((1,cf),(3,float(z['ck'][0])),(4,0.),(5,90. if cf<0 else -90.)): W.paste(ras(z,tx,az),(X+j*L,Y))
    D.text((X+4,Y+2),n+' %.0f'%cf,fill='black')
W.save(S+f'../{o}.png')
