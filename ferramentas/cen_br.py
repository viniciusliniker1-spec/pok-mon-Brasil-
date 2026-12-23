# cen_br.py: desenha o cenário brasileiro (casarões, igreja, coqueiros, ipês, bandeirinhas, chafariz, terra vermelha)
# e acrescenta tiles/metatiles/paletas ao tileset Petalburg. Sempre parte do original no git, então pode rodar de novo.
import subprocess,io,math,json
from mapa import *
D='data/tilesets/secondary/petalburg/'
g0=lambda f:subprocess.run(['git','-C',G,'show','09791b20:'+f],capture_output=True).stdout
P7=['94ce6a','fffff6','e6e0cd','bdb49c','ee9c62','cd6a3c','943f28','392931','7bb4ee','3173c5','20428b','ffd54a','d5941c','3f9a4a','948b94','94ce6a']
P12=['94ce6a','fffff6','94d55a','4a9c3c','1f5a2c','cd9c6a','8b5f42','292031','e6463c','ffd23f','3f7bd5','e6ac7b','d58d5a','b96e41','94502f','94ce6a']
P11=None # ipê-amarelo, a partir da paleta das árvores
def nova(w,h): return np.zeros((h,w),np.uint8)
def ret(a,x0,y0,x1,y1,c): a[max(0,y0):y1+1,max(0,x0):x1+1]=c
def borda(a,x0,y0,x1,y1,c): a[y0,x0:x1+1]=c; a[y1,x0:x1+1]=c; a[y0:y1+1,x0]=c; a[y0:y1+1,x1]=c
def telhado(a,x0,y0,x1,y1,inset):
    H=y1-y0
    for y in range(y0,y1+1):
        k=int(inset*(1-(y-y0)/H)); l,r=x0+k,x1-k
        for x in range(l,r+1):
            c=[4,5,5,6][(x-x0)%4]; f=(y-y0)%6
            if f==5: c=6 if (x-x0)%4 else 5
            elif f==0 and c==5: c=4
            a[y,x]=c
        a[y,l]=a[y,r]=7
    ret(a,x0+inset,y0,x1-inset,y0,7); ret(a,x0+inset+1,y0+1,x1-inset-1,y0+2,4)
def janela(a,cx,y,A,B,w=12,h=15,arco=True):
    x0=cx-w//2; x1=x0+w-1
    ret(a,x0-1,y-1,x1+1,y+h,A); ret(a,x0,y,x1,y+h-1,8); 
    ret(a,x0,y,x0+2,y+h-1,B); ret(a,x1-2,y,x1,y+h-1,B)                      # folhas abertas
    for yy in range(y+1,y+h-1,2): a[yy,x0:x0+2]=A; a[yy,x1-1:x1+1]=A
    m=(x0+x1)//2; ret(a,m,y,m+1,y+h-1,1); ret(a,x0+3,y+h//2,x1-3,y+h//2,1)
    a[y+1,x0+3]=1; a[y+h//2+1,m+2]=1
    if arco: a[y-1,x0-1]=a[y-1,x1+1]=1; ret(a,x0+1,y-2,x1-1,y-2,A)
    ret(a,x0-2,y+h+1,x1+2,y+h+1,3)
def porta(a,cx,y0,y1,A,B,w=12):
    x0=cx-w//2; x1=x0+w-1
    ret(a,x0-2,y0-1,x1+2,y1,A); ret(a,x0-1,y0-2,x1+1,y0-2,A); a[y0-1,x0-2]=a[y0-1,x1+2]=1
    ret(a,x0,y0,x1,y1,B); m=(x0+x1)//2; ret(a,m,y0,m,y1,7)
    for x in(x0+1,m+2): borda(a,x,y0+3,x+3,y0+9,A); borda(a,x,y0+12,x+3,y1-3,A)
    a[(y0+y1)//2+1,m-1]=11; a[(y0+y1)//2+1,m+1]=11; ret(a,x0,y0,x1,y0,7)
def casarao(w,h,pc,A,B,base):
    """w,h em metatiles; pc = coluna da porta; A,B = cor viva e escura"""
    W,H=w*16,h*16; a=nova(W,H); te=H-37
    ret(a,3,te,W-4,H-1,1); ret(a,W-9,te,W-4,H-1,2); ret(a,3,te,W-4,te+2,3)
    ret(a,3,H-8,W-4,H-2,base); ret(a,3,H-9,W-4,H-9,3)
    for x in(3,W-4): ret(a,x,te,x,H-1,7)
    ret(a,4,te+3,6,H-2,A); ret(a,W-7,te+3,W-5,H-2,A); ret(a,3,H-1,W-4,H-1,7)
    telhado(a,0,5,W-1,te-4,8); ret(a,0,te-3,W-1,te-3,7); ret(a,1,te-2,W-2,te-1,1); ret(a,1,te,W-2,te,7); a[te-3:te+1,0]=7; a[te-3:te+1,W-1]=7
    cx=pc*16+8; porta(a,cx,H-26,H-2,A,B)
    L,R=9,W-10
    for lo,hi in((L,cx-9),(cx+9,R)):
        n=(hi-lo)//19
        for k in range(n):
            c=lo+(hi-lo)*(2*k+1)//(2*n); janela(a,c,te+7,A,B)
    return a
def igreja():
    W,H=80,112; a=nova(W,H)
    for x0 in(3,57):                                     # torres
        x1=x0+19; ret(a,x0,34,x1,H-1,1); ret(a,x1-3,34,x1,H-1,2)
        for k in range(16):                              # coruchéu
            r=min(9,2+k*2//3); ret(a,x0+10-r,17+k,x0+9+r,17+k,5 if k%4 else 6); a[17+k,x0+10-r]=7; a[17+k,x0+9+r]=7; a[17+k,x0+11-r]=4
        ret(a,x0+9,11,x0+10,17,12); a[10,x0+9]=a[10,x0+10]=11
        for y in(33,60,84): ret(a,x0-1,y,x1+1,y+2,11); ret(a,x0-1,y+3,x1+1,y+3,12); ret(a,x0-1,y-1,x1+1,y-1,7)
        for x in(x0,x1): ret(a,x,36,x,H-1,7)
        ret(a,x0+1,37,x0+2,H-1,11); ret(a,x1-2,37,x1-1,H-1,12)
        ret(a,x0+6,42,x0+13,57,7); ret(a,x0+7,40,x0+12,41,7); ret(a,x0+8,46,x0+11,50,12); ret(a,x0+7,51,x0+12,52,11); a[53,x0+9:x0+11]=12
        janela(a,x0+10,67,9,10,8,12,True); ret(a,x0+3,H-7,x1-3,H-2,14)
    ret(a,23,46,56,H-1,1); ret(a,51,46,56,H-1,2)
    prof=[2,3,4,6,8,9,9,10,12,14,16,17,17,17,17,17,17,17]
    for k,r in enumerate(prof):
        y=28+k; ret(a,40-r,y,39+r,y,1); a[y,40-r]=11; a[y,39+r]=12
        if r>3: a[y,41-r]=11; a[y,38+r]=12
    ret(a,38,26,41,28,11); ret(a,39,14,40,26,7); ret(a,36,17,43,18,7)
    for y,x in [(y,x) for y in range(36,47) for x in range(34,46)]:
        d=math.hypot(y-41,x-39.5)
        if d<5.6: a[y,x]=11 if d>4.2 else (8 if d>1.4 else 1)
    ret(a,23,50,56,52,11); ret(a,23,53,56,53,12); ret(a,23,49,56,49,7)
    for c in(31,48): janela(a,c,58,9,10,8,13,True)
    ret(a,23,77,56,78,11); ret(a,23,79,56,79,12)
    porta(a,40,87,H-2,11,13,14); ret(a,30,84,49,84,12); ret(a,33,83,46,83,11); ret(a,24,H-7,30,H-2,14); ret(a,50,H-7,55,H-2,14); ret(a,3,H-1,76,H-1,7)
    return a
def coqueiro():
    a=nova(32,48)
    for y in range(16,47):                               # tronco curvo
        c=int(16+4*math.sin((46-y)/30*1.6)-2); ret(a,c-1,y,c+2,y,5); a[y,c+2]=6; a[y,c-2]=7; a[y,c+3]=7
        if y%4==0: ret(a,c-1,y,c+2,y,6)
    ret(a,9,45,20,46,6); ret(a,11,47,18,47,7)
    cx,cy=17,15
    for ang,L in((200,15),(235,13),(270,13),(305,13),(340,14),(170,14),(10,13),(140,12),(45,12)):
        t=math.radians(ang)
        for s in range(L*6):
            u=s/6; x=cx+u*math.cos(t); y=cy+u*math.sin(t)+u*u*0.045; e=max(1,2.6-abs(u-L*.45)*.28)
            for d in np.arange(-e,e+.1,.5):
                X,Y=int(round(x)),int(round(y+d))
                if 0<=X<32 and 0<=Y<48: a[Y,X]=2 if d<-.6 else 3 if d<.9 else 4
            Y=int(round(y+e+.8)); 
            if s%9<2 and 0<=int(x)<32 and 0<=Y<48 and a[Y,int(x)]==0: a[Y,int(x)]=4
    for x,y in((14,17),(18,18),(16,20)): ret(a,x,y,x+2,y+2,5); a[y+2,x:x+3]=6; a[y,x]=1
    return a
def bandeiras():
    a=nova(32,16)
    for x in range(32): a[int(2+2.4*math.sin(math.pi*(x+.5)/32)),x]=7
    for k,c in enumerate((8,9,10,3)):
        x0=k*8+1; y0=int(2+2.4*math.sin(math.pi*(x0+3)/32))+1
        ret(a,x0,y0,x0+5,y0+7,c); ret(a,x0,y0,x0+5,y0,1 if c!=9 else 8)
        a[y0+7,x0+2:x0+4]=0; a[y0+6,x0+2:x0+4]=0; a[y0+7,x0+1]=0 if 0 else c
        a[y0+1:y0+8,x0+5]=np.where(a[y0+1:y0+8,x0+5]>0,{8:14,9:13,10:7,3:4}[c],0)
    return a
def mandacaru():
    a=nova(16,32)
    def braco(x,y0,y1,w=4):
        ret(a,x-1,y0+1,x+w,y1,7); ret(a,x,y0,x+w-1,y1,3); ret(a,x,y0,x,y1,2); ret(a,x+w-1,y0+1,x+w-1,y1,4); ret(a,x,y0-1,x+w-1,y0-1,7)
        for y in range(y0+2,y1,3): a[y,x+1]=1
    braco(6,3,30); braco(1,10,17,3); braco(12,7,15,3)
    ret(a,1,17,6,18,3); ret(a,1,19,6,19,7); ret(a,10,15,14,16,3); ret(a,10,17,14,17,7); a[17,5:7]=3; a[15,9:12]=3
    ret(a,7,0,8,1,8); ret(a,2,8,3,8,8); a[5,13]=8; ret(a,4,30,11,31,6)
    return a
def frade():
    a=nova(16,16)
    for y in range(16):
        for x in range(16):
            d=math.hypot((x-7.5)/6.8,(y-9.5)/5.8)
            if d<=1: a[y,x]=7 if d>.86 else 2 if x%4==1 and y<12 else 4 if x%4==3 else 3
    ret(a,5,2,10,4,8); ret(a,6,1,9,1,8); ret(a,5,5,10,5,14); a[2,6]=1
    return a
def capim():
    a=nova(16,16)
    for cx,b in((3,8),(11,7),(7,15),(15,15),(0,15)):
        for dx,h in((-3,4),(-2,6),(-1,7),(0,5),(1,7),(2,6),(3,4)):
            for k in range(h):
                x=cx+int(round(dx*(.4+.6*k/h))); y=b-k
                if 0<=x<16 and 0<=y<16: a[y,x]=9 if k>h-3 else 11 if dx%2 else 13
        for x in range(max(0,cx-2),min(16,cx+3)): a[b,x]=14
    return a
def caveira():
    a=nova(16,16)
    ret(a,5,5,10,9,1); ret(a,6,10,9,13,1); ret(a,4,4,11,4,7); ret(a,4,4,4,9,7); ret(a,11,4,11,9,7); ret(a,5,10,5,14,7); ret(a,10,10,10,14,7); ret(a,6,14,9,14,7)
    a[7,6]=a[7,9]=7; a[8,6]=a[8,9]=7; a[12,7]=a[12,8]=5
    for x,y in((3,4),(2,3),(1,2),(1,1),(12,4),(13,3),(14,2),(14,1)): a[y,x]=1; a[y+1,x]=5
    return a
def rachado():
    a=nova(16,16)
    for p in(((0,4),(5,6),(8,3),(15,5)),((5,6),(6,11),(2,15)),((6,11),(12,12),(15,9)),((12,12),(13,15)),((8,3),(9,0))):
        for (x0,y0),(x1,y1) in zip(p,p[1:]):
            for k in range(17): a[round(y0+(y1-y0)*k/16),round(x0+(x1-x0)*k/16)]=14
    return a
def chafariz():
    a=nova(48,48)
    for y in range(48):
        for x in range(48):
            d=math.hypot((x-23.5)/23,(y-29)/17.5)
            if d<=1: a[y,x]=7 if d>.96 else 1 if d>.88 else 2 if d>.8 else 14 if d>.76 else 9 if y<24 else 8
    for x,y in((9,30),(35,33),(16,39),(29,40),(38,26)): ret(a,x,y,x+4,y,1)
    ret(a,20,14,27,33,2); ret(a,20,14,20,33,7); ret(a,27,14,27,33,7); ret(a,25,15,26,33,3); ret(a,17,33,30,35,14); ret(a,17,36,30,36,7)
    for y in range(9,16):
        r=13-abs(y-9)*1.1; ret(a,int(24-r),y,int(23+r),y,1 if y<11 else 2 if y<13 else 3); a[y,int(24-r)]=7; a[y,int(23+r)]=7
    ret(a,11,8,36,8,7); ret(a,13,9,34,9,8); ret(a,22,1,25,8,2); a[1:9,22]=7; a[1:9,25]=7; ret(a,22,0,25,0,7)
    for x in(12,13,34,35): ret(a,x,11,x,25,8 if x%2 else 1)
    return a
class Sec:
    def __init__(s):
        im=Image.open(io.BytesIO(g0(D+'tiles.png'))); a=np.array(im)&15; h,w=a.shape
        s.t=[x for x in a.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8)][:159]; s.ix={}
        s.m=list(np.frombuffer(g0(D+'metatiles.bin'),'<u2').reshape(-1,8)); s.a=list(np.frombuffer(g0(D+'metatile_attributes.bin'),'<u2')); s.cor={}
    def tile(s,t,p):
        if not t.any(): return 0
        for f,q in((0,t),(1024,t[:,::-1]),(2048,t[::-1]),(3072,t[::-1,::-1])):
            k=q.tobytes()
            if k in s.ix: return s.ix[k]|f|p<<12
        s.t.append(t.copy()); s.ix[t.tobytes()]=511+len(s.t); return 511+len(s.t)|p<<12
    def mt(s,ent,attr): s.m.append(np.array(ent,np.uint16)); s.a.append(attr); return 511+len(s.m)
    def obj(s,nome,a,p,attr=0x1000,porta=None,topo=0,fundo=(0x2002,0x2003,0x2003,0x2002)):
        """fatia o desenho; topo = linhas de cima que passam na frente do jogador"""
        h,w=a.shape; R=[]
        for y in range(h//16):
            r=[]
            for x in range(w//16):
                b=a[y*16:y*16+16,x*16:x*16+16]
                if not b.any(): r.append(None); continue
                e=[s.tile(b[i:i+8,j:j+8],p) for i in(0,8) for j in(0,8)]
                at=0 if y<topo else attr
                if porta==(x,y): at=0x1069
                r.append((s.mt(list(fundo)+e,at),0 if y<topo else 1))
            R.append(r)
        s.cor[nome]=R
    def recolore(s,ids,p,prim):
        return {i:s.mt([(v&0xfff|p<<12) if v>>12==5 or(p==11 and v>>12==2 and k in pos) else v for k,v in enumerate(map(int,prim[i]))],int(s.pa[i])) for i in ids for pos in [range(8)]}
def monta():
    global P11
    s=Sec(); prim=np.fromfile(G+'data/tilesets/primary/general/metatiles.bin','<u2').reshape(-1,8); s.pa=np.fromfile(G+'data/tilesets/primary/general/metatile_attributes.bin','<u2')
    p2=pal(G+'data/tilesets/primary/general/palettes/02.pal').copy()
    for i,c in {1:'fff68b',2:'ffcd31',3:'d58b10',4:'6a4110'}.items(): p2[i]=[int(c[k:k+2],16) for k in(0,2,4)]
    P11=['%02x%02x%02x'%tuple(c) for c in p2]
    AZ,AM,VD=(9,10),(11,12),(13,10)
    s.obj('casa_a',casarao(5,5,3,*AZ,9),7,porta=(3,4)); s.obj('casa_b',casarao(5,5,1,12,6,11),7,porta=(1,4))
    s.obj('casa4_a',casarao(4,4,1,*AZ,9),7,porta=(1,3)); s.obj('casa4_b',casarao(4,4,1,12,6,11),7,porta=(1,3)); s.obj('casa4_c',casarao(4,4,2,13,10,13),7,porta=(2,3))
    s.obj('casa4_d',casarao(4,4,2,*AZ,9),7,porta=(2,3)); s.obj('casa5_c',casarao(5,4,2,13,10,13),7,porta=(2,3))
    s.obj('lab',casarao(7,5,4,13,6,13),7,porta=(4,4))
    s.obj('igreja',igreja(),7); s.obj('coqueiro',coqueiro(),12,topo=2); s.obj('bandeiras',bandeiras(),12,topo=1); s.obj('chafariz',chafariz(),7)
    # bandeirinhas também sobre a terra
    TERRA=[0x118,0x119,0x11a,0x120,0x121,0x122,0x128,0x129,0x12a]
    s.terra=s.recolore(TERRA,12,prim)
    for a,b in((0x252,0x253),): pass
    s.canto={i:s.mt([(int(v)&0xfff|12<<12) if int(v)>>12==5 else int(v) for v in s.m[i-512]],int(s.a[i-512])) for i in(0x252,0x253,0x25b,0x25c,0x25d,0x25e,0x201)}
    e=s.m[s.terra[0x121]-512][:4]; s.obj('bandeiras_terra',bandeiras(),12,topo=1,fundo=e)
    for n,f,at in(('mandacaru',mandacaru,0),('frade',frade,0),('capim',capim,int(s.pa[0xd])),('caveira',caveira,0),('rachado',rachado,0)): s.obj(n,f(),12,attr=at,topo=1 if n=='mandacaru' else 0,fundo=e)
    ARV=[0xe,0xf,0x16,0x17,0x1e,0x1f,0x26,0x27]
    s.ipe=s.recolore(ARV,11,prim)
    # cantos internos da terra: [falta relva em NO,NE,SO,SE]
    T=lambda i:[int(v) for v in s.m[s.terra[i]-512][:4]]
    s.int={}
    return s
def grava(s):
    n=len(s.t); rows=-(-n//16); a=np.zeros((rows*8,128),np.uint8)
    for i,t in enumerate(s.t): a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P'); im.putpalette(sum([[i*17]*3 for i in range(16)],[])+[0]*720); im.save(G+D+'tiles.png',bits=4)
    np.array(s.m,'<u2').tofile(G+D+'metatiles.bin'); np.array(s.a,'<u2').tofile(G+D+'metatile_attributes.bin')
    for i,p in((7,P7),(11,P11),(12,P12)):
        open(G+D+f'palettes/{i:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join(' '.join(str(int(c[k:k+2],16)) for k in(0,2,4))+'\r\n' for c in p))
    p=G+'src/data/tilesets/graphics.h'; t=open(p).read(); t=re.sub(r'(petalburg/tiles\.png", "\.4bpp\.fastSmol", "-num_tiles )\d+',lambda m:m[1]+str(n),t); open(p,'w').write(t)
    json.dump({'cor':s.cor,'terra':s.terra,'canto':s.canto,'ipe':s.ipe},open('/tmp/cen_br.json','w'))
    print('tiles',n,'metatiles',len(s.m))
if __name__=='__main__':
    s=monta(); grava(s)
    W=Image.new('RGB',(560,250),(148,206,106)); x=y=0; ts=TS('gTileset_General','gTileset_Petalburg')
    for n,R in s.cor.items():
        w,h=len(R[0])*16,len(R)*16
        if x+w>560: x=0;y+=115
        for j,r in enumerate(R):
            for i,c in enumerate(r):
                if c: W.paste(Image.fromarray(ts.mt(c[0])),(x+i*16,y+j*16))
        x+=w+6
    W.resize((1680,750),0).save('v/pecas.png')
