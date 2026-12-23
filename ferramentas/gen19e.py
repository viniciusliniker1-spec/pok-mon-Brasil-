P=print
def L(l,t): P(f'@BattleFrontier_{l}\n{t}')
open_=open
EV=dict(BattleTowerSingle="as salas individuais da Torre de Batalha",BattleTowerDouble="as salas em dupla da Torre de Batalha",BattleTowerMulti="as salas em parceria da Torre de Batalha",BattleDomeSingle="o Torneio Individual da Cúpula",BattleDomeDouble="o Torneio em Dupla da Cúpula",BattleFactorySingle="o Troca-Troca Individual da Fábrica",BattleFactoryDouble="o Troca-Troca em Dupla da Fábrica",BattlePalaceSingle="os salões individuais do Palácio",BattlePalaceDouble="os salões em dupla do Palácio",BattleArena="o Torneio Mata-Mata da Arena",BattlePike="a Escolha de Batalha da Serpente",BattlePyramid="a Aventura de Batalha da Pirâmide")
for k,v in EV.items():
    L('Lounge3_Text_Challenge'+k,f'Estou atrás de um Treinador que vá encarar {v}. / Mas até agora não vi ninguém com cara de vencedor.')
    L('Lounge3_Text_GetTo'+k,f'Corre lá e encara {v}! / É ganhar ou ganhar! Não vá pisar na bola! O nosso futuro depende de você!')
for k,v in dict(HP='são os PS',Atk='é o Ataque',Def='é a Defesa',SpAtk='é o Ataque Especial',SpDef='é a Defesa Especial',Speed='é a Velocidade').items(): L('Lounge1_Text_BestAspect'+k,f'Aliás, o que ele tem de melhor, eu diria, {v}…')
who=dict(SalonMaiden=('uma Treinadora misteriosa','a Dama do Salão'),DomeAce=('um Treinador todo espalhafatoso','o Ás da Cúpula'),FactoryHead=('um Treinador meio doido','o Chefe da Fábrica'),PikeQueen=('uma Treinadora de dar medo','a Rainha da Serpente'),ArenaTycoon=('uma Treinadora bem gracinha','a Magnata da Arena'),PalaceMaven=('um Treinador sinistro','o Mestre do Palácio'),PyramidKing=('um Treinador de sangue quente','o Rei da Pirâmide'))
M=dict(SalonMaiden=("Para medir o adversário","um Psíquico cheio de poder, um de Fogo que é um vulcão e um Normal que só dorme","um Dragão com Psíquico, um Elétrico que é o próprio trovão e um Normal que só dorme"),
DomeAce=("Quando está pegando leve","um Dragão com Voador, um de Água e Terra e um de Fogo e Voador","um Dragão que plana, um de Água e Terra e um de Aço e Psíquico"),
PikeQueen=("Quando está de bom humor","uma cobra Venenosa, um Inseto com Pedra e um de Água lindo de ver","uma cobra Venenosa, uma serpente de Aço e Terra e um de Água e Voador bem bravo"),
ArenaTycoon=("Para medir a força do rival","um Inseto Lutador de chifre, um Sombrio do luar e uma casca de Inseto com Fantasma","um Sombrio do luar, um Fantasma Venenoso e um cogumelo de Planta e Lutador"),
PalaceMaven=("Para testar o espírito do rival","um morcego Venenoso, um Normal preguiçoso e um de Água e Gelo","um de Fogo lendário, um Normal preguiçoso e um de Água lendário"),
PyramidKing=("Para medir a força do rival","um gigante de Pedra, um gigante de Gelo e um gigante de Aço","uma ave de Gelo, uma ave Elétrica e uma ave de Fogo"))
for k,(d,n) in who.items():
    L(f'Lounge2_Text_{k}IsThere',f'Aposto que você não sabia! / Lá tem um dos craques que o Olavo chama de Ases da Fronteira. / Quem manda no pedaço é {d}: {n}.')
    s,se={'o':('ele','ele'),'a':('ela','ela')}[n[0]]
    if k=='FactoryHead':
        L('Lounge2_Text_FactoryHeadSilverMons','Já lutou com o Chefe da Fábrica? / Deixa eu pensar… Ele só pega três Pokémon alugados. / Luta quase nas mesmas condições que você.')
        L('Lounge2_Text_FactoryHeadGoldMons','Já lutou com o Chefe da Fábrica à vera? / Mesmo a sério, ele pega três Pokémon alugados. / Luta quase nas mesmas condições que você.'); continue
    a,b,c=M[k]; L(f'Lounge2_Text_{k}SilverMons',f'Já lutou com {n}? / {a}, dizem que {s} usa: / {b}.'); L(f'Lounge2_Text_{k}GoldMons',f'Já lutou com {n} à vera? / Quando {s} luta com tudo, dizem que usa: / {c}.')
