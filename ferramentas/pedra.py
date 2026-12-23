# pedra.py: Pedra Grande, cidade de granito do interior: platibandas art déco, sede modernista da Mandacaru, coreto, o monólito e ipês-roxos
from cid import *
COM=['94ce6a','fffff6','e6dec5','b4ac9c','293139','b4e6f6','4a83b4']
P6=COM+['9cdebd','52a483','c5524a','948b7b','6a625a','eebd4a','a4c5f6','5a73bd','7b4a31']     # verde-água + coreto
P12=COM+['f6b49c','cd6a62','c5524a','943a3a','83cda4','eebd4a','a4c5f6','5a73bd','7b4a31']    # coral
P10=COM+['ffde83','d59c39','4aac52','2a7339','2a5a7b','eebd4a','a4c5f6','5a73bd','7b4a31']    # amarelo + sede da Mandacaru
A,B=7,8
def janela8(a,cx,y0,sac=False):
    """janela de 12x16 centrada em cx (múltiplo de 8), começando em y0 (múltiplo de 8)"""
    x0,x1=cx-6,cx+5; ret(a,x0-1,y0,x1+1,y0+1,1); ret(a,x0-1,y0+2,x1+1,y0+2,B); ret(a,x0,y0+3,x1,y0+16,1); ret(a,x0+1,y0+4,x1-1,y0+15,6)
    for y in range(y0+4,y0+16):
        for x in range(x0+1,x1):
            if (x-x0)%6+(y-y0-4)<8: a[y,x]=5
    ret(a,cx-1,y0+3,cx,y0+15,1); ret(a,x0,y0+3,x1,y0+3,4)
    if sac:
        ret(a,x0-1,y0+11,x1+1,y0+12,1); ret(a,x0-1,y0+13,x1+1,y0+17,B)
        for x in range(x0-1,x1+2,2): ret(a,x,y0+13,x,y0+16,1)
        ret(a,x0-1,y0+18,x1+1,y0+18,4)
    else: ret(a,x0-1,y0+16,x1+1,y0+16,3)
def deco(w,h,pc,estilo,andares=1,caixa=None,janelas=()):
    W,H=w*16,h*16; a=nova(W,H); fy=H-16-24*andares; py=fy-16
    ret(a,3,0 if H-fy>=0 and py<8 else 4,W-4,fy,2); t0=4 if py>=8 else 0; ret(a,3,t0,W-4,t0+1,3); ret(a,3,t0,W-4,t0,4); ret(a,3,t0,3,fy,4); ret(a,W-4,t0,W-4,fy,4)
    for y in range(8,py+12,8): ret(a,4,y,W-5,y,3)
    if caixa is not None and py>=16:
        x=caixa*8; ret(a,x,2,x+15,13,14); ret(a,x+1,3,x+14,5,13); ret(a,x+1,9,x+14,9,13); borda(a,x,2,x+15,14,4)
    m=W//2
    for x in range(W):
        d=abs(x-m+.5)
        if estilo==0: t=0 if d<16 else 4 if d<m-16 else 8 if d<m-8 else 11
        elif estilo==1: t=1 if d<16 or d>m-8 else 7
        elif estilo==2: t=int(15-14.5*math.sqrt(max(0,1-(d/24)**2))) if d<20 else 8 if d>m-8 else 11
        else: t=int(d%16) if d%32<16 else 15-int(d%16); t=2+t//2
        ret(a,x,py+t,x,fy,A); ret(a,x,py+t,x,py+t+1,1); a[max(0,py+t-1),x]=4
    for x in(0,W-1): a[py+4:H,x]=np.where(a[py+4:H,x]>0,4,0)
    ret(a,0,fy,W-1,H-1,A); ret(a,W-5,fy+3,W-2,H-9,B)
    ret(a,0,fy-1,W-1,fy,1); ret(a,0,fy+1,W-1,fy+1,B); ret(a,0,fy+2,W-1,fy+2,4)
    if estilo==0:
        for x in range(m-32 if m>40 else m-24,m+(32 if m>40 else 24),8): ret(a,x+3,fy-7,x+4,fy-3,B)
        ret(a,m-8,py+4,m+7,py+5,B)
    elif estilo==1:
        for x in range(8,W-8,8):
            for k in range(3): ret(a,x+k,fy-3-k,x+7-k,fy-3-k,B)
        ret(a,m-8,py+4,m+7,py+5,B)
    elif estilo==2:
        for k in range(-3,4):
            for q in range(3,11): a[min(fy-3,int(fy-3-q*math.cos(k*.45))),int(m-.5+q*1.3*math.sin(k*.45))]=B
    else:
        for x in (m-32,m,m+32):
            if not 6<x<W-6: continue
            for k in range(4): ret(a,x-1-k,fy-10+k,x+k,fy-10+k,B); ret(a,x-4+k,fy-6+k,x+3-k,fy-6+k,B)
            ret(a,x-1,fy-7,x,fy-6,1)
    ret(a,1,H-7,W-2,H-2,3); ret(a,0,H-8,W-1,H-8,4); ret(a,0,H-1,W-1,H-1,4)
    for x in range(7,W-1,8): ret(a,x,H-7,x,H-2,2)
    for q in range(andares):
        y0=H-8-24*(q+1)
        if q: ret(a,1,y0+20,W-2,y0+21,1); ret(a,1,y0+22,W-2,y0+22,B)
        for c in janelas:
            if q==0 and pc is not None and abs(c*8-(pc*16+8))<24: continue
            janela8(a,c*8,y0,q>0)
    for x in(0,W-1): ret(a,x,fy,x,H-1,4)
    if pc is not None:
        px=pc*16+8; ret(a,px-10,H-28,px+9,H-2,1); ret(a,px-11,H-27,px-11,H-2,4); ret(a,px+10,H-27,px+10,H-2,4)
        ret(a,px-7,H-23,px+6,H-2,15); ret(a,px-7,H-23,px+6,H-20,6); ret(a,px-6,H-23,px-3,H-21,5); ret(a,px-1,H-19,px,H-2,4)
        ret(a,px-14,H-32,px+13,H-31,1); ret(a,px-14,H-30,px+13,H-29,B); ret(a,px-15,H-28,px+14,H-28,4)
        for u in(px-6,px+1): borda(a,u,H-17,u+4,H-11,12); borda(a,u,H-9,u+4,H-4,12)
        ret(a,px-7,H-1,px+6,H-1,4)
    return a
def cacto(a,x,y):
    for (x0,y0,x1,y1) in((6,0,9,19),(1,5,3,11),(1,11,6,13),(12,3,14,9),(9,9,14,11)): ret(a,x+x0,y+y0,x+x1,y+y1,9)
    ret(a,x+9,y+1,x+9,y+19,10); ret(a,x+14,y+3,x+14,y+10,10); ret(a,x+3,y+6,x+3,y+10,10)
    ret(a,x+7,y-2,x+8,y-1,12); ret(a,x+1,y+3,x+2,y+4,12); ret(a,x+13,y+1,x+14,y+2,12)
def sede():
    W,H=160,144; a=nova(W,H)
    for x0,x1 in((0,55),(104,159)):                          # alas com brises
        ret(a,x0,24,x1,127,1); ret(a,x0,24,x1,24,4); ret(a,x0,25,x1,28,2); ret(a,x0,29,x1,29,3)
        for y in range(40,104,16):
            for x in range(x0+8,x1-6,8): ret(a,x,y,x+7,y+9,6); ret(a,x+4,y,x+7,y+4,5); ret(a,x,y,x,y+9,1); ret(a,x+1,y,x+1,y+9,11)
            ret(a,x0,y+10,x1,y+11,2); ret(a,x0,y+12,x1,y+12,3)
        ret(a,x0,24,x0,103,4); ret(a,x1,24,x1,103,4)
    ret(a,48,2,111,106,1); ret(a,48,2,111,2,4); ret(a,48,2,48,106,4); ret(a,111,2,111,106,4); ret(a,49,3,110,6,2); ret(a,49,7,110,7,3)
    for y in range(40,104):                                  # torre de vidro
        for x in range(56,104):
            r=(x+2*y)%32; a[y,x]=5 if r<5 else 6 if r<20 else 14
    for y in range(40,104,16): ret(a,56,y,103,y,1); ret(a,56,y+1,103,y+1,11)
    for x in(56,72,88,103): ret(a,x,40,x,103,1)
    ret(a,64,11,95,36,2); borda(a,64,11,95,36,4); cacto(a,72,15)
    ret(a,0,104,159,108,1); ret(a,0,109,159,110,3); ret(a,0,104,159,104,4); ret(a,0,111,159,111,4); ret(a,0,112,159,127,11)
    for cx in list(range(8,56,16))+list(range(104,160,16)):  # colunas em curva
        for y in range(112,128):
            t=(y-112)/15; r=1.6+6*abs(t-.4)**1.2*1.6
            ret(a,max(0,int(cx-r)),y,min(159,int(cx+r-.01)),y,1)
    ret(a,48,112,111,143,1); borda(a,48,112,111,143,4); ret(a,49,113,110,116,9); ret(a,49,117,110,118,10)
    ret(a,64,120,95,143,11)
    for x0 in(64,80):
        ret(a,x0+1,122,x0+14,142,6)
        for y in range(122,143):
            for x in range(x0+1,x0+15):
                if 4<(x+y)%16<9: a[y,x]=5
        borda(a,x0,121,x0+15,143,1)
    for x in(54,102): ret(a,x,121,x+3,140,2); ret(a,x+3,121,x+3,140,3)
    ret(a,0,127,47,127,4); ret(a,112,127,159,127,4); ret(a,0,104,0,127,4); ret(a,159,104,159,127,4)
    return a
def coreto():
    a=nova(48,48)
    for y in range(4,20):
        r=2+(y-4)*1.35; x0,x1=int(23.5-r),int(24.5+r)
        for x in range(x0,x1+1): a[y,x]=7 if (x<24 and x%8<4) or (x>23 and (47-x)%8<4) else 8
        a[y,x0]=a[y,x1]=4
    ret(a,23,0,24,4,12); a[0,22:26]=12; ret(a,0,19,47,19,4); ret(a,0,20,47,22,1); ret(a,0,23,47,23,4)
    for x in range(0,48,4): ret(a,x+1,24,x+2,25,8)
    for x in(4,14,32,42): ret(a,x,24,x+1,38,1); a[24:39,x+(2 if x<24 else -1)]=3
    for r in((3,19),(28,44)): 
        ret(a,r[0],31,r[1],31,9)
        for x in range(r[0]+1,r[1]+1,3): ret(a,x,32,x,37,9)
    for y in range(38,47): k=max(0,y-43)*2; ret(a,1+k,y,46-k,y,2 if y<41 else 3); a[y,1+k]=a[y,46-k]=4
    ret(a,1,38,46,38,1); ret(a,8,47,39,47,4)
    for y in range(40,47,2): ret(a,19,y,28,y,1); ret(a,19,y+1,28,y+1,3)
    return a
def monolito():
    """a pedra que dá nome à cidade, com gravuras rupestres"""
    W,H=80,64; a=nova(W,H)
    top=lambda x: 60-57*max(0,1-abs((x-36)/37.5)**2.6)**.62+2.5*math.sin(x*.33)
    for x in range(W):
        for y in range(int(max(0,top(x))),H-1):
            l=(x-30)/40+(y-20)/60+.10*math.sin(x*.5+y*.22)
            a[y,x]=1 if l<-.45 else 2 if l<-.1 else 3 if l<.38 else 10 if l<.9 else 11
    cl=[1,2,3,10,11,4]
    for x0,dx in((20,.10),(31,-.04),(44,.12),(56,.2)):
        for y in range(8,60):
            x=int(x0+dx*y+1.4*math.sin(y*.3))
            if a[y,x] in cl[:5]: a[y,x]=cl[cl.index(a[y,x])+1]
    m=a>0
    for y in range(1,H):
        for x in range(W):
            if m[y,x] and (x==0 or x==W-1 or not m[y,x-1] or not m[y,x+1] or not m[y-1,x]): a[y,x]=4
    xs=np.where(a[H-2]>0)[0]; ret(a,xs.min(),H-1,xs.max(),H-1,4)
    for x,y in((26,44),(27,43),(28,42),(29,43),(30,44),(28,45),(28,46),(27,48),(29,48),(36,42),(37,41),(38,41),(39,42),(39,43),(38,44),(37,44),(36,43),(46,46),(47,45),(48,44),(49,45),(50,46),(48,46),(48,47),(48,48)): a[y,x]=9
    return a
def laje(px,py):
    """piso de lajes de granito 32x32, nas cores do calçamento original"""
    a=np.full((32,32),2,np.uint8)
    for y0,y1,cs in((0,10,(0,13,24)),(11,20,(6,19)),(21,31,(1,11,26))):
        ret(a,0,y1,31,y1,3)
        for c in cs: ret(a,c,y0,c,y1,3)
        ret(a,0,y0,31,y0,1); 
        for c in cs: a[y0,c]=3
    return a[py*16:py*16+16,px*16:px*16+16]
def paulista(px,py):
    """calçada geométrica preto e branco, em tons suaves"""
    a=np.full((16,16),2,np.uint8)
    for y in range(16):
        for x in range(16):
            u,v=x%16,y%16
            if (u<8)==(v<8): a[y,x]=3 if (u%8)+(v%8)<8 else 1
            else: a[y,x]=1 if (u%8)-(v%8)>=0 else 3
    return a
CASAS=[(12,31,15,(5,5,2,2,1,6,(2,8))),(6,9,25,(9,6,4,1,2,14,(3,6,12,15))),(10,28,24,(5,5,2,3,1,1,(2,8))),(6,24,30,(7,5,3,0,1,None,(2,4,10,12))),
 (10,7,34,(5,5,2,3,1,7,(2,8))),(12,3,43,(7,9,2,0,4,None,(2,5,9,12))),(6,24,42,(6,5,2,2,1,9,(2,8,10))),(10,31,39,(4,8,None,1,3,4,(2,6)))]
if __name__=='__main__':
    s=Cid('LAYOUT_RUSTBORO_CITY','gTileset_Rustboro','rustboro',list(range(128,160))+list(range(448,452)),(0x21f,0x22f),(6,7,10,12))
    s.pals={6:P6,10:P10,12:P12}
    p2=pal(G+'data/tilesets/primary/general/palettes/02.pal').copy()
    for i,c in {1:'f6bdff',2:'d57bee',3:'9c4abd',4:'52296a'}.items(): p2[i]=hx(c)
    s.pals[7]=['%02x%02x%02x'%tuple(int(v) for v in c) for c in p2]
    PAV,AV={736,737,738},{761,777,768,770,760,762,778,776}
    L={(i,j):s.fatia(laje(i,j),8) for i in(0,1) for j in(0,1)}; Z=s.fatia(paulista(0,0),8)
    EXTRA={(21,10),(20,21),(21,21),(20,22),(21,22),(20,40),(20,41),(20,47),(21,47),(16,48),(15,57),(16,57)}
    lj=lambda x,y:L[(x&1,y&1)]
    # limpa os prédios antigos e as sombras
    CX=[(7,7,16,14),(10,15,13,15),(31,15,35,19),(9,25,17,30),(28,24,32,28),(24,30,30,34),(7,34,11,38),(3,43,9,51),(24,42,29,46),(31,39,34,46),(27,38,29,40)]
    for x0,y0,x1,y1 in CX:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): s.v[y][x]=(lj(x,y)+[0]*4,0)
    for y in range(s.h):
        for x in range(s.w):
            if s.v[y][x]: continue
            i=int(s.g[y,x])&1023
            if i in AV or (x,y) in EXTRA: s.chao(x,y,Z); continue
            if i in(701,708): s.chao(x,y,lj(x,y)); continue
            if i==732: e,at=s.cel(x,y); s.v[y][x]=(lj(x,y)+e[4:],at); continue
    for x in(7,8,9,14,15,16): s.chao(x,7,s.ent(1)[:4])
    s.troca_chao(lambda x,y,k,v: lj(x,y)[k] if isinstance(v,int) and (v&1023) in PAV and v>>12 in(8,11) else None)
    D=lambda a,p,x,y,pt=(): s.poe(a,p,x,y,porta=pt)
    orig_at=lambda x,y:int(s.atr(int(s.orig[y,x])&1023))
    D(sede(),10,7,7)
    for p,x,y,c in CASAS: D(deco(*c),p,x,y)
    for x,y in((11,15),(12,15),(33,19),(13,30),(30,28),(27,34),(9,38),(5,51),(26,46)):
        e,_=s.v[y][x]; s.v[y][x]=(e,orig_at(x,y))
    D(coreto(),6,27,38)
    s.poe(monolito(),6,26,50,frente=1,solido=True)
    # ipês-roxos no lugar de algumas árvores (fora da faixa que a Rota 115 enxerga)
    for x,y in((4,26),(4,30),(2,34),(4,32),(26,26),(38,15),(38,23),(38,31),(38,39),(38,47),(0,42),(0,50),(2,36),(33,52),(36,54),(6,56),(22,56),(28,56),(2,56)):
        for X in(x,x+1):
            for Y,ks in((y-1,range(4,8)),(y,range(8)),(y+1,range(4))):
                if not(0<=X<s.w and 9<=Y<s.h): continue
                e,at=s.cel(X,Y); n=[(v&0xfff|7<<12) if isinstance(v,int) and k in ks and v>>12==2 and (v&1023) not in(2,3) and v&1023 else v for k,v in enumerate(e)]
                if n!=e: s.v[Y][X]=(n,at)
    s.grava()
