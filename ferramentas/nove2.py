# nove2.py: Brejo Verde, Cinzal, Águas Quentes, Seringal, Baía Bela, Lança Céu, Lagoa Funda, Palafita e Planalto, com o casario de cada região
from kit import *
import sys,os
os.makedirs('v',exist_ok=True)
from rotulos import pede
ANIM=dict(brejo=range(96,160),quentes=[*range(160,164),*range(288,296)],planalto=range(224,256),palafita=range(464,504),gaucha=range(240,336))
LAB=dict(brejo='mauville',cinzal='fallarbor',quentes='lavaridge',seringal='fortree',baia='lilycove',lanca='mossdeep',gaucha='sootopolis',palafita='pacifidlog',planalto='evergrande')
S_=os.environ.get('JOGO_BASE','/tmp/claude-0/s/032453793863/scratchpad/')
NOME={'brejo':('VERDANTURF_TOWN','mauville'),'cinzal':('FALLARBOR_TOWN','fallarbor'),'quentes':('LAVARIDGE_TOWN','lavaridge'),'seringal':('FORTREE_CITY','fortree'),'baia':('LILYCOVE_CITY','lilycove'),'lanca':('MOSSDEEP_CITY','mossdeep'),'gaucha':('SOOTOPOLIS_CITY','sootopolis'),'palafita':('PACIFIDLOG_TOWN','pacifidlog'),'planalto':('EVER_GRANDE_CITY','ever_grande')}
def usados(rs,faixa):
    r=set()
    for q in rs:
        l=LY['LAYOUT_'+q]; r|=set(int(v)&1023 for f in('blockdata_filepath','border_filepath') for v in np.fromfile(G+l[f],'<u2'))
    l=LY['LAYOUT_MAUVILLE_CITY']; m=np.fromfile(G+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])&1023; r|=set(int(v) for v in np.ravel(faixa(m)))
    return {i for i in r if i>=512}
def base(s,d,rs,faixa):
    D=G+f'data/tilesets/secondary/{d}/'; arq=S_+f'base_{d}.npz'
    if not os.path.exists(arq):                                             # estado deixado por faisca.py (guardado para poder rodar de novo)
        a=np.array(Image.open(D+'tiles.png'))&15; h,w=a.shape; np.savez(arq,t=a.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8),m=np.fromfile(D+'metatiles.bin','<u2').reshape(-1,8),a=np.fromfile(D+'metatile_attributes.bin','<u2'))
    z=np.load(arq); s.t0,s.m0,s.a0=z['t'],z['m'],z['a']; s.fixos=usados(rs,faixa)
def abre(k,extra_fixos=(),solto=()):
    c,d=NOME[k]; l='LAYOUT_'+c; s=Cid(l,LY[l]['secondary_tileset'],d,ANIM.get(k,()),(),range(6,13)); s.k=k
    if k=='brejo':                                                          # faisca.py já escreveu neste cenário: parte dele e protege o que os vizinhos usam
        base(s,'mauville',('ROUTE111','ROUTE111_NO_MIRAGE_TOWER'),lambda m:m[:6]); s.fixos|=set(range(0x3d8,0x3f3))|{0x259,0x251,0x3a1,0x3d4}|usados(('ROUTE117','ROUTE118'),lambda m:np.concatenate([m[:,:9].ravel(),m[:,-9:].ravel()]))
    s.fixos|=set(extra_fixos); s.fixos-=set(solto); s.fixos|=pede(LAB[k]); s.rel=s.ent(1)[:4]; return s
S_=os.environ.get('JOGO_BASE','/tmp/claude-0/s/032453793863/scratchpad/')
def poe(s,a,p,x,y,limpa=True,bloq=()):
    """troca o prédio que está em (x,y); limpa=True põe grama embaixo, False mantém a camada de baixo do original"""
    h,w=a.shape
    for j in range(h//16):
        for i in range(w//16):
            X,Y=x+i,y+j; b=a[j*16:j*16+16,i*16:i*16+16]
            if not(0<=X<s.w and 0<=Y<s.h): continue
            if not b.any() and not limpa: continue
            o=int(s.orig[Y,X]); at=s.atr(o&1023); sol=(o>>10&3)>0
            c=(s.rel if limpa is True else limpa if limpa else s.base(X,Y)); c=[0]*4 if (b!=0).all() else list(c)
            if not limpa and (b==0).any() and s.v[Y][X] is None and (int(s.g[Y,X])&1023) in(572,573,574) and s.k=='planalto': c=s.cel(X,Y)[0][4:]
            if (i,j) in bloq: s.g[Y,X]=s.g[Y,X]&0x3ff|0x3400; sol=True
            s.v[Y][X]=(c+s.fatia(b,p),(at&0xfff if not sol or at&0xff in(0x69,0x60,0x6e) else 0)|(0x1000 if sol or at&0xff in(0x69,0x60,0x6e) else 0))
def fecha(s,**k):
    usa=set()
    for i in s.fixos:
        if 512<=i<512+len(s.m0): usa|={int(v)>>12 for v in s.m0[i-512] if int(v)}
    for y in range(s.h):
        for x in range(s.w): usa|={(v>>12 if isinstance(v,int) else -1) for v in s.cel(x,y)[0] if v and isinstance(v,int)}
    usa|={int(v)>>12 for v in s.pm.ravel() if int(v)}
    ch=set(s.pals)&usa; assert not ch,(s.k,'paleta ocupada',ch,'livres',[i for i in range(6,13) if i not in usa])
    return s.grava(**k)
def reduz(s,C,p,q):
    """no cenário vizinho não sobra paleta: as peças usam as cores mais próximas da paleta q"""
    A=np.array([hx(c) for c in s.pals[p]]).astype(int); d=s.dn; B=pal(G+'data/tilesets/secondary/faisca_rotas/palettes/%02d.pal'%q).astype(int)
    lut=np.array([0]+[1+int(np.argmin(((B[1:]-A[i])**2).sum(1))) for i in range(1,16)],np.uint8); s.lista=[lut[b] for b in s.lista]; s.pals={}; s.pt=[q]*len(s.lista)
    f=lambda e:[v if isinstance(v,int) else (v[0],v[1],v[2],q) for v in e]
    s.v=[[None if c is None else (f(c[0]),c[1]) for c in l] for l in s.v]; return {(tuple(f(k[0])),k[1]):i for k,i in C.items()}
def brejo():
    s=abre('brejo'); s.pals={PB:PAL['brejo']}; p=PB
    poe(s,casa(4,4,1,36,'colonial','tabua',flor=True),p,0,11); poe(s,casa(5,4,2,36,'colonial','tabua',flor=True),p,8,11); poe(s,casa(4,4,1,36,'colonial','tabua',A=10,B=11),p,16,12)
    poe(s,tuiuiu(),p,7,8,False,[(0,1)]); poe(s,palmeira(),p,12,5,False,[(0,2)]); poe(s,palmeira(),p,14,9,False,[(0,2)]); C=fecha(s)
    base(s,'faisca_rotas',('ROUTE117','ROUTE118'),lambda m:np.concatenate([m[:,:9].ravel(),m[:,-9:].ravel()])); s.anim|=set(range(96,160)); C=reduz(s,C,p,10); s.grava(saida='faisca_rotas',forca=C,filtro=lambda x,y:x>9,mapa=False)
def cinzal():
    s=abre('cinzal'); s.pals={12:PAL['cinzal']}; p=12; base=s.ent(int(s.orig[12,3])&1023)[:4]
    poe(s,casa(4,4,1,35,'colonial','taipa',base=8),p,0,3,base)
    c=casa(4,5,1,51,'colonial','taipa',base=8,topo=20); d=disco(); c[1:21,8:56]=np.where(d>0,d,c[1:21,8:56]); ret(c,26,20,36,22,3); poe(s,c,p,5,13,base)
    for x in(5,11): poe(s,cupim(),p,x,6,base)
    fecha(s)
def quentes():
    s=abre('quentes'); s.pals={12:PAL['quentes']}; p=12
    a=casa(4,4,1,34,'colonial','lisa',base=8,arco=True); b=casa(4,4,1,34,'colonial','lisa',A=10,B=11,base=10,arco=True,flor=True)
    poe(s,a,p,11,12); poe(s,b,p,15,12)
    for x,y in((2,7),(2,9)): poe(s,guardasol(8 if y==7 else 10),p,x,y,False)
    fecha(s)
def oca(w=48,h=56,pc=1):
    """maloca de palha com grafismo e porta escura. porta na coluna do meio"""
    a=nova(w,64); cx=w//2; te=62
    for y in range(20,te+1):
        r=(w/2-1)*min(1,((y-20)/(te-32))**.62 if y>20 else .05)
        for x in range(int(cx-r),int(cx+r)):
            f=(y+int(abs(x-cx)*.35))%9; c=6; c=5 if (x*7+y//3*5)%5==0 else c; c=7 if (x*5+y//4*3)%7==0 else c; c=7 if f==8 else 5 if f==0 else c; a[y,x]=c
    ret(a,cx-3,18,cx+2,23,15); ret(a,cx-6,18,cx+5,18,15)
    for x in range(cx-17,cx+17):                                            # faixa com grafismo
        for y in range(32,38):
            if a[y,x]: a[y,x]=8 if (abs((x-cx)%8-4)+(y-32))%7<2 else 14 if 33<=y<=36 else 9
    x0=cx-9
    ret(a,x0,42,x0+17,62,15); ret(a,x0+2,40,x0+15,41,15); ret(a,x0+3,43,x0+14,62,13); ret(a,x0+4,45,x0+5,60,12); ret(a,x0-3,40,x0-1,62,14); ret(a,x0+18,40,x0+20,62,14)
    for y in range(42,62,5): ret(a,x0-3,y,x0-1,y+1,8); ret(a,x0+18,y,x0+20,y+1,8)
    return contorna(a)[16:]
F35=dict(H='101 101 111 101 101',O='111 101 101 101 111',T='111 010 010 010 010',E='111 100 110 100 111',L='100 100 100 100 111',S='111 100 111 001 111',A='010 101 111 101 101',M='10001 11011 10101 10001 10001',B='110 101 110 101 110')
def letras(a,x,y,t,c):
    for ch in t:
        r=F35[ch].split()
        for j,l in enumerate(r):
            for i,b in enumerate(l):
                if b=='1': a[y+j,x+i]=c
        x+=len(r[0])+2
def onda(u,v):
    """calçadão de ondas: 32 px de período"""
    a=nova(16,16)
    for y in range(16):
        for x in range(16):
            X=u*16+x; f=(y+5*math.sin(X/32*2*math.pi))%16; a[y,x]=3 if f<7 else 1
    return a
def apoteose():
    """palco dos Concursos: arco da Apoteose e arquibancada de desfile. porta (3,6)"""
    a=nova(112,112); parede(a,3,58,108,110,'lisa'); ret(a,3,58,108,62,8); ret(a,3,63,108,63,4); ret(a,3,64,108,67,10); ret(a,3,68,108,68,4)
    for x in range(3,109,7): ret(a,x,69,x+6,75,(8,10,12,5)[x//7%4]); ret(a,x+1,76,x+5,78,(8,10,12,5)[x//7%4]); a[76:80,x]=2
    for d in range(-1,2,2):                                                 # dois arcos que se encontram no meio
        for k in range(200):
            t=k/199; x=56+d*(2+50*t); y=16+42*(t**2.4); ret(a,int(x)-3,int(y)-3,int(x)+3,int(y)+3,2)
        for k in range(200):
            t=k/199; x=56+d*(2+50*t); y=16+42*(t**2.4); ret(a,int(x)-1,int(y)-3,int(x)+1,int(y)-2,1); ret(a,int(x)-2,int(y)+2,int(x)+1,int(y)+3,3)
        for k in range(120):
            t=k/119; x=56+d*(20-18*(1-t)**.5*0-18*t); y=57-34*t**.6; ret(a,int(x)-1,int(y)-1,int(x)+1,int(y)+1,2); a[int(y),int(x)+1]=3
    ret(a,50,6,61,17,8); ret(a,52,8,59,15,9); ret(a,54,9,57,14,1); ret(a,53,3,58,5,8)
    R=np.random.RandomState(4)
    for _ in range(46):
        x,y=R.randint(8,104),R.randint(24,56)
        if a[y,x]==0: ret(a,x,y,x+1,y+1,(8,10,12,5)[_%4])
    letras(a,14,85,'SAMBA',6); ret(a,8,82,47,95,8); borda(a,8,82,47,95,4); letras(a,13,86,'SAMBA',6); ret(a,66,82,103,95,12); borda(a,65,82,103,95,4)
    for k,x in enumerate((71,80,89,97)): elip(a,x,89,2.4,2.6,15); ret(a,x-2,92,x+2,94,(8,10,5,9)[k]); ret(a,x-2,85,x+2,86,(5,8,10,9)[k])
    ret(a,3,103,108,110,3); ret(a,3,102,108,102,4)
    ret(a,45,84,66,110,4); ret(a,46,85,65,110,1); ret(a,48,88,63,110,12); ret(a,55,88,56,110,4); ret(a,49,90,50,104,1); ret(a,58,90,59,104,1); ret(a,3,111,108,111,4); return contorna(a)
def hotel():
    """hotel branco à beira-mar, com varandas. porta (1,4)"""
    a=nova(96,80); parede(a,2,8,93,78,'lisa'); ret(a,2,8,93,11,1); ret(a,0,4,95,8,1); borda(a,0,4,95,9,4); ret(a,28,0,67,10,9); borda(a,27,0,68,10,4); letras(a,34,2,'HOTEL',1)
    for y in(16,37):
        for x in range(7,86,15): jan(a,x,y,11,13,8,9,False,True); ret(a,x-1,y+12,x+11,y+15,8); ret(a,x,y+13,x+10,y+13,1)
    ret(a,2,57,93,59,8); ret(a,2,60,93,60,4)
    for x in range(0,96,8): ret(a,x,56,x+7,61,8 if x//8%2 else 1); 
    ret(a,0,62,95,62,4); borda(a,0,55,95,62,4); por(a,1,78,15,8,9,True)
    for x in(38,58,76): jan(a,x,64,12,10,8,9)
    ret(a,1,79,94,79,4); return a
def boi():
    """bumba meu boi do Maranhão: boi preto bordado e saia de fitas"""
    a=nova(32,32); ret(a,8,10,28,20,4); elip(a,9,12,6,5,4); ret(a,1,4,3,9,1); ret(a,13,3,15,8,1); ret(a,3,8,6,10,1); ret(a,11,7,13,9,1); ret(a,3,13,5,14,1)
    a[11,6]=a[11,11]=1
    for k,x in enumerate(range(15,28,4)): ret(a,x,12,x+1,13,(8,10,1,5)[k%4]); ret(a,x+1,16,x+2,17,(10,5,8,1)[k%4])
    ret(a,14,10,28,10,10)
    for x in range(6,29): ret(a,x,20,x,29,(8,10,5,1,9)[x//2%5])
    ret(a,6,20,28,20,10); return contorna(a)
def chale(alt,porta_=True,A=8,B=9,par='enxaimel'):
    """casa de enxaimel da serra, telhado íngreme e jardineira"""
    H=alt*16; a=nova(48,H); te=H-28; parede(a,4,te-2,43,H-2,par); 
    for y in range(3,te+1):                                                 # frontão
        r=int(3+(y-3)*20/(te-3)); x0,x1=24-r,23+r
        ret(a,x0,y,x1,y,2); 
    for k in range(te-2):
        y=3+k; r=int(3+k*20/(te-3)); 
        for d in range(6): a[y,24-r+d]=(5,6,6,7,7,4)[d]; a[y,23+r-d]=(6,6,7,7,7,4)[d]
    ret(a,20,2,27,3,5); 
    for x in(13,23,33): linha(a,x,te-9 if x!=23 else 12,x,te,15,2)
    ret(a,6,te-1,41,te,15); ret(a,10,te-11,37,te-10,15); linha(a,24,te-10,14,te-2,15,1); linha(a,24,te-10,33,te-2,15,1)
    if alt>4: jan(a,18,te-25,12,11,A,B,True)
    if porta_: por(a,1,H-2,21,A,B); ret(a,7,H-20,12,H-12,12); borda(a,6,H-21,13,H-11,4); ret(a,35,H-20,40,H-12,12); borda(a,34,H-21,41,H-11,4)
    else: jan(a,8,H-22,13,12,A,B,True); jan(a,27,H-22,13,12,A,B,True)
    ret(a,3,H-1,44,H-1,4); return contorna(a)
def coluna(a,cx,y0,y1,l,c=1,s=2):
    """coluna de palácio: losango de lados curvos"""
    for y in range(y0,y1+1):
        t=(y-y0)/(y1-y0); r=l*(1-abs(t-.35)/.65 if t>.35 else 1-(.35-t)/.35*.75)**1.5+.6; ret(a,int(cx-r),y,int(cx+r),y,c); a[y,int(cx+r)]=s
def palacio():
    """sede da Liga: palácio de colunas curvas, com as torres gêmeas e as cúpulas ao fundo. porta (5,5)"""
    a=nova(176,96)
    for x in(76,91): ret(a,x,0,x+9,46,2); ret(a,x+7,0,x+9,46,3); ret(a,x,0,x,46,1); [ret(a,x+1,y,x+6,y,12) for y in range(3,44,4)]; borda(a,x-1,0,x+10,46,4)
    ret(a,86,16,90,20,2); ret(a,86,15,90,15,4); ret(a,86,21,90,21,4)
    elip(a,38,46,24,17,1,lambda x,y:y<=46); elip(a,42,47,19,12,2,lambda x,y:y<=46); elip(a,138,29,25,17,1,lambda x,y:y>=30); elip(a,142,28,20,12,2,lambda x,y:y>=32); ret(a,113,29,163,31,3)
    a=contorna(a)
    ret(a,0,46,175,53,1); ret(a,0,51,175,53,3); borda(a,0,45,175,54,4)
    ret(a,6,55,169,90,13); 
    for x in range(8,168,8): ret(a,x,55,x,90,12); ret(a,x+1,57,x+3,72,12)
    ret(a,0,91,175,95,2); ret(a,0,91,175,91,1); ret(a,0,95,175,95,4); ret(a,0,90,175,90,4)
    ret(a,79,60,98,95,4); ret(a,80,61,97,95,8); ret(a,82,63,95,95,12); ret(a,88,63,89,95,4); ret(a,83,65,84,88,1); ret(a,91,65,92,88,1)
    for cx in(11,30,49,68,107,126,145,164): coluna(a,cx,54,93,9)
    ret(a,66,47,109,51,8); texto(a,76,47-1,'LIGA',4) if 0 else None
    for x in range(68,108,4): a[49,x]=9
    elip(a,88,49,5,4.4,1); elip(a,88,48,4.4,2.6,8,lambda x,y:y<48); ret(a,83,49,93,49,4); a[49,88]=1; return a
def arco(w,h,vao):
    """pórtico de concreto curvo: passa-se por baixo"""
    W,H=w*16,h*16; a=nova(W,H); cx=W/2
    for y in range(2,H-1):
        for x in range(W):
            u=(x-cx+.5)/(W/2-1); v=(H-1-y)/(H-3)
            fora=v<=math.sqrt(max(0,1-abs(u)**3.2)); ui=(x-cx+.5)/(vao*8+1); dentro=v<.62*math.sqrt(max(0,1-abs(ui)**3)) if abs(ui)<1 else False
            if abs(u)<=1 and fora and not dentro: a[y,x]=2
    for x in range(W):
        ys=np.nonzero(a[:,x])[0]
        if len(ys): ret(a,x,ys[0],x,ys[0]+2,1); ret(a,x,max(ys[0],ys[-1]-3),x,ys[-1],3) if ys[-1]<H-6 else None
    ret(a,int(cx)-14,9,int(cx)+13,9,8); ret(a,int(cx)-14,10,int(cx)+13,14,9) if h>4 else None
    for x in range(int(cx)-12,int(cx)+12,4): a[12,x:x+2]=8
    return contorna(a)
def seringal():
    s=abre('seringal'); s.pals={12:PAL['seringal']}; o=oca()
    for x,y in((10,3),(17,3),(25,3),(32,2),(12,13),(37,13)): poe(s,o,12,x-1,y-2,False)
    fecha(s)
def baia():
    s=abre('baia'); s.pals={11:PAL['baia'],12:PAL['baia2']}
    A=[casa(4,4,1,34,'colonial','lisa',base=b,arco=True,flor=True,A=b,B=b+1) for b in(8,10)]
    for x,y,k in((35,3,0),(41,3,1),(54,12,0),(10,19,1),(11,11,0)): poe(s,A[k],11,x,y)
    poe(s,casa(5,4,2,34,'colonial','lisa',base=10,arco=True,flor=True,A=10,B=11),11,37,11)
    o=s.orig&1023; cal={554,555,556,562,563,564,570,571,572}
    for y in range(s.h):
        for x in range(s.w):
            if int(o[y,x]) in cal and s.v[y][x] is None: s.v[y][x]=(s.fatia(onda(x%2,y%2),12)+[0]*4,0)
    poe(s,apoteose(),12,20,18); poe(s,hotel(),11,36,20)
    poe(s,cristo(),12,50,12,False,[(1,4),(2,4)]); q=palmeira()
    for x,y in((30,20),(33,15),(18,15),(45,21),(20,8)): poe(s,q,12,x,y-0,False,[(0,2)])
    fecha(s)
def lanca():
    s=abre('lanca'); s.pals={PL:PAL['lanca']}; p=PL
    A=[casa(4,4,1,34,'colonial','azulejo',arco=True),casa(4,4,1,34,'colonial','azulejo',arco=True,A=10,B=11)]
    for k,(x,y) in enumerate(((18,7),(27,6),(48,3),(17,13),(66,22))): poe(s,A[k%2],p,x,y)
    poe(s,casa(5,5,1,42,'colonial','azulejo',arco=True),p,35,20); poe(s,boi(),p,28,20,False,[(0,1),(1,1)]) if 0 else None
    poe(s,boi(),p,37,12,False,[(0,1),(1,1)]); fecha(s)
TORRE=((8,2,1),(22,1,0),(27,0,0),(51,0,0),(54,1,0),(52,8,0),(8,13,1),(0,16,0),(43,13,1),(53,15,0),(53,33,0))
BLOCO=((30,1,0),(44,3,1),(2,6,0),(4,18,0),(56,17,0),(47,22,1),(8,23,1),(1,24,0),(52,25,1),(7,32,1),(50,33,1))
ARV=((8,39),(10,39),(10,41),(17,35),(14,44),(14,46),(51,41),(51,43),(49,43),(51,45),(49,45))
def gaucha():
    l2=LY['LAYOUT_SOOTOPOLIS_CITY_LEGENDS_BATTLE']; f2=G+l2['blockdata_filepath']; b2=np.frombuffer(g0(l2['blockdata_filepath']),'<u2').reshape(60,60).copy()
    s=abre('gaucha'); print('diferenças entre os dois mapas',int((b2!=s.orig).sum())); s.fixos=set(int(i)&1023 for i in np.concatenate([b2[b2!=s.orig],np.frombuffer(g0(s.l['border_filepath']),'<u2')]) if i&1023>=512)|pede('sootopolis')
    s.pals={12:PAL['gaucha']}; p=12
    for L,h in((TORRE,5),(BLOCO,4)):
        for x,y,d in L: poe(s,chale(h,bool(d),*((8,9) if (x+y)%2 else (10,11))),p,x,y,CH(s,x,y,h))
    X=np.zeros((60*16,60*16),np.uint8); t=araucaria()
    for x,y in sorted(ARV,key=lambda q:q[1]): z=X[y*16-0:y*16+48,x*16:x*16+32]; z[:]=np.where(t>0,t,z)
    for y in range(35,50):
        for x in range(60):
            b=X[y*16:y*16+16,x*16:x*16+16]; arv=any(x in(q,q+1) and r<=y<=r+2 for q,r in ARV)
            if arv: poe(s,b,p,x,y,True)
    C=fecha(s); g=np.fromfile(G+s.l['blockdata_filepath'],'<u2').reshape(60,60); np.where(b2==s.orig,g,b2).astype('<u2').tofile(f2)
    # portas trancadas durante a crise: mesma porta, sem a função de entrar; os roteiros do mapa apontam para elas
    D=G+s.D; M=np.fromfile(D+'metatiles.bin','<u2').reshape(-1,8); A=np.fromfile(D+'metatile_attributes.bin','<u2'); q=np.concatenate([g.ravel(),np.fromfile(f2,'<u2')])&1023
    oc=set(map(int,q))|s.fixos|set(C.values()); liv=[i for i in range(512,512+len(M)) if i not in oc]; F={}; rot=G+'data/maps/SootopolisCity/scripts.inc'; T=open(rot).read()
    for L,h in((TORRE,5),(BLOCO,4)):
        for x,y,d in L:
            if not d: continue
            X,Y=x+1,y+h-1; i=int(g[Y,X])&1023
            if i not in F: F[i]=liv.pop(0); M[F[i]-512]=M[i-512]; A[F[i]-512]=0x1000
            T,n=re.subn(rf'setmetatile {X}, {Y}, \S+, TRUE',f'setmetatile {X}, {Y}, 0x{F[i]:X}, TRUE',T); assert n==1,(X,Y,n)
    M.tofile(D+'metatiles.bin'); A.tofile(D+'metatile_attributes.bin'); open(rot,'w').write(T)
def CH(s,x,y,h): return s.ent(int(s.orig[y+h,x+1])&1023)[:4] if 0 else False
def palafita():
    s=abre('palafita'); s.pals={11:PAL['palafita']}
    for k,(x,y) in enumerate(((1,9),(15,10),(2,19),(11,21),(16,18))): poe(s,casa(3,4,1,36,'zinco','tabuav',ins=3,topo=10,A=8 if k%2 else 10,B=9 if k%2 else 11),11,x,y,False)
    fecha(s)
def planalto():
    s=abre('planalto'); s.pals={12:PAL['planalto']}; p=12; o=s.orig&1023
    def ch(x,y,i): s.g[y,x]=s.g[y,x]&0xfc00|i
    for y in range(4,26):
        for x in range(12,33):
            i=int(o[y,x])
            if i in(546,544,545): ch(x,y,1)
            elif i==575: ch(x,y,571)
            elif i in(610,631,618) or (x in(25,26) and 4<=y<=8): ch(x,y,int(o[y,36-x]))
    for y in(6,7,8,11,12,13,14,15):                                          # tira o portão e a escadaria antigos
        for x in range(15 if y>8 else 16,22 if y>8 else 21): ch(x,y,573 if 17<=x<=19 else 1)
    for y in range(19,24):
        for x in range(24,29): ch(x,y,{25:573,26:573,27:573}.get(x,1))
    poe(s,palacio(),p,13,0); poe(s,arco(7,5,5),p,15,11,False); poe(s,arco(5,5,3),p,24,19,False); fecha(s)
CID=dict(brejo=brejo,cinzal=cinzal,quentes=quentes,seringal=seringal,baia=baia,lanca=lanca,gaucha=gaucha,palafita=palafita,planalto=planalto)
PL=12
PB=12
if __name__=='__main__':
    for k in sys.argv[1:] or CID: CID[k](); desenha('LAYOUT_'+NOME[k][0]).save(f'v/n_{k}.png')
