import sys,glob,os,numpy as np; from PIL import Image; from scipy import ndimage as nd
fix='-l' in sys.argv; A=[a for a in sys.argv[1:] if a!='-l']
for p in A:
    i=Image.open(p).convert('RGBA'); a=np.asarray(i).copy(); m=a[...,3]>40; l,n=nd.label(m,np.ones((3,3))); 
    if n<2: continue
    s=np.bincount(l.ravel()); s[0]=0; g=s>=.01*s.max(); M=g[l]&m
    bb=lambda q:np.array([np.where(q.any(0))[0][[0,-1]],np.where(q.any(1))[0][[0,-1]]]).ravel()
    d=abs(bb(m)-bb(M)).max()/max(m.shape)
    if d>.03: print(os.path.basename(p),'migalhas',n-g.sum(),'borda muda %.2f'%d)
    if fix:
        a[...,3][~nd.binary_dilation(M,iterations=2)]=0; x0,x1,y0,y1=bb(a[...,3]>0); Image.fromarray(a[y0:y1+1,x0:x1+1]).save(p); print('limpo',p)
