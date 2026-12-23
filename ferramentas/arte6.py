# arte6.py: sprites dos 37 Pokémon finais, a partir das folhas magenta do Google Flow (frente em cima, costas embaixo)
import sys,os,json,numpy as np
from PIL import Image
A_=sys.argv; sys.argv=['x']; import recorte as r; sys.argv=A_
s=r.s; S=s.S; G=s.G; nd=r.nd
F={1:[('caramelim',42,.5),('caramelord',62,.55),('gatonet',56,.4)],2:[('boletrevas',62,.35),('orelhudo',58,.5),('fuscaravelho',58,.45)],3:[('mandacabra',60,.35),('calangaco',58,.5),('sanfolagarta',44,.55)],
4:[('forrobleta',62,.45),('fogueirim',52,.55),('pipacerol',60,.35)],5:[('pirarubi',62,.45),('vitoregia',56,.4),('guaranolho',46,.55)],6:[('tacacao',54,.5),('marajoar',62,.5),('buiuna',62,.5)],
7:[('queroquente',58,.55),('cucabra',62,.4),('vinhedor',60,.4)],8:[('mulacefa',62,.5),('corpisseco',62,.4),('caiporco',58,.45)],9:[('matintuba',58,.4),('uirapuro',44,.5),('frevolim',60,.45)],
10:[('guaracol',62,.45),('jaciluna',62,.4),('tupana',62,.45)],11:[('candangolem',62,.5),('pequizouro',46,.5),('sucuriaco',62,.45)],12:[('carrancudo',58,.45),('trioeltro',62,.5),('cordelirio',60,.5)],13:[('pororocaco',62,.4)]}
def corta(p,n,larg=1288):
    """fundo magenta -> [(cor,máscara)] de frente e de costas"""
    im=Image.open(p).convert('RGB'); im=im.resize((larg,round(im.height*larg/im.width)),Image.LANCZOS); a=np.array(im).astype(float); R,G_,B=a[...,0],a[...,1],a[...,2]
    mg=np.minimum(R,B)-G_                      # quanto de magenta puro há no pixel
    bg=(mg>120)&(abs(R-B)<70); L,k=nd.label(bg); ar=nd.sum(bg,L,range(1,k+1)); bg=np.isin(L,[i+1 for i in range(k) if ar[i]>=6])
    perto=nd.binary_dilation(bg,iterations=3)&~bg; t=np.clip(mg/255,0,.85)*(perto&(mg>22)&(abs(R-B)<90)); a=np.clip((a-t[...,None]*np.array([255,0,255.]))/(1-t[...,None]),0,255); bg|=perto&(t>.42)
    m=~bg; m[:2]=m[-2:]=False; m[:,:2]=m[:,-2:]=False; L,k=nd.label(m,np.ones((3,3))); ar=nd.sum(m,L,range(1,k+1)); fo=nd.find_objects(L); H,W=m.shape
    gr=np.argsort(ar)[-2*n:]; assert ar[gr].min()>.12*np.median(ar[gr]),(p,ar[gr]); C={i:((fo[i][0].start+fo[i][0].stop)/2,(fo[i][1].start+fo[i][1].stop)/2) for i in gr}
    ci=sorted([i for i in gr if C[i][0]<H/2],key=lambda i:C[i][1]); bx=sorted([i for i in gr if C[i][0]>=H/2],key=lambda i:C[i][1]); assert len(ci)==len(bx)==n,(p,len(ci),len(bx)); ord_=ci+bx
    ds=np.stack([nd.distance_transform_edt(L!=i+1) for i in ord_]); own=ds.argmin(0); dm=ds.min(0); Z=[L==i+1 for i in ord_]
    for q in range(k):
        if q in gr or ar[q]<5: continue
        M=L==q+1
        if dm[M].min()<larg/38: Z[np.bincount(own[M],minlength=2*n).argmax()]|=M
    o=[(a,z) for z in Z]; return o[:n],o[n:]
def ajusta(nm,c,lado):
    a,z=c
    if nm=='cordelirio':     # o barbante da folha vira só um pedacinho, para o pássaro não encolher
        a,z=a,z.copy(); w=z.sum(1); y=np.where(z.any(1))[0]; q=[i for i in y if w[i]>14][0]; z[:max(0,q-26)]=False
    if nm=='vitoregia':      # vestido de folha
        a=a.copy(); ys,xs=np.where(z); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; v=(yy-y0)/(y1-y0); u=(xx-x0)/(x1-x0)
        pele=z&(a[...,2]>a[...,0]-4)&(a[...,1]>a[...,0]+18)      # verde-água
        reg=((v>.42)&(v<.80)&(u>.29)&(u<.565)) if lado else ((v>.44)&(v<.765)&(u>.43)&(u<.69))
        q=nd.binary_closing(pele&reg,iterations=5)&reg&z; lum=np.clip(a.mean(-1,keepdims=True)/125,.35,1.15); c=lum*np.array([84,128,44.]); a[q]=np.clip(c,0,255)[q]; nv=q&((xx+2*yy)%26<5); a[nv]*=.68
    return a,z
def main(fs=None):
    ic=json.load(open(S+'icons.json')); W=Image.new('RGB',(8*200,5*170),(232,240,224)); n=0
    for k,v in F.items():
        fr,bk=corta(S+f'flow/{k:02d}.jpg',len(v))
        for j,(nm,H,sh) in enumerate(v):
            f,b=ajusta(nm,fr[j],0),ajusta(nm,bk[j],1); d=G+nm; os.makedirs(d,exist_ok=True); P,op=r.reduz(*f,min(H,62)); Bk,bo=r.reduz(*b,min(62,H+4)); pal=s.quant(np.vstack([P[op],Bk[bo]]))
            F_,K=r.poe(P,op,pal,4),r.poe(Bk,bo,pal,4); s.save(F_,pal,d+'/front.png'); s.save(K,pal,d+'/back.png'); s.jasc(d+'/normal.pal',pal); sp=s.shiny(pal,sh); s.jasc(d+'/shiny.pal',sp)
            P,op=s.small(*f,[25,28,30][max(0,min(2,(H-38)//9))]); best=min(((((P[...,None,:]-pp[None,None,1:])**2).sum(-1).min(-1)[op].mean(),i) for i,pp in enumerate(s.icp)))[1]; s.save(r.icone(P,op,s.icp[best]),s.icp[best],d+'/icon.png'); ic[nm]=best
            for q,(im,pl) in enumerate(((F_,pal),(K,pal),(F_,sp))):
                i=Image.fromarray(im); i.putpalette([int(t) for c in pl for t in c]); i.info['transparency']=0; i=i.convert('RGBA'); W.paste(i,(n%8*200+q*66,n//8*170),i)
            i=Image.open(d+'/icon.png').crop((0,0,32,32)).convert('RGB'); W.paste(i,(n%8*200,n//8*170+66)); n+=1
    json.dump(ic,open(S+'icons.json','w')); W=W.crop((0,0,1600,850)); W.resize((3200,1700),0).save(S+'v/lote6.png'); print(n)
if __name__=='__main__': main()
