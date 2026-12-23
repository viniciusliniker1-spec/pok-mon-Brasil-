# criancas.py [pasta]: crianças, banhistas, ciclistas e vovó da fonte no mapa, combinando com os retratos de batalha
import sys,os,io,re,subprocess
import numpy as np
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
R=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('JOGO','/home/user/pokemon-brasil')).rstrip('/')+'/'
P=R+'graphics/object_events/pics/people/'; PA=R+'graphics/object_events/palettes/'; BASE='09791b20'
VIS='SNWSSNNWW'
def g(s): return [l.ljust(16,'.')[:16] for l in s.strip('\n').split('\n')]
def orig(n): return np.array(Image.open(io.BytesIO(subprocess.run(['git','-C',R,'show',f'{BASE}:graphics/object_events/pics/people/{n}.png'],capture_output=True,check=True).stdout)))%16
def pinta(alto,partes,mapa,topo):
    """partes: S,N,W parados e S1,N1,W1,W2 andando (só o corpo); cabeça H_"""
    o=np.zeros((alto,144),int)
    for f in range(9):
        v=VIS[f]; anda=f>2
        cab=partes['H'+v]; k=v if not anda else {3:'S1',4:'S1',5:'N1',6:'N1',7:'W1',8:'W2'}[f]
        cor=partes[k]; esp=f in(4,6)
        for ls,y0 in((cor,topo+len(cab)-partes.get('sobe',1)+anda),(cab,topo+anda)):
            for j,l in enumerate(ls):
                l=l[::-1] if esp and ls is cor else l
                for x,c in enumerate(l):
                    if c!='.' and 0<=y0+j<alto: o[y0+j,f*16+x]=mapa[c] if c in mapa else int(c,16)
    return o
SK={}
# ---------- cabeças ----------
SACI=dict(HS=g('''
......KKKKK.....
....KKLLMMMKK...
...KLLLMMMMMMK..
...KLMMMMMMMMMK.
..KMMMMMMMMMMMK.
..KKKKKKKKKKKMMK
..4211111124.KMK
..42f1221f24.KK.
..43f2222f34....
...4333e334.....'''),HN=g('''
.....KKKKK......
...KKLLMMMKK....
..KLLLMMMMMMK...
.KLMMMMMMMMMMK..
.KMMMMMMMMMMMK..
KMMKKKKKKKKKKK..
KMK.QQQQQQQQ4...
KK..QQQQQQQQ4...
....QQQQQQQQ....
.....444444.....'''),HW=g('''
.....KKKKK......
....KLLMMMKKK...
...KLLMMMMMMMK..
..KLMMMMMMMMMMK.
..KMMMMMMMMMMMMK
..KKKKKKKKKKKMMK
...41112223QKMMK
...4f11f233QQKK.
...4f22f2334Q...
....43333334....'''))
CORPO=dict(S=g('''
...43BAAAAB34...
...3.BAAAAB.3...
....CRRRRRRC....
.....43..34.....
.....44..44.....'''),S1=g('''

...43BAAAAB34...
...3.BAAAAB.3...
....CRRRRRR3....
.....43..44.....
.....44.........'''.replace('\n\n','\n',1)),N=g('''
...43BAAAAB34...
...3.BBBBBB.3...
....CRRRRRRC....
.....43..34.....
.....44..44.....'''),N1=g('''
...43BAAAAB34...
...3.BBBBBB.3...
....CRRRRRR3....
.....43..44.....
.....44.........'''),W=g('''
.....BAAABB.....
.....BA33AB.....
.....CRRRRC.....
......4334......
.....4444.......'''),W1=g('''
.....BAAABB.....
....33A3AAB.....
.....CRRRRC.....
....434..434....
....44....44....'''),W2=g('''
.....BAAABB.....
.....BAA33B.....
.....CRRRRC.....
....434.434.....
....44...44.....'''))
PERNETA=dict(CORPO); PERNETA.update(S=g('''
...43BAAAAB34...
...3.BAAAAB.3...
....TRRRRRRT....
......T33T......
......4334......'''),N=g('''
...43BAAAAB34...
...3.BBBBBB.3...
....TRRRRRRT....
......T33T......
......4334......'''),S1=g('''
..43.BAAAAB.34..
.....BAAAAB.....
....TRRRRRRT....
......4334......
................'''),N1=g('''
..43.BAAAAB.34..
.....BBBBBB.....
....TRRRRRRT....
......4334......
................'''),W=g('''
.....BAAABB.....
.....BA33AB.....
.....TRRRRT.....
......4334......
.....4444.......'''),W1=g('''
.....BAAABB.....
...333AAAAB.....
.....TRRRRT.....
......4334......
................'''),W2=g('''
.....BAAABB.....
.....BA33AB.....
.....TRRRRT.....
......4334......
.....4444.......'''))
MOLEQUE=dict(HS=g('''
.....QQQQQQ.....
...QQJHJHJJQQ...
..QHJJHJJHJHJQ..
..QJHJJHJJJJHQ..
..QJJQJJQJQJJQ..
..QQ42Q22Q24QQ..
..4211111124224.
..42f1221f24.4..
..43f2222f34....
...43eeee34.....'''),HN=g('''
.....QQQQQQ.....
...QQJHJHJJQQ...
..QHJJHJJHJHJQ..
..QJHJJHJJJJHQ..
..QJJHJJJHJJJQ..
..QHJJJHJJHJJQ..
..4QJHJJJHJJQ4..
..4QQJJHJJJQQ4..
....QQQQQQQQ....
.....433334.....'''),HW=g('''
.....QQQQQQ.....
...QQHJJHJJQQ...
..QHJJHJJHJHJQ..
..QJJJJHJJJJHQ..
..QQJQJJJHJJJQ..
...4212QJJJHJQ..
...41112243QJQ..
...4f11f234QQ...
...4f22f2334....
....4ee33334....'''))
MENINA=dict(HS=g('''
.....QQQQQQ.....
.RR.QHJJJJHQ.RR.
RRRQHJJQQJJHQRRR
.QRQJJJQQJJJQRQ.
QHJQJQ2112QJQHJQ
QJJQ42111124QJJQ
QJQ4211111124QJQ
.Q.42f1221f24.Q.
...43f2222f34...
....433ff334....'''),HN=g('''
.....QQQQQQ.....
.RR.QHJQQJHQ.RR.
RRRQHJJQQJJHQRRR
.QRQJJJQQJJJQRQ.
QHJQJJJQQJJJQHJQ
QJJQJJJQQJJJQJJQ
QJQ4QJJQQJJQ4QJQ
.Q.4QJJQQJJQ4.Q.
....QQQQQQQQ....
.....433334.....'''),HW=g('''
.....QQQQQQ.....
...QQHJJJJJQRR..
..QHJJJJJJJRRRR.
..QJJJJJJJJQRRQ.
..QQ2QJJJJJQHJJQ
...4112QJJJQJJJQ
...41112243QQJJQ
...4f11f234Q.QQ.
...4f22f2334....
....43f33334....'''))
VEST=dict(S=g('''
...43BAAAAB34...
...3.AARAAA.3...
....CAAAARAC....
....CARAAAAC....
.....44..44.....'''),S1=g('''
...43BAAAAB34...
...3.AARAAA.3...
....CAAAARAC....
....CARAAAAC....
.....44.........'''),N=g('''
...43BAAAAB34...
...3.AAAARA.3...
....CARAAAAC....
....CAAAARAC....
.....44..44.....'''),N1=g('''
...43BAAAAB34...
...3.AAAARA.3...
....CARAAAAC....
....CAAAARAC....
.....44.........'''),W=g('''
.....BAAABB.....
.....AA33AB.....
....CARAAARC....
....CAAARAAC....
.....4444.......'''),W1=g('''
.....BAAABB.....
....33A3AAB.....
....CARAAARC....
....CAAARAAC....
....44...44.....'''),W2=g('''
.....BAAABB.....
.....AAA33B.....
....CARAAARC....
....CAAARAAC....
.....44.44......'''))
# gêmeas: vestido de chita rodado, gola branca e dois laços (8 linhas de corpo)
CHITA=dict(HS=g('''
..RR........RR..
.RRRRQQQQQQRRRR.
..RRQHJJJJHQRR..
.QQQHJJQQJJHQQQ.
QHJQJJJQQJJJQHJQ
QJJQJQ2112QJQJJQ
QJJ42111111 24JQ
.QQ4211111124QQ.
...42f1221f24...
...43f2222f34...
....433ff334....'''.replace('1 24JQ','24JJQ')),HN=g('''
..RR........RR..
.RRRRQQQQQQRRRR.
..RRQHJQQJHQRR..
.QQQHJJQQJJHQQQ.
QHJQJJJQQJJJQHJQ
QJJQJJJQQJJJQJJQ
QJJQJJJQQJJJQJJQ
.QQ4QJJQQJJQ4QQ.
...4QJJQQJJQ4...
....QQQQQQQQ....
.....433334.....'''),HW=g('''
...........RR...
.....QQQQQRRRR..
...QQHJJJJJRRQ..
..QHJJJJJJJQHJQ.
..QJJJJJJJJQJJQ.
..QQ2QJJJJJQJJJQ
...4112QJJJQJJJQ
...41112243QQJQ.
...4f11f234Q.Q..
...4f22f2334....
....43f33334....'''),S=g('''
...4Beeee eB4...
..43BAeeeAB34...
..3.CAAAAC.3....
...CAARAAAAC....
..CAAAAARAAAC...
..CARAAAAAARC...
...eeeeeeeee....
.....44..44.....'''),)
CHITA.update(S=g('''
...4BeeeeeeB4...
..43BAeeeeAB34..
..3.CRRRRRRC.3..
...CAAARAAAAC...
..CAARAAAARAAC..
..CAAAARAAAAAC..
..eeeeeeeeeeee..
.....44..44.....'''),N=g('''
...4BeeeeeeB4...
..43BAAAAAAB34..
..3.CRReeRRC.3..
...CAAAeeAAAC...
..CAARAAAARAAC..
..CAAAARAAAAAC..
..eeeeeeeeeeee..
.....44..44.....'''),W=g('''
.....BeeeAB.....
.....BA33AB.....
.....CR33RC.....
....CAAAARAC....
...CAARAAAAAC...
...CAAAARAARC...
...eeeeeeeeee...
.....4444.......'''))
def sem(ls,a): l=ls[:-1]+[a.ljust(16,'.')]; return l
CHITA['S1']=sem(CHITA['S'],'.....44.........'); CHITA['N1']=sem(CHITA['N'],'.....44.........'); CHITA['W1']=sem(CHITA['W'],'....44....44....'); CHITA['W2']=sem(CHITA['W'],'.....44..44.....')
# ---------- boias ----------
CACHO=dict(HS=g('''
.....QQQQQQ.....
...QQJHJJHJQQ...
..QJHJJHJJJHJQ..
..QHJJJJJHJJHQ..
..QJJQHJJQJJJQ..
..4QQ22QQ22QQ4..
..42f1111f1124..
..43f1221f1234..
...432222 334...'''.replace('f1124','2224').replace('f1234','2234').replace('2222 334','22334')),)
CACHO=dict(HS=g('''
.....QQQQQQ.....
...QQJHJJHJQQ...
..QJHJJHJJJHJQ..
..QHJJJJJHJJHQ..
..QJJQHJJQJJJQ..
..4QQ12QQ12QQ4..
..421f1111f124..
..432f1221f234..
...4332222334...'''),HN=g('''
.....QQQQQQ.....
...QQJHJJHJQQ...
..QJHJJHJJJHJQ..
..QHJJJJJHJJHQ..
..QJJHJJJJHJJQ..
..QJJJHJJJJJHQ..
..4QHJJJHJJJQ4..
..4QQJHJJJHQQ4..
....QQQQQQQQ....'''),HW=g('''
.....QQQQQQ.....
...QQJHJJHJQQ...
..QHJJJHJJJHJQ..
..QJJHJJJJHJJQ..
..QQJQQHJJJJHQ..
...4122QQJHJJQ..
...4f11f24QJQ...
...4f12f234Q....
....42233344....'''))
PUFF=dict(HS=g('''
..RR........RR..
.QQRRQQQQQQRRQQ.
QHJQQHJJJJHQQHJQ
QJJQHJJQQJJHQJJQ
.QQQJJQ22QJJQQQ.
..4QQ211112QQ4..
..421f1111f124..
..432f1221f234..
...43322223 34..'''.replace('3 34..','334...')),HN=g('''
..RR........RR..
.QQRRQQQQQQRRQQ.
QHJQQHJQQJHQQHJQ
QJJQHJJQQJJHQJJQ
.QQQJJJQQJJJQQQ.
..QJJJJQQJJJJQ..
..4QJJJQQJJJQ4..
..4QQJJQQJJQQ4..
....QQQQQQQQ....'''),HW=g('''
.........RR.....
.....QQQQRRQQ...
...QQHJJJQHJJQ..
..QHJJJJJQJJJQ..
..QQQJJJJJQQQ...
...4122QJJJJQ...
...4f11f24QJQ...
...4f12f234Q....
....42233344....'''))
# X claro, Y médio, Z escuro da boia; p/b bicho
def boia(b_s,b_w): return dict(S=b_s,N=g('''
.43ZZZZZZZZZZ34.
.4ZXXXXXXXXXXZ4.
.ZXXYYYYYYYYXXZ.
.ZYYYYYYYYYYYYZ.
..ZZYYYYYYYYZZ..
....ZZZZZZZZ....'''),W=b_w)
TUC=boia(g('''
.43ZZZDDDDZZZ34.
.4ZXXDDeeDDXXZ4.
.ZXXXDfeefDXXXZ.
.ZYYYDGGGGDYYYZ.
..ZZYYGFFGYYZZ..
....ZZZGGZZZ....'''),g('''
..DDDZZZZZZZ34..
.DDeDXXXXXXXXZ..
GGDfDXXYYYYXXXZ.
GFFGDYYYYYYYYYZ.
.GGFZYYYYYYYZZ..
...GZZZZZZZZ....'''))
CAP=boia(g('''
.43ZZDZZZZDZZ34.
.4ZXDXXXXXXDXZ4.
.ZXXXfXXXXfXXXZ.
.ZYYYXXXXXXYYYZ.
..ZZYXXDDXXYZZ..
....ZZZZZZZZ....'''),g('''
..DZDZZZZZZZ34..
.ZXXXXXXXXXXXZ..
ZXfXXXXYYYYXXXZ.
ZXXXXYYYYYYYYYZ.
DXXXZYYYYYYYZZ..
.ZZZZZZZZZZZ....'''))
def nada(p,alto=16):
    """boneco na boia; com espuma quando se mexe na água"""
    q=dict(p); 
    for k in 'SNW': q[k+'1']=p[k]
    q['W2']=p['W']; q['sobe']=1; return q
def espuma(o):
    s=o.copy()
    for f in range(9):
        a=o[:,f*16:f*16+16]; t=s[:,f*16:f*16+16]; ys=np.nonzero(a.any(1))[0]; b=ys.max()
        for y in range(b-3,b+2):
            if y>15: continue
            xs=np.nonzero(a[min(y,b)])[0]
            for x in {xs.min()-1,xs.max()+1,xs.min()-2 if f>2 and (y+f)%2 else xs.min()-1}:
                if 0<=x<16: t[y,x]=14
        if b+1<16:
            for x in range(5,11): t[b+1,x]=14
    return s
# ---------- surfistas: deitados na prancha, remando ----------
SURF_S=['''
.4433333333 3344'''.replace(' ','')[1:],]
def surf(cab,mapa):
    P0=dict(S=g('''
.44.433333334.44
43.eXXYYYYXXe.34
4.ZXXXYYYYXXXZ.4
.eZXXXYYYYXXXZe.
.eeZXXYYYYXXZee.
..eeZXXYYXXZee..
....eeZZZZee....'''),N=g('''
..e4ZXXYYXXZ4e..
.e43CAAAAAAC34e.
.e4ZCAAAAAAAZ4e.
.eZXXCAAAACXXZe.
.eeZXXCSSCXXZee.
..eeZX4224XZee..
....ee4ee4ee....'''),W=g('''
..e443CAAAACeee.
.eZZ43CAAAASS4ee
ZXXXX4XXXXXXXXZe
ZYYYYYYYYYYYYYZe
.ZZXXXXXXXXXZZe.
.eeZZZZZZZZZee..
...eeeeeeeee....'''))
    P0['S1']=g('''
4..e433333334e..
34.eXXYYYYXXe44.
.4ZXXXYYYYXXXZ34
.eZXXXYYYYXXXZe4
eeeZXXYYYYXXZeee
.eeeZXXYYXXZeee.
...eeeZZZZeee...''')
    P0['N1']=g('''
44eeZXXYYXXZeee.
.43CAAAAAAAC3e..
.eeZCAAAAAAAZ34.
.eZXXCAAAACXXZe4
eeeZXXCSSCXXZeee
.eeeZX4224XZeee.
...eee4ee4eee...''')
    P0['W1']=g('''
44e4e3CAAAACeee.
.434ZZCAAAASS4ee
ZXXXXXXXXXXXXXZe
ZYYYYYYYYYYYYYZe
.ZZXXXXXXXXXZZee
eeeZZZZZZZZZeee.
..eeeeeeeeeee...''')
    P0['W2']=P0['W']; P0['sobe']=1
    c=dict(cab); c.update(P0); return pinta(32,c,mapa,12)
COQUE=dict(HS=g('''
.....QQQQQQQ....
....QJHJJHJJQ...
....QHJJHJJJQ...
...QQQJJJJQQQ...
..QHJJQQQQJJHQ..
..QJJJJJJJJJJQ..
..4QQ12QQ12QQ4..
..421f1111f124..
..432f1221f234..
...4332222334...'''),HN=g('''
.....QQQQQQQ....
....QJHJJHJJQ...
....QHJJHJJJQ...
....QJJHJJHJQ...
...QQQQQQQQQQ...
..QHJJJJJJJJHQ..
..QJJJJJJJJJJQ..
..4QJJJJJJJJQ4..
..4QQJJJJJJQQ4..
....QQQQQQQQ....'''),HW=g('''
........QQQQQ...
.......QJHJJHQ..
.......QHJJHJQ..
....QQQQQJJJJQ..
..QQHJJJJQQQQ...
..QHJJJJJJJQ....
..QQQQQJJJJQ....
...4122QQJJQ....
...4f11f24QQ....
...4f12f2344....'''))
def m(**k): return {a:int(b,16) for a,b in k.items()}
def pal(k): return [tuple(map(int,l.split())) for l in open(f'{PA}npc_{k}.pal').read().replace('\r','').split('\n')[3:19]]
def ciclista(n):
    a=orig(n)
    if n.endswith('_m'):  # entregador: camisa cinza (já é), capacete claro, cabelo escuro e mochila térmica vermelha
        o=a.copy(); Lh=slice(0,19)
        t=o[Lh]; b=a[Lh]
        for x,y in{8:5,5:14,6:5,9:6,7:6,10:15}.items(): t[b==x]=y
        for f in range(9):
            v=VIS[f]; c=o[:,f*32:f*32+32]; z=a[:,f*32:f*32+32]; top=np.nonzero(z.any(1))[0].min(); d=top-11
            if v=='N': bx=(11,20,17+d,24+d)
            elif v=='W': bx=(19,27,15+d,23+d)
            else: bx=None
            if bx:
                x0,x1,y0,y1=bx
                for y in range(y0,y1+1):
                    for x in range(x0,x1+1):
                        bd=y in(y0,y1) or x in(x0,x1); c[y,x]=13 if bd else 14 if y==y0+1 else 12 if x>=x1-1 or y>=y1-1 else 11
                c[y0+4:y0+6,(x0+x1)//2:(x0+x1)//2+2]=14
            else:
                for y in range(17+d,23+d):
                    for x in(9,22): 
                        if z[y,x]==0: c[y,x]=12
        return o
    o=a.copy() # ciclista: capacete branco, uniforme azul com faixa rosa, rabo de cavalo escuro
    for f in range(9):
        z=a[:,f*32:f*32+32]; c=o[:,f*32:f*32+32]; top=np.nonzero(z.any(1))[0].min(); t=c[:top+9]; b=z[:top+9]
        for x,y in{9:14,8:14,6:14,5:8,7:9,10:10}.items(): t[b==x]=y
        B=c[top+9:]; Z=z[top+9:]
        B[:5][Z[:5]==10]=9
    return o
def vovo():
    a=orig('hot_springs_old_woman'); o=a.copy()
    for f in range(9):
        z=a[:,f*16:f*16+16]; c=o[:,f*16:f*16+16]; top=np.nonzero(z.any(1))[0].min()
        c[top:top+3]=0
        t=c[top+2:top+(9 if VIS[f]=='N' else 5)]; 
        if VIS[f]!='N': c[top+2,5:11]=10; t[0,4]=10; t[0,11]=10
        else: c[top+2,4:12]=10
        for x,y in{11:8,12:9,13:10}.items(): t[t==x]=y
        for y,x in((3,6),(4,9),(4,4),(3,10)): 
            if c[top+y,x] in(8,9): c[top+y,x]=14
    return o
def tudo():
    r={}
    p2=dict(K='a',L='8',M='9',Q='d',A='5',B='6',C='7',R='9',T='a')
    r['ninja_boy']=(2,pinta(16,{**SACI,**PERNETA,'sobe':0},m(**p2),0))
    r['little_boy']=(3,pinta(16,{**MOLEQUE,**CORPO,'sobe':0},m(Q='f',J='4',H='3',A='8',B='9',C='6',R='e'),0))
    r['little_girl']=(2,pinta(16,{**MENINA,**VEST,'sobe':0},m(Q='d',J='c',H='b',A='5',B='6',C='7',R='9'),0))
    r['twin']=(2,pinta(32,{**CHITA,'sobe':1},m(Q='d',J='c',H='b',A='5',B='6',C='7',R='9'),12))
    t=pinta(16,nada({**CACHO,**TUC}),m(Q='d',J='c',H='b',X='5',Y='6',Z='7',D='f',G='9',F='6'),0)
    r['tuber_m']=(2,t); r['tuber_m_swimming']=(2,espuma(t))
    r['tuber_f']=(1,pinta(16,nada({**PUFF,**CAP}),m(Q='f',J='d',H='c',X='b',Y='c',Z='d',D='d',R='6'),0))
    r['swimmer_m']=(1,surf(CACHO,m(Q='d',J='c',H='b',X='e',Y='6',Z='a',A='8',B='9',C='a',S='b')))
    r['swimmer_f']=(2,surf(COQUE,m(Q='f',J='d',H='c',X='5',Y='e',Z='7',A='8',B='9',C='a',S='a')))
    r['cycling_triathlete_m']=(3,ciclista('cycling_triathlete_m')); r['cycling_triathlete_f']=(1,ciclista('cycling_triathlete_f')); r['hot_springs_old_woman']=(4,vovo())
    return r
def menina_da_boia():
    f=R+'graphics/trainers/front_pics/tuber_f.png'; i=Image.open(f); a=np.array(i); p=i.getpalette()[:48]
    if p[6:9]==[255,120,176]: return
    for k,c in{2:(255,120,176),11:(216,72,136),10:(152,40,96),14:(80,24,48),4:(224,32,48),6:(152,8,32)}.items(): p[3*k:3*k+3]=c
    pf=[l.ljust(8,'.') for l in ('.44.44','.44644','..f1f.','.f7ff1.','1f7f7f1','1ff7ff1','.1f7f1.','..111..')]
    for x0,esp in((20,1),(35,0)):
        for y,l in enumerate(pf):
            for x,c in enumerate(l[:7][::-1] if esp else l[:7]):
                if c!='.': a[14+y,x0+x]=int(c,16)
    n=Image.fromarray(a,'P'); n.putpalette(p); n.save(f,bits=4)
TAG={'NinjaBoy':2,'LittleBoy':3}
def main():
    menina_da_boia(); r=tudo()
    for n,(k,a) in r.items():
        i=Image.fromarray(a.astype('uint8'),'P'); i.putpalette([v for c in pal(k) for v in c]); i.save(P+n+'.png',bits=4)
    f=R+'src/data/object_events/object_event_graphics_info.h'; t=open(f).read()
    for n,k in TAG.items(): t=re.sub(r'(gObjectEventGraphicsInfo_%s = \{.*?PAL_TAG_NPC_)\d(.*?PALSLOT_NPC_)\d'%n,r'\g<1>%d\g<2>%d'%(k,k),t,count=1,flags=re.S)
    open(f,'w').write(t); return r
if __name__=='__main__':
    r=main(); W=Image.new('RGB',(300*4,len(r)*34*4//2+40),(120,170,110)); y=[0,0]
    for q,n in enumerate(r):
        i=Image.open(P+n+'.png'); h=i.height; w=i.width; v=i.crop((0,0,min(w,160 if w>144 else 144),h)); mk=v.point(lambda x:255 if x else 0).convert('L'); m2=Image.fromarray((np.array(v)>0).astype('uint8')*255); c=q%2
        W.paste(v.convert('RGB').resize((v.width*4,h*4),0),(c*600+5,y[c]),m2.resize((v.width*4,h*4),0)); y[c]+=max(h,18)*4+4
    W.crop((0,0,1200,max(y))).save(AQ+'v/criancas.png')
