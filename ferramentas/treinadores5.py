# treinadores5.py: põe os Pokémon do lote 5 no lugar de espécies repetidas dentro do mesmo time (líderes e Elite ficam como estão)
import re,collections
p='/home/user/pokemon-brasil/src/data/trainers.party'; t=open(p).read(); B=t.split('\n=== '); n=collections.Counter()
TR={}
for ks,v in {'Botolabia Botinho Wailmer Jangadim Tentacool Tentacruel Carvanha Sharpedo Luvdisc':('Camarsal','Guaiazul','Francaleia','Tuiuvento'),'Hariyama Makuhita Machoke Machamp Machop Gingabau Meditite':('Berimico','Galocampo'),
 'Capivaro Guarazinho Guaraplano Zigzagoon Linoone Poochyena Mightyena':('Coxinhoto','Queijim','Pastelvento'),'Pombicho Pichombo Taillow Swellow Wingull Pelipper Swablu':('Pastelvento','Galocampo'),'Sousinho Geodude Graveler Golem Numel':('Queijim',),'Acaito Tucacai Latexim Seringor Oddish Gloom Guampare':('Folhapo',),'Shuppet Boitacha Pintuvara Duskull Banette':('Coadorzao',)}.items():
    for k in ks.split(): TR[k]=v
EV=dict(Coxinhoto=(26,'Coxinhao'),Queijim=(30,'Queijorro'),Folhapo=(28,'Kambolha')); MIN=dict(Francaleia=25,Coadorzao=18,Galocampo=15,Berimico=15,Tuiuvento=20,Camarsal=15,Guaiazul=15,Pastelvento=10)
g=collections.Counter()
for i,b in enumerate(B):
    if i==0: continue
    nome=b.split(' ===')[0]
    if re.search(r'Class: .*(Leader|Elite|Champion|Rival)',b) or re.search('BRENDAN|MAY_|WALLY|LEADER|WINSTRATE',nome): continue
    P=b.split('\n\n'); C=collections.Counter(q.split('\n')[0].strip() for q in P[1:]); feito=0
    for k in range(len(P)-1,0,-1):
        L=P[k].split('\n'); sp=L[0].strip()
        if feito or C[sp]<2 or sp not in TR or any(x.startswith('- ') for x in L): continue
        lv=re.search(r'Level: (\d+)',P[k]); lv=int(lv[1]) if lv else 0; op=[x for x in TR[sp] if lv>=MIN.get(x,1)]
        if not op: continue
        x=op[g[TR[sp]]%len(op)]; g[TR[sp]]+=1
        if x in EV and lv>=EV[x][0]: x=EV[x][1]
        if C[x]: continue
        L[0]=L[0].replace(sp,x); P[k]='\n'.join(q for q in L if not q.startswith('Ability')); n[x]+=1; feito=1
    B[i]='\n\n'.join(P)
# segunda passada: troca parte dos nossos que apareciam demais
q=0
for i,b in enumerate(B):
    nome=b.split(' ===')[0]
    if i==0 or re.search(r'Class: .*(Leader|Elite|Champion|Rival)',b) or re.search('BRENDAN|MAY_|WALLY|LEADER|WINSTRATE',nome): continue
    P=b.split('\n\n')
    for k in range(1,len(P)):
        L=P[k].split('\n'); sp=L[0].strip()
        if sp not in ('Botolabia','Capivaro','Jangadim','Gingabau','Guaraplano','Guarazinho','Botinho','Sousinho','Boitacha') or any(x.startswith('- ') for x in L): continue
        q+=1
        if q%3: continue
        lv=int(re.search(r'Level: (\d+)',P[k])[1]); op=[x for x in TR[sp] if lv>=MIN.get(x,1) and x not in b]
        if not op: continue
        x=op[g[TR[sp]]%len(op)]; g[TR[sp]]+=1
        if x in EV and lv>=EV[x][0]: x=EV[x][1]
        L[0]=x; P[k]='\n'.join(q2 for q2 in L if not q2.startswith('Ability')); n[x]+=1; break
    B[i]='\n\n'.join(P)
t='\n=== '.join(B); open(p,'w').write(t); print(sum(n.values()),dict(n))
