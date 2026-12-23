# Redesenha em português os selos de tipo, concurso, estado e botões de batalha
from PIL import Image
from collections import Counter
import subprocess,os
R=os.environ.get('JOGO','/home/user/pokemon-brasil')+'/graphics/'
def git(f):
    import io; return Image.open(io.BytesIO(subprocess.check_output(['git','show','09791b20:graphics/'+f],cwd=R)))
F={k:v.split() for k,v in {
'A':'.##. #..# #..# #### #..# #..# #..#','B':'###. #..# #..# ###. #..# #..# ###.','C':'.##. #..# #... #... #... #..# .##.',
'D':'###. #..# #..# #..# #..# #..# ###.','E':'### #.. #.. ##. #.. #.. ###','F':'### #.. #.. ##. #.. #.. #..','G':'.##. #..# #... #.## #..# #..# .##.',
'I':'# # # # # # #','L':'#.. #.. #.. #.. #.. #.. ###','M':'#...# ##.## #.#.# #.#.# #...# #...# #...#','N':'#..# ##.# ##.# #.## #.## #..# #..#',
'O':'.##. #..# #..# #..# #..# #..# .##.','P':'###. #..# #..# ###. #... #... #...','Q':'.##. #..# #..# #..# #..# #.#. .#.#','R':'###. #..# #..# ###. #.#. #..# #..#',
'S':'.### #... #... .##. ...# ...# ###.','T':'### .#. .#. .#. .#. .#. .#.','U':'#..# #..# #..# #..# #..# #..# .##.','V':'#..# #..# #..# #..# #..# .##. .##.',
'Z':'#### ...# ..#. .#.. .#.. #... ####','É':'..# ### #.. ##. #.. #.. ###','Í':'.# .. #. #. #. #. #.','Ã':'.#.# #.#. .##. #..# #### #..# #..#','Á':'..#. .#.. .##. #..# #### #..# #..#','Ç':'.##. #..# #... #... #..# .##. .#..'}.items()}
def escreve(i,t,x0,x1,y0,cf,ce):
    w=sum(len(F[c][0])+1 for c in t)-1; x=x0+max(0,(x1-x0-w)//2)
    pts=[]
    for c in t:
        for y,l in enumerate(F[c]):
            for k,v in enumerate(l):
                if v=='#': pts.append((x+k,y0+y))
        x+=len(F[c][0])+1
    if x-1>x1: print('largo',t,x-1-x1)
    if ce is not None:
        for a,b in pts:
            for d,e in((1,0),(0,1),(1,1)):
                if a+d<i.width: i.putpixel((a+d,b+e),ce)
    for a,b in pts: i.putpixel((a,b),cf)
T=dict(bug='INSETO',contest_beauty='BELEZA',contest_cool='ESTILO',contest_cute='FOFURA',contest_smart='ESPERT',contest_tough='GARRA',dark='SOMBR',dragon='DRAGÃO',electric='ELÉTR',fairy='FADA',fight='LUTA',fire='FOGO',flying='VOADOR',ghost='FANTAS',grass='PLANTA',ground='TERRA',ice='GELO',normal='NORMAL',poison='VENENO',psychic='PSÍQ',rock='PEDRA',steel='AÇO',stellar='ESTEL',water='ÁGUA')
W=Image.new('RGB',(800,420),'white')
for k,(n,t) in enumerate(T.items()):
    i=git(f'types/{n}.png'); q=i.load(); m=[Counter(q[x,y] for x in range(4,28)).most_common(1)[0][0] for y in (2,13)]
    c=Counter(q[x,y] for y in range(4,12) for x in range(1,31)); b=m[0]
    lum=lambda v:sum(i.convert('RGB').getpixel(next((x,y) for y in range(4,12) for x in range(1,31) if q[x,y]==v)))
    ot=sorted([v for v in c if v!=b and c[v]>8],key=lum); cf,ce=ot[-1],ot[0] if len(ot)>1 else None
    if ce==cf: ce=None
    for y in range(3,13):
        for x in range(1,31):
            if q[x,y] in(cf,ce): q[x,y]=b
    escreve(i,t,1,31,4,cf,ce); i.save(R+f'types/{n}.png',bits=4 if i.info.get('bits',4) else 4); r=i.convert('RGB'); W.paste(r.resize((64,32),0),(k%10*70,k//10*36))
S={'P':'###.|#..#|#..#|###.|#...|#...','A':'.##.|#..#|#..#|####|#..#|#..#','V':'#..#|#..#|#..#|#..#|.##.|.##.','E':'####|#...|###.|#...|#...|####','N':'#..#|##.#|#.##|#..#|#..#|#..#','R':'###.|#..#|###.|#.#.|#..#|#..#','S':'.###|#...|.##.|...#|...#|###.','O':'.##.|#..#|#..#|#..#|#..#|.##.','C':'.##.|#..#|#...|#...|#..#|.##.','Q':'.##.|#..#|#..#|#..#|#.#.|.#.#','U':'#..#|#..#|#..#|#..#|#..#|.##.','G':'.###|#...|#.##|#..#|#..#|.##.','L':'#...|#...|#...|#...|#...|####','K':'#..#|#.#.|##..|##..|#.#.|#..#'}
def mini(i,t,x,y,bg):
    # caixa 16x6 de texto
    for v in range(6):
        for u in range(15): i.putpixel((x+u,y+v),bg)
    for c in t:
        for v,l in enumerate(S[c].split('|')):
            for u,z in enumerate(l):
                if z=='#': i.putpixel((x+u,y+v),2)
        x+=5
for f in ['status','status2','status3','status4']:
    i=git(f'battle_interface/{f}.png')
    for k,t in enumerate(['VEN','PAR','SON','CON','QUE','GEL']): mini(i,t,2,k*8+1,i.getpixel((5,k*8)))
    i.save(R+f'battle_interface/{f}.png',bits=4)
W.paste(i.convert('RGB').resize((96,192),0),(0,120))
i=git('interface/status_icons.png')
for k,t in enumerate(['VEN','PAR','SON','CON','QUE']): 
    bg=i.getpixel((12,k*8)); mini(i,t,8,k*8+1,bg)
i.save(R+'interface/status_icons.png',bits=4); W.paste(i.convert('RGB').resize((128,256),0),(110,120))
M={'V':'#.#|#.#|#.#|#.#|.#.','E':'###|#..|##.|#..|###','R':'##.|#.#|##.|#.#|#.#','G':'.##|#..|#.#|#.#|.##','O':'.#.|#.#|#.#|#.#|.#.','L':'#..|#..|#..|#..|###','P':'##.|#.#|##.|#..|#..','S':'.##|#..|.#.|..#|##.','T':'###|.#.|.#.|.#.|.#.','A':'.#.|#.#|###|#.#|#.#','D':'##.|#.#|#.#|#.#|##.','B':'##.|#.#|##.|#.#|##.','U':'#.#|#.#|#.#|#.#|###','C':'.##|#..|#..|#..|.##','I':'#|#|#|#|#'}
def bot(n,l1,l2):
    for s in 'lr':
        i=git(f'battle_interface/{n}_{s}.png')
        xs=range(4,27) if s=='l' else range(5,28)
        q=i.load(); fd=q[xs[0]+0,23] if 0 else Counter(q[x,23] for x in range(6,26)).most_common(1)[0][0]
        tx=min({q[x,y] for x in range(6,26) for y in range(12,23)}-{fd},key=lambda v:sum(i.getpalette()[3*v:3*v+3]))
        for y in range(12,23):
            for x in range(4,28):
                q[x,y]=fd
        for t,y in((l1,12),(l2,18)):
            w=sum(len(M[c].split('|')[0])+1 for c in t)-1; x=16-w//2-(1 if s=='l' else 0)
            for c in t:
                g=M[c].split('|')
                for v,l in enumerate(g):
                    for u,z in enumerate(l):
                        if z=='#': i.putpixel((x+u,y+v),tx)
                x+=len(g[0])+1
        i.save(R+f'battle_interface/{n}_{s}.png',bits=4); W.paste(i.convert('RGB').resize((96,96),0),(260+(s=='r')*100+(n[0]=='b')*200,120))
bot('move_info_window','VER','GOLPE'); bot('battle_status_window','VER','LUTA')
i=git('title_screen/press_start.png'); bg=i.getpixel((0,0)); L=i.crop((0,0,160,8)); g=lambda a,b:L.crop((a,1,b,8))
P=[g(100,107),g(35,43),g(51,59),g(43,51),g(91,100),g(51,60)]
st=g(83,126); w=sum(p.width for p in P)+7+st.width; x=(160-w)//2-0
i.paste(bg,(0,0,160,8))
for p in P: i.paste(p,(x,1)); x+=p.width
i.paste(st,(x+7,1))
W.paste(i.convert('RGB').resize((640,96),0),(150,320))
i.save(R+'title_screen/press_start.png')
os.makedirs('v',exist_ok=True); W.save('v/selos.png')
