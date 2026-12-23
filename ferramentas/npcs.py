# npcs.py [pasta]: redesenha o povo do mapa. Corpo (passos) do sprite base + cabeça, cabelo, chapéu e roupa próprios; 4 tons de pele
import sys,os,re,subprocess
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
R=(sys.argv[1] if len(sys.argv)>1 else '/home/user/pokemon-brasil').rstrip('/')+'/'
G=R+'graphics/object_events/'; P=G+'pics/people/'; BASE='09791b20'
# --- pele por paleta: 1 parda, 2 morena, 3 negra, 4 clara ---
PELE={1:[(247,205,164),(230,172,123),(189,123,82),(98,57,49)],2:[(222,164,115),(197,131,82),(148,90,57),(82,41,32)],3:[(164,107,74),(131,82,57),(98,57,41),(49,24,24)],4:[(255,222,189),(247,197,156),(214,148,115),(123,65,57)]}
EXTRA={2:{11:(164,106,66),12:(106,65,41),13:(41,24,24)},1:{11:(197,156,98),12:(131,90,57),13:(57,41,32)}}
def h(s): return [l.ljust(16,'.')[:16] for l in s.strip('\n').split('\n')]
def esp(l): return l[::-1]
CAB={'S':(11,h('''
......4444......
....44111144....
...4111111114...
..411111111114..
..411111111114..
..411111111114..
.43211111111234.
.43211111111234.
.43211f11f11234.
..4332f22f2334..
...4332222334...''')),'N':(11,h('''
......4444......
....44222244....
...4222222224...
..422222222224..
..422222222224..
..422222222224..
..422222222224..
.43222222222234.
.43222222222234.
..433222222334..
...4433333344...''')),'W':(11,h('''
.....44444......
...4411112244...
..411111122224..
..411111112224..
..411111111224..
..411111111224..
..411111111224..
..411111122224..
..421f11212224..
..432f22313224..
...4333332334...'''))}
C1='''
.....kkkkkk.....
...kkmlllmmkk...
..kmmllmmmmmmk..
..kmmmmmmmmmmk..'''
CURTO={'S':(11,h(C1+'''
..kmmkmmkmmmmk..
..kmk.kk.kkkmk..
..kk........kk..
...k........k...''')),'W':(11,h(C1+'''
..kkmmmmmmmmmk..
...k.kkmmmmmmk..
.......kmmmmmk..
.......kkmmmmk..
.........kmmkk..
..........kkk...''')),'N':(11,h(C1+'''
..kmmmmmmmmmmk..
..kmmmmmmmmmmk..
..kmmmmmmmmmmk..
..kkmmmmmmmmkk..
...kkmkmmkmkk...
....k.kkkk.k....'''))}
LONGO={'S':(11,h(C1+'''
..kmmmkmmkmmmk..
..kmmk.kk.kmmk..
.kmmk......kmmk.
.kmmk......kmmk.
.kmkk......kkmk.
.kmmk......kmmk.
.kmmkk....kkmmk.
.kmmk......kmmk.
..kmk......kmk..
..kkk......kkk..''')),'W':(11,h(C1+'''
..kmmmmmmmmmmk..
..kkkkmmmmmmmkk.
......kmmmmmmmk.
......kmmmmmmmk.
.......kmmmmmmk.
.......kkmmmmmk.
........kmmmmmk.
........kmmmmkk.
........kmmmkk..
.........kkkk...''')),'N':(11,h(C1+'''
..kmmmmmmmmmmk..
.kmmmmmmmmmmmmk.
.kmmmmmmmmmmmmk.
.kmmmmmmmmmmmmk.
.kmmmmmmmmmmmmk.
.kmmlmmmmmmlmmk.
.kmmmmmmmmmmmmk.
.kmmmmmmmmmmmmk.
..kmmkmmmmkmmk..
...kkkkmmkkkk...'''))}
C2='''
.....kkkkkk.....
...kkmmlmmmkk...
..kmlmmmlmmmmk..
.kmmmmlmmmmlmmk.
.kmlmmmmmmmmmmk.
kmmmmmmlmmmlmmmk
kmmlmmmmmmmmmmmk'''
AFRO={'S':(8,h(C2+'''
kmmmmkkkkkkmmmmk
kmmmk......kmmmk
.kmmk......kmmk.
.kkk........kkk.''')),'W':(8,h(C2+'''
.kkkkmmmmmmmlmmk
......kmmmmmmmmk
.......kmmlmmmk.
.......kmmmmmkk.
........kkkkk...''')),'N':(8,h(C2+'''
kmmmmmmlmmmmmmmk
kmmmlmmmmmmlmmmk
.kmmmmmlmmmmmmk.
.kkmmmmmmmmmmkk.
...kkkmmmmkkk...
......kkkk......'''))}
CACHO={'S':(10,h('''
.....kkkkkk.....
...kkmlmmlmkk...
..kmlmmmmmmlmk..
.kmmmmlmmlmmmmk.
.kmlmmmmmmmmlmk.
kmmmkkmkkmkkmmmk
kmlmk......kmlmk
kmmkk......kkmmk
.kmmk......kmmk.
kmlmk......kmlmk
kmmkk......kkmmk
.kmmk......kmmk.
.kmkk......kkmk.
..kk........kk..''')),'W':(10,h('''
.....kkkkkk.....
...kkmlmmlmkk...
..kmlmmmmmmlmkk.
..kmmmlmmlmmmmmk
..kmlmmmmmmmlmmk
..kkmkkmmmmmmmmk
......kmmlmmmlmk
......kmmmmmmmkk
.......kmmmlmmmk
.......kmlmmmmmk
.......kkmmmlmkk
........kmmmmmmk
........kkmmkkk.
..........kk....''')),'N':(10,h('''
.....kkkkkk.....
...kkmlmmlmkk...
..kmlmmmmmmlmk..
.kmmmmlmmlmmmmk.
.kmlmmmmmmmmlmk.
kmmmmmlmmlmmmmmk
kmlmmmmmmmmmmlmk
kmmmmlmmmmlmmmmk
.kmmmmmlmmmmmmk.
kmlmmmmmmmlmmlmk
kmmmmlmmmmmmmmmk
.kmmmmmmlmmmmmk.
.kkmmkmmmmkmmkk.
...kk.kkkk.kk...'''))}
def soma(b,**k):
    o={}
    for v,(y,l) in b.items():
        g=[['.']*16 for _ in range(32)]
        for dy,s in enumerate(l):
            for x,c in enumerate(s):
                if c!='.': g[y+dy][x]=c
        if v in k:
            y2,t=k[v]
            for dy,s in enumerate(h(t)):
                for x,c in enumerate(s):
                    if c!='.': g[y2+dy][x]=c
        o[v]=(0,[''.join(r) for r in g])
    return o
RABO=soma(CURTO,N=(14,'''
......kRRk......
......kmmk......
.....kmlmmk.....
.....kmmmmk.....
.....kmmmmk.....
.....kmlmmk.....
.....kmmmmk.....
......kmmk......
......kmmk......
.......kk.......'''),W=(13,'''
.............kk.
............Rmmk
............Rmmk
.............kmk
.............kmk
.............kmk
.............kmk
..............k.'''))
TRANCA=soma(CURTO,S=(17,'''
.kmk........kmk.
.kmk........kmk.
..k..........k..
.kmk........kmk.
.klk........klk.
..k..........k..
.kmk........kmk.
.klk........klk.
.RRR........RRR.
..k..........k..'''),N=(17,'''
.kmk........kmk.
.kmk........kmk.
.klk........klk.
.kmk........kmk.
.klk........klk.
.kmk........kmk.
.klk........klk.
.RRR........RRR.
..k..........k..'''),W=(17,'''
.........kmmk...
.........klmk...
.........kmmk...
.........klmk...
.........kmmk...
.........klmk...
.........RRRk...
..........kk....'''))
COQUE=soma(CURTO,**{v:(8,'''
......kkkk......
.....kmlmmk.....
.....kmmmmk.....''') for v in 'SNW'})
MULLET=soma(CURTO,S=(17,'''
..kk........kk..
..kmk......kmk..
..kk........kk..
..kk........kk..
..kmk......kmk..
...k........k...'''),N=(18,'''
..kmmmmmmmmmmk..
...kmmmmmmmmk...
...kmmlmmlmmk...
...kmmmmmmmmk...
....kkmkkmkk....'''),W=(18,'''
.......kkmmmmk..
.........kmmmk..
.........kmmmkk.
..........kmmmk.
..........kkkk..'''))
CARECA={'S':(15,h('''
..k..........k..
..kk........kk..
..kk........kk..
..kk........kk..''')),'W':(16,h('''
........kmmmmk..
........kmmmmk..
........kkmmmk..
..........mmk...''')),'N':(15,h('''
..k..........k..
..kmmmmmmmmmmk..
..kmmmmmmmmmmk..
..kkmmmmmmmmkk..
...kkkkkkkkkk...'''))}
VELHA=soma(COQUE)
CAB_E=dict(curto=CURTO,longo=LONGO,afro=AFRO,cacho=CACHO,rabo=RABO,tranca=TRANCA,coque=COQUE,mullet=MULLET,careca=CARECA,liso={v:(0,['.'*16]) for v in 'SNW'})
def tri(a,w=None,n=None): return {'S':(a[0],h(a[1])),'W':(w or a)and((w or a)[0],h((w or a)[1])),'N':((n or a)[0],h((n or a)[1]))}
PALHA=(9,'''
.....KKKKKK.....
....KLLLLMMK....
...KLLLLLLMMK...
...KLLLLLLMMK...
...KRRRRRRRRK...
.KKLLLLLLLLMMKK.
KLLLLLLLLLLLMMMK
KKKKMMMMMMMMKKKK''')
BOI=(8,'''
....KKK..KKK....
...KLLLKKLLMK...
...KLLLLLLLMK...
...KLLLLLLLMK...
KK.KRRRRRRRRK.KK
KLKKLLLLLLLMKKMK
KLLLLLLLLLLLLMMK
.KMMMMMMMMMMMMK.
..KKKKKKKKKKKK..''')
CANG=(7,'''
...KKKKKKKKKK...
..KMLLLwwLLLMK..
.KMLwLwLLwLwLMK.
.KMLLwLLLLwLLMK.
KMMLLLwwwwLLLMMK
KMMMMMMMMMMMMMMK
.KKKKKKKKKKKKKK.
..KRRRRRRRRRRK..
..KKKKKKKKKKKK..''')
BONE=(10,'''
.....KKKKKK.....
...KKLLLLMMKK...
..KLLLLLLLMMMK..
..KLLLRRLLMMMK..
..KMMMMMMMMMMK..
..KLLLLLLLLLLK..
...KKKKKKKKKK...''')
BONEW=(10,'''
.....KKKKKK.....
...KKLLLLMMKK...
..KLLLLLLLMMMK..
..KLRLLLLMMMMK..
.KKMMMMMMMMMMK..
KLLLMKKKKKKKKK..
KKKKK...........''')
BONEN=(10,'''
.....KKKKKK.....
...KKLLLLMMKK...
..KLLLLLLLMMMK..
..KLLLLLLLMMMK..
..KMMMMMMMMMMK..
..KKKKKKKKKKKK..''')
TURB=(7,'''
......KKKK......
....KKLLMMKK....
...KLLMLLMLMK...
..KLLMLLMLLMMK..
..KLMLLMLLMLMK..
..KMLLMLLMLLMK..
..KLLMLLMLLMMK..
..KRRRRRRRRRRK..
...KKKKKKKKKK...''')
LENCO=(11,'''
.....KKKKKK.....
...KKLRLLRMKK...
..KLLLLRLLLRMK..
..KRLLLLLRLLMK..
..KKKKKKKKKKKK..''')
QUEPE=(9,'''
...KKKKKKKKKK...
..KLLLLLLLLLMK..
..KLLLLRRLLLMK..
...KMMMMMMMMK...
...KKKKKKKKKK...
..KKKKKKKKKKKK..''')
CAPAC=(9,'''
.....KKKKKK.....
...KKLLRRMMKK...
..KLLLLRRMMMMK..
..KLLLLRRMMMMK..
..KLLLLRRMMMMK..
.KMMMMMMMMMMMMK.
.KKKKKKKKKKKKKK.''')
COCAR=(5,'''
..K...K..K...K..
.KLK.KRKKRK.KLK.
.KLwKKRwwRKKwLK.
KRKLwKRwwRKwLKRK
KRwKLwRwwRwLKwRK
.KRwLLRwwRLLwRK.
..KRLLLRRLLLRK..
..KKKKKKKKKKKK..
...MwMwMwMwMw...''')
CHEF=(7,'''
...KKKKKKKKKK...
..KLLLLLLLLLMK..
..KLLLLLLLLLMK..
..KLLLLLLLLLMK..
...KLLLLLLLMK...
...KMMMMMMMMK...
...KKKKKKKKKK...''')
FLOR=(11,'''
.........RRR....
........RRLRR...
.........RRR....
..........R.....''')
LACO=(9,'''
...RR......RR...
..RRRR....RRRR..
...RRR....RRR...''')
GORRO=(6,'''
........KKK.....
......KKLLMK....
.....KLLLLMMK...
....KLLLLLMMMK..
...KLLLLLLLMMK..
..KLLLLLLLLMMMK.
..KLLLLLLLLMMMK.
..KRRRRRRRRRRRK.
...KKKKKKKKKKK..''')
CHIFRE=(8,'''
.K............K.
KLK..KKKKKK..KLK
KLLKKLLLLMMKKLLK
.KLLLLLLLLMMLLK.
..KKLLLLLLMMKK..
..KLLLLLLLLMMK..
..KRRRRRRRRRRK..
..KKKKKKKKKKKK..''')
BOINA=(9,'''
.....KKKKKKKK...
...KKLLLLLLMMK..
..KLLLLLLLLMMMK.
..KLLLLLLLLMMMK.
..KMMMMMMMMMMK..
...KKKKKKKKKK...''')
FAIXA=(14,'''
..RRRRRRRRRRRR..''')
OCUL=(19,'''
.....KwKKwK.....''')
OCUL2=(19,'''
.....KKKKKK.....''')
CHAP=dict(palha=tri(PALHA),boi=tri(BOI),cang=tri(CANG),bone=tri(BONE,BONEW,BONEN),turb=tri(TURB),lenco=tri(LENCO),quepe=tri(QUEPE),capac=tri(CAPAC),cocar=tri(COCAR),chef=tri(CHEF),flor=tri(FLOR),laco=tri(LACO),gorro=tri(GORRO),chifre=tri(CHIFRE),boina=tri(BOINA),faixa=tri(FAIXA))
NADA=(0,'................')
EXT=dict(oculos={'S':(18,h('''
....kkkkkkkk....
....kwfkkfwk....
.....kk..kk.....''')),'W':(18,h('''
..kkkkkkkk......
..kwfkw.........
...kk...........''')),'N':(0,['.'*16])},
barba={'S':(20,h('''
...mm.f..f.mm...
...kmmmmmmmmk...''')),'W':(20,h('''
......mmmm......
...kmmmmmm......''')),'N':(0,['.'*16])},
bigode={'S':(20,h('''
.....fmmmmf.....''')),'W':(20,h('''
...mmmm.........''')),'N':(0,['.'*16])},
escuro={'S':(18,h('''
...kkkkkkkkkk...
....kmkkkkmk....
.....kk..kk.....''')),'W':(18,h('''
..kkkkkkkkk.....
..kmkk..........
...kk...........''')),'N':(0,['.'*16])},
pintura={'S':(20,h('''
....RR....RR....''')),'W':(20,h('''
....RRR.........''')),'N':(0,['.'*16])})
# cores: trios (claro, médio, escuro) em cada paleta
T={1:dict(rosa=(5,6,7),azul=(8,9,10),caqui=(11,12,13),branco=(14,8,9),preto=(10,13,15),castanho=(11,12,13),jeans=(9,10,15)),
2:dict(amarelo=(5,6,7),vermelho=(8,9,10),marrom=(11,12,13),branco=(14,11,12),preto=(12,13,15),castanho=(11,12,13),loiro=(5,6,7),jeans=(12,13,15),palha=(5,6,7)),
3:dict(cinza=(5,6,7),verde=(8,9,10),ferrugem=(11,12,13),branco=(14,5,6),preto=(7,15,15),castanho=(12,13,15),grisalho=(14,5,6),jeans=(6,7,15)),
4:dict(azul=(5,6,7),magenta=(8,9,10),cinza=(11,12,13),branco=(14,11,12),preto=(6,7,15),castanho=(3,4,15),grisalho=(14,11,12),jeans=(5,6,7),palha=(1,2,4),grafite=(12,13,15))}
GR={'A':(5,6,7),'B':(8,9,10),'C':(11,12,13)}
_c={}
def orig(n):
    if n not in _c:
        import io; d=subprocess.run(['git','-C',R,'show',f'{BASE}:graphics/object_events/pics/people/{n}.png'],capture_output=True).stdout
        if not d: d=open(AQ+'npc_base/'+n+'.png','rb').read()
        _c[n]=Image.open(io.BytesIO(d))
    return _c[n]
VIS='SNWSSNNWW'
def monta(pal,corpo,roupa,cab,cor,ch=None,cch=None,ext='',fita=None,listra=None):
    b=orig(corpo); o=Image.new('P',b.size,0); t=T[pal]; mp={}
    for g,c in roupa.items():
        if g=='W': mp[14]=t[c][0]; continue
        for i,j in zip(GR[g],t[c]): mp[i]=j
    hc=t[cor]; cc=t[cch or cor]; ft=t[fita][1] if fita else hc[2]
    let=dict(k=hc[2],m=hc[1],l=hc[0],K=cc[2],M=cc[1],L=cc[0],R=ft,w=14,f=15,**{str(i):i for i in range(1,5)})
    for f in range(b.size[0]//16):
        v=VIS[f]; dy=0 if f<3 else 1
        for y in range(21+dy,32):
            for x in range(16):
                q=b.getpixel((f*16+x,y))%16
                if y==21+dy and q not in(0,15,4): continue
                if q: q=mp.get(q,q)
                if listra and q in t[listra[0]][:2] and y<28+dy:
                    k=x//2 if v=='W' else (x if x<8 else 15-x)//2
                    if k%2: q=t[listra[1]][0 if q==t[listra[0]][0] else 1]
                if q: o.putpixel((f*16+x,y),q)
        cam=[CAB[v],CAB_E[cab][v]]+[EXT[e][v] for e in ext.split() if e!='longe']+([CHAP[ch][v]] if ch else [])
        # sob o chapéu o cabelo não aparece acima da aba
        for n,(y0,ls) in enumerate(cam):
            for j,l in enumerate(ls):
                y=y0+j+dy
                if n and ch and n==1 and ch not in('flor','laco','faixa') and y0+j<CHAP[ch][v][0]+len(CHAP[ch][v][1])-2: continue
                for x,c in enumerate(l):
                    if c!='.' and y<32: o.putpixel((f*16+x,y),let[c])
    return o
# nome: (paleta, corpo base, {grupo:cor}, cabelo, cor, chapéu, cor, extras, fita, listra)
N={
'boy_1':(3,'boy_1',{'A':'branco','B':'verde','C':'preto'},'curto','preto'),
'boy_2':(1,'boy_1',{'A':'azul','B':'caqui','C':'caqui'},'cacho','castanho'),
'boy_3':(4,'boy_1',{'A':'magenta','B':'azul','C':'grafite'},'curto','castanho','bone','azul','','branco'),
'girl_1':(2,'woman_3',{},'rabo','preto',None,None,'','amarelo'),
'girl_2':(3,'woman_2',{'C':'cinza'},'afro','preto','flor','ferrugem','','ferrugem'),
'girl_3':(2,'woman_3',{'A':'vermelho','B':'amarelo'},'tranca','castanho',None,None,'','vermelho'),
'rich_boy':(3,'man_2',{'B':'branco','A':'verde'},'curto','castanho'),
'woman_1':(1,'mom',{'B':'azul','A':'caqui','C':'caqui'},'longo','preto'),
'woman_2':(3,'woman_2',{'C':'ferrugem'},'coque','preto','turb','branco','','ferrugem'),
'woman_3':(2,'woman_3',{},'longo','castanho'),
'woman_4':(1,'mom',{'B':'rosa','A':'azul','C':'azul'},'cacho','castanho','flor','rosa','','rosa'),
'woman_5':(2,'woman_3',{'A':'branco','B':'vermelho'},'cacho','preto'),
'fat_man':(1,'fat_man',{'B':'azul'},'curto','preto','palha','caqui','bigode','azul'),
'pokefan_f':(2,'woman_3',{'A':'amarelo','B':'amarelo'},'coque','castanho','lenco','vermelho','','amarelo'),
'pokefan_m':(2,'man_1',{'A':'amarelo','B':'amarelo','C':'marrom','W':'amarelo'},'curto','preto',None,None,'bigode',None,('amarelo','vermelho')),
'man_1':(3,'man_1',{'A':'branco','B':'branco','C':'ferrugem'},'careca','grisalho',None,None,'bigode'),
'man_2':(3,'man_2',{'B':'ferrugem','A':'branco'},'curto','preto','boi','castanho','barba','ferrugem'),
'man_3':(2,'boy_1',{'A':'vermelho','B':'marrom','C':'marrom'},'afro','preto'),
'man_4':(4,'boy_1',{'A':'branco','B':'jeans','C':'grafite'},'curto','preto',None,None,'barba'),
'man_5':(2,'boy_1',{'A':'amarelo','B':'jeans','C':'marrom'},'curto','loiro','bone','vermelho','','amarelo'),
'expert_m':(4,'expert_m',{},'careca','grisalho','palha','palha','barba','magenta'),
'expert_f':(4,'expert_f',{},'coque','grisalho',None,None,'oculos'),
'old_man':(4,'old_man',{},'careca','grisalho','boina','grafite','bigode'),
'old_woman':(3,'old_woman',{},'coque','grisalho','lenco','ferrugem','','branco'),
'cook':(3,'cook',{},'curto','preto','chef','branco'),
'link_receptionist':(3,'mom',{'B':'verde','A':'branco','C':'branco'},'rabo','preto',None,None,'','verde'),
'union_room_attendant':(3,'mom',{'B':'verde','A':'verde','C':'branco'},'coque','preto'),
'mart_employee':(1,'mart_employee',{'C':'caqui'},'curto','preto','bone','azul','','branco'),
'rooftop_sale_woman':(1,'mart_employee',{'C':'caqui'},'rabo','preto','lenco','rosa','','branco'),
'teala':(1,'mom',{'B':'rosa','A':'rosa','C':'rosa'},'longo','castanho',None,None,''),
'camper':(3,'boy_1',{'A':'verde','B':'ferrugem','C':'castanho'},'curto','preto','boi','verde','','ferrugem'),
'picnicker':(3,'woman_2',{'B':'ferrugem','C':'verde'},'tranca','preto','palha','ferrugem','','verde'),
'youngster':(1,'boy_1',{'A':'azul','B':'caqui','C':'caqui'},'curto','castanho','bone','azul','','rosa'),
'bug_catcher':(1,'boy_1',{'A':'caqui','B':'azul','C':'caqui'},'curto','preto','palha','caqui','','azul'),
'psychic_m':(4,'boy_1',{'A':'branco','B':'branco','C':'cinza'},'longo','preto',None,None,'barba'),
'school_kid_m':(1,'school_kid_m',{},'curto','preto',None,None,'oculos'),
'maniac':(4,'maniac',{},'curto','preto',None,None,'oculos'),
'hex_maniac':(4,'mom',{'B':'grafite','A':'magenta','C':'grafite'},'cacho','grisalho','lenco','magenta'),
'black_belt':(3,'boy_1',{'A':'branco','B':'branco','C':'preto'},'curto','preto',None,None,'','branco'),
'beauty':(3,'woman_2',{'B':'verde','C':'verde'},'cacho','preto','cocar','verde','','ferrugem'),
'lass':(4,'mom',{'B':'branco','A':'azul','C':'azul'},'rabo','castanho',None,None,'','magenta'),
'gentleman':(3,'man_2',{'B':'branco','A':'branco'},'curto','grisalho','boi','branco','bigode','ferrugem'),
'sailor':(1,'sailor',{},'curto','preto','quepe','branco','barba','azul'),
'fisherman':(2,'fisherman',{'B':'marrom'},'curto','preto','palha','palha','bigode','vermelho'),
'hiker':(1,'fat_man',{'B':'caqui','C':'jeans'},'curto','castanho','boi','caqui','barba','azul'),
'running_triathlete_m':(4,'boy_1',{'A':'azul','B':'grafite','C':'branco'},'curto','preto','faixa','azul','','magenta'),
'running_triathlete_f':(2,'boy_1',{'A':'amarelo','B':'vermelho','C':'branco'},'rabo','preto','faixa','amarelo','','amarelo'),
'nurse':(1,'nurse',{},'coque','preto','quepe','branco','','rosa'),
'prof_birch':(1,'scientist_2',{},'curto','castanho','palha','caqui','barba','azul'),
'reporter_m':(4,'reporter_m',{},'curto','preto',None,None,'oculos'),
'reporter_f':(4,'mom',{'B':'azul','A':'branco','C':'azul'},'longo','preto'),
'artist':(4,'cook',{},'mullet','castanho','boina','magenta','bigode'),
'cameraman':(4,'boy_1',{'A':'grafite','B':'grafite','C':'cinza'},'curto','preto','bone','grafite','barba','magenta'),
'scientist_1':(3,'scientist_1',{},'afro','preto',None,None,'oculos'),
'scientist_2':(1,'scientist_2',{},'curto','castanho',None,None,'oculos'),
'devon_employee':(2,'devon_employee',{},'curto','preto','capac','amarelo','','branco'),
'mystery_event_deliveryman':(1,'mystery_event_deliveryman',{},'curto','preto','bone','azul','','branco'),
'contest_judge':(3,'man_2',{'B':'ferrugem','A':'verde'},'curto','grisalho',None,None,'barba'),
'gameboy_kid':(3,'gameboy_kid',{},'curto','preto','bone','verde','','branco'),
'mom':(4,'mom',{'B':'magenta'},'longo','castanho','flor','magenta','','magenta'),
'scott':(1,'scott',{'C':'caqui'},'curto','castanho','boi','branco','escuro','azul'),
'wally':(1,'boy_1',{'A':'azul','B':'caqui','C':'branco'},'curto','castanho'),
'steven':(4,'juan_',{},'curto','grisalho'),
'wallace':(4,'boy_1',{'A':'branco','B':'branco','C':'grafite'},'longo','preto'),
'mauville_old_man_1':(1,'mauville_old_man_1',{},'careca','branco','palha','caqui','barba','rosa'),
'mauville_old_man_2':(1,'mauville_old_man_2',{},'coque','branco','lenco','rosa','','azul'),
# líderes
'gym_leaders/roxanne':(1,'mom',{'B':'rosa','A':'caqui','C':'caqui'},'longo','castanho','palha','caqui','','rosa'),
'gym_leaders/brawly':(3,'boy_1',{'A':'branco','B':'branco','C':'branco'},'curto','preto','lenco','branco','barba','branco'),
'gym_leaders/wattson':(1,'fat_man',{'B':'azul','C':'azul'},'curto','castanho','capac','caqui','bigode','branco'),
'gym_leaders/flannery':(2,'boy_1',{'A':'vermelho','B':'marrom','C':'preto'},'cacho','castanho','lenco','vermelho','','amarelo'),
'gym_leaders/norman':(4,'man_2',{'B':'branco','A':'grafite'},'curto','preto','boi','grafite','barba','magenta'),
'gym_leaders/winona':(1,'mom',{'B':'branco','A':'caqui','C':'caqui'},'longo','preto','cocar','azul','pintura','rosa'),
'gym_leaders/tate':(2,'boy_1',{'A':'vermelho','B':'jeans','C':'amarelo'},'curto','preto','capac','vermelho','','amarelo'),
'gym_leaders/liza':(2,'boy_1',{'A':'vermelho','B':'jeans','C':'amarelo'},'rabo','preto','capac','vermelho','','amarelo'),
'gym_leaders/juan':(4,'juan_',{'A':'azul','B':'azul','C':'azul'},'curto','grisalho','boi','grafite','barba','magenta'),
# elite
'elite_four/sidney':(2,'man_2_',{'B':'marrom','A':'branco'},'longo','preto','boi','marrom','','preto'),
'elite_four/phoebe':(3,'woman_2',{'B':'ferrugem','C':'ferrugem'},'coque','preto','turb','cinza','','ferrugem'),
'elite_four/glacia':(1,'mom',{'B':'branco','A':'caqui','C':'jeans'},'curto','branco',None,None,''),
'elite_four/drake':(3,'man_2',{'B':'jeans','A':'branco'},'curto','grisalho','palha','ferrugem','barba','branco'),
# organizações
'team_magma/magma_member_m':(2,'boy_1',{'A':'vermelho','B':'jeans','C':'marrom'},'curto','preto','palha','marrom','barba','vermelho',('vermelho','preto')),
'team_magma/magma_member_f':(2,'boy_1',{'A':'vermelho','B':'jeans','C':'marrom'},'longo','preto','boi','marrom','','vermelho',('vermelho','preto')),
'team_magma/maxie':(2,'man_2_',{'B':'vermelho','A':'marrom'},'curto','castanho','boi','preto','barba','vermelho'),
'team_aqua/aqua_member_m':(1,'boy_1',{'A':'azul','B':'jeans','C':'branco'},'mullet','preto',None,None,'',None,('azul','branco')),
'team_aqua/aqua_member_f':(1,'boy_1',{'A':'azul','B':'jeans','C':'branco'},'longo','castanho','boina','azul','',None,('azul','branco')),
'team_aqua/archie':(1,'man_2_1',{'B':'azul','A':'branco'},'mullet','branco',None,None,'',None),
# arenas
'frontier_brains/anabel':(4,'mom',{'B':'branco','A':'branco','C':'cinza'},'coque','preto','flor','magenta','','magenta'),
'frontier_brains/tucker':(1,'boy_1',{'A':'rosa','B':'azul','C':'caqui'},'cacho','castanho','cocar','rosa','','azul'),
'frontier_brains/spenser':(1,'expert_m1',{},'careca','branco','palha','caqui','barba','rosa'),
'frontier_brains/greta':(1,'boy_1',{'A':'rosa','B':'caqui','C':'azul'},'tranca','castanho','boina','rosa','','azul'),
'frontier_brains/noland':(3,'man_2',{'B':'jeans','A':'cinza'},'curto','preto','bone','jeans','barba','ferrugem'),
'frontier_brains/lucy':(4,'mom',{'B':'grafite','A':'grafite','C':'grafite'},'longo','preto','lenco','grafite'),
'frontier_brains/brandon':(3,'camper',{'B':'castanho'},'curto','castanho','boi','ferrugem','barba','verde'),
'lucrecia':(1,'mom',{'B':'azul','A':'azul','C':'branco'},'curto','preto','flor','rosa','','rosa'),
'el_tanque':(1,'fat_man',{'B':'azul','C':'jeans'},'mullet','castanho',None,None,'barba',None,('azul','branco')),
'ticao':(2,'boy_1',{'A':'amarelo','B':'vermelho','C':'marrom'},'cacho','preto','faixa','vermelho','barba','vermelho'),
'craudin':(1,'boy_1',{'A':'azul','B':'branco','C':'caqui'},'curto','castanho','bone','branco','','azul',('azul','branco')),
}
ALIAS={'juan_':'gym_leaders/juan','man_2_':('man_2',{8:8}),'man_2_1':('man_2',{}),'expert_m1':('expert_m',{})}
def faz(n):
    e=list(N[n]); c=e[1]
    if isinstance(ALIAS.get(c),str): e[1]=ALIAS[c]
    elif c in ALIAS:
        e[1]=ALIAS[c][0]
        if c=='expert_m1': e[2]={'A':'azul','B':'rosa','C':'branco'}
    return monta(*e)
def main():
    from collections import OrderedDict
    for k in PELE:
        for suf in ('','_reflection'):
            f=f'{G}palettes/npc_{k}{suf}.pal'
            if not os.path.exists(f): continue
            L=open(f).read().split('\n'); 
            cor={i+1:c for i,c in enumerate(PELE[k])}; cor.update(EXTRA.get(k,{}))
            if suf:
                o=subprocess.run(['git','-C',R,'show',f'{BASE}:graphics/object_events/palettes/npc_{k}.pal'],capture_output=True,text=True).stdout.split('\n')
                rf=subprocess.run(['git','-C',R,'show',f'{BASE}:graphics/object_events/palettes/npc_{k}_reflection.pal'],capture_output=True,text=True).stdout.split('\n')
            for i,c in cor.items():
                if suf:
                    a=list(map(int,o[3+i].split())); b=list(map(int,rf[3+i].split())); c=[max(0,min(255,x+(q-p))) for x,p,q in zip(c,a,b)]
                L[3+i]=' '.join(map(str,c))+('\r' if L[3+i].endswith('\r') else '')
            open(f,'w').write('\n'.join(L))
    pals={k:[tuple(map(int,l.split())) for l in open(f'{G}palettes/npc_{k}.pal').read().split('\n')[3:19]] for k in PELE}
    ims={}
    for n in N:
        i=faz(n); i.putpalette([v for c in pals[N[n][0]] for v in c]); ims[n]=i
        i.save(P+n+'.png',bits=4)
    return ims,pals
if __name__=='__main__':
    ims,_=main(); c=16; S=Image.new('RGB',(c*52,-(-len(ims)//c)*28),(150,190,140))
    for q,(n,i) in enumerate(ims.items()):
        for f in range(3):
            j=i.crop((f*16,4,f*16+16,32)); a=j.convert('RGBA'); a.putalpha(j.convert('L').point(lambda v:255)); m=Image.new('L',j.size); m.putdata([255 if v else 0 for v in j.getdata()]); S.paste(j.convert('RGB'),(q%c*52+f*17,q//c*28),m)
    S.resize((S.width*2,S.height*2),0).save(AQ+'npcs.png'); print(len(ims))
