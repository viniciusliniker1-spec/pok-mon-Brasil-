# programação de TV brasileira
import re,textwrap
G='/home/user/pokemon-brasil/'
P=[("Novela","Na novela “Mangue de Paixões”… / “Não vá, Dirceu! Esse Botolábia só quer o seu chapéu!” / “É tarde, Marlene. Hoje é noite de lua cheia…” / Continua no próximo capítulo!"),
("Futebol","Gol! Goool! Goooool! / Capivaro nem saiu do lugar! A bola bateu nele e entrou! / E a torcida grita: “De boa! De boa!”"),
("Receita","“Na Cozinha da Vovó”: hoje tem pão de queijo! / Sovar a massa, enrolar e pôr no forno. / E não esqueça: faça o dobro. Um Varginix pode aparecer na sua porta."),
("Tempo","Previsão do tempo para Pindorama! / Sol no Sertão, garoa em Pedra Grande e muita chuva no Seringal. / E, no céu, talvez passe um rio voador."),
("Rural","“Manhã no Campo”, ao som da viola. / Um criador conta seu segredo: “Converso com meu Guampare toda manhã. Ele nunca me negou um tereré.”"),
("Carnaval","E lá vem a escola! / O carro alegórico é um Bondaçu de verdade! / A bateria está com três Manguebit. O chão está tremendo!"),
("Lendas","“Causos de Pindorama” / “Fui cortar uma árvore e vi pegadas indo para o rio…” / “Fui atrás e dei de cara com ele: os pés eram virados para trás!” / “Nunca mais cortei nada.”"),
("Quiz","“Quem Sabe, Sabe!” / Valendo um milhão: qual Pokémon nasce em cima da linha do Equador? / “É o… Equadim?” / Certa resposta!"),
("Propaganda","“O progresso chegou à sua cidade!” / “Água limpa, engarrafada e com preço justo. Progresso S.A.!” / Letras miúdas passam correndo: “A água era sua mesmo.”"),
("Desenho","É desenho animado! / Um Sacirol roubou o chapéu do prefeito e saiu rodopiando. / O prefeito corre atrás dele até hoje."),
("Musica","“Festival da Canção” / No palco, um Gingabau faz o ritmo e uma cantora solta a voz. / Todo mundo canta junto o refrão."),
("Ciencia","“Pokémon em Foco” / Cientistas acharam novas pegadas em Sousa. / Elas são frescas. Um Sousinho passou por ali hoje cedo.")]
s=open(G+'data/scripts/tv.inc').read()
if 'TVBrasil' not in s:
    n=len(P)
    s=s.replace('goto_if_unset FLAG_SYS_TV_START, EventScript_MomDadMightLikeThis1\n\tgoto_if_set FLAG_SYS_TV_WATCH, EventScript_MomDadMightLikeThis1\n\tspecialvar VAR_RESULT, IsGabbyAndTyShowOnTheAir\n\tgoto_if_eq VAR_RESULT, TRUE, EventScript_DoInSearchOfTrainers\n\tgoto EventScript_TryDoPokeNews','goto_if_unset FLAG_SYS_TV_START, EventScript_TVBrasil\n\tgoto_if_set FLAG_SYS_TV_WATCH, EventScript_TVBrasil\n\tgoto EventScript_TryDoPokeNews')
    s=s.replace('goto_if_eq VAR_RESULT, FALSE, EventScript_TryDoTVShow','goto_if_eq VAR_RESULT, FALSE, EventScript_TVBrasil')
    assert s.count('EventScript_TVBrasil')==3
    s+=f'\n@ Programação de Pindorama: um programa sorteado por vez\nEventScript_TVBrasil::\n\trandom {n}\n\tswitch VAR_RESULT\n'+''.join(f'\tcase {i}, EventScript_TVBrasil_{k}\n' for i,(k,_) in enumerate(P))+'\tgoto EventScript_TVBrasil_Novela\n\n'
    for k,t in P: s+=f'EventScript_TVBrasil_{k}::\n\tmsgbox TVBrasil_Text_{k}, MSGBOX_DEFAULT\n\tgoto EventScript_TurnOffTV\n\n'
    for k,t in P:
        s+=f'TVBrasil_Text_{k}:\n'; ps=t.split(' / ')
        for i,p in enumerate(ps):
            ls=textwrap.wrap(p,36)
            for j,l in enumerate(ls): s+='\t.string "'+l+(('$' if i==len(ps)-1 else '\\p') if j==len(ls)-1 else '\\n' if j==0 else '\\l')+'"\n'
        s+='\n'
    open(G+'data/scripts/tv.inc','w').write(s)
