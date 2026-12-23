import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
S='/tmp/claude-0/s/032453793863/scratchpad/'
U='/root/.claude/uploads/0ac60d7c-06af-56fb-81b8-5ef7540e1d2e/'
src={'gralhuca':(U+'b6fa1865-image.png','m'),'onca':(U+'25a6635b-image.jpg','g'),'manguebit':(S+'art/manguebit.png','a')}
sizes=[42,56,64]
def cut(p,k):
    raw=np.array(Image.open(p).convert('RGBA')).astype(float); r,g,b,al=[raw[...,i] for i in range(4)]
    if k=='m': key=np.minimum(r,b)-g; bg=key>70
    elif k=='g': key=g-np.maximum(r,b); bg=key>50
    else: bg=al<128
    if k!='a':
        bg=nd.binary_dilation(bg,iterations=1)
    if k=='g': g=np.minimum(g,np.maximum(r,b))      # despill
    if k=='m':
        sp=np.minimum(r,b)-g; sp=np.where((sp>25)&nd.binary_dilation(bg,iterations=4),sp,0); r=r-sp; b=b-sp
    return np.stack([r,g,b],-1),bg
def pal15(F,X,K=15):
    C=[F[F[:,0].argmin()]]
    for _ in range(K-1):
        d=np.min([((F-c)**2).sum(1) for c in C],0); C.append(F[(d).argmax()])
    C=np.array(C)
    for _ in range(30):
        l=((F[:,None]-C[None])**2).sum(2).argmin(1); C=np.array([F[l==j].mean(0) if (l==j).any() else C[j] for j in range(K)])
    return ((F[:,None]-C[None])**2).sum(2).argmin(1)
prev=Image.new('RGB',(3*384+80,3*384+80),(232,240,224))
for row,(n,(p,k)) in enumerate(src.items()):
    rgb,bg=cut(p,k); lab,c=nd.label(nd.binary_dilation(~bg,iterations=5)); ar=nd.sum(~bg,lab,range(1,c+1))
    ids=sorted(np.argsort(ar)[-3:]+1,key=lambda i:nd.center_of_mass(lab==i)[1])
    for j,i in enumerate(ids):
        m=(lab==i)&~bg; ys,xs=np.where(m); s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)); a=m[s].astype('f4'); R=rgb[s]
        h,w=a.shape; f=min(sizes[j]/max(h,w),1); t=(round(w*f),round(h*f))
        rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(t,Image.BOX))
        A=rz(a); P=np.stack([rz(R[...,q]*a) for q in range(3)],-1)/np.maximum(A,1e-3)[...,None]
        op=A>=.45
        # local contrast, ignoring the transparent area
        w0=nd.gaussian_filter(op.astype(float),1.1)[...,None]; bl=nd.gaussian_filter(P*op[...,None],(1.1,1.1,0))/np.maximum(w0,1e-3)
        P=np.clip(P+.75*(P-bl),0,255)
        edge=op&~nd.binary_erosion(op)&(P.mean(-1)<150); P[edge]*=.6
        if n=='gralhuca': P=255*(P/255)**.82; g0=P.mean(-1,keepdims=True); P=np.clip(g0+(P-g0)*1.3,0,255)
        X=P[op]; L=X.mean(1,keepdims=True); l=pal15(np.hstack([L,(X-L)*1.6]),X,12 if n=='gralhuca' else 15)
        pal=[np.array([255,0,255])]+[X[l==q].mean(0) if (l==q).any() else np.zeros(3) for q in range(15)]
        idx=np.zeros(op.shape,'u1'); idx[op]=l+1
        out=Image.new('P',(64,64),0); out.putpalette([int(v)//8*8 if e else int(v) for e,x in enumerate(pal) for v in x])
        out.paste(Image.fromarray(idx),((64-t[0])//2,64-t[1]))
        if n=='gralhuca':
            pp=out.getpalette()[:39]+[240,240,232, 248,184,48, 16,16,24]; out.putpalette(pp); W,A_,K_=13,14,15
            gray=min(range(1,13),key=lambda q:sum((pp[q*3+z]-c)**2 for z,c in enumerate((128,124,132))))
            def put(c,pts): [out.putpixel(p,c) for p in pts]
            if j==0:
                put(K_,[(x,39) for x in (22,23,24,25,29,30,31,32)]); put(W,[(x,y) for x in (22,23,24,30,31,32) for y in (40,41,42)])
                put(K_,[(23,40),(24,40),(23,41),(24,41),(30,40),(31,40),(30,41),(31,41)]); put(gray,[(26,42),(27,42),(28,42),(26,43),(27,43)]); put(K_,[(26,44),(27,44)])
            if j==1:
                put(K_,[(x,34) for x in range(15,20)]+[(17,35),(17,36),(16,37),(17,37)]); put(W,[(16,35),(16,36),(18,35),(18,36)])
            if j==2:
                put(K_,[(x,16) for x in range(18,23)]+[(20,17)]); put(A_,[(19,17),(21,17),(22,17),(19,18),(20,18),(21,18)]); put(gray,[(16,18),(17,18),(16,19),(17,19),(18,20)]); put(W,[(16,17)])
        out.save(f'{S}v2/{n}_{j+1}.png',bits=4,transparency=0)
        big=Image.open(f'{S}v2/{n}_{j+1}.png').convert('RGBA').resize((384,384),0); prev.paste(big,(20+j*404,20+row*394),big)
prev.save(S+'v2/preview.png')
