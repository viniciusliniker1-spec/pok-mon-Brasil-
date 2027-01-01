# ver.py saida nome... : 4 ângulos sem textura (normal como luz), rasterizado por pontos com z-buffer
import sys,numpy as np; from PIL import Image
S='/tmp/claude-0/s/032453793863/scratchpad/tri/pes/'
def rasp(v,f,az,el=0.,N=300,cor=None,esc=.47):
    a,e=np.radians(az),np.radians(el); R=np.array([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]])@np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]])
    p=v@R.T; p=p-(p.min(0)+p.max(0))/2; T=p[f]; n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    I=np.zeros((N,N,3))+.62; Z=np.full((N,N),-9.); ord_=np.argsort(T[...,2].mean(1)); c=T[ord_]; nn=n[ord_]; L=np.clip(nn@np.array([-.4,.6,.7]),0,1)*.75+.25
    for w in ((1/3,1/3,1/3),(.8,.1,.1),(.1,.8,.1),(.1,.1,.8),(.45,.45,.1),(.1,.45,.45),(.45,.1,.45)):
        q=(c*np.array(w)[None,:,None]).sum(1); x=((q[:,0]*esc+.5)*N).astype(int); y=((.5-q[:,1]*esc)*N).astype(int); o=(x>=0)&(x<N)&(y>=0)&(y<N)&(nn[:,2]>0); k=y[o]*N+x[o]; z=q[o,2]; col=L[o,None]**(1 if cor is None else .45)*(np.ones(3) if cor is None else cor[ord_][o])
        s=np.argsort(z); zz=Z.reshape(-1); II=I.reshape(-1,3); k,z,col=k[s],z[s],col[s]; u=z>zz[k]-.002; k,z,col=k[u],z[u],col[u]; zz[k]=z; II[k]=col
    return (np.clip(I,0,1)*255).astype('uint8')
if __name__=='__main__':
    L=[]
    for n in sys.argv[2:]:
        d=np.load(S+f'bruto/{n}.npz'); v,f=d['v'],d['f']; L.append(np.hstack([rasp(v,f,a) for a in (0,45,90,180,-45,-90)]))
    Image.fromarray(np.vstack(L)).save(S+sys.argv[1])
