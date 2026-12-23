# folha2.py: converte a folha com duas criaturas (Assaltomon, Nóion)
import sheets; from sheets import *
def cut2(p):
    raw=np.array(Image.open(p).convert('RGB')).astype(float); c=np.median(raw[:4].reshape(-1,3),0); a=raw.copy()
    r,g,b=a[...,0],a[...,1],a[...,2]; key=np.minimum(r,b)-g; bg=(key>95)&(np.sqrt(((a-c)**2).sum(-1))<150)
    near=nd.binary_dilation(bg,iterations=2)&~bg; sp=np.clip(key,0,None)*near; bg|=near&(key>70); a[...,0]-=sp; a[...,2]-=sp
    m=~bg; W=m.shape[1]; col=m.sum(0); mid=min(range(W//3,2*W//3),key=lambda x:col[x-3:x+4].sum()); o=[]
    for l,r_ in((0,mid),(mid,W)):
        z=np.zeros_like(m); z[:,l:r_]=m[:,l:r_]; L,n=nd.label(nd.binary_dilation(z,iterations=2)); s=nd.sum(z,L,range(1,n+1)); z&=L==1+int(np.argmax(s)); o.append((a,z))
    return o
f,b=cut2('canva/f20.png'),cut2('canva/b20.png'); r_=cut2('canva/f21.png'); f.append(r_[0]); b.append(r_[1]); ic=json.load(open('icons.json')); W=Image.new('RGB',(6*260,300),(232,240,224))
for j,(n,H,sh) in enumerate((('assaltomon',64,.55),('noion',58,.4),('redengo',62,.35))):
    d=G+n; os.makedirs(d,exist_ok=True); P,op=small(*f[j],H); B,bo=small(*b[j],64 if j==0 else 62); X=np.vstack([P[op],B[bo]]); pal=quant(X)
    F_,K=put(P,op,pal),put(B,bo,pal); save(F_,pal,d+'/front.png'); save(K,pal,d+'/back.png'); jasc(d+'/normal.pal',pal); jasc(d+'/shiny.pal',shiny(pal,sh))
    P,op=small(*f[j],31 if j==0 else 28); best=min(((((P[...,None,:]-pp[None,None,1:])**2).sum(-1).min(-1)[op].mean(),pi) for pi,pp in enumerate(icp)))[1]; pp=icp[best]
    ix=np.where(op,((P[...,None,:]-pp[None,None,1:])**2).sum(-1).argmin(-1)+1,0).astype('u1'); h,w=ix.shape; q=np.zeros((64,32),'u1'); x=(32-w)//2; q[31-h:31,x:x+w]=ix; q[64-h:64,x:x+w]=ix; save(q,pp,d+'/icon.png'); ic[n]=best
    for k,(z,pl) in enumerate(((F_,pal),(K,pal))):
        i=Image.fromarray(z); i.putpalette([int(t) for c in pl for t in c]); i.info['transparency']=0; i=i.convert('RGBA').resize((256,256),0); W.paste(i,((j*2+k)*260+2,30),i)
json.dump(ic,open('icons.json','w')); W.save('v/rj.png')
