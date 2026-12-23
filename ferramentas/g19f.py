P='@BattleFrontier_BattleTower'
def L(k,t): print(P+k+'\n'+t)
q=dict(Lv50=("{STR_VAR_2}",", de Nível 50 ou menos"),LvOpen=("{STR_VAR_2}",""),Lv50Singles=("três",", de Nível 50 ou menos"),LvOpenSingles=("três",""),Lv50Doubles=("quatro",", de Nível 50 ou menos"),LvOpenDoubles=("quatro",""),Lv50Multis=("dois",", de Nível 50 ou menos"),LvOpenMultis=("dois",""))
for k,(n,x) in q.items(): L('Lobby_Text_NotEnoughValidMons'+k,f'Com licença! / Faltam {n} Pokémon que possam participar. / Precisam ser {n} diferentes{x}. / E não podem segurar itens iguais. / Ovos{{STR_VAR_1}}.')
for i,s in enumerate(['2nd','3rd','4th','5th','6th','7th'],2):
    L(f'BattleRoom_Text_ReadyFor{s}Opponent',f'Agora vem o adversário nº {i}. Tudo pronto?')
    L(f'MultiBattleRoom_Text_ReadyFor{s}OpponentSet',f'Agora vem a {i}ª dupla adversária. Tudo pronto?')
    L(f'MultiBattleRoom_Text_{s}OpponentSetNext',f'Agora vem a {i}ª dupla adversária. Capricha!')
for a,b,c,d in (('Single','Singles','individuais','três'),('Double','Doubles','em dupla','quatro')):
    L(f'Lobby_Text_Take{b}Challenge',f'Quer encarar as batalhas {c}?')
    L(f'Lobby_Text_Explain{b}Challenge',f'Aqui as batalhas são {c}, com {d} Pokémon. / Há muitas salas dessas na Torre. / Em cada uma, sete Treinadores esperam por você. / Quem vence os sete ganha Pontos de Batalha. / Para dar uma pausa, salve o jogo. / Se parar sem salvar, é desclassificação na certa.')
for k,c in (('WelcomSingleBattle','individuais'),('WelcomeDoubleBattle','em dupla'),('WelcomeMultiBattle','em parceria'),('WelcomeLinkMultiBattle','em parceria por conexão')):
    L('Lobby_Text_'+k,f'Aqui se põe à prova o talento dos Treinadores! / Boas-vindas à Torre de Batalha! / Sou o seu guia nas batalhas {c}.')
