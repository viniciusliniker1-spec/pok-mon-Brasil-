"""titulos.py: logotipo da abertura (PINDORAMA / VERSÃO BRASIL). Parte do logo original guardado no git."""
import os,io,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; P='res/graphics/title_screen/logo.png'
o=Image.open(io.BytesIO(subprocess.check_output(['git','-C',D,'show','fe02bc64:'+P]))); a=np.array(o); pal=np.array(o.getpalette()).reshape(-1,3).astype(int)
c=pal[a]; cinza=(c.max(2)-c.min(2)<26)&(a!=0); L,n=nd.label(cinza|False,np.ones((3,3)))
# tudo o que é cinza/preto/branco da linha 74 para baixo pertence ao "PLATINUM VERSION" (menos o TM)
Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; nom=np.zeros(a.shape,bool)
for k in range(1,n+1):
    m=L==k
    if m.sum()>150 and Y[m].max()>100: nom|=m&(Y>=70)
resto=(a!=0)&~nom; cor_viva=(c.max(2)-c.min(2)>=26)&(a!=0); nom|=resto&(Y>84)&~nd.binary_dilation(cor_viva,iterations=2)&~((X>222)&(Y<86))
b=a.copy(); b[nom]=0
# texto em arco, desenhado 4x maior
Q=4; W,H=256*Q,128*Q
def arco(txt,fonte,tam,cy,larg,flecha,topo,base,esp):
    f=ImageFont.truetype(fonte,tam*Q); bb=f.getbbox(txt); w=bb[2]-bb[0]; h=bb[3]-bb[1]; t=Image.new('L',(w+8*Q,h+8*Q)); ImageDraw.Draw(t).text((4*Q-bb[0],4*Q-bb[1]),txt,255,font=f); t=t.resize((larg*Q,int(t.height)),3); t=np.array(t).astype(float)
    o=np.zeros((H,W)); g=np.zeros((H,W)); x0=(W-t.shape[1])//2
    for x in range(t.shape[1]):
        u=2*x/t.shape[1]-1; dy=int(cy*Q+flecha*Q*u*u); y0=dy-t.shape[0]//2; o[y0:y0+t.shape[0],x0+x]=t[:,x]; g[y0:y0+t.shape[0],x0+x]=np.linspace(0,1,t.shape[0])
    m=o>127; e=nd.distance_transform_edt(~m)<=esp*Q; r=np.zeros((H,W,4)); r[e]=(12,40,24,255); som=np.roll(e,2*Q,0)&~e; r[som]=(0,16,12,255)
    r[m]=np.concatenate([np.array(topo)*(1-g[m][:,None])+np.array(base)*g[m][:,None],np.full((m.sum(),1),255)],1)
    br=m&~np.roll(m,int(1.2*Q),0); r[br,:3]=255; return r
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'
cam=[arco('PINDORAMA',F,26,89,186,7,(255,236,64),(18,150,58),3),arco('VERSÃO BRASIL',F,12,111,112,3,(255,255,255),(170,214,255),2.4)]
r=cam[1]; m=cam[0][...,3]>0; r[m]=cam[0][m]
al=r[...,3].reshape(128,Q,256,Q).mean((1,3))/255; pr=(r[...,:3]*(r[...,3:]>0)).reshape(128,Q,256,Q,3).sum((1,3))/np.maximum(1,(r[...,3]>0).reshape(128,Q,256,Q).sum((1,3)))[...,None]
novo=(al>.5)&(b==0); livres=[i for i in range(1,256) if not (b==i).any()]
q=Image.fromarray(np.clip(pr[novo],0,255).astype('u1')[None]).quantize(min(60,len(livres)),dither=0); qi=np.array(q)[0]; qp=np.array(q.getpalette()).reshape(-1,3)
k=qi.max()+1; b[novo]=np.array(livres)[qi]; pal[livres[:k]]=qp[:k]
i=Image.fromarray(b.astype('u1')); i.putpalette(pal.astype('u1').ravel().tolist()); i.save(D+P); print('logo ok',k,'cores novas',len(livres),'livres')
