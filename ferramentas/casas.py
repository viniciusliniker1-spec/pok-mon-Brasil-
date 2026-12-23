# casas.py: interiores brasileiros. Cinco versões do conjunto GenericBuilding (uma por região) + casa do protagonista.
import json,os,re,glob,math,sys,collections,numpy as np
from PIL import Image
G=os.environ.get('JOGO',sys.argv[1] if len(sys.argv)>1 else '/home/user/pokemon-brasil').rstrip('/')+'/'; os.environ['JOGO']=G
SEC=dict(SE='LITTLEROOT_TOWN OLDALE_TOWN PETALBURG_CITY MAUVILLE_CITY LILYCOVE_CITY SAFARI_ZONE ROUTE_104 ROUTE_110 ROUTE_124',
NE='RUSTBORO_CITY DEWFORD_TOWN SLATEPORT_CITY MOSSDEEP_CITY ROUTE_109 ROUTE_111 ROUTE_112 ROUTE_116 SERTAO',
CO='VERDANTURF_TOWN FALLARBOR_TOWN LAVARIDGE_TOWN EVER_GRANDE_CITY ROUTE_113 ROUTE_114',SU='SOOTOPOLIS_CITY ROUTE_126 ROUTE_128',NO='FORTREE_CITY PACIFIDLOG_TOWN ROUTE_119 ROUTE_123')
RG={s:r for r,l in SEC.items() for s in l.split()}
O=(65,74,106); B=(255,255,255)
# paleta 12: 1 contorno | 2-5 piso A | 6-9 piso B | a parede b textura c barrado d barrado escuro | e branco f destaque
P12=dict(
SE=[O,(112,64,32),(152,92,48),(192,128,72),(216,156,96),(112,48,40),(152,56,40),(200,84,56),(224,112,80),(248,236,204),(228,212,172),(72,136,168),(48,96,136),B,(232,192,72)],
NE=[O,(120,56,40),(168,84,56),(208,116,76),(228,144,100),(56,96,120),(88,136,160),(128,184,200),(176,216,224),(252,224,136),(236,196,104),(40,152,152),(24,104,112),B,(224,88,96)],
CO=[O,(104,56,24),(144,84,40),(184,116,60),(204,140,80),(128,64,40),(160,84,52),(196,112,72),(216,136,96),(248,248,240),(224,224,216),(56,104,184),(40,72,136),B,(88,152,88)],
SU=[O,(80,44,28),(116,68,40),(152,92,56),(176,112,72),(88,72,64),(136,112,96),(184,156,132),(216,192,164),(224,184,128),(196,148,92),(136,84,48),(96,56,32),B,(168,48,48)],
NO=[O,(116,84,40),(156,116,60),(200,156,88),(224,184,116),(128,104,40),(176,144,64),(216,184,96),(240,216,136),(184,224,192),(148,196,164),(40,120,88),(24,80,64),B,(232,136,56)])
P8=[(0,0,0),O,(139,139,148),(196,196,184),B,(250,208,72),(96,184,88),(40,116,72),(64,128,208),(172,72,49),(214,86,57),(246,139,98),(255,205,139),(92,56,36),(168,112,64),(250,234,200)]
def grade(f,n=16): return np.array([[f(x,y) for x in range(n)] for y in range(n)])
# pisos: 0 rejunte, 1 médio, 2 claro (níveis), 3 branco, 4 destaque
def taco(x,y):
    a,b=x%8,y%8
    if (x//8+y//8)%2: a,b=b,a
    return 0 if b%4==3 or a==7 else (1 if (b//4+x//8)%2 else 2)
def tijoleira(x,y): return 0 if x%16==15 or y%16==15 else (1 if (x%16,y%16) in((3,4),(4,4),(10,9),(11,9),(6,12),(12,2)) or y%16==14 or x%16==14 else 2)
def tabua(x,y):
    k=y//8; b=y%8
    return 0 if b==7 or x==(3 if k else 11) else (1 if b==6 or (b==3 and (x+5*k)%16 in(5,6,7,8)) or (b==1 and (x+9*k)%16 in(1,2,3)) else 2)
def tabuav(x,y): return tabua(y,x)
def tijolo(x,y): return 0 if y%4==3 or (x+(y//4%2)*4)%8==7 else (1 if (x//8+y//4)%3==0 else 2)
def esteira(x,y):
    a,b=x%4,y%4
    if (x//4+y//4)%2: a,b=b,a
    return 0 if a==3 and b in(0,3) else (1 if b==3 or b==1 else 2)
SEM=[(2,2),(8,1),(13,4),(5,7),(11,9),(1,11),(7,13),(14,14)]
def caquinho(x,y):
    d=sorted((min((x-a)%16,(a-x)%16)**2+min((y-b)%16,(b-y)%16)**2*1.15,i) for i,(a,b) in enumerate(SEM))
    if d[1][0]-d[0][0]<5: return 0
    return (2,1,2,1,2,4,1,2)[d[0][1]]
def ladrilho(x,y):
    a,b=min(x,15-x),min(y,15-y); 
    if a+b<4: return 0
    if a+b in(6,7): return 1
    if abs(a-7)<2 and abs(b-7)<2: return 0
    if a+b>=11: return 4
    return 3 if a+b<6 or (a==b) else 2
PISO=dict(SE=(taco,caquinho,ladrilho,ladrilho),NE=(tijoleira,ladrilho,ladrilho,tijoleira),CO=(tabua,tijolo,caquinho,tijolo),SU=(tabua,ladrilho,ladrilho,tabua),NO=(tabua,esteira,esteira,tabua))
def cor(f,b,sombra): 
    m=(b,b+1,b+2,b+1,b+1) if sombra else (b,b+2,b+3,14,15)
    return grade(lambda x,y:m[f(x,y)])
# paredes 8x8
PAR=dict(SE=lambda x,y:10,NE=lambda x,y:11 if (x,y) in((1,2),(5,6)) else 10,CO=lambda x,y:11 if (x*3+y*5)%31==7 else 10,SU=lambda x,y:11 if y%4==3 else 10,NO=lambda x,y:11 if x%4==3 else 10)
PAR2=dict(SE=PAR['SE'],NE=lambda x,y:11 if y%4==3 or (x+y//4*4)%8==7 else 10,CO=PAR['CO'],SU=PAR['SU'],NO=PAR['NO'])
def parede(r,k,dois=False):
    p=(PAR2 if dois else PAR)[r]
    def f(x,y):
        if k=='T': return (14,14,14,1,11,11,10,10)[y] if y<6 else p(x,y)
        if k=='B': return p(x,y)
        return (13,12,12,12,12,12,1,11)[y] if r in('SE','CO') else ((13,12,14,12,14,12,1,11)[y] if r=='NE' else (13,12,12,13,12,12,1,11)[y])
    return grade(f,8)
def poste(a): a=a.copy(); a[:,4]=1; a[:,5]=12; a[:,6]=13; a[:,7]=1; return a
# --- desenhos na paleta 8
def st(s): return np.array([[int(c,16) if c!='.' else 0 for c in l.ljust(16,'.')[:16]] for l in s.strip('\n').split('\n')])
FILTRO=st('''
......1111......
.....1bcca1.....
....1bccaaa1....
...1111111111...
...1accbaaa91...
...1accaaaa91...
...1acbaaa991...
...1111111111...
...1accbaaa91...
...1acca12a91...
...1abaa14191...
....19991991....
.....111111.....
....1eeeeee1....
...1edddddde1...
...1111111111...''')
PINGUIM=st('''
................
................
................
................
................
................
................
......111.......
.....11111......
.....14141......
.....11511......
....1144411.....
....1144411.....
.....14441......
.....55155......
................''')
QD={}
QD['SE']=st('''
.dddddddddddddd.
.dffffffffffffd.
.dfcccccccccccd.
.dfcc55ccccccfd.
.dfc5555cc77cfd.
.dfcc55cc7667fd.
.dfccccc766667d.
.dfcc77c766667d.
.dfc7667666667d.
.df76666666666d.
.d888888888888d.
.d848884888488d.
.d888888888888d.
.dffffffffffffd.
.dddddddddddddd.
................''')
QD['NE']=st('''
.dddddddddddddd.
.dffffffffffffd.
.dff1f1f1fffffd.
.dfff111ff1fffd.
.df1111111ffffd.
.dfff111ff1f1fd.
.dff1f1f1f1f1fd.
.dfffffff1111fd.
.df1fffffff1ffd.
.df1f1fffff1ffd.
.df111fffff1ffd.
.dff1ffffff1ffd.
.d111111111111d.
.dffffffffffffd.
.dddddddddddddd.
................''')
QD['CO']=st('''
................
.......11.......
......1ff1......
.....15555......
....1555551.....
...15f5555e1....
...1555555e1....
..1155555ee11...
.15199999999151.
15f1ddddddd1f5e1
1555111111155ee1
.1555555555eee1.
..11eeeeeeee11..
....11111111....
................
................''')
QD['SU']=st('''
.......11.......
......1ee1......
.....1eeee1.....
....1eeddee1....
...1eedffdee1...
..1eeddffddee1..
.1111111111111..
..1e14444441e1..
..1e14414441e1..
..1e14411141e1..
..1e14444441e1..
..1eeeeeeeeee1..
..11111111111...
.....1..1.......
.....1.555......
....55..5.......''')
def cocar():
    a=np.zeros((16,16),int)
    for y in range(16):
        for x in range(16):
            dx,dy=x-7.5,13-y; r=math.hypot(dx,dy); g=math.degrees(math.atan2(dy,dx))
            if dy<0 or r>12.6: continue
            k=int((g+0)//18)
            a[y,x]=1 if r>11.7 else ((10,5,8,6,5,10,5,8,6,10,10)[k] if r>5 else (15 if r>3.4 else (0 if r<2.4 else 13)))
            if r>5 and abs((g%18)-9)>7.5: a[y,x]=1
    return a
QD['NO']=cocar()
EST=st('''
.dddddddddddddd.
..188888888881..
..188885588881..
..185555555581..
..188555555881..
..188855558881..
..188558855881..
..188888888881..
..1aaaaaaaaaa1..
..1a4a4a4a4aa1..
..1aaaaaaaaaa1..
..15555555 5551..
..1551111551....
..151....151....
..5.5....5.5....
................'''.replace(' ',''))
TAMB=st('''
................
................
...1111111111...
..1ccccccccee1..
.1ccaaccaaccee1.
.1cccaaaacccee1.
.1ccaaccaaccee1.
.1eeeeeeeeeeee1.
..111111111111..
..1d1..11..1d1..
..1d1......1d1..
.1d11111111dd1..
.1d1......11d1..
.1d1.......1d1..
.111.......111..
................''')
MANDACARU=st('''
................
.......11.......
......1db1......
......1dc1......
.11...1dc1......
1db1..1dc1..11..
1dc1..1db1.1db1.
1dc1..1dc1.1dc1.
1dc1..1dc1.1db1.
1dcb111dc1.1dc1.
.1dccbbdb1.1dc1.
..1111bdc111dc1.
......1dcdccba1.
......1db1111 1..
......1dc1......
......1dc1......'''.replace(' ',''))
TRONCO_M=st('''
......1db1......
......1dc1......
......1dc1......''')
BANANA=st('''
.....11...11....
..111dd1.1dd111.
.1dddcc1.1cdddd1
1dccbb1.1.1bccd1
1cb111d11d11 1bc1
.11.1dcb1cd1.11.
..11dcc1a1cdd1..
.1ddcb1.1a1ccd1.
1dccb1..1.1bccd1
1cbb1..1b1.1bcc1
1b11...1c1..11b1
.1.....1b1....1.
.......1c1......
.......1b1......
.......1c1......
......1cb1......'''.replace(' ',''))
VASO=st('''
......1771......
......1771......
...1111111111...
...1888888771...
...1111111111...
....18888771....
....18888771....
....18888771....
....18888771....
.....188871.....
.....188871.....
......1111......
................
................
................
................''')
VASO=np.vstack([VASO[:2],VASO[2:12],np.zeros((4,16),int)])
PINGUIM=np.vstack([PINGUIM[5:],np.zeros((5,16),int)])
def planta(r):
    cima={'NE':MANDACARU,'NO':BANANA}.get(r); v=VASO.copy()
    if r=='NE': v[:2]=TRONCO_M[:2]
    if r=='NO': v[:2]=st('......1cb1......\n......1bb1......')
    return cima,v
TAP=dict( # preenchimento 16x16, friso1, friso2, contorno
SE=(lambda x,y:15 if (y+round(2.2*math.sin(2*math.pi*x/16)))%8<4 else 2,2,15,1),
NE=(lambda x,y:(lambda a,b:5 if a+b==0 else (4 if a+b<=2 and max(a,b)<2 else(6 if a+b==3 and a==b+1 else 10)))(abs((x+(y//8)*4)%8-3),abs(y%8-3)),5,10,9),
CO=(lambda x,y:14 if (math.hypot((x-4),(y-5)*1.3)<4.3 or math.hypot((x-12),(y-12))<3.2 or math.hypot(x-13,(y-2)*1.6)<2.4) else 15,14,15,13),
SU=(lambda x,y:(9,9,10,10,5,9,9,1)[y%8] if not(y%8 in(1,2) and (x+y)%4==0) else 15,9,5,1),
NO=(lambda x,y:13 if (x%8==0 and y%8<6) or (y%8==0 and x%8<6) or (x%8==5 and 0<y%8<4) or (y%8==5 and 2<=x%8<8) or (x%8==2 and 2<y%8<6) else 15,10,15,13))
def capacho(r):
    f,a,b,c=TAP[r]
    def g(x,y):
        if x==0 or y==0: return 1
        if x==1 or y==1: return c if c!=1 else a
        if x==2 or y==2: return b
        return b if (x+y)%6<3 else a if a!=b else c
    return grade(g)[:8]
def fogao():
    a=np.zeros((32,32),int)
    a[0:8,22:28]=2; a[0:8,22]=1; a[0:8,27]=1; a[0:8,24]=3      # chaminé
    a[3:8,5:14]=st('.1111111.\n133333321\n133222221\n133222221\n.1111111.')[:,:9]  # panela
    a[8:11]=3; a[8]=1; a[10]=2; a[11]=1
    for y in range(12,30):
        for x in range(32): a[y,x]=9 if (y%4==3 or (x+(y//4%2)*4)%8==7) else (10 if (x//8+y//4)%3 else 11)
    for y in range(16,27):
        for x in range(5,19):
            if math.hypot((x-11.5)/6.8,(y-26)/10)<=1: a[y,x]=1
    for i,(x,h) in enumerate(((8,3),(9,5),(10,4),(11,7),(12,5),(13,6),(14,3),(15,4))):
        for y in range(h): a[26-y,x]=5 if y<h-2 else 10
    a[25:27,6:18]=np.where((np.indices((2,12)).sum(0))%5==0,13,14); a[19:23,23:29]=1; a[20:22,24:28]=14
    a[30]=1; a[8:31,0]=1; a[8:31,31]=1; a[31]=0; return a
def rede(r):
    a=np.zeros((32,48),int); c=(5,10,8,4,6) if r=='NE' else (15,10,15,13,5)
    for x in range(48):
        t=(x-23.5)/18.5
        if abs(t)>1.0:
            y=int(5+(abs(t)-1)*-14); y=max(1,y+2); a[y:y+2,x]=(14,13); continue
        y0=7+9*(1-t*t); h=4+6*(1-t*t); y0i=int(round(y0)); y1=int(round(y0+h))
        a[y0i:y1,x]=[c[int((y-y0)//2)%5] for y in range(y0i,y1)]; a[y0i,x]=1; a[y1,x]=1
        for k in (1,2,3): a[min(31,y1+k),x]=(4 if x%2 else 0) if k<3 else (3 if x%4==1 else 0)
    for x in(1,46): a[3:7,x-1:x+2]=1; a[4:6,x]=3
    return a
BAND=np.zeros((8,16),int)
for x in range(16):
    BAND[2+(1 if 4<=x<12 else 0),x]=13
    k=x//4; i=x%4
    if i<3:
        y=3+(1 if 4<=x<12 else 0); c=(10,5,8,6)[k]; BAND[y:y+3,x]=c
        if i!=1: BAND[y+3,x]=c
def ler_pal(p): return [tuple(map(int,l.split())) for l in open(p).read().split('\n')[3:19]]
def gr_pal(p,c): open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(q) for q in c))
class Conj:
    def __init__(s,sec):
        import mapa; s.d=mapa.tsdir(sec,1); s.ts=mapa.TS('gTileset_Building',sec); s.at=np.fromfile(s.d+'metatile_attributes.bin','<u2'); s.p={i:ler_pal(s.d+'palettes/%02d.pal'%i) for i in range(16)}; n=len(s.at); s.n=n
        s.M=[[s.e(int(v)) for v in s.ts.m[512+i]] for i in range(n)]
    def e(s,v): # entrada = (matriz já virada, paleta) ou None ou inteiro (tile do conjunto primário)
        t=v&1023
        if t==0: return None
        if t<512: return v
        a=s.ts.t[t].astype(int)
        if v&1024:a=a[:,::-1]
        if v&2048:a=a[::-1]
        return (a.copy(),v>>12)
    def grava(s,dest,usados):
        os.makedirs(dest+'palettes',exist_ok=True); T=[np.zeros((8,8),int)]; ix={}
        def reg(a):
            for f in range(4):
                b=a[:,::-1] if f&1 else a; b=b[::-1] if f&2 else b
                if b.tobytes() in ix: return 512+ix[b.tobytes()],f
            ix[a.tobytes()]=len(T); T.append(a); return 512+len(T)-1,0
        m=np.zeros((s.n,8),'<u2')
        for i in range(s.n):
            if 512+i not in usados: continue
            for k,x in enumerate(s.M[i]):
                if x is None: continue
                if isinstance(x,int): m[i,k]=x; continue
                a=np.ascontiguousarray(x[0],dtype=np.int64)
                if not a.any(): continue
                t,f=reg(a); m[i,k]=t|f<<10|x[1]<<12
        assert len(T)<=512,len(T)
        im=np.zeros((256,128),np.uint8)
        for i,a in enumerate(T): y,x=divmod(i,16); im[y*8:y*8+8,x*8:x*8+8]=a
        I=Image.fromarray(im,'P'); I.putpalette(sum(([i*17]*3 for i in range(16)),[])); I.save(dest+'tiles.png',bits=4)
        m.tofile(dest+'metatiles.bin'); s.at.astype('<u2').tofile(dest+'metatile_attributes.bin')
        for i,c in s.p.items(): gr_pal(dest+'palettes/%02d.pal'%i,c)
        return len(T)
_BX={1:1,2:1,3:11,4:14,5:11,6:10,7:11,8:11,9:10,10:13,11:12,12:12,13:12,14:14,15:11}; _PT={1:1,2:14,3:11,5:9,6:10,7:13,8:12,4:14}; _FT={1:1,12:14,11:10,10:11,9:12}
MAPA12={**{t:_BX for t in(0x229,0x22a,0x239,0x23a,0x23b,0x249,0x24a,0x24b,0x30e,0x30f,0x31e,0x31f,0x32e,0x32f,0x33e,0x33f)},**{t:_PT for t in(0x2b1,0x2b2,0x2b3,0x2c1,0x2c3,0x2d1,0x2d3)},**{t:_FT for t in(0x22c,0x22d,0x23c,0x23d,0x24c,0x24d,0x25c,0x25d,0x25e,0x23b+0)if t!=0x23b}}
CHAO_PRESO=(0x3c2,0x3c5,0x3f4,0x3f5)
PORTA_W2=(0x212,0x261,0x264,0x274,0x284,0x29e,0x29f,0x2b9,0x2ba,0x2bb,0x2c9,0x2cc,0x2d9,0x2dc)
def quad(a,k): r,c=(k%4)//2*8,(k%2)*8; return a[r:r+8,c:c+8]
def regional(r):
    s=Conj('gTileset_GenericBuilding'); m=s.ts.m; PI=PISO[r]
    A=[cor(PI[0],2,0),cor(PI[0],2,1)]; F2=[cor(PI[1],6,0),cor(PI[1],6,1)]; F3=[cor(PI[2],6,0),cor(PI[2],6,1)]; F4=[cor(PI[3],2,0),cor(PI[3],2,1)]; F5=[cor(tabuav,2,0),cor(tabuav,2,1)]
    diag=np.where(grade(lambda x,y:x<y,8),1,0)
    W={k:parede(r,k) for k in 'TBR'}; W2={k:parede(r,k,1) for k in 'TBR'}
    piso={0x230:A[0],0x231:A[0],0x240:A[1],0x241:A[1],0x2e4:F5[0],0x2f4:F5[0],0x2e5:F5[1],0x2f5:F5[1]}
    for t in(0x292,0x293,0x2a2,0x2a3): piso[t]=F2[0]
    for t in(0x290,0x291,0x2a0,0x2a1): piso[t]=F2[1]
    for t in(0x2e0,0x2e1): piso[t]=F3[0]
    for t in(0x2f0,0x2f1): piso[t]=F3[1]
    for t in(0x26d,0x27d): piso[t]=F4[0]
    for t in(0x26e,0x27e): piso[t]=F4[1]
    par={0x201:W['T'],0x210:W['B'],0x220:W['R'],0x26c:W['B'],0x27c:W['R'],0x2b0:W['T'],0x2c0:W['B'],0x2d0:W['R'],0x270:W2['B'],0x280:W2['R'],0x211:poste(W['B']),0x221:poste(W['R']),0x2c1:poste(W['B']),0x2d1:poste(W['R']),0x271:poste(W2['B']),0x281:poste(W2['R'])}
    f,a1,a2,co=TAP[r]; tp=grade(f); cap=capacho(r)
    orna={0x235:(0,0),0x236:(0,8),0x245:(8,0),0x246:(8,8)}; tam={0x378:(0,0),0x379:(0,8),0x388:(8,0),0x389:(8,8)}; cima,vaso=planta(r)
    fol={0x2cd:(0,0),0x2ce:(0,8),0x2dd:(8,0),0x2de:(8,8)}; vas={0x2ed:(0,0),0x2ee:(0,8),0x2fd:(8,0),0x2fe:(8,8)}
    for i in range(s.n):
        for k in range(8):
            v=int(m[512+i][k]); t=v&1023; h=v&1024; vv=v&2048; x=s.M[i][k]
            if x is None or (isinstance(x,int) and t!=0x10): continue
            def pf(a): a=a[:,::-1] if h else a; return a[::-1] if vv else a
            if t==0x10 and k<2 and (int(m[512+i][k+4])&1023)==0x260:
                T2=W2['B'].copy(); T2[0:4]=14; T2[4]=1; T2[5:7]=13; T2[7]=1
                s.M[i][k]=(T2,12); s.M[i][k+4]=None
            elif t in MAPA12: s.M[i][k]=(np.vectorize(lambda v:MAPA12[t].get(int(v),1 if v else 0))(x[0]),12)
            elif t in PORTA_W2: s.M[i][k]=(np.where(np.isin(x[0],(5,6)),15,x[0]),10)
            elif t in CHAO_PRESO:
                q=np.where(np.isin(x[0],(5,6,7,8)),0,x[0]); s.M[i][k%4+4]=(q,x[1]) if q.any() else None; s.M[i][k%4]=(quad(A[1 if (x[0]==8).sum()>8 else 0],k),12)
            elif t in piso: s.M[i][k]=(quad(piso[t],k),12)
            elif t==0x250: s.M[i][k]=(np.where(diag==1,quad(A[0],k),quad(A[1],k)),12)
            elif t in par: s.M[i][k]=(pf(par[t]) if not vv else par[t],12)
            elif t in orna:
                y,z=orna[t]; s.M[i][k]=(W['B'] if y==0 else W['B'],12); s.M[i][k+4]=(QD[r][y:y+8,z:z+8],8)
            elif t in(0x2ae,0x2af,0x2be,0x2bf):
                y,z={0x2ae:(0,0),0x2af:(0,8),0x2be:(8,0),0x2bf:(8,8)}[t]; s.M[i][k]=(W2['B'] if y==0 else W2['R'],12); s.M[i][k+4]=(EST[y:y+8,z:z+8],8)
            elif t in tam: y,z=tam[t]; s.M[i][k]=(TAMB[y:y+8,z:z+8],8)
            elif t in fol and cima is not None: y,z=fol[t]; s.M[i][k]=(cima[y:y+8,z:z+8],10)
            elif t in vas: y,z=vas[t]; s.M[i][k]=(vaso[y:y+8,z:z+8],10)
            elif t in(0x207,0x208,0x217,0x218,0x2e6,0x2e7,0x2e8,0x2f6,0x2f7):
                a=x[0]; q=quad(tp,k)
                if t in(0x207,0x208,0x217,0x218): fr=a==14; bd=a==2; fill=a==13
                else: fr=(a==11); bd=a==10; fill=(a==12)
                if t in(0x218,0x2f7): n=q
                else: n=np.where(bd,co,np.where(fr,a1,np.where(fill,a2,0)))
                s.M[i][k]=(n,8)
            elif t in(0x205,0x206,0x215,0x216,0x252,0x253,0x225,0x226): s.M[i][k]=(pf(cap[:,:8] if t&1==(1 if t in(0x205,0x215,0x225) else 0) and t in(0x205,0x215,0x225,0x252) else cap[:,8:]),8)
    p6=s.p[6]; p6[9]=P12[r][9]
    if r!='SU': p6[10]=P12[r][11]
    s.p[10][15]=P12[r][9]; s.p[8]=P8; s.p[12]=[(0,0,0)]+P12[r]
    # geladeira com pinguim
    for i in range(s.n):
        if any((int(v)&1023)==0x340 for v in m[512+i]) and (int(m[512+i][6])&1023)==0x340 and s.M[i][4] in(None,):
            t=s.M[i][6][0]; q=PINGUIM[8:,4:12].copy(); fr=np.where(t==0,0,np.where(t==4,4,1)); q=np.where(fr>0,fr,q)
            s.M[i][4]=(PINGUIM[:8,4:12],8); s.M[i][6]=(q,8)
    return s
def casa_protagonista():
    s=Conj('gTileset_BrendansMaysHouse')
    if s.p[12][2]==P12['SE'][1]: print('casa do protagonista: já feita'); return
    P=[(0,0,0)]+list(P12['SE']); P[15]=(150,172,208); A=[cor(taco,2,0),cor(taco,2,1)]; W={k:parede('SE',k) for k in 'TBR'}
    BD={1:1,2:11,3:11,4:14,9:10,10:15,11:15,12:15,13:12}; FR={9:10,3:12,1:1,2:1,5:4,6:5,4:14,7:3,8:2}
    def lado(a): a=a.copy(); a[:,0]=1; return a
    PW={0x201:W['T'],0x211:W['B'],0x221:W['R'],0x20c:lado(W['B']),0x21c:lado(W['R']),0x22b:lado(W['T'])}; TAPETE=(0x208,0x209,0x20a,0x218,0x21a,0x228,0x229,0x22a,0x22e,0x22f,0x23e,0x24e,0x24f)
    m=s.ts.m
    for i in range(s.n):
        for k in range(8):
            v=int(m[512+i][k]); t=v&1023; h,vv=v&1024,v&2048; x=s.M[i][k]
            if x is None or isinstance(x,int): continue
            a,p=x
            if t in range(0x339,0x33f): s.M[i][k]=(np.where((a==6)|(a==5),0,a),p); continue
            if t in PW: q=PW[t]; s.M[i][k]=(q[:,::-1] if h and t not in(0x201,0x211,0x221) else q,12)
            elif t in(0x202,0x203,0x204,0x205,0x212,0x215,0x222,0x225): s.M[i][k]=(np.vectorize(lambda z:FR.get(int(z),0))(a),12)
            elif t in(0x219,0x23f):
                w=quad(grade(lambda X,Y:1 if (Y+round(2.2*math.sin(2*math.pi*X/16)))%8<4 else 0),k) if t==0x219 else quad(grade(lambda X,Y:1 if (X%8,Y%8) in((3,2),(2,3),(4,3),(3,4)) else 0),k)
                s.M[i][k]=(np.where(w,(12 if t==0x219 else 14),(10 if t==0x219 else 13)),p)
            elif k<4 and p in(6,9) and np.isin(a,(5,6)).any() and (t in TAPETE or np.isin(a[6],(7,)).any()):
                claro=(a==6) if t==0x235 else np.full((8,8),bool((a==6).any())); chao=np.isin(a,(5,6,7,8)) if t in TAPETE else (np.isin(a,(5,6,7,8)) | ((a==1)&(np.indices((8,8))[0]==7)&(t in(0x231,0x232,0x233,0x234,0x235,0x238,0x241,0x242,0x243,0x244))))
                if t in(0x231,0x232,0x233,0x234,0x235,0x238,0x241,0x242,0x243,0x244): chao[:]=True
                f=np.where(claro,quad(A[0],k),quad(A[1],k))
                if t in TAPETE and s.M[i][4+k] is None: s.M[i][k]=(f,12); s.M[i][4+k]=(np.where(chao,0,a),p)
                elif t in TAPETE:
                    c=s.M[i][4+k]; assert c[1]==p; s.M[i][k]=(f,12); s.M[i][4+k]=(np.where(c[0]>0,c[0],np.where(chao,0,a)),p)
                else: s.M[i][k]=(np.where(chao,f,np.vectorize(lambda z:BD.get(int(z),1))(a)),12)
    for i in(0x48,0x49,0x4a,0xb1,0xb2,0xb3,0x5d): # móvel da TV: o piso fica por baixo
        for k in range(4,8):
            if s.M[i][k] and s.M[i][k][1]==6: b=s.M[i][k-4]; s.M[i][k]=(np.where(np.isin(s.M[i][k][0],(5,6)),0,s.M[i][k][0]),6)
    s.p[12]=P; s.p[6][9]=P[10]; s.p[11]=[P8[0],(0,0,0)]+P8[2:]
    # geladeira com pinguim e filtro de barro em cima do armário
    pg=PINGUIM[:,4:12]; pg=np.where(pg==5,8,pg); pg=np.vstack([np.zeros((6,8),int),pg[0:10]])  # pés na linha 13 (duas a menos que o topo)
    usados=set(range(512,512+s.n)); s.M=[list(q) for q in s.M]
    def add(b,tiles,pal):
        M=list(s.M[b-512]); 
        for k,q in tiles.items(): M[4+k]=(q,pal)
        s.M.append(M); s.at=np.append(s.at,s.at[b-512]); usados.add(512+s.n); s.n+=1; return 511+s.n
    pg=np.vstack([np.zeros((2,8),int),pg])[:16+2]
    a300=s.M[0x230-512][4]; f=np.where(a300[0]==0,0,a300[0]); f[:2]=np.where(f[:2]==0,pg[16:18],f[:2]); s.M[0x230-512][4]=(f,6)
    FI=np.where(FILTRO==1,13,FILTRO)
    c1=add(0x26e,{0:pg[:8],2:pg[8:16]},6); c2=add(0x26e,{0:FI[:8,:8],1:FI[:8,8:],2:FI[8:,:8],3:FI[8:,8:]},11)
    for f,l in((G+'data/layouts/LittlerootTown_BrendansHouse_1F/map.bin',((0,c1),(3,c2))),(G+'data/layouts/LittlerootTown_MaysHouse_1F/map.bin',((10,c1),(6,c2)))):
        g=np.fromfile(f,'<u2')
        for x,c in l: assert g[x]&1023==0x26e,hex(g[x]); g[x]=(g[x]&0xFC00)|c
        g.tofile(f)
    print('casa do protagonista: tiles',s.grava(s.d,usados))
    t=open(G+'src/data/tilesets/graphics.h').read(); t=re.sub(r'(brendans_mays_house/tiles.png", ".4bpp.fastSmol")[^;]*;',r'\1);',t); open(G+'src/data/tilesets/graphics.h','w').write(t)
def main():
    casa_protagonista()
    import mapa
    LJ=json.load(open(G+'data/layouts/layouts.json')); LL=[l for l in LJ['layouts'] if not (l.get('id') or '').endswith(tuple('_CASA_'+r for r in SEC))]; Lb={l['id']:l for l in LL if l.get('id')}
    base={}; ev=collections.defaultdict(list); arq={}
    for f in sorted(glob.glob(G+'data/maps/*/map.json')):
        t=open(f).read()
        if 'LAYOUT_' not in t: continue
        j=json.loads(t); id=re.sub(r'_CASA_..$','',j['layout'])
        if id in Lb and Lb[id]['secondary_tileset']=='gTileset_GenericBuilding':
            r=RG.get(j['region_map_section'].replace('MAPSEC_',''),'CO')
            if j['region_map_section'] not in('MAPSEC_'+k for k in RG): print('sem região:',j['name'],j['region_map_section'])
            base[(id,r)]=1; ev[(id,r)].append(j); arq[f]=(t,j['layout'],f'{id}_CASA_{r}')
    os.makedirs(G+'data/layouts/Casas',exist_ok=True); novos=[]; rel=collections.Counter(); prev={}
    for r in SEC:
        s=regional(r); usados=set(); gr={}
        for (id,q) in base:
            if q==r: gr[id]=np.fromfile(G+Lb[id]['blockdata_filepath'],'<u2').reshape(Lb[id]['height'],Lb[id]['width']).copy(); usados|=set((gr[id]&1023).ravel().tolist())
        usados|={0x2f1,0x21b,0x219,512,513}
        livres=[i for i in range(1023,511,-1) if i not in usados]; cache={}
        def novo(b,camada,nome): # cópia do metatile b com desenho por cima
            if (b,nome) in cache: return cache[(b,nome)]
            i=livres.pop(); usados.add(i); M=[None]*8; o=s.M[b-512]
            for k in range(8): M[k]=o[k]
            for k in range(4):
                q=quad(camada,k)
                if q.any():
                    if M[4+k] is not None and not isinstance(M[4+k],int) and M[4+k][0].any():
                        lo,pl=M[4+k]
                        if pl==12: M[k]=M[4+k]
                        else: # madeira do Norte: junta as duas camadas na paleta 8
                            c=np.array(s.p[pl])[lo]; P=np.array(P8[1:]); z=1+((c[:,:,None]-P[None,None])**2).sum(-1).argmin(-1); q=np.where(q>0,q,np.where(lo>0,z,0))
                    M[4+k]=(q,8)
            s.M[i-512]=M; s.at[i-512]=0x1000; cache[(b,nome)]=i; return i
        topo={0x205,0x215,0x338,0x3f0,0x303}; baixo={0x20d,0x21d,0x340,0x3f8,0x30a}; chao=lambda v:(v&1023) in(0x223,0x224,0x221,0x229,0x32b,0x32c,0x3fe,0x3ff,0x239,0x2d6,0x31e) and not v&0xC00
        FO,RE=fogao(),rede(r)
        for id,g in sorted(gr.items()):
            H,Wd=g.shape; oc=set(); so=set()
            for j in ev[(id,r)]:
                for k in('object_events','warp_events','coord_events','bg_events'):
                    for e in j.get(k) or []: oc.add((e['x'],e['y']))
                for e in j.get('warp_events') or []: so.add((e['x'],e['y']))
            def alc(g):
                vis=set(so); fila=list(so)
                while fila:
                    x,y=fila.pop()
                    for a,b in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                        if 0<=a<Wd and 0<=b<H and (a,b) not in vis and not g[b,a]&0xC00: vis.add((a,b)); fila.append((a,b))
                return vis
            antes=alc(g); org=g.copy(); gab={0x268,0x2a0,0x2cd,0x348,0x3a8,0x3e0}
            # filtro de barro em cima do gaveteiro
            for y in range(1,H):
                for x in range(Wd):
                    if (org[y,x]&1023) in gab and (org[y-1,x]&1023) in topo|{0x391,0x3c9}: g[y-1,x]=(g[y-1,x]&0xFC00)|novo(int(org[y-1,x]&1023),np.vstack([FILTRO[:0],FILTRO]),'filtro'); rel[r,'filtro']+=1
            # móvel grande no espaço vazio da parede
            lar=3 if r in('NE','NO') else 2
            if r!='SE':
                ord_=sorted(range(0,Wd-lar+1),key=lambda x:abs(x-(Wd-lar)/2))
                for x in ord_:
                    cs=range(x,x+lar)
                    if not all((lar==3 or (org[0,c]&1023) in topo) and (org[1,c]&1023) in baixo and chao(int(org[2,c])) and chao(int(org[3,c])) for c in cs): continue
                    if any((c,y) in oc for c in range(x-0,x+lar) for y in(0,1,2,3)): continue
                    n=g.copy()
                    for c in cs: n[2,c]|=0x400
                    dep=alc(n)
                    if antes-dep-{(c,2) for c in cs}: continue
                    for q,c in enumerate(cs):
                        for y in((1,2) if lar==3 else (0,1,2)):
                            if lar==3: ca=RE[(y-1)*16:y*16,q*16:q*16+16]; nm=f'rede{q}{y}'
                            else:
                                T=np.vstack([np.zeros((8,32),int),FO,np.zeros((8,32),int)]); ca=T[y*16:y*16+16,q*16:q*16+16]; nm=f'fogao{q}{y}'
                            n[y,c]=(n[y,c]&0xFC00)|novo(int(org[y,c]&1023),ca,nm)
                    g[:]=n; rel[r,'rede' if lar==3 else 'fogão']+=1; break
            if not any((int(v)&1023) in(0x206,0x3f1) for v in g.ravel()):
                for x in sorted(range(1,Wd-1),key=lambda x:abs(x-(Wd-1)/2)):
                    if all((g[0,c]&1023) in topo and (g[1,c]&1023) in baixo for c in(x,)) and (g[2,x]&1023) not in(0x203,) and not any((x,y) in oc for y in(0,1)):
                        for y in(0,1): g[y,x]=(g[y,x]&0xFC00)|novo(int(g[y,x]&1023),np.vstack([np.zeros((8,16),int),QD[r],np.zeros((8,16),int)])[y*16:y*16+16],f'quadro{y}')
                        rel[r,'quadro']+=1; break
            if r=='NE':
                for x in range(Wd):
                    if (g[0,x]&1023) in topo: g[0,x]=(g[0,x]&0xFC00)|novo(int(g[0,x]&1023),np.vstack([np.zeros((8,16),int),BAND]),'band')
            fn=f'data/layouts/Casas/{id[7:].lower()}_{r.lower()}.bin'; g.astype('<u2').tofile(G+fn)
            l=dict(Lb[id]); l.update(id=f'{id}_CASA_{r}',name=re.sub('_Layout$','',Lb[id]['name'])+f'_Casa{r.title()}_Layout',secondary_tileset=f'gTileset_Casa{r.title()}',blockdata_filepath=fn); novos.append(l)
        n=s.grava(G+f'data/tilesets/secondary/casa_{r.lower()}/',usados); print(r,'tiles',n,'casas',len(gr),'metatiles novos',len(cache))
    LJ['layouts']=LL+novos
    open(G+'data/layouts/layouts.json','w').write(json.dumps(LJ,indent=2,ensure_ascii=False)+'\n')
    for f,(t,a,b) in arq.items(): open(f,'w').write(t.replace(f'"{a}"',f'"{b}"',1))
    # registro dos conjuntos
    D=G+'src/data/tilesets/'
    def troca(fn,mk,txt):
        t=open(D+fn).read(); t=re.sub(r'\n// CASAS INICIO.*?// CASAS FIM\n','',t,flags=re.S)
        p=t.rfind('#endif') if False else len(t); open(D+fn,'w').write(t.rstrip('\n')+'\n\n// CASAS INICIO\n'+txt+'// CASAS FIM\n')
    R=list(SEC); 
    troca('graphics.h',0,''.join(f'const u32 gTilesetTiles_Casa{r.title()}[] = INCGFX_U32("data/tilesets/secondary/casa_{r.lower()}/tiles.png", ".4bpp.fastSmol");\n\nconst u16 gTilesetPalettes_Casa{r.title()}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("data/tilesets/secondary/casa_{r.lower()}/palettes/{i:02d}.pal", ".gbapal"),\n' for i in range(16))+'};\n\n' for r in R))
    troca('metatiles.h',0,''.join(f'const u16 gMetatiles_Casa{r.title()}[] = INCBIN_U16("data/tilesets/secondary/casa_{r.lower()}/metatiles.bin");\nconst u16 gMetatileAttributes_Casa{r.title()}[] = INCBIN_U16("data/tilesets/secondary/casa_{r.lower()}/metatile_attributes.bin");\n' for r in R))
    troca('headers.h',0,''.join(f'const struct Tileset gTileset_Casa{r.title()} =\n{{\n    .isCompressed = TRUE,\n    .isSecondary = TRUE,\n    .tiles = gTilesetTiles_Casa{r.title()},\n    .palettes = gTilesetPalettes_Casa{r.title()},\n    .metatiles = gMetatiles_Casa{r.title()},\n    .metatileAttributes = gMetatileAttributes_Casa{r.title()},\n    .callback = NULL,\n}};\n\n' for r in R))
    print(dict(rel))
if __name__=='__main__': main()
