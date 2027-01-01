import numpy as np, scipy.ndimage as nd, sys; from PIL import Image
f=np.asarray(Image.open('arte/catassal_f.png').convert('RGBA')).copy(); b=np.asarray(Image.open('arte/catassal_c.png').convert('RGBA').resize((f.shape[1],f.shape[0]))).copy(); print(f.shape)
H,W=f.shape[:2]; cx=lambda a:np.mean(np.where(a[int(H*.55):int(H*.8),:,3]>200)[1]); dx=round(cx(f)-cx(b)); b=np.roll(b,dx,1); print('desvio',dx)
def pas(a):
    global H,W
    c=a[...,:3].astype(float); mx,mn=c.max(-1),c.min(-1); sat=(mx-mn)/(mx+1); m=(a[...,3]>200)&(c[...,0]>c[...,2]*1.25)&(sat>.38)&(mx<215); return m
H,W=f.shape[:2]; torre=np.zeros((H,W),bool); al=f[...,3]>200
# torre: trecho opaco central por linha, sem as pás
mp=pas(f); mpb=pas(b); Y=np.arange(H); larg=[]
ba=(b[...,3]>200)&~nd.binary_dilation(mpb,iterations=3); ba=nd.binary_opening(ba,iterations=5); l,n=nd.label(ba); s=nd.sum(ba,l,range(1,n+1)); torre=nd.binary_fill_holes(nd.binary_dilation(l==1+np.argmax(s),iterations=3)&(b[...,3]>200)); eixo=round(cx(f)); J=2*eixo-np.arange(W); va=(J>=0)&(J<W); esp=np.zeros_like(torre); esp[:,va]=torre[:,J[va]]; cima=np.arange(H)[:,None]<H*.5; torre=torre|(esp&cima)
T=torre|(torre[:,::-1]&0); esc=nd.binary_dilation(mp,iterations=4); tf=b.copy(); olh=(np.abs(np.arange(H)[:,None]-118)<15)&(np.abs(np.arange(W)[None]-eixo)<58); ok=(~esc|olh)&al; tf[ok]=f[ok]; falta=torre&~ok&(nd.binary_dilation(mpb,iterations=4)|(b[...,3]<200)); I=nd.distance_transform_edt(falta|~torre,return_distances=False,return_indices=True); tf[falta]=tf[I[0][falta],I[1][falta]]; tf[...,3]=torre*255; tb=b.copy(); rb=(nd.binary_dilation(mpb,iterations=4)|(b[...,3]<200))&torre; I=nd.distance_transform_edt(rb|~torre,return_distances=False,return_indices=True); tb[rb]=b[I[0][rb],I[1][rb]]; tb[...,3]=torre*255
q=f.copy(); esc=(f[...,:3].max(-1)<70)&al; fora=~nd.binary_dilation(torre,iterations=2)&al; hubr=np.hypot(np.arange(W)[None]-W/2,np.arange(H)[:,None]-H*.325)<H*.045; m=(mp|fora|(esc&nd.binary_dilation(mp,iterations=3))|(hubr&al)); m=nd.binary_closing(m,iterations=1); l,n=nd.label(m,np.ones((3,3))); s=nd.sum(m,l,range(1,n+1)); m=l==1+np.argmax(s); yy=np.arange(H)[:,None]; m&=(yy<H*.68)&~olh; l,n=nd.label(m,np.ones((3,3))); m=l==1+np.argmax(nd.sum(m,l,range(1,n+1))); q[...,3]=m*255
for n,(x,y) in dict(torre=(tf,tb),pas=(q,q[:,::-1])).items():
    for k,a in(('f',x),('c',y)): Image.fromarray(a).save(f'moinho/{n}_{k}.png')
S=Image.new('RGB',(W*4,H),(0,160,160))
for i,a in enumerate((tf,tb,q,f)): im=Image.fromarray(a); S.paste(im,(i*W,0),im)
S.save('moinho/v.png')
