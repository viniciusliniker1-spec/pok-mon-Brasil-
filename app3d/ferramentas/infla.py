# infla.py nome[:raio[:esp]] -> corpo chato (relógio, serpente em S): volume tirado do contorno da própria arte
import sys,os,numpy as np; from PIL import Image; from scipy import ndimage as nd; from skimage.measure import marching_cubes
S='/tmp/claude-0/s/032453793863/scratchpad/tri/'
for a in sys.argv[1:]:
    n,R,E=(a.split(':')+['.09','1'])[:3] if a.count(':')<2 else a.split(':'); R,E=float(R),float(E)
    al=Image.open(S+f'arte/{n}_f.png').getchannel('A'); k=300/max(al.size); m=np.asarray(al.resize((round(al.width*k),round(al.height*k)),3))>127; m=nd.binary_fill_holes(nd.binary_closing(np.pad(m,8),iterations=1)) if E<1 else np.pad(m,8)
    d=nd.distance_transform_edt(m)-nd.distance_transform_edt(~m); r=R*300; t=np.clip(d/r,0,1); z=r*E*np.sqrt(np.clip(1-(1-t)**2,0,1)); z=np.maximum(nd.gaussian_filter(z,1.5),1.6)
    D=int(z.max())+6; zz=np.arange(-D,D+1); V=np.minimum(d[...,None].clip(-3,3),z[...,None]-np.abs(zz)); V=nd.gaussian_filter(V.astype('f4'),.7)
    v,f,_,_=marching_cubes(V,0); v=np.stack([v[:,1],-v[:,0],v[:,2]-D],1)/150; f=f[:,::-1].copy() if 0 else f
    T=v[f]; vol=np.einsum('ij,ij->i',T[:,0],np.cross(T[:,1],T[:,2])).sum(); f=f if vol>0 else f[:,::-1].copy()
    np.savez_compressed(S+f'bruto/{n}_tmp.npz',v=v.astype('f4'),f=f.astype('i4')); os.replace(S+f'bruto/{n}_tmp.npz',S+f'bruto/{n}_mini1.npz'); [os.remove(S+f'pronto/{n}{x}') for x in('.npz','.png') if os.path.exists(S+f'pronto/{n}{x}')]; print(n,len(v),len(f))
