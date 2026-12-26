"""dex_quebra.py: requebra as descrições da Pokédex para caber na caixa branca (198 px, 3 linhas); lista as que não cabem"""
import sys,json,glob,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import textos as T
TROCA=dict(l.split('|') for l in '''alakazam|Mente poderosa e inteligente, mas músculos fracos. Move o corpo com a força psíquica.
baltoy|Anda girando num pé só. Aparece pintado nas paredes de uma cidade antiga e abandonada.
bastiodon|A cara dura feito pedra segura qualquer ataque. Em grupo, faz muro para os filhotes.
bibarel|Faz o ninho represando o rio com casca e barro. O rio não transborda, e o povo agradece.
bondim|Balança em qualquer fio. Leva Pokémon pequenos de morro em morro e nem cobra passagem.
curupiro|Guardião das matas. Os pés virados para trás enganam quem segue o seu rastro por maldade.
delibird|Leva comida na cauda. Um explorador só subiu o Everest porque ganhou um pouco dela.
exeggcute|São seis ovos que cuidam uns dos outros. Quando racham bastante, a evolução está perto.
giratina|Dizem que vive do outro lado do mundo, onde nada faz sentido. Foi expulso pela violência.
kyogre|Dizem que criou o mar. Depois de brigar com Groudon por anos, dormiu no fundo do oceano.
lapras|A espécie quase acabou. Ao entardecer, canta triste, procurando os poucos que restam.
latios|Mesmo escondido, sente os outros e suas emoções. Inteligente, entende a nossa língua.
masquerain|Assusta com os olhos desenhados nas antenas. Com a asa molhada não voa, então foge da chuva.
medicham|De tanto treinar ioga, prevê o que o rival vai fazer. Luta como se estivesse dançando.
nidoran_f|Pequeno, criou espinhos venenosos para se defender. Bravo, solta toxina pelo chifre.
ninetales|Cada cauda guarda um poder encantado. O pelo dos bem velhos brilha como ouro.
parasect|Atacam em bando as raízes das árvores e sugam tudo. Quando uma morre, vão para outra.
pichu|Ainda não segura a eletricidade e dá choque sem querer quando leva susto.
pinsir|Suas pinças quebram troncos grossos. Odeia frio e se enterra nas noites geladas.
plusle|Vive torcendo pelos amigos. Faz pompons de faísca nas mãos para animar a turma.
primeape|Furioso, o sangue ferve e os músculos crescem. Em troca, a cabeça para de funcionar.
psyduck|Quando a dor de cabeça aperta, solta poderes estranhos. Depois não lembra de nada.
rattata|Desconfiado que só. Até dormindo mexe as orelhas. Faz ninho em qualquer canto.
roserade|Atrai a presa com perfume doce. Dançando, ataca com chicotes de espinhos venenosos.
snubbull|Faz cara feia para espantar os menores. Mas parece meio triste quando eles fogem.
spearow|Seu grito se ouve a quase um quilômetro. É assim que um avisa o outro do perigo.
staryu|À noite, em bando, pisca o núcleo vermelho com as estrelas. Se perder uma ponta, ela cresce.
sudowoodo|Finge ser árvore para não ser atacado. No inverno, as patas verdes entregam o disfarce.
torchic|Atacado, cospe bolas de fogo que faz na barriga. Tem medo do escuro porque não enxerga.
victreebel|Balança o cipó da cabeça como isca. Quem chega perto por curiosidade é engolido inteiro.
volbeat|Com a lanterna acesa, o bando desenha no céu da noite. Se a lagoa suja, ele se muda.'''.split('\n'))
D=T.D; LIM=198; ruim=[]; q=0
for p in sorted(glob.glob(D+'res/pokemon/*/data.json')):
    J=json.load(open(p)); x=J.get('pokedex_data')
    if not x or 'en' not in x: continue
    t=x['en']['entry_text']; s=' '.join(''.join(t).split()) if isinstance(t,list) else ' '.join(t.split())
    s=TROCA.get(os.path.basename(os.path.dirname(p)),s)
    L=T.quebra(s,LIM)[0]
    if len(L)>3: ruim.append((os.path.basename(os.path.dirname(p)),s)); continue
    n=[l+'\n' for l in L[:-1]]+[L[-1]]
    if n!=t:
        q+=1
        for k in('en','fr','de','it','es','jp'):
            if k in x and isinstance(x[k],dict): x[k]['entry_text']=n
        open(p,'w').write(json.dumps(J,ensure_ascii=False,indent=4)+'\n')
print(q,'requebradas',len(ruim),'nao cabem')
for r in ruim: print('|'.join(r))
