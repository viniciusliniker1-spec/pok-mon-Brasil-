# converte folhas (frente f*.png / costas b*.png) em sprites 64x64 de 15 cores
import sys,os,json,colorsys,numpy as np
from PIL import Image
from scipy import ndimage as nd
S='/tmp/claude-0/s/032453793863/scratchpad/'; G='/home/user/pokemon-brasil/graphics/pokemon/'
# nome, altura-alvo do sprite
F={3:[('botinho',44),('botolabia',64),None],4:[('mapingor',64),('boitacha',62),('bumbrasa',62)],5:[('iarapema',64),None,('sacirol',58)],6:[('gralhuca_mega',64),('oncalor_mega',64),('manguebit_mega',64)],
7:[None,None,('roraipo',52)],9:[None,None,('cupiluz',58)],10:[('sousinho',44),('sousauro',64),('pintuvara',58)],11:[None,None,('panelaro',56)],12:[('guarazinho',46),('guaraplano',64),None],13:[('varginix',56),('capivaro',50),('aeroara',64)],
14:[('bondim',44),('bondacu',64),('equadim',52)],15:[('latexim',40),('seringor',64),('guampare',54)],16:[('acaito',42),('tucacai',64),('mandalouro',60)],17:[('gingabau',58),('jangadim',58),('catassal',64)],18:[('bilrenda',56),('guerrespelho',62),('estanchama',60)],19:[('pombicho',46),('pichombo',62),('curupiro',58)]}
HOLE=38
def cut(p):
    raw=np.array(Image.open(p).convert('RGBA')).astype(float); a=raw[...,:3]; al=raw[...,3]
    c=np.median(np.concatenate([a[:4].reshape(-1,3),a[-4:].reshape(-1,3)]),0)
    if al[2,2]<10: bg=al<128
    else:
        # distância em crominância, fundo ligado à borda + buracos bem parecidos
        d=np.sqrt(((a-c)**2).sum(-1)); th=60
        lab,k=nd.label(d<th); e=set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])-{0}; bg=np.isin(lab,list(e))|(d<HOLE)
        near=nd.binary_dilation(bg,iterations=2)&~bg
        # remove mistura do fundo na borda: a = t*c+(1-t)*x
        hue=c-c.mean(); hn=hue/np.linalg.norm(hue); ch=a-a.mean(-1,keepdims=True); proj=(ch@hn)/np.linalg.norm(hue); t=np.clip(proj,0,.75)*near
        a=np.where(near[...,None],np.clip((a-t[...,None]*c)/(1-t[...,None]),0,255),a); bg|=near&(t>.5)
    m=~bg; lab,k=nd.label(m); ar=nd.sum(m,lab,range(1,k+1)); m&=np.isin(lab,np.where(ar>=4)[0]+1); W=a.shape[1]; col=m.sum(0).astype(float)
    # dois cortes verticais nas colunas mais vazias (penaliza cortes que deixem uma parte pequena)
    cum=np.cumsum(col); tot=cum[-1]; best=None
    for x in range(20,W-50):
        for y in range(x+25,W-15):
            p=min(cum[x],cum[y]-cum[x],tot-cum[y])/tot
            if p<.05: continue
            # largura do vão vazio em volta de cada corte
            v=col[x-1:x+2].sum()+col[y-1:y+2].sum(); q=v*10-gap(col,x)-gap(col,y)
            if best is None or q<best[0]: best=(q,x,y)
    q,x,y=best; o=[]
    for l,r in ((0,x),(x,y),(y,W)):
        z=np.zeros_like(m); z[:,l:r]=m[:,l:r]
        L2,n2=nd.label(z,np.ones((3,3))); A2=nd.sum(z,L2,range(1,n2+1)); mi=int(np.argmax(A2)); fo=nd.find_objects(L2); M0=fo[mi]
        for q2,(b2,s2) in enumerate(zip(fo,A2)):   # pontinhos soltos longe do corpo
            dx=max(M0[1].start-b2[1].stop,b2[1].start-M0[1].stop,0); dy=max(M0[0].start-b2[0].stop,b2[0].start-M0[0].stop,0)
            if q2!=mi and (max(dx,dy)>=6 or dx>=1 or s2<5 and max(dx,dy)>=1): z[L2==q2+1]=False
        o.append((a,z))
    return o
def gap(col,x):
    if col[x]>0: return 0
    l=x
    while l>0 and col[l]==0: l-=1
    r=x
    while r<len(col)-1 and col[r]==0: r+=1
    return min(x-l,r-x)
def small(a,m,H):
    ys,xs=np.where(m); s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)); M=m[s].astype('f4'); R=a[s]; h,w=M.shape; f=H/max(h,w); t=(max(1,round(w*f)),max(1,round(h*f)))
    rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(t,Image.BOX if f<1 else Image.BICUBIC)); A=rz(M); P=np.stack([rz(R[...,q]*M) for q in range(3)],-1)/np.maximum(A,.05)[...,None]; op=A>.5
    w0=nd.gaussian_filter(op*1.,1)[...,None]; P=np.clip(P+.8*(P-nd.gaussian_filter(P*op[...,None],(1,1,0))/np.maximum(w0,1e-3)),0,255)
    e=op&~nd.binary_erosion(op)&(P.mean(-1)<170); P[e]*=.55
    return P,op
def quant(X):
    L=X.mean(1,keepdims=True); V=np.hstack([L,(X-L)*1.6]); C=[V[V[:,0].argmin()]]
    for _ in range(14): C.append(V[(np.min([((V-c)**2).sum(1) for c in C],0)*1.).argmax()])
    C=np.array(C)
    for _ in range(30): l=((V[:,None]-C[None])**2).sum(2).argmin(1); C=np.array([V[l==j].mean(0) if (l==j).any() else C[j] for j in range(15)])
    return np.array([[115,197,164]]+[X[l==j].mean(0) if (l==j).any() else [0,0,0] for j in range(15)]).astype(int)//8*8
def put(P,op,pal,floor=True):
    ix=((P[...,None,:]-pal[None,None,1:].astype(float))**2).sum(-1).argmin(-1)+1; ix=np.where(op,ix,0).astype('u1'); h,w=ix.shape; o=np.zeros((64,64),'u1'); o[64-h:,(64-w)//2:(64-w)//2+w]=ix; return o
def save(ix,pal,p): im=Image.fromarray(ix); im.putpalette([int(v) for c in pal for v in c]); im.save(p,bits=4)
def jasc(p,c): open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(x) for x in c))
def shiny(pal,sh):
    r=[]
    for q,c in enumerate(pal):
        h,s,v=colorsys.rgb_to_hsv(*[x/255 for x in c]); r.append([int(z*255)//8*8 for z in colorsys.hsv_to_rgb((h+sh)%1 if s>.18 and q else h,s,v)])
    return r
icp=[np.array([list(map(int,l.split())) for l in open(f'{G}icon_palettes/pal{i}.pal').read().split('\n')[3:19]]) for i in range(6)]
if __name__=='__main__':
    icons=json.load(open(S+'icons.json')); W=Image.new('RGB',(19*132,3*2*132),(232,240,224))
    for k,v in F.items():
        HOLE=110 if k in (16,17) else 38
        fr=cut(S+f'canva/f{k}.png'); bp=S+f'canva/b{k}.png'; bk=cut(bp) if os.path.exists(bp) else None
        for j,z0 in enumerate(v):
            if not z0: continue
            n,H=z0
            d=G+(n.replace('_mega','/mega') if n.endswith('_mega') else n); os.makedirs(d,exist_ok=True)
            P,op=small(*fr[j],H); X=P[op]
            if bk: B,bo=small(*bk[j],min(64,H+4)); X=np.vstack([X,B[bo]])
            pal=quant(X); f=put(P,op,pal); b=put(B,bo,pal) if bk else f[:,::-1].copy()
            save(f,pal,d+'/front.png'); save(b,pal,d+'/back.png'); jasc(d+'/normal.pal',pal); jasc(d+'/shiny.pal',shiny(pal,[.45,.3,.6][(k+j)%3]))
            P,op=small(*fr[j],[25,29,31][min(2,(H-38)//9)]); best=min(((( (P[...,None,:]-pp[None,None,1:])**2).sum(-1).min(-1)[op].mean(),pi) for pi,pp in enumerate(icp)))[1]
            pp=icp[best]; ix=np.where(op,((P[...,None,:]-pp[None,None,1:])**2).sum(-1).argmin(-1)+1,0).astype('u1'); h,w=ix.shape; ic=np.zeros((64,32),'u1'); x=(32-w)//2; ic[31-h:31,x:x+w]=ix; ic[64-h:64,x:x+w]=ix; save(ic,pp,d+'/icon.png'); icons[n]=best
            for q,z in enumerate((f,b)):
                im=Image.fromarray(z); im.putpalette([int(t) for c in pal for t in c]); im.info['transparency']=0; im=im.convert('RGBA').resize((128,128),0); W.paste(im,((k-1)*132+2,(j*2+q)*132+2),im)
    json.dump(icons,open(S+'icons.json','w')); W.save(S+'todos.png')
