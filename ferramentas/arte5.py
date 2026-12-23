# arte5.py: sprites dos novos Pokémon (lote 5). FOLHAS: (frente, costas, [(nome,altura,matiz do shiny)|None]*n)
import sys,os,json,numpy as np
from PIL import Image
A_=sys.argv; sys.argv=['x']; import recorte as r; sys.argv=A_
s=r.s; S=s.S; G=s.G
def meia(p):   # folha 3x2 com transparência -> (frente, costas)
    im=Image.open(S+p).convert('RGBA'); a=np.array(im); al=(a[...,3]>40).sum(1); H=len(al); m=min(range(H*2//5,H*3//5),key=lambda y:al[y-2:y+3].sum())
    o=[]
    for k,(u,v) in enumerate(((0,m),(m,H))):
        b=np.zeros((v-u+16,a.shape[1],4),'u1'); b[8:-8]=a[u:v]; b[:8,:8]=0; q=S+p[:-4]+'_'+'fc'[k]+'.png'; Image.fromarray(b).save(q); o.append(q)
    return o
N=[]
def folha3x2(p,v): N.append((*meia(p),v))
folha3x2('novos/g1.png',[('coxinhoto',42,.45),('coxinhao',62,.6),('pastelvento',56,.3)])
folha3x2('novos/g2.png',[('queijim',42,.55),('queijorro',62,.5),('coadorzao',58,.4)])
N+=[('canva/f3.png','canva/b3.png',[None,None,('francaleia',62,.5)]),('canva/f5.png','canva/b5.png',[None,('lobiserio',62,.55),None]),
('canva/f7.png','canva/b7.png',[('folhapo',36,.6),('kambolha',60,.45),None]),('canva/f9.png','canva/b9.png',[('berimico',60,.35),('galocampo',58,.55),None]),
('canva/f11.png','canva/b11.png',[('camarsal',58,.5),('guaiazul',54,.4),None]),('canva/f12.png','canva/b12.png',[None,None,('tuiuvento',62,.3)])]
def limpa(a,z):   # tira o vento azul solto e contorna de escuro
    nd=r.nd; z=z&~((a[...,2]>a[...,0]+18)&(a[...,2]>110)); L,k=nd.label(z,np.ones((3,3))); z=L==1+int(np.argmax(nd.sum(z,L,range(1,k+1))))
    z=nd.binary_closing(z,iterations=1)|z; b=z&~nd.binary_erosion(z); a=a.copy(); v=(a[...,1]>a[...,0]+40)&(a[...,1]>a[...,2]+40); a[v]=[225,214,198]; a[b]=a[b]*.3+np.array([14,10,16]); return a,z
def main():
    ic=json.load(open(S+'icons.json')); W=Image.new('RGB',(4*270,8*140),(232,240,224)); n=0
    for f,b,v in N:
        fr=r.separa(f,len(v)); bk=r.separa(b,len(v))
        for j,z in enumerate(v):
            if not z: continue
            nm,H,sh=z
            if nm=='tuiuvento': fr[j],bk[j]=limpa(*fr[j]),limpa(*bk[j])
            d=G+nm; os.makedirs(d,exist_ok=True); P,op=r.reduz(*fr[j],min(H,62)); B,bo=r.reduz(*bk[j],min(62,H+4)); pal=s.quant(np.vstack([P[op],B[bo]]))
            F_,K=r.poe(P,op,pal),r.poe(B,bo,pal); s.save(F_,pal,d+'/front.png'); s.save(K,pal,d+'/back.png'); s.jasc(d+'/normal.pal',pal); sp=s.shiny(pal,sh); s.jasc(d+'/shiny.pal',sp)
            P,op=s.small(*fr[j],[25,28,30][max(0,min(2,(H-38)//9))]); best=min(((((P[...,None,:]-pp[None,None,1:])**2).sum(-1).min(-1)[op].mean(),i) for i,pp in enumerate(s.icp)))[1]; s.save(r.icone(P,op,s.icp[best]),s.icp[best],d+'/icon.png'); ic[nm]=best
            for k,(q,pl) in enumerate(((F_,pal),(K,pal))):
                i=Image.fromarray(q); i.putpalette([int(t) for c in pl for t in c]); i.info['transparency']=0; i=i.convert('RGBA').resize((128,128),0); W.paste(i,(n%4*270+k*132,n//4*140),i)
            i=Image.fromarray(F_); i.putpalette([int(t) for c in sp for t in c]); i.info['transparency']=0; i=i.convert('RGBA').resize((128,128),0); W.paste(i,(n%4*270,560+n//4*140),i)
            i=Image.open(d+'/icon.png').crop((0,0,32,32)).convert('RGB').resize((64,64),0); W.paste(i,(n%4*270+140,560+n//4*140)); n+=1
    json.dump(ic,open(S+'icons.json','w')); W.save(S+'v/lote5.png'); print(n)
if __name__=='__main__': main()
