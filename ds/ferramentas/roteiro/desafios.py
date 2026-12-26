# desafios.py: desafio do coordenador em cada Ginásio (o líder só luta depois) e as seis Provas do Litoral, com Totem e Cristais Z
import re,json,sys,os
sys.argv=sys.argv[:1]
import pt
G=os.environ.get('JOGO','/home/user/pokemon-brasil')+'/'
S=[]; X=[]; N=[0]; PRE='BR_Desafio'
def T(t,mx=206):
    N[0]+=1; l=f'{PRE}_Texto{N[0]}'; X.append(f'{l}:\n{pt.render(t,mx)}'); return l
def op(t): N[0]+=1; l=f'{PRE}_Opcao{N[0]}'; assert pt.wid(t)<150,t; X.append(f'{l}:\n\t.string "{t}$"\n'); return l
def L(l): S.append(f'\n{l}::')
def e(*c): S.extend('\t'+x for x in c)
def diz(t): e(f'msgbox {T(t)}, MSGBOX_DEFAULT')
def pergunta(t,ops,topo=0): e(f'message {T(t)}','waitmessage',f'dynmultichoice 0, {topo}, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, '+', '.join(op(o) for o in ops),'closemessage')
def sim(t,nao): e(f'msgbox {T(t)}, MSGBOX_YESNO',f'goto_if_eq VAR_RESULT, NO, {nao}')
def fim(): e('release','end')
def som(s): e(f'playse {s}','waitse')
F=['FLAG_BR_DESAFIO_%d'%i for i in range(1,9)]
#       mapa do ginásio, líder(rótulo, TRAINER), flag de vitória, var livre, recusa do líder, chamado do coordenador, texto depois
GY=[
('RustboroCity_Gym','Roxanne','ROXANNE_1','RUSTBORO',"Calma, visse? Aqui em Pedra Grande ninguém me enfrenta sem passar no Desafio do Cordel. / Fale com o Zé Rimador, o coordenador, lá na entrada. Eu espero!","Ei, visitante! Antes da Líder, venha cá: tem o Desafio do Cordel!"),
('DewfordTown_Gym','Brawly','BRAWLY_1','DEWFORD',"Ôxe, meu rei! Pra jogar comigo tem que entrar na roda primeiro. / Procure o Contramestre Mola na entrada. Passe na roda dele e volte!","Iê! Antes do Mestre, meu rei, tem a roda. Fale comigo!"),
('MauvilleCity_Gym','Wattson','WATTSON_1','MAUVILLE',"Ô loco, meu! Sem crachá da firma não tem luta! / Fala com o Cidão, o coordenador, ali na porta. Ele te passa o serviço.","Ô, chefia! Antes da luta tem um trampo. Cola aqui, meu!"),
('LavaridgeTown_Gym_1F','Flannery','FLANNERY_1','LAVARIDGE',"Uai, sô! Cê ainda não fez o Chá da Casa! / Sem ele ninguém aguenta o calor da minha luta. O Seu Nonô, na entrada, explica o trem direitim.","Ô sô! Antes de subir, chega aqui pra mode eu explicar o Chá da Casa!"),
('PetalburgCity_Gym','NormanBattle',None,'PETALBURG',"Filho de peixe também entra na fila! / Antes de me enfrentar, passe pela Balança de Ouro do Tonho, na entrada. Eu passei por ela na sua idade.","Uai, chegou! Antes do Bento, tem a Balança de Ouro. Prosa comigo aqui!"),
('FortreeCity_Gym','Winona','WINONA_1','FORTREE',"Égua, mano! Tu ainda não me trouxe as penas da arara. / O Cauã, lá na entrada, coordena a busca. Ache as três e a gente voa junto!","Mano, espia aqui! Antes da Iracema tem a Busca das Penas."),
('MossdeepCity_Gym','TateAndLiza','TATE_AND_LIZA_1','MOSSDEEP',"Cosme: A gente já sabia que tu vinha! / Damião: E que tu não fez a Contagem com o Cazumbá! / Cosme: Ele tá na entrada, viu? Vai lá!","Hum, já sabia que tu vinha! Antes dos Gêmeos, faz a Contagem comigo."),
('SootopolisCity_Gym_1F','Juan','JUAN_1','SOOTOPOLIS',"Bah, tchê! Falta a Prova do Minuano. / O Bagual te espera na entrada. Quem aguenta o vento dele, aguenta a minha chuva.","Buenas, vivente! Antes do Januário, tem a Prova do Minuano. Te achega!"),
]
RUIM='BR_Desafio_Tchau'
def feito(i,t): e('playfanfare MUS_OBTAIN_ITEM',f'message {T(f"Desafio do Ginásio concluído!")}','waitfanfare','waitmessage',f'setflag {F[i]}'); diz(t); fim()
# --- 1 Pedra Grande: completar a rima do cordel
def d1(p):
    sim("Eu sou o Zé Rimador, coordenador do Ginásio. / A regra da casa: quem quer enfrentar a Aurora completa três rimas de cordel. / Vamos?",RUIM)
    L(p+'_De1'); 
    Q=[("Subi a serra de pedra|com meu Pokémon na mão, /na ladeira mais comprida|bateu forte o…",["coração","joelho","cansaço"],0),("O Geodude é bem pesado,|não corre, só sabe rolar. /Se vem chuva lá do alto,|é melhor ele se…",["molhar","abrigar","dormir cedo"],1),("Quem luta só pela glória|perde o gosto da jornada. /Quem luta pelos amigos|nunca sai de mão…",["cheia","aberta","abanando… nada"],1)]
    Q[2]=("Quem só pensa na vitória|esquece quem o ajudou. /Quem divide a sua história|já no começo…",["perdeu","ganhou","cansou"],1)
    for k,(t,o,c) in enumerate(Q): pergunta(t.replace(' /',' / '),o); e(f'goto_if_ne VAR_RESULT, {c}, {p}_Errou'); som('SE_SUCCESS')
    feito(0,"Eita, que rima arretada! Pode ir falar com a Aurora, visse? / Dica de poeta: Água e Planta acabam com Pedra.")
    L(p+'_Errou'); som('SE_FAILURE'); sim("Vixe! Quebrou o verso! Preste atenção no som da última palavra. / Quer começar de novo?",RUIM); e(f'goto {p}_De1')
# --- 2 Ilha da Jangada: roda de capoeira, responder o golpe certo
def d2(p):
    sim("Eu sou o Contramestre Mola. Na roda é assim, meu rei: / na meia-lua, você AGACHA. / Na rasteira, você PULA. / Na bênção, que vem reta, você ESQUIVA pro lado. / Acerte quatro seguidas e o Mestre Dendê te recebe. Bora?",RUIM)
    L(p+'_De1'); e('setvar VAR_0x8008, 0'); diz("Iê! Olha o berimbau!"); L(p+'_Golpe'); e('random 3','copyvar VAR_0x8009, VAR_RESULT','playse SE_M_DOUBLE_TEAM',f'goto_if_eq VAR_0x8009, 1, {p}_G1',f'goto_if_eq VAR_0x8009, 2, {p}_G2')
    for k,g in enumerate(("Lá vem a MEIA-LUA!","Lá vem a RASTEIRA!","Lá vem a BÊNÇÃO!")):
        if k: L(f'{p}_G{k}')
        pergunta(g,["Agachar","Pular","Esquivar"]); e(f'goto {p}_Ve')
    L(p+'_Ve'); e(f'goto_if_ne VAR_RESULT, VAR_0x8009, {p}_Errou','playse SE_SUCCESS','addvar VAR_0x8008, 1',f'goto_if_lt VAR_0x8008, 4, {p}_Golpe')
    feito(1,"Que ginga, meu rei! O Mestre vai gostar de você. / Leve um Pokémon Voador ou Psíquico pra essa roda.")
    L(p+'_Errou'); e('playse SE_M_COMET_PUNCH'); sim("Ai, essa pegou! Meia-lua AGACHA, rasteira PULA, bênção ESQUIVA. / De novo?",RUIM); e(f'goto {p}_De1')
# --- 3 Nova Faísca: entrega dos pastéis na cidade
PA=['FLAG_BR_PASTEL_%s'%c for c in 'ABC']
def d3(p):
    e(f'goto_if_set FLAG_BR_COMECOU_3, {p}_Anda'); sim("Cidão, da firma. O negócio é o seguinte: o motoboy faltou e tem três entregas na rua. / Entregou tudo certo, o Seu Faísca te recebe. Pega o trampo?",RUIM); e('setflag FLAG_BR_COMECOU_3','playfanfare MUS_OBTAIN_ITEM',f'message {T("Você pegou a sacola dos pastéis!")}','waitfanfare','waitmessage')
    L(p+'_Pedido'); diz("Anota aí, meu: / o de QUEIJO é do mecânico, na frente da bicicletaria. / O de CARNE é da moleca do fliperama. / E o de PALMITO é da dona que espera na calçada de baixo, no sul da cidade."); fim()
    L(p+'_Anda')
    for f in PA: e(f'goto_if_unset {f}, {p}_Pedido')
    feito(2,"Entregou tudo e nem amassou! Cê é ligeiro, meu! / Pode ir no Seu Faísca. Pokémon de Terra nem sente o choque dele.")
FREG=[('Mecanico','OBJ_EVENT_GFX_MAN_4',38,7,0,"Opa, é o meu pastel? De que que é esse aí?","Queijo derretendo! Agora sim eu conserto bicicleta o dia todo. Valeu, meu!","Firmeza? Aqui em Nova Faísca todo mundo tá com pressa e com fome, meu."),
('Moleca','OBJ_EVENT_GFX_GIRL_1',8,15,1,"Aí sim! Bateu a fome bem na fase do chefão. Qual cê trouxe pra mim?","De carne! Mano, agora eu zero esse jogo. Tamo junto!","Mano, tô a três fichas de bater o recorde do fliper!"),
('Dona','OBJ_EVENT_GFX_WOMAN_5',21,17,2,"Ai, meu filho, até que enfim! Trouxe qual pastel?","De palmito, do jeitinho que eu gosto. Deus te pague, viu?","Pastel de feira bom é o que queima a boca, meu bem.")]
def fregueses():
    for n,g,x,y,c,q,ok,papo in FREG:
        l=f'MauvilleCity_EventScript_BR_{n}'; L(l); e('lock','faceplayer',f'goto_if_set {PA[c]}, {l}_Papo',f'goto_if_unset FLAG_BR_COMECOU_3, {l}_Papo'); pergunta(q,["Queijo","Carne","Palmito"]); e(f'goto_if_ne VAR_RESULT, {c}, {l}_Nao'); som('SE_SUCCESS'); e(f'setflag {PA[c]}'); diz(ok); fim()
        L(l+'_Nao'); som('SE_FAILURE'); diz("Xi, esse não é o meu, não! Confere com o Cidão, lá no Ginásio."); fim(); L(l+'_Papo'); diz(papo); fim()
# --- 4 Águas Quentes: receita do chá, com pistas na cidade
def d4(p):
    sim("Eu sou o Nonô, sô. Aqui a gente só luta depois de fazer o Chá da Casa. / A receita não é segredo: três pessoas da cidade sabem um pedacim cada uma. / Já perguntou pra elas? Bora fazer o chá?",RUIM)
    for t,o,c in(("Qual erva vai no chá?",["Boldo","Capim-cidreira","Hortelã"],1),("E a água, como é que tem que tá?",["Fervendo forte","Fria da bica","Só chiando"],2),("Quanto tempo abafado?",["O de uma prosa","O de uma soneca","Nem um tiquim"],0)): pergunta(t,o); e(f'goto_if_ne VAR_RESULT, {c}, {p}_Errou'); e('playse SE_SUCCESS')
    feito(3,"Nó, mas que chá bão, sô! Agora ocê guenta o calor. / A Jurema é fogo puro. Água, Pedra e Terra ajudam demais da conta.")
    L(p+'_Errou'); som('SE_FAILURE'); diz("Credo, que trem ruim! Cê errou a receita. / Tem uma senhora perto da Loja, um moço embaixo do Ginásio e um menino no meio da praça que sabem tudim."); fim()
PIST=[('Erva','OBJ_EVENT_GFX_WOMAN_2',17,8,"O chá do Ginásio, uai? Boldo é pra ressaca e hortelã é pra bala. / Chá de verdade é de CAPIM-CIDREIRA!"),('Agua','OBJ_EVENT_GFX_MAN_4',9,17,"Se a água ferver forte, queima a erva, sô. / Tira do fogo quando ela tiver SÓ CHIANDO."),('Tempo','OBJ_EVENT_GFX_NINJA_BOY',9,11,"Vovó abafa o chá só O TEMPO DE UMA PROSA. / Uma vez ela tirou uma soneca e ficou amargo que só!")]
def pistas():
    for n,g,x,y,t in PIST: L(f'LavaridgeTown_EventScript_BR_{n}'); e(f'msgbox {T(t)}, MSGBOX_NPC','end')
# --- 5 Ouro Velho: achar a pepita falsa na balança com duas pesagens
def d5(p):
    sim("Tonho, às ordens. Aqui em Ouro Velho o desafio é de equilíbrio. / São nove pepitas em três saquinhos: A, B e C. Oito são iguais e UMA pesa mais. / Ocê tem duas pesagens pra achar a pesada. Topa?",RUIM)
    L(p+'_De1'); e('random 3','copyvar VAR_0x8008, VAR_RESULT','random 3','copyvar VAR_0x8009, VAR_RESULT')
    def pesa(v,t,ops,noms,seg):
        pergunta(t,ops); e('copyvar VAR_0x800A, VAR_RESULT','playse SE_BALL_TRADE',f'goto_if_eq VAR_0x800A, 1, {p}_{seg}P1',f'goto_if_eq VAR_0x800A, 2, {p}_{seg}P2')
        for k,(a,b) in enumerate(((0,1),(0,2),(1,2))):
            if k: L(f'{p}_{seg}P{k}')
            e(f'goto_if_eq {v}, {a}, {p}_{seg}D{a}',f'goto_if_eq {v}, {b}, {p}_{seg}D{b}',f'goto {p}_{seg}Igual')
        for k in range(3): L(f'{p}_{seg}D{k}'); diz(f"A balança desceu do lado {noms[k]}!"); e(f'goto {p}_{seg}Fim')
        L(f'{p}_{seg}Igual'); diz("A balança ficou retinha, sem mexer."); L(f'{p}_{seg}Fim')
    pesa('VAR_0x8008',"Primeira pesagem. Quais saquinhos vão na balança?",["A contra B","A contra C","B contra C"],["do saquinho A","do saquinho B","do saquinho C"],'S')
    pergunta("Em qual saquinho tá a pepita pesada?",["Saquinho A","Saquinho B","Saquinho C"]); e(f'goto_if_ne VAR_RESULT, VAR_0x8008, {p}_Errou')
    pesa('VAR_0x8009',"Isso! Agora abre o saquinho: tem três pepitas. Quais ocê pesa?",["1 contra 2","1 contra 3","2 contra 3"],["da pepita 1","da pepita 2","da pepita 3"],'N')
    pergunta("E então, qual é a pesada?",["Pepita 1","Pepita 2","Pepita 3"]); e(f'goto_if_ne VAR_RESULT, VAR_0x8009, {p}_Errou')
    feito(4,"Na mosca, uai! Cabeça fria, igual ao pai. / O Bento bate com calma e bate forte. Um Lutador ajuda demais.")
    L(p+'_Errou'); som('SE_FAILURE'); sim("Ih, essa era das leves. Lembra: se a balança não mexe, a pesada é a que ficou de fora! / Embaralho e a gente tenta de novo?",RUIM); e(f'goto {p}_De1')
# --- 6 Seringal: três penas de arara pela cidade
PE=['FLAG_BR_PENA_%s'%c for c in 'ABC']; PXY=[(9,17,3),(35,8,3),(33,17,3)]
def d6(p):
    e(f'goto_if_set FLAG_BR_COMECOU_6, {p}_Anda'); sim("Fala, mano! Eu sou o Cauã. A arara da Iracema trocou de pena e o vento levou três pela cidade. / Achou as três, a Líder te recebe. Bora lá?",RUIM); e('setflag FLAG_BR_COMECOU_6')
    L(p+'_Falta'); diz("Procura no chão, no meio das árvores, dos dois lados da cidade. / É uma perto da saída de baixo, a oeste, e duas lá pro lado leste, mano."); fim()
    L(p+'_Anda')
    for f in PE: e(f'goto_if_unset {f}, {p}_Falta')
    feito(5,"Égua, achou todas! Essas aqui vão virar cocar de festa. / A Iracema é do vento. Elétrico, Gelo e Pedra derrubam até arara braba.")
def penas():
    for k in range(3):
        l=f'FortreeCity_EventScript_BR_Pena{k+1}'; L(l); e('lockall',f'goto_if_unset FLAG_BR_COMECOU_6, {l}_Olha','playfanfare MUS_OBTAIN_ITEM',f'message {T("Você achou uma pena de arara!")}','waitfanfare','waitmessage','closemessage',f'setflag {PE[k]}','removeobject VAR_LAST_TALKED','releaseall','end'); L(l+'_Olha'); diz("Tem uma pena colorida presa aqui. De quem será?"); e('releaseall','end')
# --- 7 Lança Céu: adivinhar o número da contagem
def d7(p):
    sim("Cazumbá, do boi e do foguete! Pensei no número da nossa contagem, de 1 a 15. / Tu tem quatro palpites, e eu digo se é mais alto ou mais baixo. Bora?",RUIM)
    L(p+'_De1'); e('random 15','copyvar VAR_0x8008, VAR_RESULT','setvar VAR_0x8009, 4'); L(p+'_Chute'); pergunta("Diz aí: qual número?",[str(i) for i in range(1,16)]); e(f'goto_if_eq VAR_RESULT, VAR_0x8008, {p}_Certo','subvar VAR_0x8009, 1','copyvar VAR_0x800A, VAR_RESULT','playse SE_FAILURE',f'goto_if_eq VAR_0x8009, 0, {p}_Errou','buffernumberstring STR_VAR_1, VAR_0x8009',f'goto_if_lt VAR_0x800A, VAR_0x8008, {p}_Alto'); diz("É mais BAIXO! Palpites que sobram: {STR_VAR_1}."); e(f'goto {p}_Chute'); L(p+'_Alto'); diz("É mais ALTO! Palpites que sobram: {STR_VAR_1}."); e(f'goto {p}_Chute')
    L(p+'_Certo'); feito(6,"Três, dois, um… subiu! Tu leu meu pensamento! / Os Gêmeos lutam em dupla. Sombrio e Fantasma quebram a mente deles.")
    L(p+'_Errou'); sim("Acabou a contagem e o foguete não subiu, viu? / Começa pelo meio que tu acha! Outro número?",RUIM); e(f'goto {p}_De1')
# --- 8 Lagoa Funda: aguentar a luta do Minuano
def luta(sp,nv,item,b): e('setflag FLAG_BR_PROVA_EM_CURSO',f'playmoncry {sp}, CRY_MODE_ENCOUNTER','waitmoncry','settotemboost B_POSITION_OPPONENT_LEFT, '+', '.join(map(str,b)),f'setwildbattle {sp}, {nv}, {item}','dowildbattle','clearflag FLAG_BR_PROVA_EM_CURSO','specialvar VAR_RESULT, GetBattleOutcome')
def d8(p):
    sim("Buenas! Sou o Bagual, e a prova é simples: aguentar o Minuano. / Minha Gralhuca vai soprar com força. Se tu vencer, o Januário te recebe. Tá pronto, tchê?",RUIM); e('closemessage'); luta('SPECIES_GRALHUCA',42,'ITEM_SITRUS_BERRY',(0,0,1,1)); e(f'goto_if_ne VAR_RESULT, B_OUTCOME_WON, {p}_Nao')
    feito(7,"Bah, mas que barbaridade! Nem o Minuano te derruba, vivente! / O Januário é da Água. Leva Planta e Elétrico, e boa peleia!")
    L(p+'_Nao'); diz("O vento passou, mas tu não venceu. Descansa e volta, tchê."); fim()
D=[d1,d2,d3,d4,d5,d6,d7,d8]
# --- Provas do Litoral
PV=[ # mapa, x, y, elev, gfx, nome, totem, nível, reforço, cristais, apresentação, pergunta, opções, certa, erro, vitória
('DewfordTown',14,15,3,'OLD_MAN','Jangada','SPECIES_JANGADIM',17,(0,1,0),('WATERIUM','FIGHTINIUM','GROUNDIUM'),"Ôxe, macho! Aqui no litoral de Pindorama tem as PROVAS DO MAR. São seis, uma em cada praia. / Quem vence o Totem da praia leva os Cristais Z dela!","Pra chamar o meu Totem, puxe a rede na hora certa. Quando é que se puxa?",["Na maré enchendo","Quando a onda recua","De olho fechado"],1,"Vixe, a rede voltou vazia! Rede se puxa com a onda voltando, macho.","Arre égua, tu venceu o Totem da jangada!"),
('SlateportCity',14,17,3,'MAN_5','Mangue','SPECIES_PARABOLEJO',21,(0,0,1),('ELECTRIUM','FLYINIUM','POISONIUM'),"Diga aí! Eu vim do mangue, visse? E trouxe a minha prova. / O Totem daqui tem uma parabólica no lugar da garra e só vem quando a batida tá certa.","Bumbo, caixa, bumbo, bumbo… Qual vem pra fechar o baque?",["Caixa","Silêncio","Buzina"],0,"Oxe, atravessou o ritmo! Bumbo, caixa, bumbo, bumbo… e caixa!","Eita, que descarga! Tu venceu o Totem do mangue!"),
('Route109',30,12,3,'POKEFAN_M','Rede','SPECIES_REDENGO',24,(0,1,0,0,1),('NORMALIUM','GRASSIUM','BUGINIUM'),"Ô, meu rei… chegue devagar. Aqui é a Prova da Rede. / O Totem tá dormindo entre os coqueiros. Tem que acordar ele com jeito.","Como é que se acorda quem tá na rede?",["Gritando","Balançando de leve","Jogando água"],1,"Assim não, meu rei! Ele virou pro outro lado e dormiu mais. Tem que ser de levinho.","Oxente, ele levantou e você derrubou! Que preguiça boa, meu rei!"),
('LilycoveCity',41,29,3,'SAILOR','Arrastao','SPECIES_ASSALTOMON',38,(1,0,1),('DARKINIUM','ROCKIUM','STEELIUM'),"Qual é, parceiro? Aqui na areia rola a Prova do Arrastão. / O Totem é uma dupla ligeira de moto. Eles vêm atrás do teu celular.","Tão chegando! Onde tu esconde o celular?",["Na mão, filmando","Dentro da sunga","Na mochila aberta"],1,"Ih, perdeu, parceiro! Assim eles levam e nem lutam. Esconde direito!","Caraca, maluco! Tu botou o arrastão pra correr!"),
('MossdeepCity',36,14,5,'EXPERT_F','Boi','SPECIES_BUMBRASA',42,(1,0,0,1),('FIRIUM','FAIRIUM','PSYCHIUM'),"Tu chegou na hora da Prova do Boi, viu? / No nosso auto, o boi morre, todo mundo chora e aí ele levanta pra dançar. Só então o Totem aparece.","Quem é que cura o boi pra ele levantar?",["O pajé","O dono da fazenda","O foguete"],0,"Não, meu bem! No auto do boi é o PAJÉ que faz ele levantar.","Urrou meu boi! Tu dançou bonito e venceu o Totem!"),
('PacifidlogTown',4,13,3,'WOMAN_2','Boto','SPECIES_BOTOLABIA',42,(0,0,1,1),('ICIUM','GHOSTIUM','DRAGONIUM'),"Égua, visitante por aqui! Então encare a Prova do Boto. / Em noite de festa ele vira moço bonito, de chapéu. Tem que descobrir qual é ele.","Três moços no trapiche. Qual deles é o boto?",["O que dança mal","O que não tira o chapéu","O que comeu açaí"],1,"Que nada, mana, esse é o meu primo! O boto esconde o furo da cabeça embaixo do chapéu.","Pai d'égua! Tu fisgou a atenção do boto e venceu!"),
]
def prova(i,m,x,y,el,g,n,sp,nv,b,cz,ap,q,o,c,er,vi):
    l=f'{m}_EventScript_BR_Prova{n}'; fp=f'FLAG_BR_PROVA_{i}'; fr=f'FLAG_BR_PREMIO_{i}'
    L(l); e('lock','faceplayer',f'goto_if_set {fr}, {l}_Depois',f'goto_if_set {fp}, {l}_Premio'); diz(ap); sim("Quer encarar a prova agora? O Totem é forte, viu?",l+'_Nao'); pergunta(q,o); e(f'goto_if_ne VAR_RESULT, {c}, {l}_Errou'); som('SE_SUCCESS'); e(f'message {T("O Pokémon Totem apareceu!")}','waitmessage'); luta(sp,nv,'ITEM_SITRUS_BERRY',b); e(f'goto_if_ne VAR_RESULT, B_OUTCOME_WON, {l}_Nao',f'setflag {fp}'); diz(vi)
    L(l+'_Premio'); e('checkitem ITEM_Z_POWER_RING',f'goto_if_eq VAR_RESULT, TRUE, {l}_TemAnel'); diz("Tome este Anel Z. Sem ele o cristal é só enfeite."); e('giveitem ITEM_Z_POWER_RING',f'goto_if_eq VAR_RESULT, FALSE, {l}_Cheia'); L(l+'_TemAnel')
    for k,z in enumerate(cz): e(f'checkitem ITEM_{z}_Z',f'goto_if_eq VAR_RESULT, TRUE, {l}_C{k}',f'giveitem ITEM_{z}_Z',f'goto_if_eq VAR_RESULT, FALSE, {l}_Cheia'); L(f'{l}_C{k}')
    e(f'setflag {fr}'); diz("Dê o cristal para o Pokémon segurar. Na luta, aperte START na hora de escolher o golpe. / Se o golpe for do mesmo tipo do cristal, sai um GOLPE Z! Só vale uma vez por batalha."); fim()
    L(l+'_Depois'); diz("As Provas do Mar ficam em Ilha da Jangada, Porto Maré, na praia da Rota 109, em Baía Bela, Lança Céu e Palafita. / Já passou por todas?"); fim()
    L(l+'_Cheia'); diz("Sua Mochila está cheia! Abra um espaço e volte aqui, que eu guardo o resto."); fim()
    L(l+'_Errou'); som('SE_FAILURE'); diz(er); fim(); L(l+'_Nao'); diz("Tudo bem. O mar não foge. Volte quando quiser."); fim()
# ---------------------------------------------------------------- aplica
def obj(g,x,y,el,sc,fl='0',mv='MOVEMENT_TYPE_LOOK_AROUND'): return dict(graphics_id=g,x=x,y=y,elevation=el,movement_type=mv,movement_range_x=0,movement_range_y=0,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script=sc,flag=fl)
NOVOS={}
def mapa(m,obs=(),coord=()):
    p=G+f'data/maps/{m}/map.json'; J=json.load(open(p)); J['object_events']=[o for o in J['object_events'] if '_BR_' not in o['script']]+list(obs); J['coord_events']=[c for c in J['coord_events'] if 'BR_Desafio' not in c.get('script','')]+list(coord); open(p,'w').write(json.dumps(J,indent=2,ensure_ascii=False)+'\n')
if __name__=='__main__':
    L(RUIM); diz("Sem pressa. Quando quiser, é só falar comigo."); fim()
    for i,(m,ld,tr,fv,rec,cha) in enumerate(GY):
        p=f'BR_Desafio{i+1}'; ok=f'FLAG_DEFEATED_{fv}_GYM'
        L(p+'_Lider'); e('lock','faceplayer'); diz(rec); fim()
        L(p+'_Chama'); e('setvar VAR_TEMP_9, 1',f'goto_if_set {ok}, {p}_Nada',f'goto_if_set {F[i]}, {p}_Nada')
        if i==4: e(f'goto_if_set FLAG_HIDE_PETALBURG_GYM_GREETER, {p}_Nada')
        e('lockall','playse SE_PIN'); diz(cha); e('releaseall','end'); L(p+'_Nada'); e('end')
        L(p); D[i](p)
        f=G+f'data/maps/{m}/scripts.inc'; t=open(f).read()
        if p+'_Lider' not in t:
            a=f'{m}_EventScript_{ld}::\n'; assert t.count(a)==1,(m,ld)
            t=t.replace(a,a+(f'\tvsseeker_rematchid TRAINER_{tr}\n' if tr else '')+f'\tgoto_if_set {ok}, {p}_Pode{i}\n\tgoto_if_unset {F[i]}, {p}_Lider\n{p}_Pode{i}::\n')
            a=f'{m}_EventScript_GymGuidePostVictory\n'; b=re.search(r'(?m)^\tgoto_if_set '+ok+r', '+a,t); assert b,m
            t=t.replace(b[0],b[0]+f'\tgoto_if_unset {F[i]}, {p}\n',1); open(f,'w').write(t)
        J=json.load(open(G+f'data/maps/{m}/map.json')); w=[q for q in J['warp_events'][:2]]
        mapa(m,coord=[dict(type='trigger',x=q['x'],y=q['y']-1,elevation=3,var='VAR_TEMP_9',var_value='0',script=p+'_Chama') for q in w])
    fregueses(); pistas(); penas()
    por={}
    for n,g,x,y,*_ in FREG: por.setdefault('MauvilleCity',[]).append(obj(g,x,y,3,f'MauvilleCity_EventScript_BR_{n}'))
    for n,g,x,y,t in PIST: por.setdefault('LavaridgeTown',[]).append(obj(g,x,y,3,f'LavaridgeTown_EventScript_BR_{n}'))
    for k,(x,y,el) in enumerate(PXY): por.setdefault('FortreeCity',[]).append(obj('OBJ_EVENT_GFX_ITEM_BALL',x,y,el,f'FortreeCity_EventScript_BR_Pena{k+1}',PE[k]))
    for i,q in enumerate(PV,1): prova(i,*q); por.setdefault(q[0],[]).append(obj('OBJ_EVENT_GFX_'+q[4],q[1],q[2],q[3],f'{q[0]}_EventScript_BR_Prova{q[5]}'))
    for m,o in por.items(): mapa(m,o)
    open(G+'data/scripts/brasil_desafios.inc','w').write('@ Gerado por ferramentas/desafios.py: desafios dos coordenadores e Provas do Mar\n'+'\n'.join(S)+'\n\n'+'\n'.join(X))
    f=G+'data/event_scripts.s'; t=open(f).read()
    if 'brasil_desafios' not in t: a='\t.include "data/scripts/brasil_lendarios.inc"\n'; assert a in t; open(f,'w').write(t.replace(a,a+'\t.include "data/scripts/brasil_desafios.inc"\n'))
    f=G+'include/constants/flags.h'; t=open(f).read(); nm=F+['FLAG_BR_COMECOU_3','FLAG_BR_COMECOU_6']+PA+PE+[f'FLAG_BR_PROVA_{i}' for i in range(1,7)]+[f'FLAG_BR_PREMIO_{i}' for i in range(1,7)]
    if F[0] not in t:
        for k,n in enumerate(nm):
            v=0x2D+k; t,q=re.subn(rf'#define FLAG_UNUSED_0x0{v:02X}\b.*',f'#define {n:<28}0x{v:02X}',t); assert q==1,hex(v)
        t,q=re.subn(r'(#define FLAG_TEMP_1F .*\n)',r'\1#define FLAG_BR_PROVA_EM_CURSO  FLAG_TEMP_C // luta de prova: sem captura e sem fuga; some ao trocar de mapa\n',t); assert q==1; open(f,'w').write(t)
    f=G+'include/config/wild_encounter.h'; t=open(f).read(); t=re.sub(r'(#define WE_FLAG_NO_(?:CATCHING|RUNNING)\s+)0 ',r'\1FLAG_TEMP_C ',t); open(f,'w').write(t)
    print('roteiro',len(S),'linhas,',len(X),'textos')
