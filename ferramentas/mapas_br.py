# mapas_br.py: redesenha Vila Cafundó, Arraial do Meio e Ouro Velho com o cenário brasileiro
import cen_br
from cen_br import *
def g_orig(l): return np.frombuffer(g0(l['blockdata_filepath']),'<u2').reshape(l['height'],l['width']).copy()
s=monta(); PR=np.fromfile(G+'data/tilesets/primary/general/metatiles.bin','<u2').reshape(-1,8); PA=s.pa
def ent(i): return [int(v) for v in (PR[i] if i<512 else s.m[i-512])]
def atr(i): return int(PA[i] if i<512 else s.a[i-512])
CX={}
def cria(e,at):
    k=(tuple(e),at)
    if k not in CX: CX[k]=s.mt(e,at)
    return CX[k]
TB={(0,0):0x118,(1,0):0x119,(2,0):0x11a,(0,1):0x120,(1,1):0x121,(2,1):0x122,(0,2):0x128,(1,2):0x129,(2,2):0x12a}
class M:
    def __init__(o,id): o.l=LY[id]; o.id=id; o.g=g_orig(o.l); o.h,o.w=o.g.shape; o.t=np.zeros((o.h,o.w),bool)
    def relva(o,x0,y0,x1,y1): o.g[y0:y1+1,x0:x1+1]=0x3001
    def poe(o,n,x,y,solo=False,livre=False):
        for j,r in enumerate(s.cor[n]):
            for i,c in enumerate(r):
                X,Y=x+i,y+j
                if c and 0<=X<o.w and 0<=Y<o.h:
                    mt,sol=c
                    if not sol:                                   # peça que passa na frente: mantém o chão
                        b=int(o.g[Y,X])&1023; e=ent(b)[:4]+ent(mt)[4:]; mt=cria(e,atr(b)&0xff); o.g[Y,X]=mt|(o.g[Y,X]&0xfc00)
                    else:
                        if solo: b=int(o.g[Y,X])&1023; mt=cria(ent(b)[:4]+ent(mt)[4:],atr(mt))
                        o.g[Y,X]=mt|(0x3000 if livre else 0x400)
    def chao(o,x0,y0,x1,y1): o.t[y0:y1+1,x0:x1+1]=True
    def pinta(o):
        T=o.t; f=lambda x,y: T[min(max(y,0),o.h-1),min(max(x,0),o.w-1)]
        for y in range(o.h):
            for x in range(o.w):
                if not T[y,x]: continue
                e=[]
                for k in range(4):
                    dx,dy=(-1,1)[k&1],(-1,1)[k>>1]; H,V=f(x+dx,y),f(x,y+dy)
                    p=TB[(1 if H else (0 if dx<0 else 2)),(1 if V else (0 if dy<0 else 2))]
                    v=ent(p)[k]; e.append(v&0xfff|12<<12)
                o.g[y,x]=cria(e+[0]*4,0)|0x3000
    def ipe(o,x,y):
        for X in(x,x+1):
            for Y,ks in((y,range(8)),(y+1,range(4)),(y-1,range(4,8))):
                if not(0<=Y<o.h and 0<=X<o.w): continue
                v=int(o.g[Y,X]); b=v&1023; e=ent(b)
                e=[(q&0xfff|11<<12) if k in ks and q>>12==2 and (q&1023) not in (2,3) else q for k,q in enumerate(e)]
                o.g[Y,X]=cria(e,atr(b))|v&0xfc00
    def grava(o): o.g.astype('<u2').tofile(G+o.l['blockdata_filepath'])
def linha(m,n,x0,x1,y):
    for x in range(x0,x1+1,2): m.poe(n,x,y)
# ---------- Vila Cafundó
v=M('LAYOUT_LITTLEROOT_TOWN')
v.relva(2,4,7,8); v.relva(12,4,17,8); v.relva(3,12,9,17); v.relva(13,10,19,18); v.relva(11,10,15,14); v.relva(2,9,17,10)
for x in range(12,20): v.g[19,x]=0x31ce+(x&1)
v.g[18,16:18]=0x3001
v.chao(10,0,11,11); v.chao(4,9,15,11); v.chao(10,11,14,18); v.chao(6,17,18,18); v.pinta()
v.poe('casa_a',2,4); v.poe('casa_b',13,4); v.poe('lab',3,12); v.poe('igreja',15,11); v.poe('chafariz',10,13)
for x,y in((7,8),(12,8),(13,3),(6,17)): v.g[y,x]=0x3403 if (x,y)!=(6,17) else 0x3403
linha(v,'bandeiras',8,11,7); linha(v,'bandeiras',7,12,11)
v.poe('coqueiro',0,6); v.poe('coqueiro',18,4); v.poe('coqueiro',0,12); v.ipe(0,2); v.ipe(18,2); v.ipe(6,0); v.ipe(12,0); v.ipe(0,18)
for x,y in((2,9),(3,10),(16,10),(18,9),(8,3),(9,4),(12,4),(1,16),(2,16)): v.g[y,x]=0x3004
# ---------- Arraial do Meio
a=M('LAYOUT_OLDALE_TOWN'); LUZ={0x1d0,0x1d1,0x1d2,0x1d8,0x1d9,0x1da,0x1e0,0x1e1,0x1e2,0x206,0x207,0x270,0x271,0x272,0x278,0x279,0x27a}
a.t=np.isin(a.g&1023,list(LUZ)); k=a.t.copy()
a.relva(9,8,12,10); a.t[7:12,8:14]=True
a.pinta(); a.relva(4,4,7,7); a.relva(14,13,17,16)
a.poe('casa4_b',4,4); a.poe('casa4_a',14,13)
linha(a,'bandeiras',8,13,7); linha(a,'bandeiras',9,12,12)
for x,y in((2,4),(16,18),(18,0),(2,16)): a.ipe(x,y)
a.poe('coqueiro',10,4) if 0 else None; a.ipe(18,2)
# ---------- Ouro Velho
o=M('LAYOUT_PETALBURG_CITY'); AREIA=set(TB.values())|{0x252,0x253,0x25b,0x25c,0x25d,0x25e,0x13d,0x13e}
o.t=np.isin(o.g&1023,list(AREIA)); o.relva(19,2,25,9); o.g[2:10,18]=np.where((o.g[2:10,18]&1023)==0x64c,o.g[2:10,18],o.g[2:10,18])
o.chao(21,9,23,16); o.t[13:17,19:23]=False; o.t[9:13,21:24]=True; o.chao(16,12,23,12) 
o.relva(5,2,9,5); o.relva(9,16,12,19); o.relva(19,21,22,24)
o.g[:,:8][o.t[:,:8]]=0x3001; o.t[:,:8]=False
o.pinta(); o.poe('casa5_c',5,2) if 'casa5_c' in s.cor else None
o.poe('casa4_a',9,16); o.poe('casa4_b',19,21); o.poe('igreja',20,2); linha(o,'bandeiras',18,22,10); o.poe('coqueiro',9,12); o.poe('coqueiro',11,20); o.poe('coqueiro',25,3)
for x,y in((28,2),(11,2),(15,2),(26,20),(7,28)): o.ipe(x,y)
# ---------- Rotas 101, 102 e 103: clareiras de terra vermelha e ipês
rs=[]
for id,ips in(('LAYOUT_ROUTE101',((0,2),(18,2),(0,12),(14,16))),('LAYOUT_ROUTE102',((30,6),(46,2),(0,2),(34,18),(12,18))),('LAYOUT_ROUTE103',((0,2),(18,4),(20,16),(2,16),(24,18)))):
    r=M(id); r.t=np.isin(r.g&1023,list(LUZ)); r.g[r.t]=0x3001
    r.t&=(r.g>>10&3)==0
    if id!='LAYOUT_ROUTE102': pass
    else: r.t[:,:7]=False
    r.pinta()
    for x,y in ips: r.ipe(x,y)
    rs.append(r)
# ---------- Sertão (mapa novo)
W_,H_=36,20
st=M.__new__(M); st.l=dict(blockdata_filepath='data/layouts/Sertao/map.bin',border_filepath='data/layouts/Sertao/border.bin',width=W_,height=H_); st.id='LAYOUT_SERTAO'; st.h,st.w=H_,W_
st.g=np.full((H_,W_),0x3001,np.uint16); st.t=np.zeros((H_,W_),bool)
AR=((0x5d4,0x5d5),(0x5dc,0x5dd))
def arv(x0,y0,x1,y1):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): st.g[y,x]=AR[y&1][x&1]
arv(0,0,35,1); arv(0,2,1,7); arv(0,12,1,17); arv(0,18,35,19); arv(34,2,35,17); arv(2,16,5,17); arv(28,2,33,3)
st.chao(0,8,4,10); st.chao(3,5,31,15); st.chao(6,3,26,16); st.chao(12,2,20,3)
st.t[2:9,26:32]=False                                            # oásis do açude
st.pinta()
for y in range(4,8):
    for x in range(27,32):
        k=(0 if y==4 else 2 if y==7 else 1); c=(0 if x==27 else 2 if x==31 else 1)
        st.g[y,x]=[[0x10b0,0x10b1,0x10b2],[0x10b8,0x10a1,0x10ba],[0x3002]*3][k][c]
st.poe('coqueiro',25,2); st.poe('coqueiro',32,5); st.poe('coqueiro',26,7) 
st.poe('casa4_b',14,4,solo=True)
def capinzal(*rs):
    for x0,y0,x1,y1 in rs:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): st.poe('capim',x,y,livre=True)
capinzal((6,5,10,7),(7,4,9,4),(4,12,10,14),(6,15,9,15),(17,12,24,14),(19,15,23,15),(21,4,23,8),(28,11,31,13))
for x,y in((3,9),(13,9),(20,10),(12,14),(26,14),(11,4),(16,10),(27,10),(14,15)): st.poe('rachado',x,y,livre=True)
for x,y in((5,10),(12,6),(19,5),(11,11),(15,13),(25,11),(29,14),(5,4),(24,9),(16,14)): st.poe('mandacaru',x,y)
for x,y in((8,10),(13,13),(20,8),(27,13),(4,6),(22,10)): st.poe('frade',x,y)
for x,y in((10,9),(25,5)): st.poe('caveira',x,y)
for x in range(0,36,4):
    for y in(0,18): st.ipe(x,y)
for y in(4,14): st.ipe(0,y); st.ipe(34,y)
st.g[8,17]=0x3403&0xffff
if __name__=='__main__':
    import os; os.makedirs(G+'data/layouts/Sertao',exist_ok=True)
    st.grava(); np.array([0x5d4,0x5d5,0x5dc,0x5dd],'<u2').tofile(G+st.l['border_filepath'])
    for r in rs: r.grava()
    for m in(v,a,o): m.grava()
    grava(s); print('novos',len(CX)); import importlib
    assert len(s.m)<=512 and len(s.t)<=512
    if len(sys.argv)<2: sys.exit()
    import ver_mapas; ver_mapas.painel(['LAYOUT_SERTAO']+[r.id for r in rs],'v/m5.png',1300); ver_mapas.painel([m.id for m in(v,a,o)],'v/m3.png',1140)
