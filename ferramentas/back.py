import numpy as np
from PIL import Image
from scipy import ndimage as nd
S='/tmp/claude-0/s/032453793863/scratchpad/'; G='/home/user/pokemon-brasil/graphics/pokemon/'
N={'gralhuca':['pinhapio','gralpinha','gralhuca'],'onca':['filhonca','brasonca','oncalor'],'manguebit':['mangueco','parabolejo','manguebit']}
o=Image.new('RGB',(3*266,3*266),(232,240,224))
for r,(l,ns) in enumerate(N.items()):
    raw=np.array(Image.open(S+f'canva/{l}.png').convert('RGBA')).astype(float); a=raw[...,:3]; alpha=raw[...,3]; c=a[2,2]; tr=alpha[2,2]<10; print(l,'fundo',c,'transp',tr)
    d=np.sqrt(((a-c)**2).sum(-1)); bg=d<(38 if c.min()>200 else 110)
    lab,k=nd.label(bg); edge=set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]); bg=np.isin(lab,list(edge-{0})) if c.min()>200 else bg
    if tr: bg=alpha<128
    if c.min()<200 and not tr:  # tira o vazamento magenta da borda
        near=nd.binary_dilation(bg,iterations=2)&~bg; sp=np.clip(np.minimum(a[...,0],a[...,2])-a[...,1]-10,0,None)*near; a[...,0]-=sp; a[...,2]-=sp
    lab,k=nd.label(nd.binary_dilation(~bg,iterations=2)); ar=nd.sum(~bg,lab,range(1,k+1)); ids=sorted(np.argsort(ar)[-3:]+1,key=lambda i:nd.center_of_mass(lab==i)[1])
    for j,i in enumerate(ids):
        m=(lab==i)&~bg; ys,xs=np.where(m); s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)); M=m[s].astype('f4'); R=a[s]; h,w=M.shape
        f=[46,56,64][j]/max(h,w); t=(round(w*f),round(h*f)); rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(t,Image.BOX if f<1 else Image.BICUBIC))
        A=rz(M); P=np.stack([rz(R[...,q]*M) for q in range(3)],-1)/np.maximum(A,.05)[...,None]; op=A>.5
        w0=nd.gaussian_filter(op*1.,1)[...,None]; P=np.clip(P+.8*(P-nd.gaussian_filter(P*op[...,None],(1,1,0))/np.maximum(w0,1e-3)),0,255)
        e=op&~nd.binary_erosion(op)&(P.mean(-1)<170); P[e]*=.55
        fr=Image.open(G+ns[j]+'/front.png'); pal=np.array(fr.getpalette()[:48]).reshape(16,3).astype(float)
        ix=((P[...,None,:]-pal[None,None,1:])**2).sum(-1).argmin(-1)+1; ix=np.where(op,ix,0).astype('u1')
        out=Image.new('P',(64,64),0); out.putpalette(fr.getpalette()); out.paste(Image.fromarray(ix),((64-t[0])//2,64-t[1])); out.save(G+ns[j]+'/back.png',bits=4)
        print(ns[j],(w,h),'->',t); out.info['transparency']=0; b=out.convert('RGBA').resize((256,256),0); o.paste(b,(j*266+5,r*266+5),b)
o.save(S+'backs.png')
