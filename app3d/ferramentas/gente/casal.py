# casal.py: vovô e vovó vieram de uma arte só, de braços dados; refaz o lado cortado espelhando o próprio corpo
from PIL import Image; import numpy as np; from scipy import ndimage as nd
def largo(n,e,d):
    a=np.array(Image.open(f'arte_orig/{n}_f.png').convert('RGBA')); return np.pad(a,((0,0),(e,d),(0,0)))
# vovô
a=largo('vovo_m',0,60); H,W=a.shape[:2]; o=a.copy(); ax=97
for y in range(92,H):
    for x in range(ax,W):
        k=2*ax-x
        if y<226: lim=126
        else: lim=138
        if x<lim: continue
        a[y,x]=0
        if k<0: continue
        if y>=212 and k<(48 if y<370 else 200): continue
        if y<236 and k>=0: a[y,x]=o[y,k]
a[226:,138:][...,3]=np.where(np.arange(W-138)[None]>6,0,o[226:,138:,3]); 
for y in range(226,H):
    if y<372:
        a[y,138:]=0; L=[k for k in range(44,97) if o[y,k,3]>127]
        for k in L:
            x=2*ax-k
            if x>=134: a[y,x]=o[y,k]
    else: a[y]=o[y]
A={'vovo_m':a}
# vovó
E=26; a=largo('vovo_f',E,0); o=a.copy(); H,W=a.shape[:2]; ax=53+E
for y in range(104,H):
    if y>352: break
    for x in range(0,ax):
        k=2*ax-x
        if x<(24 if y<206 else 8)+E: a[y,x]=o[y,k] if k<W else 0
# encosto da cadeira atrás do ombro
r,g,b=[a[...,i].astype(int) for i in range(3)]; Y,X=np.mgrid[:H,:W]
ct=(Y>90)&(Y<140)&((X>84+E)|(X<2*ax-(84+E)))&(Y<100+(np.abs(X-ax)-30)*.9)&(np.abs(X-ax)>30); a[ct]=0
A['vovo_f']=a
for n,a in A.items():
    r,g,b=[a[...,i].astype(int) for i in range(3)]; mg=(r>g+35)&(b>g+35)&(np.abs(r-b)<110)&(b>60)
    if n=='vovo_m': a[mg&(np.mgrid[:a.shape[0],:a.shape[1]][0]>190)]=0; a[mg,:3]=(40,28,30)
    l,k=nd.label(a[...,3]>127); m=l==1+int(np.argmax(nd.sum(a[...,3]>127,l,range(1,k+1)))); a[~m]=0; i=Image.fromarray(a); i.crop(i.getbbox()).save(f'arte/{n}_f.png')
W_=Image.new('RGB',(1000,830),(150,180,160)); x=0
for n in A:
    i=Image.open(f'arte/{n}_f.png'); i=i.resize((i.width*2,i.height*2)); W_.paste(i,(x,0),i); x+=480
W_.save('/tmp/claude-0/s/032453793863/scratchpad/app3d/t/z2.png')
