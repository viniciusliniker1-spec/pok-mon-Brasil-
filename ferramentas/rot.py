# Rótulos desenhados em português: PokéNav, resumo, cartão, equipe
import re
src=open('/tmp/claude-0/s/032453793863/scratchpad/selos.py').read()
from PIL import Image
exec(src[src.index('F={k'):src.index('def escreve')]); exec(re.search(r'^S=\{.*\}$',src,re.M)[0])
S.update({'M':'#...#|##.##|#.#.#|#...#|#...#|#...#','I':'#|#|#|#|#|#','T':'###|.#.|.#.|.#.|.#.|.#.','D':'###.|#..#|#..#|#..#|#..#|###.'})
G='/home/user/pokemon-brasil/graphics/'
import subprocess,io
def ab(f): return Image.open(io.BytesIO(subprocess.check_output(['git','show','09791b20:graphics/'+f],cwd=G)))
def alto(c): r=F[c]; return [r[0],r[1],r[1],r[2],r[3],r[4],r[5],r[5],r[6]]
def larg(t): return sum(4 if c==' ' else 2 if c=='.' else len(F[c][0])+1 for c in t)-1
F['H']='#..# #..# #..# #### #..# #..# #..#'.split()
F['.']=['#' if k==6 else '.' for k in range(7)]
def pts(t,x,y,tall):
    o=[]
    for c in t:
        if c==' ': x+=4; continue
        for v,l in enumerate(alto(c) if tall else F[c]):
            for u,k in enumerate(l):
                if k=='#': o.append((x+u,y+v))
        x+=len(F[c][0])+1
    return o
def texto(get,put,t,x,y,ct,cs,lim,tall):
    assert x+larg(t)<=lim,(t,x+larg(t),lim)
    p=pts(t,x,y,tall)
    for a,b in p:
        for d,e in((1,0),(0,1),(1,1)): put(a+d,b+e,cs)
    for a,b in p: put(a,b,ct)
def faixa(f,t,W,H,larg_ult,x0=None,y0=None,strip=0):
    # imagem lógica formada por pedaços; W largura do pedaço, H altura do pedaço
    i=ab(f); 
    m=lambda x,y:(x%W,y+H*(x//W)+strip)
    get=lambda x,y:i.getpixel(m(x,y)); put=lambda x,y,c:i.putpixel(m(x,y),c)
    return i,get,put
def cab(f,ts,W,H,fim,ini=None,tall=True):
    i=ab(f)
    for n,t in enumerate(ts if isinstance(ts,list) else [ts]):
        off=n*H if isinstance(ts,list) else 0
        def m(x,y): return (x,y+off) if isinstance(ts,list) else (x%W,y+H*(x//W))
        bg=i.getpixel(m(6 if W==64 else 4,5)); xs=[]
        for x in range(fim):
            for y in range(4 if W==32 else 5,14 if W==32 else 19):
                if i.getpixel(m(x,y)) in(1,2): xs.append(x)
        for x in range(fim):
            for y in range(2,22 if W==64 else 14):
                if i.getpixel(m(x,y)) in(1,2): i.putpixel(m(x,y),bg)
        x0=min(xs); 
        if ini is not None: x0=ini
        texto(None,lambda x,y,c:i.putpixel(m(x,y),c),t,x0,7 if W==64 else 4,1,2,fim-1,tall)
    i.save(G+f); return i
L='pokenav/left_headers/'; O='pokenav/options/'
cab(L+'main_menu.png','MENU PRINCIPAL',64,32,86,6); cab(L+'hoenn_map.png',['MAPA','GERAL','DE PERTO'],64,32,56,4)
cab(L+'condition.png','ATRIBUTOS',64,32,86); cab(L+'match_call.png','CONTATOS',64,32,86); cab(L+'ribbons.png','FITAS',64,32,86)
cab(L+'party.png','EQUIPE',32,16,60)
i=ab(L+'party.png')
for f,t in dict(search='PROCURAR',beauty='BELEZA',cool='ESTILO',cute='FOFURA',smart='ESPERTEZA',tough='GARRA').items(): cab(L+f+'.png',t,32,16,60)
E2=dict(hoenn_map='MAPA',condition='ATRIBUTOS',match_call='CONTATOS',ribbons='FITAS',switch_off='DESLIGAR',party='EQUIPE',search='PROCURAR',cancel='CANCELAR',beauty='BELEZA',cool='ESTILO',cute='FOFURA',smart='ESPERTEZA',tough='GARRA')
for f,t in E2.items(): cab(O+f+'.png',t,32,16,90)
def rotulos(f):
    i=ab(f); pal=lambda x,y:i.getpixel((x,y))&0xF0
    for y,x0,x1,t in[(64,0,72,'PERFIL'),(72,0,72,'HABILIDADE'),(88,0,72,'ESTADO'),(96,0,72,'GOLPES'),(104,0,80,'DESCRIÇÃO'),(112,0,80,'NOTAS'),(72,72,120,'FITAS'),(80,72,120,'ATRIB.'),(96,80,120,'EFEITO')]:
        ps=[i.getpixel((x,v)) for x in range(x0,x1-8) for v in range(y,y+8)]; ps=[q for q in ps if q not in(2,6,0)]; bg=max(set(ps),key=ps.count); xs=[]
        for x in range(x0,x1):
            for v in range(y,y+8):
                q=i.getpixel((x,v))
                if q in(2,6): xs.append(x); i.putpixel((x,v),bg)
        lim=(max(xs)//8+1)*8
        texto(None,lambda x,v,c:i.putpixel((x,v),c) if v<y+8 else None,t,min(xs),y,2,6,lim,False)
    i.save(G+f); return i
a=rotulos('summary_screen/tiles.png'); rotulos('summary_screen/iv_ev_tiles.png')
i=ab('trainer_card/tiles.png')
def fino(t,x,y,c,neg):
    for ch in t:
        r=S[ch].split('|')
        for v,l in enumerate(r):
            for u,k in enumerate(l):
                if k=='#':
                    i.putpixel((x+u,y+v),c)
                    if neg: i.putpixel((x+u+1,y+v),c)
        x+=len(r[0])+1+neg
for x in range(48,90):
    for y in range(1,7): i.putpixel((x,y),10)
fino('INSIGNIAS',50,1,1,0)
for x in range(2,90):
    for y in range(69,75): i.putpixel((x,y),13)
fino('TREINADOR',18,69,15,1); i.save(G+'trainer_card/tiles.png'); c=i
i=ab('party_menu/bg.png'); P='11111 11.11 11111 11... 11...'.split(); Q='11111 11... 11111 ...11 11111'.split()
for bx,by in((34,49),(27,58)):
    for v in range(5):
        for k,g in((0,P),(6,Q)):
            for u,z in enumerate(g[v]): i.putpixel((bx+k+u,by+v),(0x3e if v<2 else 0x3f) if z=='1' else 0x3d)
i.save(G+'party_menu/bg.png')
i=ab('pokenav/region_map/city_zoom_text.png'); B=0
for x in range(64):
    for y in range(8): B=max(B,0)
lp=lambda x,y,c:i.putpixel((x%64,y+8*(x//64)),c); lg=lambda x,y:i.getpixel((x%64,y+8*(x//64)))
ini=[x for x in range(512) if lg(x,1) and all(lg(x+k,v)==lg(x,1) for k in range(5) for v in range(1,7)) and not lg(x-1,1)]
cor=[lg(x,1) for x in ini]; print(ini,cor)
for a,c,t,e in zip(ini,cor,['CENTRO','MERCADO','GINASIO','TENDA','CONCURSO'],ini[1:]+[512]):
    for x in range(a+6,e):
        for y in range(8): lp(x,y,0)
    x=a+7
    for ch in t:
        r=S[ch].split('|')
        for v,l in enumerate(r):
            for u,k in enumerate(l):
                if k=='#': lp(x+u,1+v,c)
        x+=len(r[0])+1
i.save(G+'pokenav/region_map/city_zoom_text.png')
F.update({'À':'.#.. ..#. .##. #..# #### #..# #..#'.split(),'K':'#..# #.#. ##.. #... ##.. #.#. #..#'.split(),'X':'#..# #..# .##. .##. .##. #..# #..#'.split()})
def bloco(i,m,x0,y0,x1,y1,bg,ct,cs,t,tx,ty,tall):
    for x in range(x0,x1):
        for y in range(y0,y1): i.putpixel(m(x,y),bg)
    texto(None,lambda x,y,c:i.putpixel(m(x,y),c),t,tx,ty,ct,cs,x1,tall)
I=lambda x,y:(x,y)
i=ab('pokedex/menu.png')
bloco(i,I,57,20,82,30,12,15,13,'VOZ',61,20,True); bloco(i,I,94,20,126,30,12,15,13,'PORTE',98,20,True)
bloco(i,I,17,36,56,46,7,9,5,'VOLTAR',18,36,True); bloco(i,I,64,36,103,46,11,15,2,'VOLTAR',68,36,True)
for y,t,w in((51,'VOLTAR À LISTA',72),(67,'INÍCIO DA LISTA',72),(83,'FIM DA LISTA',72),(99,'VOLTAR À POKEDEX',86),(115,'FECHAR POKEDEX',86)):
    bloco(i,I,0,y,w,y+10,13,9,5,t,0,y,True)
i.save(G+'pokedex/menu.png')
i=ab('pokedex/search_menu.png')
for x,y,t,bg,sh in((0,20,'MODO',10,11),(40,20,'ORDEM',10,11),(80,20,'NOME',10,11),(0,36,'COR',10,11),(40,36,'TIPO',10,11),(80,36,'VOLTAR',8,9),(40,52,'TROCAR',8,9),(80,52,'BUSCAR',8,9)):
    bloco(i,I,x+5,y,x+35,y+8,bg,4,sh,t,x+5+(30-larg(t))//2,y,False)
i.save(G+'pokedex/search_menu.png')
i=ab('pokedex/interface.png')
bloco(i,I,0,83,32,93,0,1,15,'BUSCA',0,83,True)
for b,t in((128,'VISTOS'),(192,'PEGOS')):
    m=lambda x,y,b=b:(x%32,b+(y//8)*16+(x//32)*8+y%8)
    bloco(i,m,6,6,60,14,0,1,15,t,20,6,False)
for b,t in((324,'REGIÃO'),(340,'TOTAL')): bloco(i,I,0,b,32,b+8,0,1,15,t,0,b,False)
i.save(G+'pokedex/interface.png')
W=Image.new('RGB',(1000,1500),'gray'); x=y=h=0
for j in [L+k+'.png' for k in 'main_menu hoenn_map condition party search smart'.split()]+[O+k+'.png' for k in 'hoenn_map switch_off cool'.split()]+['summary_screen/tiles.png','trainer_card/tiles.png','party_menu/bg.png','pokedex/menu.png','pokedex/search_menu.png','pokedex/interface.png','pokenav/region_map/city_zoom_text.png']:
    z=Image.open(G+j).convert('RGB'); z=z.resize((z.width*2,z.height*2),0)
    if x+z.width>1000: x=0;y+=h+4;h=0
    W.paste(z,(x,y)); x+=z.width+4; h=max(h,z.height)
W.save('/tmp/claude-0/s/032453793863/scratchpad/v/rot.png')
