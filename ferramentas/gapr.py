import re
R='/home/user/pokemon-brasil/'
D=[l.strip().split('|') for l in open('apr.txt')]; assert len(D)==16 and all(len(d)==10 for d in D),[len(d) for d in D]
V='{STR_VAR_1}'; W='{STR_VAR_2}'; X='{STR_VAR_3}'
T=dict(
LevelMode=['Na Torre de Batalha tem Nível 50 e Nível Livre, né? / Qual combina mais comigo?','Minha primeira dúvida é sobre a Torre de Batalha. / Nível 50 ou Nível Livre: qual eu devo encarar?','Quero encarar a Torre, mas empaquei no começo. / Vou de Nível 50 ou de Nível Livre?'],
LevelOk=[f'{V}, então? Vou dar tudo lá!',f'{V}? Entendido! É para lá que eu vou!',f'Então é {V}! Decidido!'],
First=['Dos meus Pokémon, qual deve entrar primeiro na batalha?','Dizem que quem entra primeiro decide a batalha. / Dos que eu tenho, com qual eu começo?','Preciso de um Pokémon para abrir a batalha. / Qual destes você escolheria?'],
FirstOk=[f'{V} na frente, então? Vou fazer assim!',f'Começar com {V}? Entendi!',f'Então {V} abre a batalha!'],
Mon=[f'Estou na dúvida entre criar {V} ou {W}. / Qual dos dois você acha melhor?',f'Quero um Pokémon novo no time: {V} ou {W}? / Com qual você ficaria?',f'Não durmo pensando nisso: {V} ou {W}? / Me ajuda a escolher?'],
MonOk=[f'{V} é melhor, então? Vou criar um!',f'{V}? Vou já atrás de um bem forte!',f'Então vai ser {V}!'],
Move=[f'É sobre os golpes de {V}. / Estou entre {W} e {X}. Qual é melhor?',f'Quero ensinar um golpe a {V}. / {W} ou {X}: qual você recomenda?',f'{V} pode aprender {W} ou {X}. / Qual dos dois eu ensino?'],
MoveOk=[f'{V} é melhor, então? Vou ensinar esse!',f'{V}? Vou ensinar já!',f'Então fica {V}!'],
Item=[f'Você dá itens para os Pokémon segurarem? / Qual seria bom para {V}?',f'Quero que {V} segure um item bom. / Qual você daria?',f'{V} está de mãos vazias. / Que item combina com ele?'],
Already=[f'Mas {V} já me indicaram antes… Queria um item diferente. / Ou {W} não precisa segurar nada?',f'Esse eu já conheço: {V}. Queria outro. / Ou é melhor {W} ficar sem nada?',f'{V}? Esse já me ensinaram. Tem outro? / Ou {W} vai sem item mesmo?'],
ItemOk=[f'{V}, então? Vou atrás de um!',f'{V}? Entendido! Vou procurar!',f'Então é {V} que eu vou usar!'],
NoItem=['Sem item, então. Vou fazer assim!','Entendi! Vai sem nada mesmo!','Então está decidido: sem item!'],
Hold=[f'Ué? Então {V} não precisa segurar nada?',f'Quer dizer que {V} vai sem item?',f'Então é para {V} não segurar nada?'],
Speech=['Quero dizer uma coisa bonita quando ganhar uma batalha. / Tem alguma frase boa para mim?','Está tudo pronto, menos uma coisa: a frase da vitória! / Inventa uma para mim?','Quando eu ganhar, o que eu grito? / Pensa numa frase caprichada!'],
SpeechOk=['Adorei! Vou falar isso! / Obrigad{g} por tudo até aqui! Agora vou lutar por esse mundo afora! / Na próxima, a gente se vê em batalha!','Que frase! É minha agora! / Vou sair por aí lutando. Quem sabe não enfrento você, {PLAYER}? / Até lá!','Perfeito! Vou decorar! / Aprendi muito com você, {PLAYER}. / Quando a gente se encontrar de novo, vai ser para lutar!'])
O=open('19g.txt','w')
def L(k,t): O.write(f'@{k}\n{t}\n')
MP=open(R+'data/maps/BattleFrontier_BattleTowerMultiPartnerRoom/scripts.inc').read(); labs=set(re.findall(r'(?m)^@(\S+)',open('ap_en.txt').read())); done=set()
def G(n,i,t): L(f'gText_Apprentice{n}{i}',t); done.add(f'gText_Apprentice{n}{i}')
for i,(nome,g,oi,sim,tchau,insiste,ped,dupla,ac,rej) in enumerate(D):
    t=lambda k: T[k][(i*2+len(k)+i//3)%3].replace('{g}',g)
    G('PleaseTeach',i,ped); G('RejectTeaching',i,insiste)
    G('WhichLevelMode',i,sim+' / '+t('LevelMode')); G('LevelModeThanks',i,t('LevelOk')+' / '+tchau)
    for a,b in (('WhichMonFirst','First'),('WhichMon','Mon'),('WhichMove','Move'),('WhatHeldItem','Item'),('PickWinSpeech','Speech')): G(a,i,oi+' / '+t(b))
    for a,b in (('MonFirstThanks','FirstOk'),('MonThanks','MonOk'),('MoveThanks','MoveOk'),('ThanksHeldItem','ItemOk'),('ThanksNoHeldItem','NoItem')): G(a,i,sim+' '+t(b)+' / '+tchau)
    G('ItemAlreadyRecommended',i,t('Already')); G('HoldNothing',i,t('Hold')); G('WinSpeechThanks',i,V+' / '+sim+' '+t('SpeechOk'))
    m=f'BattleFrontier_BattleTowerMultiPartnerRoom_Text_Apprentice{i+1}'
    ap='aprendiz'
    r=(f'{sim} / Eu sou {"a" if g=="a" else "o"} {X}, {ap} nº {W} de {V}!') if i%2 else (f'Meu nome é {X}. / Sou {ap} nº {W} de {V}!')
    base=[(m+'Intro',r),(m+'Mon1',[f'Com os conselhos de {X}, criei um {W} com {V} e',f'{X} me ajudou a escolher! Tenho um {W} com {V} e'][i%2]),(m+'Mon2Ask',f'um {W} com {V}. / {dupla}'),(m+'Accept',ac),(m+'Reject',rej)]
    if i==10: base[0]=(m+'Intro',f'Corre! Hoje é o último dia da Torre! / … … … … … … Mentira! / Eu sou o {X}, aprendiz nº mil de {V}! Mentira, sou o nº {W}!')
    if i==11: base[0]=(m+'Intro',f'Sou o {X}, e não tem outro igual! Marujo de verso e de sal! / Sou aprendiz nº {W} de {V}! Pode confiar em mim, meu rei!')
    for k,x in base:
        if (k+':') in MP: L(k,x); done.add(k)
        else: print('sem',k)
C={0:'Snif… Sou aprendiz nº {0} de {1}… Que nervoso…',2:'Sou aprendiz nº {0} de {1}! Aceite o meu desafio!',6:'Sou aprendiz nº {0} de {1}! Prazer!',12:'Uhuu! Sou aprendiz nº {0} de {1}!',13:'Cof! Sou aprendiz nº {0} de {1}. Prazer! Cof!',14:'Que vergonha… Sou aprendiz nº {0} de {1}.'}
for k,v in C.items(): G('Challenge',k,v.format(W,V))
u='BattleFrontier_BattleTowerMultiPartnerRoom_Text_UnusedApprentice'
for n in '12':
    for s,x in dict(Intro=f'Sou aprendiz nº {W} de {V}. Pode me chamar de {X}!',Mon1=f'Com os conselhos de {V}, trouxe um {X} com {W} e',Mon2Ask=f'um {W} com {V}. / Por favor, faça dupla comigo.',Accept='Obrigado! Vou já fazer a inscrição.',Reject='{PLAYER}, eu queria tanto fazer dupla com você…').items(): 
        if u+n+s in labs: L(u+n+s,x); done.add(u+n+s)
print('faltam',labs-done)
p=R+'src/data/battle_frontier/apprentice.h'; t=open(p).read(); it=iter(D)
t=re.sub(r'(\.name = \{_\("[^"]*"\), _\(")[^"]*',lambda m:m[1]+next(it)[0],t); open(p,'w').write(t)
