# ilha.py: Ilha da Jangada, vila de pescadores: coqueiral, palhoça, casa com teto de barco virado, falésias coloridas, rede e jangada na areia
from cid import *
import cen_br
from porto import jangada
P6=['182952','fff6d5','f6d583','d5a44a','a46a31','734a29','31292a','a4de5a','52a441','1f6239','ffffff','e6523a','318bc5','83cdee','ffd54a','bdb49c']
P7=['182952','fff6d5','f6d583','d5a44a','a46a31','734a29','31292a','ff9c8b','de5a5a','9c3142','ffffff','ffc531','2f9c94','83e6d5','ee8b31','bdb49c']
def palha(a,x0,y0,x1,y1,ins,curva=1.6,seed=3):
    """teto de palha: mais estreito em cima, franja irregular embaixo"""
    R=np.random.RandomState(seed); H=y1-y0; W=x1-x0+1; fr=R.randint(0,4,W); per=R.randint(0,3,16)
    for y in range(y0,y1+1):
        t=(y-y0)/H; k=int(ins*(1-t)**curva)
        for x in range(x0+k,x1-k+1):
            if y>y1-fr[(x-x0)%8] : continue
            q=(y-y0+per[(x//2)%8])%9; c=2 if q<3 else 3 if q<7 else 4
            if (x+y//3)%5==0: c={2:3,3:4,4:5}[c]
            if x-x0-k<2 or x1-k-x<2: c=5
            a[y,x]=c
        for x in(x0+k,x1-k): a[y,x]=6
    for y in range(y0+9,y1-3,9):                                            # camadas de palha
        k=int(ins*(1-(y-y0)/H)**curva)
        for x in range(x0+k+1,x1-k):
            a[y+(x%4)//2,x]=5 if x%4<3 else 4
    k=int(ins); ret(a,x0+k,y0,x1-k,y0,6); ret(a,x0+k+1,y0+1,x1-k-1,y0+2,1); ret(a,x0+k+1,y0+3,x1-k-1,y0+3,5)
    for x in range(x0,x1+1):
        y=y1-fr[(x-x0)%8]; 
        if a[y,x]: a[y,x]=5
def folha_porta(a,x0,y0,y1,A,B):
    ret(a,x0-1,y0-1,x0+12,y1,6); ret(a,x0,y0,x0+11,y1,A); ret(a,x0+5,y0,x0+6,y1,B)
    for y in(y0+2,(y0+y1)//2+2): borda(a,x0+1,y,x0+4,y+6,B); borda(a,x0+7,y,x0+10,y+6,B)
    a[(y0+y1)//2+1,x0+8]=14
def jan(a,x0,y0,w,h,A,B):
    ret(a,x0-1,y0-1,x0+w,y0+h,6); ret(a,x0,y0,x0+w-1,y0+h-1,A); ret(a,x0+4,y0,x0+w-5,y0+h-1,5); ret(a,x0+4,y0,x0+w-5,y0+2,6); ret(a,x0+3,y0,x0+3,y0+h-1,B); ret(a,x0+w-4,y0,x0+w-4,y0+h-1,B); ret(a,x0-2,y0+h+1,x0+w+1,y0+h+1,10)
def barracao():
    """palhoça grande do povo, aberta na frente, com bandeirinhas e lampiões. porta na coluna 2"""
    a=nova(80,64); ret(a,6,34,73,63,4)
    for y in range(34,63):
        for x in range(6,74): a[y,x]=5 if x%6==0 else 3 if (x%6)in(1,2) else 4
    ret(a,6,52,73,62,12); ret(a,6,51,73,51,10); ret(a,6,57,73,57,13)         # mureta azul
    for x0 in(9,55): ret(a,x0,41,x0+15,50,6); ret(a,x0+1,46,x0+14,50,5); ret(a,x0+3,44,x0+6,50,14); ret(a,x0+9,43,x0+12,50,11)
    for x in(6,28,50,72): ret(a,x-1,36,x+2,63,5); ret(a,x,36,x,63,3); ret(a,x+2,36,x+2,63,6)
    folha_porta(a,34,41,62,14,3); ret(a,31,36,49,39,10); ret(a,32,37,48,38,11)
    palha(a,0,2,79,38,20)
    for k,x in enumerate(range(3,77,6)):                                     # bandeirinhas
        c=(11,12,14,8)[k%4]; y=39+int(2*math.sin(k*1.1)+1)
        if 30<x<50: continue
        ret(a,x,y,x+3,y+4,c); a[y+4,x+1:x+3]=0 if a[y+4,x]==0 else 6
    for x in(23,54): ret(a,x,38,x,41,6); ret(a,x-1,42,x+1,45,14); a[42,x]=1
    ret(a,6,63,73,63,6); return a
def casa_peixe():
    """casa caiada de pescador com teto de palha, peixe pintado e rede secando. porta na coluna 1"""
    a=nova(64,64); ret(a,4,30,59,63,10); ret(a,55,30,59,63,15); ret(a,4,55,59,62,12); ret(a,4,54,59,54,6); ret(a,4,30,4,63,6); ret(a,59,30,59,63,6)
    folha_porta(a,18,40,62,12,13); ret(a,17,37,30,38,11)
    jan(a,37,39,14,10,11,14)
    for k in range(12):                                                     # peixe pintado na barra
        h=int(2.6*math.sin((k+.6)/12*math.pi)+.6); ret(a,38+k,58-h,38+k,58+h,14)
    for h in range(4): ret(a,50+h,58-h,50+h,58+h,14)
    a[57,40]=6
    ret(a,7,38,13,53,0); 
    for y in range(38,54):
        for x in range(6,15): a[y,x]=5 if (x+y)%4==0 or (x-y)%4==0 else 10   # rede de pesca
    ret(a,6,37,14,37,5); [ret(a,x,52,x+1,53,11) for x in(6,10,13)]
    palha(a,0,4,63,36,13,seed=8); ret(a,4,63,59,63,6); return a
def casa_barco():
    """casa rosa com um barco virado fazendo de teto. porta na coluna 1"""
    a=nova(64,64); ret(a,6,32,57,63,7); ret(a,53,32,57,63,8); ret(a,6,57,57,62,15); ret(a,6,32,6,63,6); ret(a,57,32,57,63,6)
    for y in range(6,33):                                                   # casco virado
        t=(y-6)/26; r=int(31.5*math.sqrt(1-(1-t)**2.2)) if t>0 else 6; r=max(r,8); x0,x1=32-r,31+r
        c=[10,10,12,12,12,12,11,11,10][min(8,int(t*9))]
        for x in range(x0,x1+1): a[y,x]=c
        if y%5==0: ret(a,x0,y,x1,y,{10:15,12:13,11:14}[c])
        a[y,x0]=a[y,x1]=6; a[y,x1-1]=a[y,x1-2]=9 if c==11 else 6 if c==12 else 15
    ret(a,24,5,39,5,6); ret(a,28,2,35,5,5); ret(a,28,1,35,1,6); ret(a,29,2,29,5,3)       # quilha
    ret(a,0,30,63,32,5); ret(a,0,30,63,30,3); ret(a,0,33,63,33,6); ret(a,0,30,0,33,6); ret(a,63,30,63,33,6)
    folha_porta(a,18,41,62,12,13); ret(a,17,38,30,39,10)
    ret(a,36,40,49,53,6)                                                    # escotilha redonda
    for y in range(38,54):
        for x in range(35,52):
            d=math.hypot(x-43,y-46); 
            if d<8.4: a[y,x]=6 if d>7.4 else 11 if d>5.4 else 6 if d>4.6 else 13 if x+y<88 else 12
            elif 36<=x<=49 and 40<=y<=53: a[y,x]=7
    ret(a,43,42,43,50,10); ret(a,39,46,47,46,10)
    ret(a,9,42,13,56,5); ret(a,10,40,12,57,3); ret(a,11,36,11,62,5)             # remo encostado
    ret(a,6,63,57,63,6); return a
def coq():
    m=np.array([0,1,7,8,9,3,5,6,0,0,0,0,0,0,0,0],np.uint8); a=m[cen_br.coqueiro()]; a[46:48]=0; return a
def rede():
    """dois coqueiros com uma rede listrada no meio"""
    a=nova(64,48); c=coq()
    for x0 in(-6,38):
        for y in range(48):
            for x in range(32):
                if c[y,x] and 0<=x+x0<64: a[y,x+x0]=c[y,x]
    for x in range(12,54):
        t=(x-12)/41; y=int(27+11*math.sin(t*math.pi)); e=int(7*math.sin(t*math.pi)**.6)
        if t<.12 or t>.88: a[y,x]=10; continue
        for k in range(e): a[y-e//2+k,x]=(11,14,10,12)[(x//3)%4]
        a[y-e//2-1,x]=6; a[y-e//2+e,x]=6
        if x%2: a[y-e//2+e+1,x]=10; a[y-e//2+e+2,x]=10
    return a
def guardasol():
    a=nova(32,32)
    for y in range(2,17):
        r=int(15.5*math.sqrt(1-((16-y)/15)**2)) 
        for x in range(16-r,16+r):
            a[y,x]=(11,10)[int((x-16)/(r+.01)*2.5+2.5)%2]
        if r: a[y,16-r]=a[y,15+r]=6
    ret(a,1,16,30,16,6); ret(a,15,17,16,29,5); ret(a,16,17,16,29,3)
    ret(a,3,25,13,29,12); ret(a,3,27,13,27,14); borda(a,3,24,13,30,6); ret(a,20,24,26,29,8); borda(a,20,24,26,29,6); ret(a,21,22,25,23,10)
    return a
def barco():
    m=np.array([0,10,13,15,6,12,5,11,8,9,8,14,3,5,2,7],np.uint8); a=m[jangada(7,11)]; a[45]=0; a[45,6:42:3]=5; return a
if __name__=='__main__':
    s=Cid('LAYOUT_DEWFORD_TOWN','gTileset_Dewford','dewford',list(range(170,176)),(),(6,7,10,11,12)); s.pals={6:P6,7:P7}
    SAND=s.ent(292)[:4]; g=s.g&1023; ARV={569,570,579,578}; arv=np.isin(g,list(ARV)); casa=lambda x,y,w,h:[(i,j) for i in range(x,x+w) for j in range(y,y+h)]
    at0=lambda x,y:int(s.atr(int(s.orig[y,x])&1023))
    for y in range(s.h):
        for x in range(s.w):
            if arv[y,x]: s.v[y][x]=(SAND+[0]*4,0)
    for x,y,w,h in((1,0,5,4),(7,5,4,4),(16,11,4,4)):
        for i,j in casa(x,y,w,h): s.v[j][i]=(SAND+[0]*4,0)
    # coqueiral contínuo, desenhado numa tela maior que o mapa
    W,H=s.w*16+64,s.h*16+96; T=np.zeros((H,W),np.uint8); c=coq()
    def planta(cx,cy):
        X,Y=cx*16+32-8,cy*16+48-32
        for y in range(48):
            for x in range(32):
                if c[y,x] and 0<=Y+y<H and 0<=X+x<W: T[Y+y,X+x]=c[y,x]
    def mata(x,y): return not(0<=x<s.w and 0<=y<s.h) or arv[y,x]
    for y in range(-3,s.h+3):
        for x in range(-2,s.w+2):
            if (x+y)%2: continue
            if 0<=x<s.w and 0<=y<s.h:
                if arv[y,x] : planta(x,y)
            elif (y>=s.h) or (x<0 and (arv[min(max(y,0),s.h-1),0])): planta(x,y)
    for y in range(s.h):
        for x in range(s.w):
            b=T[y*16+48:y*16+64,x*16+32:x*16+48]
            if not b.any(): continue
            e,at=s.cel(x,y); 
            if any(e[4:]) and e[4:]!=SAND: continue
            s.v[y][x]=(e[:4]+s.fatia(b,6),at&0xff)
    # borda do mapa: o mesmo coqueiral
    T2=np.zeros((192,192),np.uint8)
    for y in range(-2,12):
        for x in range(-2,12):
            if (x+y)%2==0:
                for j in range(48):
                    for i in range(32):
                        Y,X=y*16-32+j,x*16-8+i
                        if c[j,i] and 0<=Y<192 and 0<=X<192: T2[Y,X]=c[j,i]
    s.vb=[(SAND+s.fatia(T2[96+j*16:112+j*16,96+i*16:112+i*16],6),0) for j in(0,1) for i in(0,1)]
    s.poe(barracao(),6,1,0); s.poe(casa_peixe(),6,7,5); s.poe(casa_barco(),7,16,11)
    for x,y in((3,3),(8,8),(17,14)): e,_=s.v[y][x]; s.v[y][x]=(e,at0(x,y))
    def solta(a,p,x,y,solidos):
        """objeto novo na areia: bloqueia só as células pedidas; o resto passa na frente"""
        for j in range(a.shape[0]//16):
            for i in range(a.shape[1]//16):
                b=a[j*16:j*16+16,i*16:i*16+16]
                if not b.any(): continue
                X,Y=x+i,y+j; e,at=s.cel(X,Y); so=(i,j) in solidos; s.v[Y][X]=(e[:4]+s.fatia(b,p),0x1000 if so else at&0xff)
                if so: s.g[Y,X]=s.g[Y,X]&0x3ff|0x3400
    solta(rede(),6,1,13,[(i,2) for i in range(4)]); solta(barco(),6,13,15,[(i,2) for i in range(3)]+[(1,1)]); solta(guardasol(),6,13,12,[(0,1),(1,1)])
    # falésias coloridas, à moda de Canoa Quebrada (paleta 10), com lua e estrela entalhadas
    p3=pal(G+'data/tilesets/primary/general/palettes/03.pal').astype(int); q=[]
    for i,v in enumerate(p3):
        l=v.mean()/255; a_,b_=((np.array([139,49,41]),np.array([238,123,74])) if l<.5 else (np.array([238,123,74]),np.array([255,230,180]))); t=l*2 if l<.5 else l*2-1; q.append('%02x%02x%02x'%tuple(int(z) for z in a_+(b_-a_)*min(1,t*1.3)))
    s.pals[10]=q; claro=int(np.argmax([sum(hx(z)) for z in q])); esc=int(np.argmin([sum(hx(z)) for z in q[1:]]))+1
    P=tiles(G+'data/tilesets/primary/general/')
    def tile(v):
        t=P[v&1023]; t=t[:,::-1] if v&1024 else t; return t[::-1] if v&2048 else t
    lua=nova(16,16)
    for y in range(16):
        for x in range(16):
            if math.hypot(x-6.5,y-7.5)<5.6 and math.hypot(x-9.2,y-6.4)>=4.8: lua[y,x]=1
    for x,y in((11,6),(10,7),(11,7),(12,7),(11,8),(9,7),(13,7),(11,5),(11,9)): lua[y,x]=1
    for y in range(s.h):
        for x in range(s.w):
            i=int(g[y,x])
            if i not in(378,386,121,137): continue
            e,at=s.cel(x,y); e=list(e)
            for k,v in enumerate(e):
                if isinstance(v,int) and v>>12==3 and v&1023: e[k]=v&0xfff|10<<12
            if (x,y)==(18,7):
                for k in range(4):
                    j=k+4 if isinstance(e[k+4],int) and e[k+4]&1023 and e[k+4]>>12==10 else k; b=tile(e[j]).copy(); m=lua[k//2*8:k//2*8+8,k%2*8:k%2*8+8]
                    sb=np.roll(m,1,0); b=np.where(m>0,claro,np.where((sb>0),esc,b)).astype(np.uint8); e[j]=s.tn(b,10)
            s.v[y][x]=(e,at)
    s.grava()
