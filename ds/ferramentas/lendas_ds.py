"""lendas_ds.py: leva para o DS o roteiro do GBA (ferramentas/roteiro/lendas.py e desafios.py): tramas do Caderno da Vó Sinhá,
desafios dos coordenadores, Provas do Mar, Ciro Rocha e a briga de Curupyro e Iarapema.
Gera res/field/scripts/lendas_br.s, res/text/lendas_br.json, include/data/bichos_de_lenda.h e coloca os personagens nos mapas (pode rodar de novo)."""
import sys,types,re,json,collections,os,subprocess
A=os.path.dirname(os.path.abspath(__file__))+'/'; D=os.path.dirname(A[:-1])+'/'; sys.path.insert(0,A)
import textos as TX
import colisao
def fonte(n): return open(A+f'roteiro/{n}.py',encoding='utf8').read()
def troca(t,pares):
    for a,b in pares:
        if a not in t: raise SystemExit('não achei no roteiro: '+a[:70])
        t=t.replace(a,b)
    return t
S=[]; TXT={}; N=[0]; CUR=[None]; OPC=set(); FL={}
MAPA=dict(OldaleTown='sandgem_town',Route102='route_202',PetalburgCity='jubilife_city',Route101='route_201',FallarborTown='solaceon_town',Route113='route_210_south',Route114='route_209',VerdanturfTown='floaroma_town',Route117='route_205_south',FortreeCity='eterna_city',Route120='route_205_north',Route119='route_205_north',LilycoveCity='hearthome_city',SlateportCity='canalave_city',LavaridgeTown='resort_area',Route112='route_229',MauvilleCity='sunyshore_city',RusturfTunnel='wayward_cave_1f',Route111='route_228',MtPyre_Exterior='stark_mountain_outside',JaggedPass='mt_coronet_outside_north',DewfordTown='fight_area',Route109='route_213',MossdeepCity='veilstone_city',PacifidlogTown='celestic_town')
DOUTRO=dict(Zeca='route_213',Iara='route_213',Nestor='route_222')
# --------------------------------------------------- desafios
d=types.ModuleType('desafios'); sys.modules['desafios']=d; d.__file__=A+'roteiro/desafios.py'; sys.modules['pt']=types.ModuleType('pt'); sys.modules['pt'].wid=lambda t:0; sys.modules['pt'].render=lambda t,m=0:t
src=fonte('desafios'); src=src[:src.index('# ---------------------------------------------------------------- aplica')]+"def obj(*a,**k): return a\n"
src=troca(src,[
 ("Uai, sô! Cê ainda não fez o Chá da Casa! / Sem ele ninguém aguenta o calor da minha luta. O Seu Nonô, na entrada, explica o trem direitim.","Bah, piá! Tu ainda não fez o Chá da Casa! / Sem ele ninguém aguenta o frio do meu Ginásio. O Seu Nonô, na entrada, te explica."),
 ("Filho de peixe também entra na fila! / Antes de me enfrentar, passe pela Balança de Ouro do Tonho, na entrada. Eu passei por ela na sua idade.","Ôxe! Quem venceu minha filha também entra na fila! / Antes de me enfrentar, passe pela Balança de Ouro do Tonho, na entrada. Eu mesmo já passei por ela."),
 ("Bora fazer o chá?","Bora fazer o chá?"),
 ("Agora ocê guenta o calor. / A Jurema é fogo puro. Água, Pedra e Terra ajudam demais da conta.","Agora ocê guenta o frio. / A Jurema é do Gelo. Fogo, Lutador e Pedra ajudam demais da conta."),
 ("Tem uma senhora perto da Loja, um moço embaixo do Ginásio e um menino no meio da praça que sabem tudim.","Tem uma senhora, um moço e um menino aqui pela cidade que sabem tudim."),
 ("Aqui em Ouro Velho o desafio é de equilíbrio.","Eu vim de Ouro Velho, e o meu desafio é de equilíbrio."),
 ("Cabeça fria, igual ao pai. / O Bento bate com calma e bate forte. Um Lutador ajuda demais.","Cabeça fria, balança certa. / O Bento é do Aço. Fogo, Lutador e Terra ajudam demais."),
 ("A Iracema é do vento. Elétrico, Gelo e Pedra derrubam até arara braba.","A Iracema é da Planta. Fogo, Gelo e Voador dão conta do mato dela."),
 ("Procura no chão, no meio das árvores, dos dois lados da cidade. / É uma perto da saída de baixo, a oeste, e duas lá pro lado leste, mano.","Procura no chão, pela cidade toda, mano. O vento espalhou uma pra cada canto!"),
 ("Os Gêmeos lutam em dupla. Sombrio e Fantasma quebram a mente deles.","Os Gêmeos vivem com os Fantasmas. Sombrio e Fantasma assustam até eles."),
 ("o de QUEIJO é do mecânico, na frente da bicicletaria. / O de CARNE é da moleca do fliperama. / E o de PALMITO é da dona que espera na calçada de baixo, no sul da cidade.","o de QUEIJO é do mecânico. / O de CARNE é da moleca que vive no fliperama. / E o de PALMITO é da dona que tá esperando na rua. Os três tão aqui pela cidade!"),
 ("na praia da Rota 109","na praia da Rota 213"),
 ("O chá do Ginásio, uai? Boldo é pra ressaca","O chá do Ginásio, piá? Boldo é pra ressaca"),
 ("queima a erva, sô.","queima a erva, tchê."),
 ("aperte START na hora de escolher o golpe","toque em PODER Z na hora de escolher o golpe"),
 ("luta('SPECIES_GRALHUCA',42,","luta('SPECIES_GRALHUCA',34,"),
 ("'SPECIES_JANGADIM',17,","'SPECIES_JANGADIM',58,"),("'SPECIES_PARABOLEJO',21,","'SPECIES_PARABOLEJO',37,"),("'SPECIES_REDENGO',24,","'SPECIES_REDENGO',31,"),
 ("'SPECIES_ASSALTOMON',38,","'SPECIES_ASSALTOMON',27,"),("'SPECIES_BUMBRASA',42,","'SPECIES_BUMBRASA',32,"),("'SPECIES_BOTOLABIA',42,","'SPECIES_BOTOLABIA',35,"),
])
argv=sys.argv[:]; exec(compile(src,'desafios','exec'),d.__dict__); sys.argv=argv
def T(t,mx=0): N[0]+=1; l=f'LendasBR_Text_{N[0]}'; TXT[l]=t; return l
def op(t): N[0]+=1; l=f'LendasBR_Text_Opcao{N[0]}'; TXT[l]=t; OPC.add(l); return l
d.T=T; d.op=op; S=d.S
PLIM='FLAG_HIDE_BR_'
def e(*c):
    for x in c:
        m=re.search(r'FLAG_TEMP_1[A-F]',x)
        if m: x=x.replace(m[0],f'@{CUR[0]}|{m[0]}@')
        S.append('\t'+x)
d.e=e
# --------------------------------------------------- objetos
EV={}; NOVOS=collections.defaultdict(list); TAB=[]; IDX={}
def ev(m):
    if m not in EV:
        J=json.load(open(D+f'res/field/maps/{m}/events.json')); J['object_events']=[o for o in J['object_events'] if not o.get('id','').startswith('LOCALID_BR_')]; EV[m]=J
    return EV[m]
def poe(m,gfx,sc,rot,flag='0',mv='MOVEMENT_TYPE_LOOK_AROUND',fr=(.5,.5),dx=None,chao=None,dire='DIR_SOUTH',livre=1):
    J=ev(m); x,z=dx or colisao.lugar(m,J,*fr,chao=chao,livre=livre); y=min(J['object_events'],key=lambda o:abs(o['x']-x)+abs(o['z']-z))['y'] if J['object_events'] else 0
    if sc.upper()=='LUA': x,z=762,250     # fora da boca da escada
    y=ALT.get(sc.upper(),y); i='LOCALID_BR_'+sc.upper(); IDX[i]=len(J['object_events'])
    J['object_events'].append(dict(id=i,graphics_id=gfx,movement_type=mv,trainer_type='TRAINER_TYPE_NONE',hidden_flag=flag,script=rot,initial_dir=dire,data=[],movement_range_x=0 if mv!='MOVEMENT_TYPE_LOOK_AROUND' else 1,movement_range_z=0 if mv!='MOVEMENT_TYPE_LOOK_AROUND' else 1,x=x,z=z,y=y)); print(m,sc,x,z,y); return x,z
# altura do chao de cada um, medida no emulador (metade do que MapObject_GetY devolve)
ALT={"FEIRA": 1, "PROVA2": 1, "NHA": 5, "CONA": 1, "BUIUNA": 7, "IARA": 1, "ERVA": 2, "PROVA6": 5, "MARLENE": 2, "CONB": 1, "GALDINO": 7, "PROVA3": 1, "AGUA": 2, "MAE": 1, "RAIMUNDO": 7, "PROVA4": 2, "CONC": 1, "LOBI": 5, "CURUPIRA": 2, "TEMPO": 2, "CIRO": 2, "SOCORRO": 7, "ZICA": 2, "COND": 1, "SETINHO": 5, "NESTOR": 1, "BRIGADA": 2, "PROVA5": 1, "PENA1": 7, "TROVAO": 13, "GARIMPO": 1, "BOITA": 2, "SOL": 1, "LUA": 9, "PENA2": 7, "DORIVAL": 1, "CURICA": 7, "PENA3": 7, "TIAO": 1, "LENHA": 7, "CAPANGA": 2, "MULA": 1, "JOSUE": 7, "ZECA": 1, "CHICO": 1, "CUCA": 1, "SINHA": 1, "SACI": 1, "PROVA1": 1, "RIO": 8, "CIDA": 1, "MECANICO": 1, "MOLECA": 1, "DONA": 1}
GFX=dict(EXPERT_F='EXPERT_F',HIKER='HIKER',WOMAN_4='MIDDLE_AGED_WOMAN',MAN_4='WORKER',MAGMA_MEMBER_M='ROUGHNECK',WOMAN_5='MIDDLE_AGED_WOMAN',OLD_MAN='EXPERT_M',LITTLE_BOY='NINJA_BOY',GIRL_1='LASS',AQUA_MEMBER_M='GRUNT_M',WOMAN_2='BEAUTY',FISHERMAN='FISHERMAN',MANIAC='COLLECTOR',BLACK_BELT='BLACK_BELT',GENTLEMAN='GENTLEMAN',SAILOR='SAILOR',NINJA_BOY='NINJA_BOY',MAN_5='GUITARIST',POKEFAN_M='POKEFAN_M',EXPERT_F_='EXPERT_F')
MV={'MOVEMENT_TYPE_WALK_IN_PLACE_DOWN':'MOVEMENT_TYPE_LOOK_SOUTH','MOVEMENT_TYPE_LOOK_AROUND':'MOVEMENT_TYPE_LOOK_AROUND','MOVEMENT_TYPE_FACE_DOWN':'MOVEMENT_TYPE_LOOK_SOUTH','MOVEMENT_TYPE_FACE_LEFT':'MOVEMENT_TYPE_LOOK_WEST'}
ESP=set(); MOBJ={}; pos=collections.defaultdict(list); ULT={}
LAY={l.get('id'):(l['width'],l['height']) for l in json.load(open(A+'roteiro/layouts.json'))}
def especie(s): ESP.add(s); return 'OBJ_EVENT_GFX_ESPECIE_'+s
def npc(m,g,x,y,sc,flag='0',mv='MOVEMENT_TYPE_LOOK_AROUND',dist=2,chao=(0,)):
    dm=DOUTRO.get(sc) or MAPA[m]; a=re.search(r'SPECIES\((\w+)\)',g); gf=especie(a[1]) if a else 'OBJ_EVENT_GFX_'+GFX[g]; MOBJ[sc]=(m,dm)
    if flag!='0': FL[(dm,flag)]=f=PLIM+sc.upper(); 
    else: f='0'
    w,h=LAY[m]; fr=(x/w,y/h)
    if sc=='Zeca': fr=(.5,.75)
    dx=None
    if dist==1 and dm in ULT:
        (gx,gy),(px,pz)=ULT[dm]; dx=colisao.perto(dm,ev(dm),px+(x-gx),pz+(y-gy))
    p=poe(dm,gf,sc,'BR_Lenda_'+sc,f,MV[mv],fr,dx); ULT[dm]=((x,y),p); pos[m].append((x,y)); return x,y
def bicho(m,sp,x,y,sc,flag,cond,chao=(0,)):
    npc(m,f'SPECIES({sp})',x,y,sc,flag,'MOVEMENT_TYPE_WALK_IN_PLACE_DOWN',chao=chao); TR[m].append((flag,cond))
class Trans(collections.defaultdict):
    pass
class Reg(list):
    def __init__(s,m): s.m=m
    def append(s,v):
        fl,c=v; dm=next(x for x in (MAPA[s.m],'route_213') if (x,fl) in FL); r=(FL[(dm,fl)],c)
        TAB[:]=[t for t in TAB if t[0]!=r[0]]+[r]
class TRc(dict):
    def __missing__(s,m): s[m]=Reg(m); return s[m]
TR=TRc()
# --------------------------------------------------- lendas
src=fonte('lendas'); src=src[:src.index('# ---------------------------------------------------------------- aplica')]
i=src.index('def bloco('); j=src.index('def se('); cab=src[src.index('d.PRE='):i]; src=src[j:]
src=troca(src,[
 ("Rota 117, o Seu Nestor","Rota 222, o Seu Nestor"),("O Seu Nestor fica na Rota 117","O Seu Nestor fica na Rota 222"),
 ("Rota 102","Rota 202"),("Rota 101","Rota 201"),("Rota 113","Rota 210"),("Rota 114","Rota 209"),("Rota 117","Rota 205"),("Rota 120","Rota 205"),("Rota 119","Rota 205"),("Rota 112","Rota 229"),("Rota 111","Rota 228"),
 ("Túnel Esperança","Gruta Perdida"),("é no Gruta","é na Gruta"),("na Trilha de Pedras, em riba da pedra","no Pico da Neblina, do lado de fora, em riba da pedra"),
 ("Fala com ele ali na areia.","Fala com ele na areia da Rota 213."),("O Zeca tá lá na praia do lado do hotel, feito poste.","O Zeca tá na praia da Rota 213, do lado do hotel, feito poste."),("Então corre lá na praia, mermão!","Então corre lá na praia da Rota 213, mermão!"),("Agora volte pra praia de Baía Bela","Agora volte pra praia da Rota 213"),
 ("FLAG_BADGE02_GET","INSIGNIAS_2"),
 ("'CRAWDAUNT',38","'CRAWDAUNT',24"),("'MAPINGOR',42","'MAPINGOR',28"),("'LOBISERIO',34","'LOBISERIO',24"),("'BOITACHA',36","'BOITACHA',32"),("'MULACEFA',48","'MULACEFA',58"),
 ("def anda(q,n): ","def anda(q,n):\n    if q in(13,14) and n in(3,4): e(f'call_if_eq {V[q+1]}, 0, BR_Lenda_Abre{q+1}')\n    "),
])
cab=cab.replace('range(1,13)','range(1,16)')
_L=d.L
def L(l):
    _L(l); k=l.replace('BR_Lenda_','')
    if k in MOBJ: CUR[0]=MOBJ[k][1]
d.L=L
ns=dict(json=json,re=re,sys=sys,collections=collections,d=d,L=L,e=e,diz=d.diz,pergunta=d.pergunta,sim=d.sim,fim=d.fim,som=d.som,G='',S=S,X=[],obj=None,npc=npc,bicho=bicho,pos=pos)
MAPA.update(Route214='route_214',Lagoa='valor_lakefront',Serra='route_210_north',Pastoria='pastoria_city',Veil='veilstone_city'); LAY.update(Route214=(10,10),Lagoa=(10,10),Serra=(10,10),Pastoria=(10,10),Veil=(10,10))
exec(cab,ns); ns['TR']=TR
def D8(l): # duas insígnias
    pass
exec(compile(src,'lendas','exec'),ns)
novo='''
# ===== 13 a 15. A queimada e a represa: Curupyro, Iarapema e Aeroará (gaúcho, seu Dorival) =====
for q in (14,15): L(f'BR_Lenda_Abre{q}'); e(f'setvar {V[q]}, 2','return')
npc('Pastoria','SAILOR',6,6,'Dorival'); inicio('Dorival'); se(15,'ge',5,'BR_Lenda_Dorival5'); se(15,'ge',3,'BR_Lenda_Dorival3'); se(15,'eq',2,'BR_Lenda_Dorival2'); se(14,'eq',2,'BR_Lenda_Dorival1'); se(13,'eq',2,'BR_Lenda_Dorival0')
diz("Buenas, vivente! Sou o Dorival, barqueiro velho. E essa é a Pipa, a minha gaivota de estimação. Ela tá lá fora, braba com o tempo."); e('goto_if_unset INSIGNIAS_5, BR_Lenda_DorivalCedo')
diz("Olha esse céu, tchê! Dum lado, seca e fumaça. Do outro, enchente. Isso não é tempo, é briga! / A Coivara queimou a mata do Curupyro. O tal de El Progresso prendeu a água da Iarapema. / Agora cada um acha que a culpa é do outro, e Pindorama fica no meio."); sim("Tu tem coragem de apartar briga de lenda?",'BR_Lenda_DorivalNao'); anda(13,2); diz("Bah, eu sabia! Começa pelo Curupyro, na Rota 214. Vai com respeito, que ele não gosta de quem quebra galho à toa."); fim()
sub('DorivalCedo'); diz("Tu ainda tá verde pra essa peleia. Volta com cinco Insígnias que eu te conto uma história."); fim()
sub('DorivalNao'); diz("Não te culpo, vivente. Mas a água tá subindo."); fim()
sub('Dorival0'); diz("O Curupyro tá na Rota 214. Olha as pegadas ao contrário, tchê!"); fim()
sub('Dorival1'); diz("Um já sossegou? Falta a Mãe do Rio. Ela tá na beira da Lagoa da Iara."); fim()
sub('Dorival2'); diz("O céu tá se mexendo que nem rio, vivente! É a Aeroará, a serpente dos rios voadores. / Ela desceu na Rota 210, lá no alto da serra, no meio da neblina!"); fim()
entrega(15,'Dorival',"Parou! Olha ali, tchê: chuva mansa e sol, tudo junto. Casamento de raposa! / A Aeroará botou ordem na casa. E foi tu que chamou ela.",'ITEM_BIG_PEARL',"A Coivara e El Progresso queriam mandar no fogo e na água. Mas quem manda no céu é o rio que voa.")
sub('Dorival5'); diz("Quando o vento muda, eu tiro o chapéu. Vai que é a Aeroará passando."); fim()
lendaria(13,'Route214','CURUPIRO',50,5,4,'Curupira','FLAG_TEMP_1A',"Pegadas ao contrário cercam você. No meio do mato, dois olhos de brasa observam. / Curupyro: Quem queima a mata tem nome. E você, veio fazer o quê?",("Curupyro bate o pé, e o chão responde. O que você faz?",("Quebra um galho","Mostra as mãos vazias","Segue as pegadas"),1,"As pegadas giram e, quando você percebe, está de volta onde começou. / Na mata do Curupyro, entra quem não leva nada."),"Curupyro apaga a brasa do cabelo, devagar. / Curupyro: Então não foi a água que me feriu. Foi gente. Diga isso a ela, na Lagoa da Iara.","Curupyro abre a mão e deixa você levar uma semente e a companhia dele. / Curupyro: Não foi a água que me feriu. Diga isso a ela, na Lagoa da Iara.","Curupyro está sentado num tronco, de pés virados. Quer medir forças de novo?",'ITEM_CHARCOAL',boost='1, 0, 1, 1')
lendaria(14,'Lagoa','IARAPEMA',50,5,5,'Mae','FLAG_TEMP_1B',"A água da lagoa sobe até os seus tornozelos. É um canto triste, sem palavra nenhuma. / Iarapema: Prenderam os meus rios. O fogo riu de mim.",("Iarapema: O que você traz do meu irmão da mata?",("Uma desculpa e uma verdade","Um balde vazio","Um desafio"),0,"A onda empurra você de volta. Iarapema já ouviu isso antes."),"Iarapema solta a água, e ela desce mansa, do tamanho que sempre teve. / No céu, um rio de nuvens começa a se mexer… bem em cima da Rota 210!","Iarapema guarda o canto e segue ao seu lado. A lagoa volta ao tamanho de sempre. / No céu, um rio de nuvens começa a se mexer… bem em cima da Rota 210!","Iarapema penteia o cabelo com o pente de ouro. Quer ouvir o canto lutando?",'ITEM_MYSTIC_WATER',boost='0, 1, 0, 1, 1')
lendaria(15,'Serra','AEROARA',60,5,5,'Rio','FLAG_TEMP_1C',"A neblina escorre para cima. Um rio inteiro passa voando, com escamas de chuva. / Aeroará: Eu levo a água da mata até o último roçado. Quem me prende, seca. Quem me queima, também.",None,"Aeroará sobe em espiral e a chuva cai em Pindorama inteira, sem pressa. / O fogo e a água fizeram as pazes. Conte ao Seu Dorival, em Lagoa Funda!","Aeroará se enrola no seu braço como um riacho. Onde você for, vai ter chuva boa. / Conte ao Seu Dorival, em Lagoa Funda!","Aeroará flutua na neblina, sem pressa. Quer enfrentar o rio que voa de novo?",'ITEM_MYSTIC_WATER',boost='1, 1, 1, 1, 1')
# ===== Ciro Rocha =====
npc('Veil','RUIN_MANIAC',3,6,'Ciro'); inicio('Ciro'); e('checkitem ITEM_MEGA_ANEL','goto_if_eq VAR_RESULT, TRUE, BR_Lenda_CiroDepois')
diz("Opa! Eu sou o Ciro Rocha. Ando por Pindorama inteira atrás de pedra rara."); diz("Nas minhas andanças, achei um anel que brilha quando um Pokémon confia no Treinador. / Ele combina mais com você do que comigo."); premio('ITEM_MEGA_ANEL','Ciro')
for k,s in enumerate(('ONCALOR','GRALHUCA','MANGUEBIT')): pass
e('buffer_inicial','goto_if_eq VAR_RESULT, SPECIES_PINHAPIO, BR_Lenda_CiroB','goto_if_eq VAR_RESULT, SPECIES_MANGUECO, BR_Lenda_CiroC'); premio('ITEM_PEDRA_ONCALOR','Ciro'); e('goto BR_Lenda_CiroUso'); sub('CiroB'); premio('ITEM_PEDRA_GRALHUCA','Ciro'); e('goto BR_Lenda_CiroUso'); sub('CiroC'); premio('ITEM_PEDRA_MANGUEBIT','Ciro')
sub('CiroUso'); diz("E leve esta pedra junto: é do seu primeiro parceiro. / Quando ele chegar à forma final, dê a pedra para ele segurar. / Na luta, toque em MEGA antes de escolher o golpe. Isso é a Megaevolução!"); fim()
sub('CiroDepois'); diz("As outras pedras de Mega estão à venda no quinto andar da Loja de Departamentos, aqui em Lança Céu. / Cada pedra só serve para o seu Pokémon. E é uma Megaevolução por batalha!"); fim()
'''
GFX['RUIN_MANIAC']='RUIN_MANIAC'
exec(compile(novo,'novo','exec'),ns)
# --------------------------------------------------- desafios e provas
d.PRE='BR_Desafio'; GYM=[('oreburgh_city_gym','oreburgh_city_gym','ROARK','COAL'),('veilstone_city_gym','veilstone_city_gym','MAYLENE','COBBLE'),('sunyshore_city_gym_room_1','sunyshore_city_gym_room_3','VOLKNER','BEACON'),('snowpoint_city_gym','snowpoint_city_gym','CANDICE','ICICLE'),('canalave_city_gym','canalave_city_gym','BYRON','MINE'),('eterna_city_gym','eterna_city_gym','GARDENIA','FOREST'),('hearthome_city_gym_entrance_room','hearthome_city_gym_leader_room','FANTINA','RELIC'),('pastoria_city_gym','pastoria_city_gym','WAKE','FEN')]
INI=len(S); L(d.RUIM); d.diz("Sem pressa. Quando quiser, é só falar comigo."); d.fim()
for i,(ge,le,ld,bd) in enumerate(GYM):
    p=f'BR_Desafio{i+1}'; L(p+'_Lider'); e('lock','faceplayer'); d.diz(d.GY[i][4]); d.fim()
    L(p); e('lock','faceplayer'); d.D[i](p)
FIM=len(S)
d.fregueses(); d.pistas(); d.penas()
for (n,g,x,y,*_),gf in zip(d.FREG,('CYCLIST_M','LASS','MIDDLE_AGED_WOMAN')): poe('sunyshore_city','OBJ_EVENT_GFX_'+gf,n,f'MauvilleCity_EventScript_BR_{n}',fr=(x/40,y/20))
for (n,g,x,y,t),gf,fr in zip(d.PIST,('EXPERT_F','SNOWPOINT_NPC_M','NINJA_BOY'),((.3,.35),(.7,.6),(.45,.7))): poe('snowpoint_city','OBJ_EVENT_GFX_'+gf,n,f'LavaridgeTown_EventScript_BR_{n}',fr=fr)
for k,fr in enumerate(((.2,.75),(.8,.3),(.8,.8))): poe('eterna_city','OBJ_EVENT_GFX_POKEBALL',f'Pena{k+1}',f'FortreeCity_EventScript_BR_Pena{k+1}',flag=d.PE[k],mv='MOVEMENT_TYPE_NONE',fr=fr)
for i,q in enumerate(d.PV,1):
    d.prova(i,*q); m=MAPA[q[0]]; w,h=LAY[q[0]]; fr={'hearthome_city':(.75,.75),'route_213':(.3,.6),'celestic_town':(.3,.6)}.get(m,(q[1]/w,q[2]/h)); dx=(692,600) if m=='veilstone_city' else None; poe(m,'OBJ_EVENT_GFX_'+GFX[q[4]],'PROVA'+str(i),f'{q[0]}_EventScript_BR_Prova{q[5]}',fr=fr,dx=dx)
# --------------------------------------------------- traduz os comandos
SOM=dict(SE_SUCCESS='SEQ_SE_DP_PIRORIRO_sseq',SE_FAILURE='SEQ_SE_DP_BOX03_sseq',SE_M_DOUBLE_TEAM='SEQ_SE_DP_HYUN_sseq',SE_M_COMET_PUNCH='SEQ_SE_DP_KOUKA_M_sseq',SE_BALL_TRADE='SEQ_SE_DP_KON_sseq',SE_PIN='SEQ_SE_DP_PINPON_sseq')
ITEM={'ITEM_BLACK_GLASSES':'ITEM_BLACKGLASSES','ITEM_Z_POWER_RING':'ITEM_ANEL_Z','ITEM_ABILITY_PATCH':'ITEM_ADESIVO_DO_DOM'}
for a,b in dict(WATER='WATER',FIGHTIN='FIGHTING',GROUND='GROUND',ELECTR='ELECTRIC',FLYIN='FLYING',POISON='POISON',NORMAL='NORMAL',GRASS='GRASS',BUGIN='BUG',DARKIN='DARK',ROCK='ROCK',STEEL='STEEL',FIR='FIRE',FAIR='MYSTERY',PSYCH='PSYCHIC',IC='ICE',GHOST='GHOST',DRAGON='DRAGON').items(): ITEM[f'ITEM_{a}IUM_Z']='ITEM_CRISTAL_'+b
itens=set(re.findall(r'^ITEM_\w+',open(D+'generated/items.txt').read(),re.M))
if 'ITEM_ADESIVO_DO_DOM' not in itens: ITEM['ITEM_ABILITY_PATCH']='ITEM_MASTER_BALL'
def it(x): x=ITEM.get(x,x); assert x in itens,x; return x
def sp(x): return x
def val(x): return {'NO':'MENU_NO','YES':'MENU_YES','B_OUTCOME_WON':'BATTLE_RESULT_WIN','B_OUTCOME_CAUGHT':'BATTLE_RESULT_CAPTURED_MON'}.get(x,IDX_or(x))
def IDX_or(x): return str(IDX['LOCALID_BR_'+x[len('LOCALID_BR_LENDA_'):]]) if x.startswith('LOCALID_BR_LENDA_') else x
S[:]=[re.sub(r'@(\w+)\|(\w+)@',lambda m:FL[(m[1],m[2])],x) for x in S]
O=[]; o=O.append; aberta=[False]; cnt=[0]
def msg(l):
    t=TXT[l]
    if '{PLAYER}' in t: o('BufferPlayerName 0')
    o(f'SetVar VAR_0x800B, {l}'); o('MessageVar VAR_0x800B')
def fecha():
    o('WaitButton'); o('CloseMessage')
desaf=False; i=0; prova=False; boost=0; NOVA=('msgbox','message')
while i<len(S):
    if i==INI: desaf=True
    if i==FIM: desaf=False
    s=S[i]; i+=1
    if not s.startswith('\t'): o(''); O.append('!'+s.strip().rstrip(':')+':'); continue
    c,_,a=s.strip().partition(' '); A_=[x.strip() for x in a.split(',')] if a else []
    prox=S[i].strip() if i<len(S) else ''
    if c=='msgbox':
        if A_[1]=='MSGBOX_YESNO': msg(A_[0]); o('ShowYesNoMenu VAR_RESULT'); o('CloseMessage')
        elif A_[1]=='MSGBOX_NPC': o('PlaySE SE_CONFIRM_sseq_3'); o('LockAll'); o('FacePlayer'); msg(A_[0]); fecha(); o('ReleaseAll')
        else:
            msg(A_[0]); o('WaitButton')
            if prox.split(' ')[0] not in NOVA: o('CloseMessage')
    elif c=='message':
        msg(A_[0]); resto=[S[i+k].strip().split(' ')[0] for k in range(3) if i+k<len(S)]
        if 'dynmultichoice' not in resto[:2]:
            if 'waitfanfare' in resto[:2]: o('WaitFanfare')
            fecha()
    elif c in('waitmessage','waitfanfare','waitse','closemessage','specialvar'): pass
    elif c=='dynmultichoice':
        ops=A_[6:]; n=len(ops)
        if n>8:
            o('InitLocalTextListMenu 30, 1, 0, VAR_RESULT, FALSE'); o('SetMenuXOriginToRight')
            for k,q in enumerate(ops): o(f'AddListMenuEntry {q}, {k}')
            o('ShowListMenu')
        else:
            o(f'InitLocalTextMenu 30, {17-2*n}, 0, VAR_RESULT, FALSE'); o('SetMenuXOriginToRight')
            for k,q in enumerate(ops): o(f'AddMenuEntryImm {q}, {k}')
            o('ShowMenu')
        o('CloseMessage')
    elif c=='playfanfare': o('PlayFanfare SEQ_FANFA4_sseq')
    elif c=='playse': o('PlaySE '+SOM[A_[0]])
    elif re.match(r'goto_if_(eq|ne|lt|ge)$',c): o(f'GoToIf{c[8:].title()} {A_[0]}, {val(A_[1])}, {A_[2]}')
    elif c=='call_if_eq': o(f'CallIfEq {A_[0]}, {val(A_[1])}, {A_[2]}')
    elif c=='goto_if_set': o(f'GoToIfSet {A_[0]}, {A_[1]}')
    elif c=='goto_if_unset':
        m=re.match(r'INSIGNIAS_(\d)',A_[0])
        if m: o('CountBadgesAcquired VAR_RESULT'); o(f'GoToIfLt VAR_RESULT, {m[1]}, {A_[1]}')
        else: o(f'GoToIfUnset {A_[0]}, {A_[1]}')
    elif c=='setvar': o(f'SetVar {A_[0]}, {A_[1]}')
    elif c=='copyvar': o(f'SetVar {A_[0]}, {A_[1]}')
    elif c=='addvar': o(f'AddVar {A_[0]}, {A_[1]}')
    elif c=='subvar': o(f'SubVar {A_[0]}, {A_[1]}')
    elif c=='random': o(f'GetRandom VAR_RESULT, {A_[0]}')
    elif c=='buffernumberstring': o(f'BufferNumber 0, {A_[1]}')
    elif c=='buffer_inicial': o('GetPlayerStarterSpecies VAR_RESULT')
    elif c in('setflag','clearflag'):
        if A_[0]=='FLAG_BR_PROVA_EM_CURSO': prova=c=='setflag'
        else: o(f'{"SetFlag" if c=="setflag" else "ClearFlag"} {A_[0]}')
    elif c in('lock','faceplayer') and desaf: pass
    elif c=='lock': o('PlaySE SE_CONFIRM_sseq_3'); o('LockAll')
    elif c=='lockall': o('LockAll')
    elif c=='faceplayer': o('FacePlayer')
    elif c in('release','releaseall'):
        if not desaf: o('ReleaseAll')
    elif c=='end': o('ReturnCommonScript\n    End' if desaf else 'End')
    elif c=='return': o('Return')
    elif c=='goto': o(f'GoTo {A_[0]}')
    elif c=='playmoncry': o(f'PlayCry {sp(A_[0])}')
    elif c=='waitmoncry': o('WaitCry')
    elif c=='settotemboost': boost=sum(1<<k for k,v in enumerate(A_[1:]) if v=='1')
    elif c=='setwildbattle':
        o(f'SetVar VAR_BR_TOTEM, {boost|(32 if prova else 0)}'); o(f'SetVar VAR_BR_TOTEM_ITEM, {it(A_[2])}'); o(f'StartWildBattle {sp(A_[0])}, {A_[1]}'); boost=0
    elif c=='dowildbattle':
        cnt[0]+=1; o('GetBattleResult VAR_RESULT'); o('GoToIfEq VAR_RESULT, BATTLE_RESULT_LOSE, '+('BR_Desafio_Perdeu' if desaf else 'BR_Perdeu')); o('GoToIfEq VAR_RESULT, BATTLE_RESULT_DRAW, '+('BR_Desafio_Perdeu' if desaf else 'BR_Perdeu'))
    elif c=='giveitem':
        n=A_[1] if len(A_)>1 else '1'; m=re.match(r'goto_if_eq VAR_RESULT, FALSE, (\w+)',prox); assert m,prox; i+=1
        o(f'SetVar VAR_0x8004, {it(A_[0])}'); o(f'SetVar VAR_0x8005, {n}'); o(f'GoToIfCannotFitItem VAR_0x8004, VAR_0x8005, VAR_RESULT, {m[1]}'); o('Call BR_RecebeItem')
    elif c=='checkitem': o(f'CheckItem {it(A_[0])}, 1, VAR_RESULT')
    elif c=='fadescreen': o('FadeScreenOut' if 'TO_BLACK' in a else 'FadeScreenIn'); o('WaitFadeScreen')
    elif c=='removeobject': o('RemoveObject '+IDX_or(A_[0]))
    elif c=='addobject': o('AddObject '+IDX_or(A_[0]))
    else: raise SystemExit('comando: '+s)
FALA=["{STRVAR_1 1, 0, 0} está todo feliz andando com você!","{STRVAR_1 1, 0, 0} olha em volta, com o peito estufado.","{STRVAR_1 1, 0, 0} deu um pulinho e pediu carinho.","{STRVAR_1 1, 0, 0} está farejando alguma coisa boa. Será pão de queijo?","{STRVAR_1 1, 0, 0} encosta em você e fecha os olhos.","{STRVAR_1 1, 0, 0} quer continuar a caminhada. Bora!","{STRVAR_1 1, 0, 0} está de olho no mato. Tem bicho por perto!","{STRVAR_1 1, 0, 0} espreguiça e boceja bem alto."]
fl=[T(x) for x in FALA]
vend=[T("Bem-vindo ao balcão das Pedras de Mega! / Cada pedra acorda a força de um só Pokémon. Só funciona com o Mega Anel, viu?")]
FIXO=f'''
BR_Companheiro:
    LockAll
    FacePlayer
    BufferPartyMonNickname 0, VAR_0x8004
    PlayCry VAR_0x8005
    GetRandom VAR_RESULT, {len(fl)}
    AddVar VAR_RESULT, {fl[0]}
    MessageVar VAR_RESULT
    WaitCry
    WaitButton
    CloseMessage
    ReleaseAll
    End

BR_VendedorDePedras:
    PlaySE SE_CONFIRM_sseq_3
    LockAll
    FacePlayer
    SetVar VAR_0x800B, {vend[0]}
    MessageVar VAR_0x800B
    WaitButton
    CloseMessageWithoutErasing
    PokeMartSpecialties MART_SPECIALTIES_ID_PEDRAS_BR
    ReleaseAll
    End

BR_RecebeItem:
    CallCommonScript CommonScript_AddItemQuantity
    CloseMessage
    Return

BR_Perdeu:
    BlackOutFromBattle
    ReleaseAll
    End

BR_Desafio_Perdeu:
    BlackOutFromBattle
    ReturnCommonScript\n    End
'''
rot=['BR_Companheiro','BR_VendedorDePedras']+[f'BR_Desafio{i}{s}' for i in range(1,9) for s in('','_Lider')]
usados={ob['script'] for m in EV.values() for ob in m['object_events'] if ob.get('id','').startswith('LOCALID_BR_')}
rot+=sorted(usados-set(rot))
nomes=list(OPC and [l for l in TXT if l in OPC])+[l for l in TXT if l not in OPC]; assert len(OPC)<256,len(OPC)
out='// Gerado por ferramentas/lendas_ds.py: nao edite aqui\n#define ROTEIRO_LENDAS_BR\n#include "macros/scrcmd.inc"\n#include "res/text/bank/lendas_br.h"\n\n\n'+''.join(f'    ScriptEntry {r}\n' for r in rot)+'    ScriptEntryEnd\n'+FIXO+'\n'.join(x[1:] if x.startswith('!') else ('    '+x if x else '') for x in O)+'\n\n    .balign 4, 0\n'
open(D+'res/field/scripts/lendas_br.s','w',encoding='utf8').write(out)
def compoe(t,opc):
    t=t.replace('{PLAYER}','{STRVAR_1 3, 0, 0}').replace('{STR_VAR_1}','{STRVAR_1 50, 0, 0}').replace('“','"').replace('”','"') if False else t.replace('{PLAYER}','{STRVAR_1 3, 0, 0}').replace('{STR_VAR_1}','{STRVAR_1 50, 0, 0}')
    t=t.replace("'",'’')
    if opc: return t
    cx=TX.quebra(re.sub(r'\s+/\s+','¶',t.strip()),216); r=''
    for k,c in enumerate(cx): r+=''.join(('' if n==0 else '\n' if n==1 else '\f')+x for n,x in enumerate(c))+('\r' if k<len(cx)-1 else '')
    return re.findall(r'[^\n\r\f]*[\n\r\f]|[^\n\r\f]+',r)
json.dump(dict(key=54321,messages=[dict(id=l,en_US=compoe(TXT[l],l in OPC)) for l in nomes]),open(D+'res/text/lendas_br.json','w',encoding='utf8'),ensure_ascii=False,indent=2)
# --------------------------------------------------- mapas, tabela e nomes
if 'grava' in sys.argv:
    p5=ev('veilstone_store_5f')
    p5['object_events'].append(dict(id='LOCALID_BR_PEDRAS',graphics_id='OBJ_EVENT_GFX_CASHIER_F',movement_type='MOVEMENT_TYPE_LOOK_SOUTH',trainer_type='TRAINER_TYPE_NONE',hidden_flag='0',script='BR_VendedorDePedras',initial_dir='DIR_SOUTH',data=[],movement_range_x=0,movement_range_z=0,x=colisao.PEDRAS[0],z=colisao.PEDRAS[1],y=0))
    for m,J in EV.items(): open(D+f'res/field/maps/{m}/events.json','w',encoding='utf8').write(json.dumps(J,ensure_ascii=False,indent=4)+'\n')
masc=[]
for f,c in TAB:
    if c is None: masc.append((f,'VAR_BR_LENDA_1',0)); continue
    q,_,n=c; masc.append((f,f'VAR_BR_LENDA_{q}',sum(1<<k for k in (n if isinstance(n,tuple) else (n,)))))
open(D+'include/data/bichos_de_lenda.h','w').write('// Gerado por ferramentas/lendas_ds.py: quem so aparece no mapa em certos momentos da trama\nstatic const struct {\n    u16 flag;\n    u16 var;\n    u16 estados; // bit n ligado = aparece quando a trama esta no estado n\n} sBichosDeLenda[] = {\n'+''.join(f'    {{ {f}, {v}, 0x{b:X} }},\n' for f,v,b in masc)+'};\n')
flags=[f for f,_ in TAB]+d.F+['FLAG_BR_COMECOU_3','FLAG_BR_COMECOU_6']+d.PA+d.PE+[f'FLAG_BR_{k}_{i}' for k in('PROVA','PREMIO') for i in range(1,7)]
vars_=[f'VAR_BR_LENDA_{i}' for i in range(1,16)]+['VAR_BR_TOTEM','VAR_BR_TOTEM_ITEM']
P=D+'generated/vars_flags.txt'; t=open(P).read(); lf=re.findall(r'^FLAG_UNUSED_0x(?:03[BCD]|02[CD]|016|0170|0171)\w*',t,re.M); lv=['VAR_UNUSED_0x'+x for x in '406C 406D 406E 406F 408F 40A2 40AF 40B0 40B3 40C0 40C9 40D2 40EA 40EB 40EC 40EE 40FA 4109 411C'.split()]
for nm,livres in((flags,lf),(vars_,lv)):
    falta=[n for n in nm if not re.search(rf'^{n}\b',t,re.M)]; livres=[x for x in livres if re.search(rf'^{x}\b',t,re.M)]; assert len(falta)<=len(livres),(len(falta),len(livres))
    for n,x in zip(falta,livres): t=re.sub(rf'^{x}\b',n,t,flags=re.M); assert not subprocess.run(['git','-C',D,'grep','-lw',x,'--','src','res','include'],capture_output=True).stdout,x
open(P,'w').write(t)
P=D+'generated/object_events_gfx.txt'; t=open(P).read(); t=re.sub(r'OBJ_EVENT_GFX_ESPECIE_\w+ = .*\n','',t)
esp=[l.split(' ')[0] for l in open(D+'generated/species.txt').read().split('\n')]
t=t.replace('OBJ_EVENT_GFX_ESPECIE = 12288\n','OBJ_EVENT_GFX_ESPECIE = 12288\n'+''.join(f'OBJ_EVENT_GFX_ESPECIE_{s} = {12288+esp.index("SPECIES_"+s)}\n' for s in sorted(ESP,key=lambda s:esp.index('SPECIES_'+s)))); open(P,'w').write(t)
print(len(O),'linhas',len(TXT),'textos',len(OPC),'opções',len(flags),'flags',cnt[0],'lutas')
