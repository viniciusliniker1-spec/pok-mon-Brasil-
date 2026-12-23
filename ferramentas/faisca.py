# faisca.py: Nova Faísca, metrópole que não apaga a luz: asfalto, fliperama de neon, muros e empena grafitados, casa de laje com caixa-d'água,
# postes com fiação embolada, Kombi de pastel e orelhão. A cidade (nova_faisca), as rotas 117 e 118 (faisca_rotas) e a 110 (faisca_sul) ganham cenários próprios,
# copiados do Mauville original; a rota 111 e o Brejo Verde continuam no antigo, que recebe só as peças do norte da cidade.
from cid import *
import shutil,os
P10=['182952','ffffff','dedeD5'.lower(),'acaca4','292939','5a5a6a','7b7b8b','ffd531','f68331','e6416a','8b4ac5','318bde','6aeef6','4abd5a','1f7b52','a4523a']
P12=['182952','ffffff','ff9cd5','ee319c','20183a','39296a','5a41a4','8b73de','5af6ff','2094c5','ffe652','ff8b31','73ff83','bdbdcd','737394','b4623a']
P11=['182952','ffffff','dedede','b4b4bd','292939','5a5a6a','83838b','f6d5a4','d58b52','ac5a39','73392a','3173c5','7bc5f6','ffd531','4aa452','d53941']
LETRA={'F':'11111 10000 11110 10000 10000 10000 10000','L':'10000 10000 10000 10000 10000 10000 11111','I':'111 010 010 010 010 010 111','P':'11110 10001 10001 11110 10000 10000 10000','E':'11111 10000 10000 11110 10000 10000 11111','R':'11110 10001 10001 11110 10100 10010 10001',
'B':'11110 10001 10001 11110 10001 10001 11110','C':'01111 10000 10000 10000 10000 10000 01111','S':'01111 10000 10000 01110 00001 00001 11110','A':'01110 10001 10001 11111 10001 10001 10001','T':'11111 00100 00100 00100 00100 00100 00100','O':'01110 10001 10001 10001 10001 10001 01110','Z':'11111 00001 00010 00100 01000 10000 11111','M':'10001 11011 10101 10101 10001 10001 10001','G':'01111 10000 10000 10011 10001 10001 01111','K':'10001 10010 10100 11000 10100 10010 10001'}
def texto(a,x,y,t,c,somb=None,z=1):
    for ch in t:
        r=LETRA[ch].split()
        for j,l in enumerate(r):
            for i,b in enumerate(l):
                if b=='1':
                    if somb is not None: ret(a,x+i*z+1,y+j*z+1,x+i*z+z,y+j*z+z,somb)
        for j,l in enumerate(r):
            for i,b in enumerate(l):
                if b=='1': ret(a,x+i*z,y+j*z,x+i*z+z-1,y+j*z+z-1,c)
        x+=(len(r[0])+1)*z
def fliper():
    """fliperama Nova Faísca: caixa escura com neon, capivara de pixel e vitrine de máquinas. porta (3,3)"""
    a=nova(112,64); ret(a,0,6,111,63,5); ret(a,0,6,111,7,14); borda(a,0,6,111,63,4)
    for x in range(8,112,16): ret(a,x,8,x,35,4)
    borda(a,2,9,109,37,3); borda(a,3,10,108,36,2)                             # tubo rosa
    texto(a,9,15,'FLIPER',8,9,2)
    cap=['....XXX.....','...XXXXXXXXX','.XXXoXXXXXXX','.XXXXXXXXXXX','.XXXXXXXXXXX','...XXXXXXXXX','....XX...XX.','....XX...XX.']   # capivara de pixel
    for j,l in enumerate(cap):
        for i,b in enumerate(l):
            if b!='.': ret(a,79+i*2,14+j*2,80+i*2,15+j*2,11 if b=='X' else 4)
    ret(a,76,31,104,31,12); [ret(a,x,33,x+1,34,10) for x in range(76,105,5)]
    ret(a,0,0,111,5,0)
    for x,h in((12,6),(92,4)): ret(a,x,6-h,x+7,6,14); borda(a,x,6-h,x+7,6,4)
    ret(a,0,39,111,41,3); ret(a,0,42,111,42,4)                                # marquise com lâmpadas
    for x in range(1,111,4): ret(a,x,40,x+1,41,10)
    ret(a,1,43,110,62,4)
    for k,x in enumerate((5,19,33,66,80,94)):                                 # máquinas acesas
        c=(9,3,12,10,8,11)[k]; ret(a,x,44,x+10,61,6); ret(a,x,44,x+10,46,c); ret(a,x+2,48,x+8,53,c); ret(a,x+3,49,x+5,50,1); ret(a,x+1,55,x+9,56,13); a[55,x+3]=3; a[55,x+7]=10; borda(a,x,43,x+10,61,5)
    ret(a,47,43,64,63,7); ret(a,49,45,62,63,4); ret(a,49,44,62,44,8); ret(a,51,49,60,63,5); ret(a,54,51,57,63,6)
    ret(a,0,62,111,63,14); ret(a,49,62,62,63,4); return a
def roda(a,cx,cy,r,c,c2,raios=8):
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            d=math.hypot(x-cx,y-cy)
            if d<=r+.4: 
                if d>r-1.6: a[y,x]=c
                elif d>r-2.8: a[y,x]=c2
    for k in range(raios):
        t=math.pi*k/raios
        for u in np.arange(-r+2,r-1,.4): a[int(round(cy+u*math.sin(t))),int(round(cx+u*math.cos(t)))]=c2
    ret(a,int(cx)-1,int(cy)-1,int(cx)+1,int(cy)+1,c)
def bici():
    """oficina do Zé Magrela: bicicleta gigante na fachada laranja. porta (1,3)"""
    a=nova(80,64); ret(a,0,2,79,63,8); ret(a,74,2,79,63,15); borda(a,0,2,79,63,4); ret(a,1,3,78,5,1); ret(a,1,6,78,6,4); ret(a,1,58,78,62,5)
    roda(a,19,24,12,4,1); roda(a,59,24,12,4,1)
    def lin(x0,y0,x1,y1,c):
        for k in range(61):
            x=round(x0+(x1-x0)*k/60); y=round(y0+(y1-y0)*k/60); ret(a,x,y,x+1,y+1,c)
    for p in((19,24,30,12),(30,12,52,12),(30,12,38,25),(38,25,52,12),(19,24,38,25),(52,9,59,24)): lin(*p,11)
    ret(a,26,9,34,10,4); ret(a,48,7,55,8,4); a[8,48]=4; ret(a,37,24,40,27,4)
    ret(a,1,38,78,39,4)
    for x in range(0,80,8): ret(a,x,40,x+7,43,9 if x//8%2 else 1); ret(a,x+1,44,x+6,44,9 if x//8%2 else 2)
    ret(a,0,40,0,44,4); ret(a,79,40,79,44,4)
    ret(a,17,46,30,63,4); ret(a,18,47,29,63,11); ret(a,19,48,28,54,12); ret(a,20,49,23,51,1); ret(a,27,57,28,58,7)
    ret(a,36,46,73,59,4); ret(a,37,47,72,58,12); ret(a,37,47,72,49,1)          # vitrine
    roda(a,45,54,4,4,3,2); roda(a,56,54,4,4,3,2);
    ret(a,63,49,69,56,7); borda(a,62,48,70,57,4); ret(a,65,51,67,54,9)
    return a
def tijolo(a,x0,y0,x1,y1,A,B):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): a[y,x]=B if (y-y0)%4==3 or (x+(4 if (y-y0)//4%2 else 0))%8==7 else A
def laje():
    """casa de laje em tijolo aparente, com caixa-d'água azul, antena e varal. porta (1,3)"""
    a=nova(64,64); tijolo(a,0,28,63,62,8,9); ret(a,58,28,62,62,9); borda(a,0,28,63,63,4)
    ret(a,0,24,63,27,3); ret(a,0,24,63,24,2); ret(a,0,28,63,28,4); borda(a,0,23,63,28,4); ret(a,1,24,62,24,1)
    for x in(3,59): ret(a,x,16,x+1,23,6); ret(a,x,12,x,16,10); ret(a,x+2,13,x+2,16,10)    # vergalhões à espera do próximo andar
    ret(a,38,6,55,22,11); ret(a,40,3,53,5,12); borda(a,38,6,55,23,4); ret(a,39,7,41,21,12); ret(a,40,2,53,2,4); ret(a,39,3,39,5,4); ret(a,54,3,54,5,4); ret(a,39,12,54,12,4)   # caixa-d'água
    ret(a,5,14,33,14,4); ret(a,5,14,5,23,6); ret(a,33,10,33,23,6)              # varal
    for x,c in((8,15),(15,13),(22,1),(27,14)): ret(a,x,15,x+4,20,c); ret(a,x,15,x+4,15,2); a[20,x]=4
    ret(a,30,10,36,10,4); ret(a,29,7,37,7,4); ret(a,33,4,33,10,4)
    ret(a,17,38,30,62,4); ret(a,18,39,29,62,14); ret(a,20,41,27,48,12); ret(a,21,42,22,47,1); ret(a,20,44,27,44,4); ret(a,27,53,28,54,13)
    for x in(38,): ret(a,x,38,x+17,50,4); ret(a,x+1,39,x+16,49,12); [ret(a,q,39,q,49,1) for q in range(x+3,x+16,3)]; ret(a,x-1,51,x+18,52,3)
    ret(a,6,38,11,49,4); ret(a,7,39,10,48,12); ret(a,8,39,8,48,1)
    ret(a,40,54,52,58,15); ret(a,42,53,43,53,14); ret(a,47,52,48,53,14); ret(a,50,53,50,53,14)      # vasos
    ret(a,1,60,62,62,6); ret(a,18,60,29,62,14); return a
def grafite(a,x0,y0,x1,y1):
    """arara enorme pintada na empena"""
    W,H=x1-x0+1,y1-y0+1
    for y in range(H):
        for x in range(W):
            v=x/W+math.sin(y/9)*.12; w=y/H
            c=(10,11,12,11)[int((w*3+v*2))%4]
            a[y0+y,x0+x]=c
    def el(cx,cy,rx,ry,c,rot=0):
        for y in range(H):
            for x in range(W):
                dx,dy=x-cx,y-cy; u=dx*math.cos(rot)+dy*math.sin(rot); v=-dx*math.sin(rot)+dy*math.cos(rot)
                if (u/rx)**2+(v/ry)**2<=1: a[y0+y,x0+x]=c
    for c,g in((4,1.6),(9,0)):                                                # corpo, cabeça e asas
        el(30,38,10+g,22+g,c,.35); el(24,17,11+g,10+g,c)
    el(38,42,6.6,18,4,.45); el(38,42,5,16,7,.45); el(41,49,4.5,13,11,.45); el(43,54,3,9,14,.45)
    el(21,17,6,5.5,1); el(22,16,2.4,2.4,4); el(21.4,15.4,.8,.8,1)
    el(10,20,6.5,7.5,4,.4); el(10.5,19.5,5,6,2,.4); el(9,25,3,3,4)
    for k in range(3): el(46+k*3,63-k*3,2.2,12,(9,7,11)[k],.5)
    el(9,58,8,6,14,.5); el(18,64,9,5,13,-.3); el(52,10,5,5,7); el(52,10,2.5,2.5,8)
def empena():
    """prédio com a lateral toda grafitada"""
    a=nova(64,80); ret(a,0,4,63,79,2); grafite(a,3,11,60,74); borda(a,2,10,61,75,4); ret(a,0,4,63,8,3); ret(a,0,4,63,4,1); borda(a,0,3,63,79,4); ret(a,1,76,62,78,6)
    ret(a,44,0,55,3,6); borda(a,44,0,55,4,4); ret(a,8,0,8,3,4); ret(a,5,1,11,1,4); return a
def sobrado_neon():
    """predinho comercial com porta de aço e letreiro. porta (1,3)"""
    a=nova(80,64); ret(a,0,4,79,63,2); ret(a,74,4,78,62,3); borda(a,0,4,79,63,4); ret(a,1,5,78,7,1); ret(a,1,8,78,8,3)
    for x in(6,28,50):
        ret(a,x,12,x+15,25,4); ret(a,x+1,13,x+14,24,11); ret(a,x+1,13,x+14,15,12); ret(a,x+7,13,x+8,24,1); ret(a,x,26,x+15,27,3)
    ret(a,68,14,73,20,1); borda(a,67,13,74,21,4); a[17,69:73]=3; a[19,69:73]=3                   # ar-condicionado
    ret(a,1,30,78,38,10); ret(a,1,29,78,29,4); ret(a,1,39,78,39,4); texto(a,8,31,'SO',1); texto(a,24,31,'CAFE',7); ret(a,16,30,18,30,1); ret(a,44,30,46,30,7); texto(a,52,31,'BOM',1)
    ret(a,17,42,30,63,4); ret(a,18,43,29,63,15); ret(a,20,45,27,52,12); ret(a,21,46,22,51,1); ret(a,27,56,28,57,7)
    ret(a,36,42,71,61,4)                                                    # porta de aço com pichação
    for y in range(43,61): ret(a,37,y,70,y,3 if y%3 else 6)
    for k in range(29):
        y=int(52+4*math.sin(k*.75)); ret(a,39+k,y,40+k,y+1,9); 
        if k%7==3: ret(a,39+k,y-3,39+k,y+4,11)
    ret(a,6,42,12,55,4); ret(a,7,43,11,54,7); ret(a,8,45,10,48,9); ret(a,1,61,16,62,6); ret(a,31,61,78,62,6); return a
def muro(kx):
    """muro baixo grafitado, padrão de 4 células"""
    a=nova(64,16); ret(a,0,0,63,3,2); ret(a,0,0,63,0,1); ret(a,0,4,63,4,4); ret(a,0,5,63,14,3); ret(a,0,15,63,15,4)
    for x in range(64):
        y=10+int(2.6*math.sin(x/64*math.pi*4)); ret(a,x,max(5,y-3),x,min(14,y+3),(10,11,9,13)[(x//16)%4])
        a[min(14,y),x]=1 if x%3 else 7
    for x,c in((6,7),(23,12),(38,7),(55,1)): ret(a,x,6,x+3,9,c); ret(a,x+1,5,x+2,10,c); a[7,x+1]=4
    return a[:,kx%4*16:kx%4*16+16]
def kombi():
    """Kombi de pastel, com toldo e cardápio"""
    a=nova(48,48)
    ret(a,3,18,44,30,1); ret(a,3,31,44,41,11); ret(a,2,30,45,30,4); ret(a,5,16,42,17,2); borda(a,2,17,45,41,4); ret(a,4,15,43,15,4)
    ret(a,35,20,43,28,4); ret(a,36,21,42,27,12); ret(a,37,21,38,27,1)
    ret(a,6,19,31,29,4); ret(a,7,20,30,28,10); ret(a,9,23,13,28,7); ret(a,17,22,20,26,8); ret(a,24,24,28,28,13)        # balcão aberto
    for k,x in enumerate(range(4,34,4)): ret(a,x,11,x+3,17,15 if k%2 else 1); ret(a,x+1,18,x+2,18,15 if k%2 else 1)
    ret(a,3,10,34,10,4); ret(a,3,11,3,17,4); ret(a,34,11,34,17,4)
    texto(a,6,32,'PASTEL',13); ret(a,40,33,43,35,13)
    for x in(8,34): ret(a,x,40,x+7,47,4); ret(a,x+2,42,x+5,45,3)
    ret(a,2,40,7,42,2); ret(a,42,40,46,42,2); return a
def orelhao():
    a=nova(16,32); ret(a,7,14,8,30,6); ret(a,4,30,11,31,4)
    for y in range(1,18):
        for x in range(16):
            d=math.hypot((x-7.5)/7.6,(y-9)/8.2)
            if d<=1: a[y,x]=4 if d>.88 else 13 if d>.55 or y<6 else 4
    ret(a,5,8,10,15,11); ret(a,6,9,9,11,12); ret(a,6,13,9,13,1); ret(a,3,4,5,5,1); return a
def poste():
    """poste de concreto com transformador e gato de energia"""
    a=nova(16,48); ret(a,7,0,9,46,3); ret(a,7,0,7,46,1); ret(a,9,0,9,46,6); ret(a,1,5,14,6,10); ret(a,1,4,14,4,4); ret(a,3,12,13,13,10)
    for x in(2,8,13): ret(a,x,2,x+1,4,15)
    ret(a,10,16,15,25,6); borda(a,10,15,15,26,4); ret(a,11,17,11,24,2)
    for k in range(40): 
        t=k*.8; x,y=8+int(4.5*math.cos(t)*(1-k/60)),11+int(3.5*math.sin(t*1.3)); a[y,x]=4
    ret(a,6,46,10,47,4); ret(a,6,34,10,38,13); ret(a,6,35,10,35,4); return a
if __name__=='__main__':
    N='nova_faisca'; src=G+'data/tilesets/secondary/mauville/'; dst=G+f'data/tilesets/secondary/{N}/'
    s=Cid('LAYOUT_MAUVILLE_CITY','gTileset_Mauville','mauville',[],(),(10,11,12)); s.pals={10:P10,11:P11,12:P12}
    def m0(n,f='blockdata_filepath'): l=LY['LAYOUT_'+n]; m=np.frombuffer(g0(l[f]),'<u2')&1023; return m.reshape(l['height'],l['width']) if f[1]=='l' else m
    S=lambda *q:set(int(x) for z in q for x in np.ravel(z) if x>=512); bd=lambda n:m0(n,'border_filepath')
    # quatro cenários: o da cidade; o das rotas 117 e 118; o da 110; e o antigo (111 e Brejo Verde). Cada um guarda a faixa que enxerga dos vizinhos
    FC=S(m0('ROUTE110')[:9],m0('ROUTE117')[:,-9:],m0('ROUTE118')[:,:9],m0('ROUTE111')[-9:],bd('MAUVILLE_CITY'))
    FA=S(*[m0(r) for r in('ROUTE117','ROUTE118')],*[bd(r) for r in('ROUTE117','ROUTE118')],m0('VERDANTURF_TOWN')[:,-9:])
    FD=S(m0('ROUTE110'),bd('ROUTE110'))|{0x289}
    FB=S(*[m0(r) for r in('ROUTE111','ROUTE111_NO_MIRAGE_TOWER','VERDANTURF_TOWN')],*[bd(r) for r in('ROUTE111','ROUTE111_NO_MIRAGE_TOWER','VERDANTURF_TOWN')],m0('ROUTE117')[:,:9])
    FB|=set(range(0x3d8,0x3f3))|{0x259,0x251,0x3a1,0x3d4}                    # portas e Torre da Miragem, trocadas pelo código do jogo
    VA=lambda x,y:x<8 or x>31
    VD=lambda x,y:y>13
    VB=lambda x,y:y<6
    o=s.orig&1023; RUA={94,256,257,258,264,266,272,273,274}; CERCA={627,640,642,648,650,656,657,658,689,690,698,303,304} ; H,W=o.shape
    CERCA-={304,303}
    cas=[(5,10,7,4),(34,2,5,4),(18,11,4,4),(31,11,5,4),(36,11,4,5)]; dentro=np.zeros((H,W),bool)
    for x,y,w,h in cas: dentro[y:y+h,x:x+w]=True
    rua=np.isin(o,list(RUA))&~dentro; entr=np.zeros((H,W),bool)
    for xs in((7,8,9),(22,23),(35,36)): entr[6:8,list(xs)]=True
    rua&=~entr; REL=s.ent(1)[:4]
    sol=(s.orig>>10&3)>0; calc=(np.isin(o,[1])&~sol&~dentro)
    viz=np.zeros((H,W),bool)
    for y in range(H):
        for x in range(W):
            viz[y,x]=rua[max(0,y-1):y+2,max(0,x-1):x+2].any()
    calc=(calc&viz)|entr; calc[14,[8]]=True
    # tela do chão
    T=np.zeros((H*16,W*16),np.uint8); R=np.random.RandomState(5); tex=np.where(R.rand(16,16)<.07,6,5).astype(np.uint8)
    for y in range(H):
        for x in range(W):
            b=T[y*16:y*16+16,x*16:x*16+16]
            if rua[y,x]: b[:]=tex
            elif calc[y,x]:
                b[:]=2; b[7::8]=3; b[:,7::8]=3
                f=lambda j,i:not(0<=j<H and 0<=i<W) or rua[j,i]
                if 0<=y-1 and rua[y-1,x]: b[0:2]=1; b[2]=3
                if y+1<H and rua[y+1,x]: b[14:16]=1; b[13]=3
                if x and rua[y,x-1]: b[:,0:2]=1; b[:,2]=3
                if x+1<W and rua[y,x+1]: b[:,14:16]=1; b[:,13]=3
    # faixas: amarela tracejada no meio e faixas de pedestre
    def hor(y,x0,x1):
        for x in range(x0*16,x1*16+16):
            if x%16<10: T[y*16-1:y*16+1,x]=7
    def ver(x,y0,y1):
        for y in range(y0*16,y1*16+16):
            if y%16<10: T[y,x-1:x+1]=7
    hor(9,0,13); hor(9,19,39); ver(16*16+8,0,6); ver(16*16+8,17,19); hor(16,18,33); ver(13*16,11,16); ver(29*16,10,14)
    def zebra(x0,y0,x1,y1,v):
        for y in range(y0*16,y1*16+16):
            for x in range(x0*16,x1*16+16):
                if rua[y//16,x//16]: T[y,x]=1 if ((y if v else x)%8)<4 else 5
    zebra(14,8,14,9,True); zebra(18,8,18,9,True); zebra(15,7,17,7,False); zebra(22,8,22,9,True)
    for y in range(H):
        for x in range(W):
            if rua[y,x] or calc[y,x]:
                b=T[y*16:y*16+16,x*16:x*16+16]; s.v[y][x]=(s.fatia(b,10)+[0]*4,0)
    # muros no lugar das cercas de tora
    cer=np.isin(o,list(CERCA))&~dentro; hz=np.zeros((H,W),bool)
    for y in range(H):
        for x in range(W):
            if cer[y,x]: hz[y,x]=(x and cer[y,x-1]) or (x+1<W and cer[y,x+1])
    for y in range(H):
        for x in range(W):
            if not cer[y,x]: continue
            a=nova(16,16); up=y and cer[y-1,x]; dn=y+1<H and cer[y+1,x]; l=x and cer[y,x-1]; r_=x+1<W and cer[y,x+1]
            def pilar(y0,y1): ret(a,4,y0,11,y1,2); ret(a,4,y0,4,y1,4); ret(a,11,y0,11,y1,4); ret(a,5,y0,5,y1,1); ret(a,10,y0,10,y1,3)
            if l or r_:
                m=muro(x); x0=0 if l else 4; x1=15 if r_ else 11; a[:,x0:x1+1]=m[:,x0:x1+1]
                if not l: a[:,4]=4
                if not r_: a[:,11]=4
                if up: pilar(0,3)
                if dn: pilar(4,15)
            else:
                pilar(0,15)
                if not up: ret(a,4,0,11,0,4)
                if not dn: ret(a,4,9,11,9,4); ret(a,5,10,10,14,3); ret(a,4,15,11,15,4); ret(a,4,9,4,15,4); ret(a,11,9,11,15,4)
            s.v[y][x]=(REL+s.fatia(a,10),0x1000)
    for x,y,w,h in cas:
        for j in range(y,y+h):
            for i in range(x,x+w): s.v[j][i]=(REL+[0]*4,0)
    s.poe(fliper(),12,5,10); s.poe(bici(),10,34,2); s.poe(laje(),11,18,11); s.poe(sobrado_neon(),10,31,11); s.poe(empena(),10,36,11)
    for x,y in((8,13),(35,5),(19,14),(32,14)): e,_=s.v[y][x]; s.v[y][x]=(e,0x1069 if (x,y)!=(8,13) else s.atr(int(o[y,x])))
    v=nova(16,16); ret(v,4,7,11,14,14); borda(v,4,7,11,15,4); ret(v,5,8,5,13,13); ret(v,3,5,12,7,14); borda(v,3,4,12,7,4)          # vasos de coqueirinho ao lado da entrada
    for t in range(9):
        for d in(-1,1): v[4-min(4,t//2)+ (t//3),8+d*min(6,t)-(d>0)]=12
    ret(v,6,0,9,4,12)
    for x in(7,9): s.poe(v,12,x,14)
    def solta(a,p,x,y,solidos):
        for j in range(a.shape[0]//16):
            for i in range(a.shape[1]//16):
                b=a[j*16:j*16+16,i*16:i*16+16]
                if not b.any(): continue
                X,Y=x+i,y+j; e,at=s.cel(X,Y); so=(i,j) in solidos; s.v[Y][X]=(list(e[:4])+s.fatia(b,p),0x1000 if so else 0)
                if so: s.g[Y,X]=s.g[Y,X]&0x3ff|0x3400
    solta(kombi(),11,1,10,[(i,2) for i in range(3)]+[(i,1) for i in range(3)]); solta(orelhao(),11,27,6,[(0,1)])
    # postes e fiação por cima da avenida
    PX=(4,14,20,26,32,38); F=np.zeros((48,W*16),np.uint8)
    for a_,b_ in zip((-2,)+PX,PX+(44,)):
        X0,X1=a_*16+8,b_*16+8
        for k,(y0,fl) in enumerate(((3,5),(5,8),(13,5))):
            for X in range(max(0,X0),min(W*16,X1)):
                t=(X-X0)/(X1-X0); F[int(y0+fl*4*t*(1-t)),X]=4
    p=poste()
    for x in PX: q=F[:,x*16:x*16+16]; q[:]=np.where(p>0,p,q)
    for y in(8,9,10):
        for x in range(W):
            b=F[(y-8)*16:(y-8)*16+16,x*16:x*16+16]
            if not b.any(): continue
            e,at=s.cel(x,y); so=y==10
            if any(e[4:]): print('poste sobre objeto',x,y); continue
            s.v[y][x]=(list(e[:4])+s.fatia(b,11),0x1000 if so else 0)
            if so: s.g[y,x]=s.g[y,x]&0x3ff|0x3400
    R_='faisca_rotas'; S_='faisca_sul'; dr=G+f'data/tilesets/secondary/{R_}/'
    for d in(dst,dr,G+f'data/tilesets/secondary/{S_}/'):
        os.makedirs(d+'palettes',exist_ok=True)
        for i in range(16): shutil.copyfile(src+f'palettes/{i:02d}.pal',d+f'palettes/{i:02d}.pal')   # já com as cores tropicais
    s.fixos=FC; C=s.grava(saida=N,restr=[(VA,FA),(VD,FD),(VB,FB)]); g1=s.g
    # nos outros cenários só entram as peças novas da faixa visível; o resto do mapa não conta
    s.anim|=set(range(96,160))                                              # flores animadas das rotas
    for fx,f,d in((FA,VA,R_),(FD,VD,S_),(FB,VB,None)):
        s.fixos=fx|{int(o[y,x]) for y in range(H) for x in range(W) if f(x,y) and s.v[y][x] is None and o[y,x]>=512}
        s.g=np.where(np.array([[f(x,y) for x in range(W)] for y in range(H)]),s.orig,1); us={v[3] for y in range(H) for x in range(W) if f(x,y) and s.v[y][x] for v in s.v[y][x][0] if not isinstance(v,int)}
        p_=s.pals; s.pals={k:v for k,v in p_.items() if k in us}; s.grava(saida=d,forca=C,filtro=f,mapa=False); s.pals=p_
