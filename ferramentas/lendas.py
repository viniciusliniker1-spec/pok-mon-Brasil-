# lendas.py: doze tramas de lendas brasileiras, com pistas, enigmas do folclore e encontros (estado em VAR_BR_LENDA_1..12)
import json,re,sys,collections
import desafios as d
from desafios import L,e,diz,pergunta,sim,fim,som,G,S,X,obj
d.PRE='BR_Lenda'; V=[None]+[f'VAR_BR_LENDA_{i}' for i in range(1,13)]; O=collections.defaultdict(list); TR=collections.defaultdict(list)
GX='OBJ_EVENT_GFX_'
def bloco(m): 
    J=json.load(open(G+f'data/maps/{m}/map.json')); LY=next(l for l in json.load(open(G+'data/layouts/layouts.json'))['layouts'] if l.get('id')==J['layout'])
    b=open(G+LY['blockdata_filepath'],'rb').read(); w,h=LY['width'],LY['height']; at=[]
    for k in('primary','secondary'):
        n=re.search(r'const u(?:16|32) (?:gMetatileAttributes_)'+LY[k+'_tileset'].replace('gTileset_','')+r'\[\] = INCBIN_U(?:16|32)\("([^"]+)"',ATR); at.append(open(G+n[1],'rb').read())
    def beh(i): a,j=(at[0],i) if i<512 else (at[1],i-512); return a[2*j]
    c=[[int.from_bytes(b[2*(y*w+x):2*(y*w+x)+2],'little') for x in range(w)] for y in range(h)]
    return J,w,h,[[(q>>10&3,q>>12,beh(q&1023)) for q in l] for l in c]
ATR=open(G+'src/data/tilesets/metatiles.h').read(); pos={}
def lugar(m,x0,y0,dist=2,chao=(0,)):
    J,w,h,c=bloco(m); oc=[(o['x'],o['y']) for o in J['object_events'] if 'BR_Lenda' not in o['script']]+pos.setdefault(m,[]); wp=[(q['x'],q['y']) for q in J['warp_events']]+[(q['x'],q['y']) for q in J['coord_events']]+[(q['x'],q['y']) for q in J['bg_events']]
    liv=lambda x,y:0<=x<w and 0<=y<h and c[y][x][0]==0 and c[y][x][1] in(3,) and c[y][x][2]!=0x10
    R=sorted((abs(x-x0)+abs(y-y0),x,y) for x in range(2,w-2) for y in range(2,h-2))
    for _,x,y in R:
        if all(liv(x+i,y+j) for i in(-1,0,1) for j in(-1,0,1)) and c[y][x][2] in chao and all(abs(x-a)+abs(y-b)>dist for a,b in oc) and all(abs(x-a)+abs(y-b)>1 for a,b in wp): pos[m].append((x,y)); return x,y
    raise SystemExit(f'sem lugar em {m}')
def npc(m,g,x,y,sc,flag='0',mv='MOVEMENT_TYPE_LOOK_AROUND',dist=2,chao=(0,)):
    x,y=lugar(m,x,y,dist,chao); o=dict(local_id='LOCALID_BR_LENDA_'+sc.split('_')[-1].upper()) if flag!='0' else {}; o.update(obj(g if '(' in g else GX+g,x,y,3,'BR_Lenda_'+sc,flag,mv)); O[m].append(o); print(m,sc,x,y); return x,y
def bicho(m,sp,x,y,sc,flag,cond,chao=(0,)):   # some até a condição valer
    npc(m,f'{GX}SPECIES({sp})',x,y,sc,flag,'MOVEMENT_TYPE_WALK_IN_PLACE_DOWN',chao=chao); TR[m].append((flag,cond))
def se(q,op,n,l): e(f'goto_if_{op} {V[q]}, {n}, {l}')
def inicio(l): L('BR_Lenda_'+l); e('lock','faceplayer')
def sub(l): L('BR_Lenda_'+l)
def anda(q,n): e(f'setvar {V[q]}, {n}')
def premio(item,l,n=1): e(f'giveitem {item}'+(f', {n}' if n>1 else ''),f'goto_if_eq VAR_RESULT, FALSE, BR_Lenda_Cheia')
def luta(sp,lv,l,item='ITEM_SITRUS_BERRY',prova=True,boost='1, 1, 0, 1'):
    e('closemessage')
    if prova: e('setflag FLAG_BR_PROVA_EM_CURSO')
    e('waitse',f'playmoncry SPECIES_{sp}, CRY_MODE_ENCOUNTER','waitmoncry',f'settotemboost B_POSITION_OPPONENT_LEFT, {boost}',f'setwildbattle SPECIES_{sp}, {lv}, {item}','dowildbattle')
    if prova: e('clearflag FLAG_BR_PROVA_EM_CURSO')
    e('specialvar VAR_RESULT, GetBattleOutcome')
def some(flag): e('fadescreen FADE_TO_BLACK',f'setflag {flag}','removeobject VAR_LAST_TALKED','fadescreen FADE_FROM_BLACK')
def fecha(): e('playfanfare MUS_OBTAIN_ITEM',f'message {d.T("Lenda registrada no Caderno da Vó Sinhá!")}','waitfanfare','waitmessage')
C=GX
L('BR_Lenda_Cheia'); diz("Sua Mochila está cheia! Abra um espaço e fale comigo de novo."); fim()

# ===== 1. O arteiro do Arraial: Sacirol (caipira) =====
npc('OldaleTown','EXPERT_F',8,14,'Sinha')
inicio('Sinha')
for n,l in ((1,'Sinha1'),(2,'Sinha2'),(3,'Sinha3'),(4,'Sinha4'),(5,'Sinha5')): se(1,'eq',n,'BR_Lenda_'+l)
diz("Ocê gosta de causo, fio? Eu sou a Vó Sinhá e guardo no meu Caderno toda lenda dessa terra. / Lenda é bicho vivo: se ninguém conta, ela some.")
e('goto_if_unset FLAG_BADGE02_GET, BR_Lenda_SinhaCedo'); diz("E tem uma aqui no Arraial aprontano! Sargaram meu café, deram nó na crina da égua e sumiram com meus óculos. / Isso é arte do Sacirol! Pra pegar ele carece de peneira, garrafa e reza.")
sim("Ocê me ajuda a pegar esse danado?",'BR_Lenda_SinhaNao'); anda(1,1); diz("Deus lhe pague! A peneira tá com o Zé do Garimpo, na Rota 102. / Despois a garrafa, com a Dona Zica, em Ouro Velho."); fim()
sub('SinhaCedo'); diz("Ocê inda é novinho na estrada. Volte com duas Insígnias, que eu tenho um serviço procê!"); fim()
sub('SinhaNao'); diz("Tá bão. Mas esconde bem as suas meia, viu? Ele adora um pé só!"); fim()
sub('Sinha1'); diz("A peneira tá com o Zé do Garimpo, ali na Rota 102. Vai lá, fio!"); fim()
sub('Sinha2'); diz("Peneira boa! Agora farta a garrafa da Dona Zica, em Ouro Velho."); fim()
sub('Sinha3'); diz("Já tem tudo! O redemoinho dele tá rodano na Rota 101. / Joga a peneira em riba e não pisca!"); fim()
sub('Sinha4'); diz("Meus óculos! Tavam na minha cabeça o tempo todo… Mas o resto foi ele, viu?"); premio('ITEM_LUCKY_EGG','Sinha'); fecha(); anda(1,5)
diz("Arteiro também é gente boa. Sem o Sacirol, quem é que ia lembrar a gente de rir? / Agora eu vô lhe contar onde tem mais lenda precisano docê."); e('goto BR_Lenda_Sinha5')
sub('Sinha5'); se(6,'ge',4,'BR_Lenda_SinhaFim'); se(6,'eq',3,'BR_Lenda_SinhaTres'); se(6,'eq',2,'BR_Lenda_SinhaMedo')
for q,n,l in ((2,4,'SDica2'),(3,4,'SDica3'),(4,4,'SDica4'),(5,4,'SDica5')): se(q,'lt',n,'BR_Lenda_'+l)
anda(6,1); diz("Fio do céu… O Caderno tá cheinho! O Arteiro, a Cobra de Fogo, o Sétimo Filho, o Guardião e a Mãe do Rio! / Hoje de noite as lendas tão se juntano na Rota 101. É o Conselho! / Vai lá, que é ocê que elas tão esperano."); fim()
for k,t in ((2,"Em Cinzal tem brigadista pedino socorro. O cerrado tá queimano e tem cobra de fogo no meio!"),(3,"Em Brejo Verde tem mãe chorano: o sétimo filho some toda lua cheia. Vá ver, fio."),(4,"Lá no Seringal tão ouvino grito na mata e árvore caino. Procure o Seu Raimundo."),(5,"Em Baía Bela tem pescador que largou tudo pra ficar olhano o mar. Isso é canto da Iara!")): sub(f'SDica{k}'); diz(t); fim()
sub('SinhaFim'); diz("O Caderno da Vó Sinhá tá completo, e a última página tem o seu nome, {PLAYER}. / Agora conta ocê os causo pros mais novo. É assim que a lenda vive!"); fim()
npc('Route102','HIKER',22,8,'Garimpo'); inicio('Garimpo'); se(1,'eq',1,'BR_Lenda_Garimpo1'); diz("Tô peneirano esse córgo faz vinte ano. Já achei três botão e uma dentadura!"); fim()
sub('Garimpo1'); pergunta("A Vó Sinhá mandou buscar a peneira? Mas só levo fé em quem conhece o Sacirol! Quantas perna ele tem?",("Duas","Uma só","Quatro, igual mesa")); e('goto_if_ne VAR_RESULT, 1, BR_Lenda_GarimpoNao'); som('SE_SUCCESS'); anda(1,2); diz("Uma só, e corre mais que nóis tudo! Toma a peneira. / Falta a garrafa: Dona Zica, em Ouro Velho!"); fim()
sub('GarimpoNao'); som('SE_FAILURE'); diz("Xii! Assim ele leva até as suas bota. Pensa mió e volta."); fim()
npc('PetalburgCity','WOMAN_4',12,18,'Zica'); inicio('Zica'); se(1,'eq',2,'BR_Lenda_Zica2'); diz("Uai, eu faço doce de leite, sô! Guardo tudo em garrafa, por causa das formiga."); fim()
sub('Zica2'); pergunta("Garrafa pra prender o Sacirol? Eu tenho! Mas e a rolha? O que é que a gente risca nela pra ele num fugir?",("Uma cruz","Um coração","O preço")); e('goto_if_ne VAR_RESULT, 0, BR_Lenda_ZicaNao'); som('SE_SUCCESS'); anda(1,3); diz("Isso mesmo, uma cruz! Leva a garrafa, uai. / O redemoinho passou aqui agorinha, ino pras banda da Rota 101."); fim()
sub('ZicaNao'); som('SE_FAILURE'); diz("Nó! Desse jeito ele sai e ainda come o doce. Pensa outra vez, sô."); fim()
bicho('Route101','SACIROL',10,10,'Saci','FLAG_TEMP_1A',(1,'eq',3)); inicio('Saci'); diz("O redemoinho para bem na sua frente. Lá dentro alguém ri! / Você joga a peneira…"); luta('SACIROL',20,'Saci',boost='0, 0, 1'); e('goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Lenda_SaciNao')
pergunta("Sacirol está preso na garrafa! Ele tira a carapuça e faz cara de choro. O que você faz?",("Solta o Sacirol","Fecha com a rolha")); e('goto_if_eq VAR_RESULT, 1, BR_Lenda_SaciPreso'); diz("Sacirol ri, dá uma pirueta e devolve tudo: os óculos, as meias e o açúcar!"); e('goto BR_Lenda_SaciSai')
sub('SaciPreso'); diz("Você fecha a garrafa… mas ela está vazia! / Sacirol já está atrás de você, com a sua rolha na mão. Ele ri e devolve o que pegou."); e('goto BR_Lenda_SaciSai')
sub('SaciSai'); anda(1,4); some('FLAG_TEMP_1A'); diz("O vento sumiu. A Vó Sinhá precisa saber disso!"); fim(); sub('SaciNao'); diz("O redemoinho escapou da peneira!"); fim()

# ===== 2. A cobra de fogo: Boitachá e a queimada (goiano) =====
npc('FallarborTown','MAN_4',10,13,'Brigada'); inicio('Brigada')
for n in (1,2,3,4): se(2,'eq',n,f'BR_Lenda_Brigada{n}')
diz("Uai, moço, ajuda nóis! Sou o Tonhão, da Brigada do Cerrado. O fogo tá comeno tudo na beira da Rota 113! / E num foi raio não. Foi gente da Coivara, com galão de gasolina!"); sim("Cê vai lá apagar esse trem com nóis?",'BR_Lenda_BrigadaNao'); anda(2,1); diz("Bão demais! O sujeito tá na Rota 113, no meio da cinza. Cuidado, que ele num é flor que se cheire!"); fim()
sub('BrigadaNao'); diz("Tá certo. Mas se mudar de ideia, o cerrado agradece."); fim(); sub('Brigada1'); diz("O homem da Coivara tá na Rota 113, com o galão na mão!"); fim()
sub('Brigada2'); diz("Cê botou ele pra correr! Mas agora tem um fogo diferente andano na Rota 114, cheio de olho… / Minha avó dizia: com a Boitachá, num corre e num encara. Fecha o olho e fica quietim!"); fim()
sub('Brigada3'); diz("Ela te reconheceu? Então é verdade: a Boitachá num queima a mata, ela guarda!"); premio('ITEM_CHARCOAL','Brigada'); fecha(); anda(2,4); diz("Esse Carvão sobrou do último incêndio. Que ele sirva pra lembrar, e não pra queimar."); fim()
sub('Brigada4'); diz("O capim-dourado já tá brotano de novo. O cerrado é teimoso, uai!"); fim()
npc('Route113','MAGMA_MEMBER_M',30,8,'Capanga','FLAG_TEMP_1B',chao=(0,0x24,0x2,0x3,0x21)); TR['Route113'].append(('FLAG_TEMP_1B',(2,'eq',1))); inicio('Capanga'); diz("Coivara: Qual é? Tô só limpando o terreno! Com fogo é mais rápido. / Quem vai me impedir? Você? Torkoal, acende esse aí!"); luta('TORKOAL',27,'Capanga','ITEM_ORAN_BERRY',boost='1'); e('goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Lenda_CapangaNao'); anda(2,2); diz("Coivara: Meu Torkoal apagou! E… que luz é aquela na Rota 114? São olhos! Muitos olhos! / Eu vou embora daqui!"); some('FLAG_TEMP_1B'); diz("O homem fugiu e largou o galão. Você apagou o resto do fogo."); fim(); sub('CapangaNao'); diz("Coivara: Vai ficar olhando?"); fim()
bicho('Route114','BOITACHA',22,37,'Boita','FLAG_TEMP_1A',(2,'eq',2)); inicio('Boita'); pergunta("Uma cobra de fogo com cem olhos se ergue na sua frente. Ela acha que foi você! O que você faz?",("Sai correndo","Encara os olhos dela","Fecha os olhos, parado")); e('goto_if_ne VAR_RESULT, 2, BR_Lenda_BoitaNao'); som('SE_SUCCESS'); diz("O calor passa bem perto do seu rosto… e para. / Boitachá sentiu a água nas suas mãos. Ela sabe quem apagou o fogo! / Agora ela quer medir a sua coragem."); luta('BOITACHA',36,'Boita','ITEM_CHARCOAL',False)
e('goto_if_eq VAR_RESULT, B_OUTCOME_WON, BR_Lenda_BoitaSim','goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_Lenda_BoitaSim'); diz("Boitachá continua ali, de olhos abertos."); fim(); sub('BoitaSim'); anda(2,3); some('FLAG_TEMP_1A'); diz("No chão queimado, já apareceu um broto verde. Tonhão vai gostar de saber!"); fim()
sub('BoitaNao'); som('SE_FAILURE'); diz("O clarão cega você por um instante! Quem corre ou encara a Boitachá perde o rumo. / Pense no que os antigos ensinam."); fim()

# ===== 3. O sétimo filho: Lobisério (cuiabano / Rota 117) =====
npc('VerdanturfTown','WOMAN_5',9,8,'Nha'); inicio('Nha')
for n in (1,2,3,4): se(3,'eq',n,f'BR_Lenda_Nha{n}')
diz("Vôte! Num prego o olho faz é tempo, tchá por Deus! Tenho sete filho homem, e o caçula, o Setinho, some toda noite de lua. / O povo já tá falano que ele vira bicho!"); sim("Ocê procura meu guri pra mim?",'BR_Lenda_NhaNao'); anda(3,1); diz("Agora o quê que nós faz? Pergunta pro Seu Galdino, que cria galo na Rota 117. Ele vê tudo que passa de noite."); fim()
sub('NhaNao'); diz("Ah… Então num vai espalhar, que o povo daqui fala demais."); fim(); sub('Nha1'); diz("O Seu Galdino tá na Rota 117, com os galo dele. Vai lá, xômano!"); fim(); sub('Nha2'); diz("Tem uivo na Rota 117? Ai, meu Setinho! Corre lá!"); fim()
sub('Nha3'); diz("O Setinho voltou e contou tudo! Ele num virava bicho, vôte! Ele levava janta pro bicho! / E eu aqui sem saber por que sumia tanto bolo de arroz…"); premio('ITEM_BLACK_GLASSES','Nha'); fecha(); anda(3,4); diz("Cuida bem do Lobisério. Noite de lua, dá um bolo de arroz pra ele!"); fim(); sub('Nha4'); diz("O Setinho agora quer ser Treinador. Culpa sua, xômano!"); fim()
npc('Route117','OLD_MAN',20,10,'Galdino'); inicio('Galdino'); se(3,'eq',1,'BR_Lenda_Galdino1'); se(3,'eq',2,'BR_Lenda_Galdino2'); diz("Meu galo canta às quatro e meia, faça sol ou faça chuva. Relógio pra quê, meu?"); fim()
sub('Galdino1'); pergunta("O filho da Nhá? Ó, na lua cheia meu galo não cantou, e tinha pegada de lobo no terreiro. Você sabe até quando dura o Lobisomem?",("Até o galo cantar","Até o Carnaval","Até a hora do almoço")); e('goto_if_ne VAR_RESULT, 0, BR_Lenda_GaldinoNao'); som('SE_SUCCESS'); anda(3,2); e('clearflag FLAG_TEMP_1A','clearflag FLAG_TEMP_1B','addobject LOCALID_BR_LENDA_LOBI','addobject LOCALID_BR_LENDA_SETINHO'); e('playmoncry SPECIES_LOBISERIO, CRY_MODE_ROAR_1','waitmoncry'); diz("Isso! Quando o galo canta, ele volta ao normal. / Orra, você ouviu? Tá uivando aqui na rota! Vai, que eu fico com os galos!"); fim()
sub('GaldinoNao'); som('SE_FAILURE'); diz("Tá de brincadeira, né, meu? Pensa bem: quem é que manda a noite embora?"); fim(); sub('Galdino2'); diz("O uivo veio daqui da rota mesmo! Eu não saio do galinheiro nem a pau!"); fim()
bicho('Route117','LOBISERIO',30,8,'Lobi','FLAG_TEMP_1A',(3,'eq',2)); lx,ly=pos['Route117'][-1]; npc('Route117','LITTLE_BOY',lx+2,ly,'Setinho','FLAG_TEMP_1B','MOVEMENT_TYPE_FACE_LEFT',dist=1); TR['Route117'].append(('FLAG_TEMP_1B',(3,'eq',2)))
inicio('Setinho'); diz("Setinho: Psiu! Eu não sou lobisomem, não! Eu trago comida pra ele. / Ele guarda a estrada de noite, e todo mundo joga pedra só porque ele é feio. / Se você ganhar dele numa luta justa, ele confia em você. Leva ele pra um lugar bom?"); fim()
inicio('Lobi'); diz("O lobo de juba em brasa mostra os dentes. Atrás dele, um menino segura um prato de bolo de arroz."); luta('LOBISERIO',34,'Lobi','ITEM_BLACK_GLASSES',False,'1, 0, 1'); e('goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_Lenda_LobiSim','goto_if_eq VAR_RESULT, B_OUTCOME_WON, BR_Lenda_LobiVolta'); diz("Lobisério recuou um passo, mas não foi embora."); fim()
sub('LobiVolta'); diz("Setinho: Você ganhou! Mas ele só vai embora com quem oferece uma Poké Bola. Descansa e tenta de novo, eu cuido dele!"); fim()
sub('LobiSim'); anda(3,3); e('fadescreen FADE_TO_BLACK','setflag FLAG_TEMP_1A','setflag FLAG_TEMP_1B','removeobject LOCALID_BR_LENDA_LOBI','fadescreen FADE_FROM_BLACK'); diz("Setinho: Ele abanou o rabo! Os dois rabos! / Vou correndo contar tudo pra minha mãe. Passa lá em casa, em Brejo Verde!"); e('fadescreen FADE_TO_BLACK','removeobject LOCALID_BR_LENDA_SETINHO','fadescreen FADE_FROM_BLACK'); fim()

# ===== 4. O guardião da mata: Mapingor (amazonense) =====
npc('FortreeCity','OLD_MAN',14,12,'Raimundo'); inicio('Raimundo')
for n in (1,2,3,4): se(4,'eq',n,f'BR_Lenda_Raimundo{n}')
diz("Égua, maninho, a mata tá gritando! É motosserra de dia e um urro medonho de noite. / Eu cortei seringa quarenta anos e te digo: é o Mapingor. Ele só aparece quando derrubam árvore."); sim("Tu ajuda a descobrir quem tá derrubando?",'BR_Lenda_RaimundoNao'); anda(4,1); diz("Tu é dos bons! A Curica, minha neta, tá na Rota 120 seguindo uns rastros. Fala com ela!"); fim()
sub('RaimundoNao'); diz("Pois fica esperto na mata, maninho. Ela tem dono."); fim(); sub('Raimundo1'); diz("A Curica tá na Rota 120, atrás dos rastros."); fim(); sub('Raimundo2'); diz("O pessoal de El Progresso tá na Rota 120! Vai lá antes do Mapingor, que ele não conversa!"); fim()
sub('Raimundo3'); diz("Maninho, a motosserra calou! Ouve só: é passarinho!"); premio('ITEM_MIRACLE_SEED','Raimundo'); fecha(); anda(4,4); diz("Eu já plantei cem mudas onde eles derrubaram. O Mapingor ficou olhando de longe, e foi embora em paz."); fim(); sub('Raimundo4'); diz("De noite ainda ouço o urro. Mas agora eu durmo tranquilo: é o vigia trabalhando."); fim()
npc('Route120','GIRL_1',12,12,'Curica',chao=(0,)); inicio('Curica'); se(4,'eq',1,'BR_Lenda_Curica1'); diz("Meu avô me ensinou a ler rastro. Este aqui é de… hum, é o meu mesmo."); fim()
sub('Curica1'); pergunta("Tem dois rastros! Um é de bota e vai pro sul. O outro é de pé descalço e vai pro norte, mas o calcanhar tá na frente. De quem é esse?",("De um dançarino","Do Curupyro","De El Progresso")); e('goto_if_ne VAR_RESULT, 1, BR_Lenda_CuricaNao'); som('SE_SUCCESS'); anda(4,2); e('clearflag FLAG_TEMP_1A','addobject LOCALID_BR_LENDA_LENHA'); diz("Pés virados, é o Curupyro! Então ele foi foi pro sul, atrás das botas!".replace('foi foi','foi')+" / É lá que tá quem derruba a mata. Procura mais pra baixo aqui na rota!"); fim()
sub('CuricaNao'); som('SE_FAILURE'); diz("Olha direito, maninho! Que bicho anda com o pé virado pra trás?"); fim()
npc('Route120','AQUA_MEMBER_M',14,26,'Lenha','FLAG_TEMP_1A',chao=(0,2)); TR['Route120'].append(('FLAG_TEMP_1A',(4,'eq',2)))
inicio('Lenha'); diz("Progresso: ¡Che, pibe! Esta madera es para la nueva represa del Jefe. Árbol hay de sobra, ¿no? / ¿Que no? ¡Crawdaunt, cortá a este también!"); luta('CRAWDAUNT',38,'Lenha',boost='1'); e('goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Lenda_LenhaNao'); diz("Progresso: ¡Mi sierra se rompió! ¿Y ese olor? ¿Y esa boca en la panza? / ¡Mamita querida!"); some('FLAG_TEMP_1A')
diz("O chão treme. Mapingor sai da mata e olha para a motosserra quebrada… e depois para você. / Ele bate no peito: quer saber se você é forte o bastante para guardar a mata."); luta('MAPINGOR',42,'Lenha','ITEM_MIRACLE_SEED',False); e('goto_if_eq VAR_RESULT, B_OUTCOME_WON, BR_Lenda_LenhaSim','goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_Lenda_LenhaSim'); diz("Mapingor voltou para o meio das árvores, mas a questão não acabou."); fim()
sub('LenhaSim'); anda(4,3); diz("A mata ficou em silêncio, e depois cheia de cantos. O Seu Raimundo precisa ouvir isso!"); fim(); sub('LenhaNao'); diz("Progresso: ¿Seguís acá?"); fim()

# ===== 5. O canto da Mãe do Rio: Iarapema (carioca / baiano) =====
npc('LilycoveCity','WOMAN_2',26,24,'Marlene'); inicio('Marlene')
for n in (1,2,3,4): se(5,'eq',n,f'BR_Lenda_Marlene{n}')
diz("Caraca, me ajuda! Meu marido, o Zeca, tá plantado na praia há três dias. Não come, não dorme, só olha pro mar! / Diz que tem uma moça cantando. Eu não ouço é nada!"); sim("Tu descobre o que tá rolando com ele?",'BR_Lenda_MarleneNao'); anda(5,1); diz("Valeu, tu é brabo! Fala com ele ali na areia. Mas não escuta cantoria nenhuma, hein?"); fim()
sub('MarleneNao'); diz("Pô, mané… Se ouvir alguém cantando, tapa o ouvido!"); fim(); sub('Marlene1'); diz("O Zeca tá lá na praia do lado do hotel, feito poste. Fala com ele!"); fim(); sub('Marlene2'); diz("Pente? Que pente? Ih, em Porto Maré tem uma feira que vende de tudo, até coisa que não devia…"); fim(); sub('Marlene3'); diz("Tu achou o pente dela? Então corre lá na praia, mermão!"); fim()
sub('Marlene4'); diz("O Zeca voltou! Com fome de três dias, mas voltou! / Agora ele só pesca o que a gente come, e joga uma flor no mar toda sexta. Valeu demais!"); fim()
zx,zy=npc('LilycoveCity','FISHERMAN',46,31,'Zeca',mv='MOVEMENT_TYPE_FACE_DOWN',chao=(0,0x21,0x22,0x17)); inicio('Zeca'); se(5,'eq',1,'BR_Lenda_Zeca1'); se(5,'eq',2,'BR_Lenda_Zeca2'); se(5,'eq',3,'BR_Lenda_Zeca3'); se(5,'ge',4,'BR_Lenda_Zeca4'); diz("Zeca: …Que voz bonita…"); fim()
sub('Zeca1'); e('playmoncry SPECIES_IARAPEMA, CRY_MODE_ENCOUNTER','waitmoncry'); pergunta("O canto sai das ondas e as suas pernas começam a andar sozinhas! O que você faz?",("Canta junto","Entra na água","Tapa os ouvidos")); e('goto_if_ne VAR_RESULT, 2, BR_Lenda_ZecaNao'); som('SE_SUCCESS'); anda(5,2); diz("Com os ouvidos tapados, você enxerga: Iarapema chora entre as ondas. / Ela passa a mão no cabelo solto. Roubaram o pente dela! / Zeca: Um argentino… passou aqui… vendendo um pente de ouro… ia pra feira… de Porto Maré…"); fim()
sub('ZecaNao'); som('SE_FAILURE'); diz("Quando você percebe, está com água pela cintura! Uma onda joga você de volta na areia. / Não dá para vencer esse canto ouvindo."); fim(); sub('Zeca2'); diz("Zeca: …o pente dela… na feira… de Porto Maré…"); fim()
sub('Zeca3'); diz("Você ergue o pente de ouro. O mar fica liso feito espelho."); e('clearflag FLAG_TEMP_1A','addobject LOCALID_BR_LENDA_IARA','playmoncry SPECIES_IARAPEMA, CRY_MODE_ENCOUNTER','waitmoncry'); diz("Iarapema: Quem cuida do que é da água, a água cuida também. / O homem que você soltou vai lembrar do meu canto só em sonho. / Guarde esta gota. Quando os rios forem presos, eu vou precisar de você."); premio('ITEM_MYSTIC_WATER','Zeca'); fecha(); anda(5,4); e('fadescreen FADE_TO_BLACK','setflag FLAG_TEMP_1A','removeobject LOCALID_BR_LENDA_IARA','fadescreen FADE_FROM_BLACK'); diz("Zeca: Ué… que dia é hoje? Mermão, que fome! Cadê a Marlene?"); fim()
sub('Zeca4'); diz("Zeca: Eu sonhei com uma música… Mas ó, não conta pra Marlene, não!"); fim()
npc('LilycoveCity',f'{GX}SPECIES(IARAPEMA)',zx+2,zy,'Iara','FLAG_TEMP_1A','MOVEMENT_TYPE_WALK_IN_PLACE_DOWN',dist=1,chao=(0,0x21,0x22,0x17)); TR['LilycoveCity'].append(('FLAG_TEMP_1A',None)); inicio('Iara'); fim()
npc('SlateportCity','MANIAC',12,28,'Feira',chao=(0,0x21)); inicio('Feira'); se(5,'eq',2,'BR_Lenda_Feira2'); diz("Ôxe, chegue mais! Tenho rádio sem pilha, pilha sem rádio e sandália do pé esquerdo!"); fim()
sub('Feira2'); diz("O pente de ouro? Comprei de um gringo de El Progresso, meu rei. Desde então, toda noite pinga água do mar no meu teto!"); pergunta("Se tu me disser de quem é, eu devolvo sem cobrar nada!",("É da sua sogra","É da Mãe do Rio","É de plástico")); e('goto_if_ne VAR_RESULT, 1, BR_Lenda_FeiraNao'); som('SE_SUCCESS'); anda(5,3); diz("Valei-me! Leve, leve logo! E diga a ela que eu sou inocente, viu? / Agora volte pra praia de Baía Bela, e vá com fé!"); fim(); sub('FeiraNao'); som('SE_FAILURE'); diz("Ôxe, e desde quando isso faz chover dentro de casa? Pense direito, painho!"); fim()

# ===== 6. O Conselho das Lendas =====
for sp,x,y,sc,fl in (('LOBISERIO',7,12,'ConA','FLAG_TEMP_1B'),('SACIROL',9,12,'ConB','FLAG_TEMP_1C'),('BOITACHA',11,12,'ConC','FLAG_TEMP_1D'),('MAPINGOR',13,12,'ConD','FLAG_TEMP_1E')): bicho('Route101',sp,x,y,sc,fl,(6,'eq',1))
for sc in ('ConA','ConC','ConD'): inicio(sc); e('goto BR_Lenda_Conselho')
inicio('ConB'); e('goto BR_Lenda_Conselho'); sub('Conselho')
diz("Lobisério uiva, Boitachá acende os cem olhos, Mapingor bate no peito e Sacirol… rouba o seu boné e devolve. / De longe, no vento, vem o canto de Iarapema.")
diz("Vozes: Você nos ouviu quando ninguém mais contava as nossas histórias. / Mas há três mais antigos do que nós. O Sol, que acende o dia. A Lua, que conta as noites. E aquele que fala com o trovão. / Eles dormem. Quando Pindorama lembrar os nomes deles, vão acordar."); sim("O Conselho pede uma última prova. Você aceita?",'BR_Lenda_ConNao')
luta('SACIROL',55,'Con','ITEM_SITRUS_BERRY',boost='1, 1, 1, 1, 1'); e('goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Lenda_ConNao'); diz("Vozes: Guardião de Pindorama, leve o que é seu."); premio('ITEM_MASTER_BALL','Con'); fecha(); anda(6,2); e('fadescreen FADE_TO_BLACK')
for q in 'ABCD': e(f'removeobject LOCALID_BR_LENDA_CON{q}')
e(*[f'setflag FLAG_TEMP_1{q}' for q in 'BCDE'],'fadescreen FADE_FROM_BLACK'); diz("A clareira está vazia. No chão ficaram uma pegada virada, um tufo de pelo, uma brasa e… o seu boné, de novo."); fim(); sub('ConNao'); diz("Vozes: Estaremos aqui até o galo cantar."); fim()


# ===== depois do Conselho: três causos de medo e os três mais antigos =====
# estados: 0 nada, 1 pediram ajuda, 2 a lenda aparece, 3 venceu, 4 pegou, 5 venceu e já contou, 6 pegou e já contou
def lendaria(q,m,sp,lv,x,y,sc,fl,chega,prova,venceu,pegou,volta,item='ITEM_SITRUS_BERRY',chao=(0,),boost='1, 1, 0, 1'):
    bicho(m,sp,x,y,sc,fl,(q,'eq',(2,3,5)),chao=chao); inicio(sc); se(q,'ge',3,f'BR_Lenda_{sc}De'); diz(chega)
    if prova: t,o,k,errou=prova; pergunta(t,o); e(f'goto_if_ne VAR_RESULT, {k}, BR_Lenda_{sc}Errou'); som('SE_SUCCESS')
    e(f'goto BR_Lenda_{sc}Luta'); sub(sc+'De'); sim(volta,f'BR_Lenda_{sc}Sai'); sub(sc+'Luta'); luta(sp,lv,sc,item,False,boost)
    e(f'goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_Lenda_{sc}Pegou',f'goto_if_eq VAR_RESULT, B_OUTCOME_WON, BR_Lenda_{sc}Venceu',f'goto BR_Lenda_{sc}Sai')
    sub(sc+'Venceu'); se(q,'ge',3,f'BR_Lenda_{sc}Sai'); anda(q,3); diz(venceu); fim()
    sub(sc+'Pegou'); some(fl); se(q,'eq',5,f'BR_Lenda_{sc}Pegou2'); anda(q,4); diz(pegou); fim(); sub(sc+'Pegou2'); anda(q,6); diz(pegou); fim()
    if prova: sub(sc+'Errou'); som('SE_FAILURE'); diz(errou)
    else: sub(sc+'Errou')
    fim(); sub(sc+'Sai'); fim()
def entrega(q,sc,fala,item,depois):   # quem pediu ajuda ouve o fim da história
    sub(sc+'3'); diz(fala); premio(item,sc); fecha(); se(q,'eq',4,f'BR_Lenda_{sc}4b'); anda(q,5); diz(depois); fim(); sub(sc+'4b'); anda(q,6); diz(depois); fim()
def pede(q,sc,m,g,x,y,abre,quer,nao,vai,lembra,fala,item,depois,**k):
    npc(m,g,x,y,sc,**k); inicio(sc); se(q,'ge',5,f'BR_Lenda_{sc}5'); se(q,'ge',3,f'BR_Lenda_{sc}3'); se(q,'ge',1,f'BR_Lenda_{sc}1'); diz(abre); sim(quer,f'BR_Lenda_{sc}Nao'); anda(q,1); diz(vai); fim(); sub(sc+'Nao'); diz(nao); fim(); sub(sc+'1'); diz(lembra); fim(); entrega(q,sc,fala,item,depois); sub(sc+'5'); diz(depois); fim()
def sabe(q,sc,m,g,x,y,papo,enigma,certo,errou,**k):
    npc(m,g,x,y,sc,**k); t,o,c=enigma; inicio(sc); se(q,'eq',1,f'BR_Lenda_{sc}1'); diz(papo); fim(); sub(sc+'1'); pergunta(t,o); e(f'goto_if_ne VAR_RESULT, {c}, BR_Lenda_{sc}Nao'); som('SE_SUCCESS'); anda(q,2); diz(certo); fim(); sub(sc+'Nao'); som('SE_FAILURE'); diz(errou); fim()

# ===== 7. A Mula sem Cabeça (mineiro) =====
pede(7,'Tiao','LavaridgeTown','OLD_MAN',9,9,"Uai, sô, cê ouviu? Toda quinta de noite passa um galope aqui na rua, com fogo e relincho. / E o trem não tem cabeça! É a Mulacefa, sô!","Cê tem coragem de ajudar a coitada?","Tá certo. Dorme de janela fechada, viu?","Ela sofre por causa do freio de ferro. Quem tirar o freio, apaga a dor dela. / O Chico Ferreiro, na Rota 112, sabe como chegar perto sem levar coice!","O Chico Ferreiro tá na Rota 112. Ele que entende de ferro, uai!","Cê tirou o freio da Mulacefa? Nó, que coragem! / Na quinta passada não teve galope. Teve só uma moça cantarolando na estrada, de longe.",'ITEM_SPELL_TAG',"Agora eu durmo que é uma beleza, sô. Mas ainda deixo um balde d'água na porta, por via das dúvida.")
sabe(7,'Chico','Route112','BLACK_BELT',20,30,"Eu faço ferradura, uai. Só não faço freio. Freio prende demais.",("Quer chegar perto da Mulacefa? Então responde: o que é que a gente esconde pra ela não atacar?",("O dinheiro e o chapéu","As unhas e os dentes","O pão de queijo"),1),"Isso! Tudo que brilha: unha, dente e olho. Deita de bruço e deixa ela passar. / Ela anda aqui pertinho, na Rota 112. Vai com Deus, sô!","Nó! Assim ela te acerta no primeiro galope. Pensa: o que é que brilha no escuro?")
lendaria(7,'Route112','MULACEFA',48,26,34,'Mula','FLAG_TEMP_1B',"Um galope sacode o chão. No lugar da cabeça, um fogaréu! / Você se deita, esconde as unhas e fecha a boca. A Mulacefa para bem ao seu lado… e o freio de ferro brilha.",None,"Você puxa o freio de ferro e o fogo vira um sopro morno. / Por um segundo, alguém diz “obrigada”. Conte isso ao Seu Tião!","Sem o freio, a Mulacefa encosta o fogo na sua mão. Ele não queima. / Conte isso ao Seu Tião!","A Mulacefa espera na estrada, sem freio. Quer correr com ela?",'ITEM_CHARCOAL')

# ===== 8. A Cuca vem pegar (paulistano) =====
pede(8,'Cida','MauvilleCity','WOMAN_2',24,11,"Meu, olha a minha olheira! Faz sete noites que nenhuma criança dorme aqui em Nova Faísca. / Alguém sumiu com a cantiga de ninar. Ninguém lembra mais como é, tá ligado?","Cê ajuda a gente a achar a cantiga?","Suave. Vou passar mais um café, então.","Valeu, mano! Tem um seresteiro na Rota 117, o Seu Nestor. Se alguém lembra de música velha, é ele!","O Seu Nestor fica na Rota 117, com o violão dele. Vai lá, meu!","Shhh! Fala baixo! Eles dormiram! Dormiram, meu! / A cantiga voltou inteirinha. E sabe quem ficou cantando na janela até o fim? Uma velha de cabelo loiro…",'ITEM_BLACK_SLUDGE',"A Cuca só dorme uma noite a cada sete anos, sabia? Vai ver, ela só queria que alguém cantasse pra ela.")
sabe(8,'Nestor','Route117','GENTLEMAN',30,9,"Ô noite, ô lua… Meu, hoje ninguém mais faz serenata. É tudo caixinha de som!",("Cantiga de ninar? Eu lembro só do começo: “Nana, neném, que a Cuca vem…” O que é que vem depois, mesmo?",("Jantar","Dançar","Pegar"),2),"“…pegar!” É isso! Meu, me arrepiei todo! / Quem roubou a cantiga foi a própria Cucabra. A toca dela é no Túnel Esperança. Canta pra ela e fica esperto!","Hmm, não rimou. Pensa bem, mano: o que é que a Cuca faz com quem não dorme?")
lendaria(8,'RusturfTunnel','CUCABRA',50,16,8,'Cuca','FLAG_TEMP_1B',"O caldeirão borbulha no escuro. Dentro dele gira uma cantiga, presa numa bolha verde. / Cucabra: Quem é que ainda está acordado?",("Cucabra: Se sabe cantar, cante. Se não sabe, durma! O que você faz?",("Canta “Nana, neném”","Sai correndo","Prova a sopa"),0,"Seus olhos pesam… Quando você acorda, está de babador. A Cucabra ri baixinho."),"A bolha estoura e a cantiga voa para Nova Faísca! / Cucabra boceja. Faz sete anos que ela não fazia isso. Conte à Dona Cida!","Cucabra solta a cantiga, deita no fundo da bola e ronca. / Conte à Dona Cida!","Cucabra: Veio cantar de novo? Então cante lutando!",'ITEM_BLACK_SLUDGE',chao=(8,0))

# ===== 9. A Cobra Grande (amazonense) =====
pede(9,'Socorro','FortreeCity','EXPERT_F',22,8,"Maninho, três barcos sumiram no igarapé este mês. Quem voltou jura que viu um navio todo aceso, sem ninguém dentro. / Navio nada! É a Buiúna, a Cobra Grande!","Tu tem coragem de ir atrás dela?","Tá bom, mano. Mas de noite, na água, não te mete!","Égua, tu é valente! O Mestre Josué, na Rota 119, conhece cada curva desse rio. Fala com ele primeiro!","O Mestre Josué fica na beira do rio, na Rota 119.","Os três barcos voltaram, maninho! Cheios de peixe, e com as luzes acesas! / Ela não engolia ninguém. Ela tava era tirando os barcos do caminho da represa de El Progresso, que ia estourar!",'ITEM_LEFTOVERS',"Quando vejo luz grande no rio, eu aceno. E não é que ela pisca de volta?")
sabe(9,'Josue','Route119','SAILOR',16,30,"O rio é uma rua, mano. Só que a rua se mexe.",("Tu procura a Buiúna? Então me diz: a luz vem vindo no rio, de noite. Como tu sabe que não é barco?",("Não tem barulho de motor","A luz é cor-de-rosa","Toca brega bem alto"),0),"Isso, maninho! Barco faz zoada. A Buiúna só faz banzeiro, e no silêncio. / Ela tá encostada na beira, aqui mesmo na Rota 119. Vai devagar!","Se fosse isso, era a festa da minha prima! Escuta o rio e pensa de novo.")
lendaria(9,'Route119','BUIUNA',52,18,36,'Buiuna','FLAG_TEMP_1B',"Duas lanternas amarelas se acendem na margem. Não há motor. Não há vento. Só o banzeiro batendo nos seus pés. / As lanternas piscam. São olhos.",None,"A Buiúna baixa a cabeça e afunda sem fazer barulho. Atrás dela, três barcos soltos descem o rio. / Conte isso à Dona Socorro!","As lanternas se apagam, uma por uma, e o rio volta a correr. Três barcos soltos aparecem na curva. / Conte isso à Dona Socorro!","As lanternas ainda estão acesas na margem. Quer encarar a Buiúna de novo?",'ITEM_MYSTIC_WATER',chao=(0,2,3))

# ===== 10 a 12. Os três mais antigos =====
sub('SinhaMedo')
for q,l in ((7,'SDica7'),(8,'SDica8'),(9,'SDica9')): se(q,'lt',5,'BR_Lenda_'+l)
for q in (10,11,12): anda(q,2)
anda(6,3); diz("Nossa Senhora, fio! A Sem Cabeça, a Cuca e a Cobra Grande! Isso era tudo medo, e ocê foi lá e escutou. / Agora óia o Caderno: apareceu página nova sozinha! São os nome dos três mais antigo."); e('goto BR_Lenda_SinhaTres')
for k,t in ((7,"Inda farta três causo de medo no Caderno. Em Águas Quentes tem um fogo que galopa toda quinta. Procure o Seu Tião!"),(8,"Em Nova Faísca as criança num dorme mais. Procure a Dona Cida, que isso tem dedo da Cuca!"),(9,"Lá no Seringal tem barco sumino no rio. A Dona Socorro sabe do que se trata!")): sub(f'SDica{k}'); diz(t); fim()
sub('SinhaTres'); se(10,'lt',3,'BR_Lenda_SinhaTresNao'); se(11,'lt',3,'BR_Lenda_SinhaTresNao'); se(12,'lt',3,'BR_Lenda_SinhaTresNao')
diz("O Sol, a Lua e o Trovão! Ocê chamou os três pelo nome, e eles acordaro sorrino! / Fio… eu tenho oitenta e nove ano. Achei que ia levar essas história comigo. / Agora elas vão com ocê. Toma, é a coisa mais preciosa que eu guardei."); premio('ITEM_ABILITY_PATCH','SinhaTres'); fecha(); anda(6,4); e('goto BR_Lenda_SinhaFim')
sub('SinhaTresNao'); diz("O Sol, no nome antigo, é Guaraci. Ele drome na areia quente da Rota 111. / A Lua é Jaci. Ela drome no Monte das Almas, onde a noite é mais comprida. / E o Trovão é Tupã. Esse drome na Trilha de Pedras, em riba da pedra. / Chama cada um pelo nome certo, fio. Nome errado eles num escuta!"); fim()
NOME=("Guaraci","Jaci","Tupã")
lendaria(10,'Route111','GUARACOL',65,20,66,'Sol','FLAG_TEMP_1B',"A areia aqui está morna mesmo na sombra. Uma juba dourada sobe e desce, devagar, como quem respira a manhã.",("Ele espera ouvir um nome. Como você chama aquele que acende o dia?",NOME,0,"A juba nem se mexe. Esse nome não é o dele."),"Guaraçol ruge e, por um instante, não há nenhuma sombra no mundo. / Ele se deita de novo, agora de olhos abertos.","O Sol aceitou andar ao seu lado. Está um dia lindo.","Guaraçol olha para você como quem olha o horizonte. Quer enfrentar o Sol de novo?",'ITEM_CHARCOAL',chao=(0,6,0x21),boost='1, 1, 1, 1, 1')
lendaria(11,'MtPyre_Exterior','JACILUNA',65,20,30,'Lua','FLAG_TEMP_1B',"Um luar que não vem do céu cobre as pedras. Uma corça azul dorme em pé, e os chifres dela são a própria Lua.",("Ela espera ouvir um nome. Como você chama aquela que conta as noites?",NOME,1,"O luar tremula, triste. Esse nome não é o dela."),"Jaciluna encosta os chifres no chão e, lá longe, a maré sobe. / Ela fica ali, acordada, contando as noites.","A Lua aceitou andar ao seu lado. Nunca mais vai ficar escuro demais.","Jaciluna conta: uma noite, duas noites… Quer enfrentar a Lua de novo?",'ITEM_MOON_STONE',chao=(0,8),boost='1, 1, 1, 1, 1')
lendaria(12,'JaggedPass','TUPANA',65,18,20,'Trovao','FLAG_TEMP_1B',"Uma nuvem dorme encostada na pedra. A cada ronco dela, o chão responde: tum… tum… tum…",("Ele espera ouvir um nome. Como você chama aquele que fala com o trovão?",NOME,2,"Tum. A nuvem se vira para o outro lado. Esse nome não é o dele."),"Tupanã bate uma vez no tambor do peito. Em toda Pindorama, chove ao mesmo tempo. / Depois ele se senta e fica ouvindo o eco.","O Trovão aceitou andar ao seu lado. Quando ele ri, melhor recolher a roupa do varal.","Tupanã batuca no peito, chamando. Quer enfrentar o Trovão de novo?",'ITEM_MAGNET',chao=(0,12),boost='1, 1, 1, 1, 1')

# ---------------------------------------------------------------- aplica
for m in set(O)|set(TR):
    p=G+f'data/maps/{m}/map.json'; J=json.load(open(p)); J['object_events']=[o for o in J['object_events'] if 'BR_Lenda' not in o['script']]+O[m]; assert len(J['object_events'])<=64,m
    if any('local_id' in o for o in O[m]): pass
    open(p,'w').write(json.dumps(J,indent=2,ensure_ascii=False)+'\n')
for m,v in TR.items():
    L(f'BR_Lenda_Transicao_{m}'); k=0
    for fl,c in v:
        e(f'setflag {fl}')
        if c: k+=1; q,op,n=c; assert op=='eq'; e(*[f'call_if_eq {V[q]}, {z}, BR_Lenda_Mostra_{fl[10:]}' for z in (n if isinstance(n,tuple) else (n,))])
    e('return')
    p=G+f'data/maps/{m}/scripts.inc'; t=open(p).read()
    if 'BR_Lenda_Transicao' in t: continue
    if 'MAP_SCRIPT_ON_TRANSITION' in t: a=re.search(r'MAP_SCRIPT_ON_TRANSITION, (\w+)',t)[1]; b=re.search(rf'(?m)^{a}:+.*\n',t); t=t[:b.end()]+f'\tcall BR_Lenda_Transicao_{m}\n'+t[b.end():]
    else: b=re.search(rf'(?m)^{m}_MapScripts::.*\n',t); t=t[:b.end()]+f'\tmap_script MAP_SCRIPT_ON_TRANSITION, {m}_OnTransition\n'+t[b.end():]; i=t.index('\t.byte 0\n')+9; t=t[:i]+f'\n{m}_OnTransition:\n\tcall BR_Lenda_Transicao_{m}\n\tend\n'+t[i:]
    open(p,'w').write(t)
for f in sorted({fl for v in TR.values() for fl,c in v}): L(f'BR_Lenda_Mostra_{f[10:]}'); e(f'clearflag {f}','return')
open(G+'data/scripts/brasil_lendas.inc','w').write('@ Gerado por ferramentas/lendas.py: tramas das lendas de Pindorama\n'+'\n'.join(S)+'\n\n'+'\n'.join(X))
f=G+'data/event_scripts.s'; t=open(f).read()
if 'brasil_lendas' not in t: a='\t.include "data/scripts/brasil_lendarios.inc"\n'; open(f,'w').write(t.replace(a,a+'\t.include "data/scripts/brasil_lendas.inc"\n'))
f=G+'include/constants/vars.h'; t=open(f).read()
for i in range(1,7): t=re.sub(rf'#define VAR_UNUSED_0x40F{7+i:X}\b.*',f'#define VAR_BR_LENDA_{i}                                  0x40F{7+i:X} // trama de lenda (lendas.py)',t)
for i,h in zip(range(7,13),('40FE','40FF','40F7','40E5','40DC','40DB')): t=re.sub(rf'#define VAR_UNUSED_0x{h}\b.*',f'#define VAR_BR_LENDA_{i:<2}                                 0x{h} // trama de lenda (lendas.py)',t)
open(f,'w').write(t); print(len(S),'linhas',len(X),'textos',{m:len(v) for m,v in O.items()})
