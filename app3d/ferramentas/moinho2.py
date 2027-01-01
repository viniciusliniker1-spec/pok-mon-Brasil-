# junta torre (pintada) e pás (recorte da arte) em pronto/catassal.npz
import sys,numpy as np,fast_simplification as fs; sys.argv=['x']; sys.path.insert(0,'.'); from PIL import Image; from assa import limpa,normais
z=dict(np.load('pronto/_torre.npz',allow_pickle=True)); d=np.load('bruto/_torre_mini1.npz'); V,_=limpa(d['v'].astype(float),d['f']); c=(V.min(0)+V.max(0))/2; V=V-c; e=np.abs(V).max()
p=np.load('bruto/_pas_mini1.npz'); v,f=fs.simplify(p['v'],p['f'],target_count=5200,agg=4); v=v.astype(float); W,H=413,613; k=300/613
u=np.stack([(v[:,0]*150-8)/k/W,(-v[:,1]*150-8)/k/H],1)
w=(v-c)/e; w[:,2]-=w[:,2].mean(); hub=np.array([(205*k+8)/150,-(183*k+8)/150]); hub=(hub-c[:2])/e; sv=z['sv']; pr=(np.abs(sv[:,0]-hub[0])<.06)&(np.abs(sv[:,1]-hub[1])<.06); zf=sv[pr,2].max()+.05; w[:,2]+=zf; print('cubo',hub,zf)
n=normais(w,f); n0=len(z['sv']); m0=len(z['v']); TX=1024
a=Image.open('pronto/_torre.png').convert('RGB'); q=np.asarray(Image.open('moinho/pas_f.png')); import scipy.ndimage as nd
I=nd.distance_transform_edt(nd.binary_erosion(q[...,3]<200,iterations=0)|(q[...,3]<200),return_distances=False,return_indices=True); q=q[I[0],I[1]][...,:3]; T=Image.new('RGB',(2*a.width,a.height)); T.paste(a,(0,0)); T.paste(Image.fromarray(q).resize((a.width,a.height),3),(a.width,0)); T.save('pronto/catassal.png')
uv=np.vstack([z['uv']*[.5,1],u.clip(0,1)*[.5,1]+[.5,0]]); cub=np.r_[np.zeros(n0,bool),np.ones(len(w),bool)]
z.update(v=np.vstack([z['v'],w]),n=np.vstack([z['n'],n]),uv=uv,f=np.vstack([z['f'],f+m0]),vm=np.r_[z['vm'],np.arange(len(w))+n0],sv=np.vstack([z['sv'],w]),sf=np.vstack([z['sf'],f+n0]),geo=np.r_[z['geo'],np.zeros(len(w))],ponta=np.zeros(0,int),raiz=np.zeros(0,int),t=np.zeros(0),memb=np.array([None],object),pas=cub,cubo=np.r_[hub,zf])
np.savez('pronto/catassal.npz',**z)
