import re,subprocess
R='/home/user/pokemon-brasil/'; p=R+'src/data/trainers.party'
t=subprocess.run(['git','-C',R[:-1],'show','HEAD:src/data/trainers.party'],capture_output=True,text=True).stdout
i0=t.index('*/')+2 if '*/' in t else 0
EV={'Pombicho':(20,'Pichombo'),'Botinho':(28,'Botolabia'),'Acaito':(27,'Tucacai'),'Latexim':(26,'Seringor'),'Sousinho':(38,'Sousauro'),'Guarazinho':(30,'Guaraplano'),'Bondim':(30,'Bondacu'),
'Pinhapio':(16,'Gralpinha'),'Gralpinha':(36,'Gralhuca'),'Filhonca':(16,'Brasonca'),'Brasonca':(36,'Oncalor'),'Mangueco':(16,'Parabolejo'),'Parabolejo':(36,'Manguebit')}
M={}
for l in '''Pombicho:Taillow Swellow Pidgey Zigzagoon Wurmple Doduo
Capivaro:Linoone Slaking Vigoroth Slakoth Marill Azumarill Azurill Spinda Kangaskhan
Botinho:Goldeen Seaking Luvdisc Tentacool Tentacruel Feebas Horsea Seadra Slowpoke Wailmer Wailord
Jangadim:Wingull Machoke Corphish Crawdaunt Poliwhirl Staryu Whiscash
Guampare:Lotad Lombre Ludicolo Surskit Barboach
Latexim:Roselia Shroomish Gulpin Oddish Gloom Muk
Acaito:Nuzleaf Shiftry Seedot Cacturne Poochyena
Guarazinho:Mightyena Kadabra Skitty Delcatty Abra Girafarig Kecleon
Bondim:Magnemite Magneton Voltorb Electrode Nosepass Geodude Onix
Gingabau:Meditite Medicham Makuhita Hitmontop Hitmonchan Machop
Cupiluz:Electrike Volbeat Illumise Plusle Minun Beautifly Dustox Nincada
Panelaro:Numel Slugma Torkoal Koffing Sandshrew
Estanchama:Camerupt Magcargo Growlithe Ponyta
Bumbrasa:Rapidash Ninetales Zangoose
Sousinho:Aron Rhyhorn Bagon Shelgon Trapinch
Pintuvara:Baltoy Claydol Solrock Golem Kabutops
Catassal:Xatu Natu Skarmory Omastar
Boitacha:Shuppet Banette Duskull Dusclops Seviper Sableye
Mapingor:Tropius Absol Sharpedo Breloom
Mandalouro:Lunatone Lairon Mawile Beldum
Guerrespelho:Gardevoir Kirlia Ralts
Bilrenda:Glalie Masquerain Spheal Sealeo Walrein
Equadim:Castform Spoink Grumpig
Varginix:Wobbuffet Alakazam Hypno
Roraipo:Graveler Sandslash'''.split('\n'):
    a,b=l.split(':'); M.update({x:a for x in b.split()})
def ev(s,l):
    while s in EV and l>=EV[s][0]: s=EV[s][1]
    return s
def mon(s,l,item='',iv=12,ab=''): return f'\n{ev(s,l)}{" @ "+item if item else ""}\nLevel: {l}\n'+(f'Ability: {ab}\n' if ab else '')+f'IVs: {iv} HP / {iv} Atk / {iv} Def / {iv} SpA / {iv} SpD / {iv} Spe\n'
# times à mão
H={
'ROXANNE_1':[('Geodude',12),('Bondim',13),('Sousinho',15,'Oran Berry',24)],
'BRAWLY_1':[('Machop',16),('Makuhita',17),('Gingabau',19,'Sitrus Berry',24)],
'WATTSON_1':[('Voltorb',20),('Electrike',21),('Bondim',22),('Cupiluz',24,'Sitrus Berry',28)],
'FLANNERY_1':[('Numel',24),('Slugma',24),('Panelaro',26),('Estanchama',29,'White Herb',28)],
'NORMAN_1':[('Pichombo',27),('Linoone',27),('Capivaro',29),('Guaraplano',31,'Sitrus Berry',28)],
'WINONA_1':[('Pichombo',30),('Tropius',30),('Pelipper',31),('Catassal',32),('Altaria',34,'Oran Berry',30)],
'TATE_AND_LIZA_1':[('Equadim',41),('Claydol',41),('Varginix',42,'Sitrus Berry',30),('Guaraplano',42,'Sitrus Berry',30)],
'JUAN_1':[('Jangadim',42),('Whiscash',42),('Guampare',43),('Crawdaunt',43),('Botolabia',46,'Chesto Berry',31)],
'SIDNEY':[('Mightyena',47),('Tucacai',48),('Sharpedo',48),('Absol',49),('Mapingor',50,'Sitrus Berry',31)],
'PHOEBE':[('Dusclops',49),('Banette',50),('Pintuvara',50),('Sableye',50),('Boitacha',52,'Sitrus Berry',31)],
'GLACIA':[('Glalie',51),('Sealeo',51),('Equadim',52),('Bilrenda',52),('Walrein',54,'Sitrus Berry',31)],
'DRAKE':[('Shelgon',53),('Altaria',54),('Flygon',54),('Sousauro',55),('Salamence',56,'Sitrus Berry',31)],
'WALLACE':[('Botolabia',57),('Jangadim',56),('Guerrespelho',56),('Seringor',57),('Bumbrasa',57),('Milotic',59,'Sitrus Berry',31)],
'STEVEN':[('Skarmory',77),('Mandalouro',76),('Aggron',76),('Bondacu',77),('Sousauro',77),('Metagross',79,'Sitrus Berry',31)],
'MAXIE_MAGMA_HIDEOUT':[('Mightyena',37),('Panelaro',38),('Estanchama',38),('Camerupt',39,'',24)],
'MAXIE_MT_CHIMNEY':[('Mightyena',24),('Panelaro',24),('Camerupt',25,'',20)],
'MAXIE_MOSSDEEP':[('Mightyena',42),('Estanchama',43),('Panelaro',43),('Camerupt',44,'',28)],
'ARCHIE':[('Mightyena',41),('Golbat',41),('Jangadim',42),('Sharpedo',43,'',28)],
}
NM={'ROXANNE':'Aurora','BRAWLY':'Dendê','WATTSON':'Faísca','FLANNERY':'Jurema','NORMAN':'Bento','WINONA':'Iracema','TATE&LIZA':'Os Gêmeos','JUAN':'Januário','SIDNEY':'Ferrugem','PHOEBE':'Dandara','GLACIA':'Catarina','DRAKE':'Jaú','WALLACE':'Iberê','STEVEN':'Ciro','MAXIE':'Brasa','ARCHIE':'Valério','TABITHA':'Tição','COURTNEY':'Labareda','SHELLY':'Lucrécia','MATT':'Turbina','WALLY':'Tico','BRENDAN':'Craudin','MAY':'Craudin'}
b=re.split(r'(?m)^=== (\w+) ===\n',t); out=[b[0]]; feito=set(); ch=0
for i in range(1,len(b),2):
    n,x=b[i],b[i+1]; hd,*ms=re.split(r'\n\n',x.rstrip('\n')); k=n.replace('TRAINER_','')
    mm=re.search(r'^Name: (.*)$',hd,re.M)
    if mm and mm[1].strip() in NM: hd=hd.replace(mm[0],'Name: '+NM[mm[1].strip()])
    elif mm: hd=hd.replace(mm[0],'Name: '+(mm[1].title() if mm[1].isupper() else mm[1]))
    hd=hd.replace('GRUNT','Capanga').replace('Name: Grunt','Name: Capanga')
    if k in H: ms=[mon(*z).strip('\n') for z in H[k]]; feito.add(k)
    else:
        nn=[]
        for z in ms:
            L=z.split('\n'); m=re.match(r'([^(@]+?)(\s*\([MF]\))?(\s*@.*)?$',L[0]); lv=int(re.search(r'Level: (\d+)',z)[1]) if 'Level:' in z else 100; s=m[1].strip()
            # inicial do rival: acompanha a escolha do jogador
            st={'Treecko':'Pinhapio','Grovyle':'Pinhapio','Sceptile':'Pinhapio','Torchic':'Filhonca','Combusken':'Filhonca','Blaziken':'Filhonca','Mudkip':'Mangueco','Marshtomp':'Mangueco','Swampert':'Mangueco'}.get(s)
            new=st or M.get(s)
            if new: L[0]=ev(new,lv)+(m[2] or '' if False else '')+(m[3] or ''); L=[q for q in L if not q.startswith(('- ','Ability:'))]; ch+=1
            nn.append('\n'.join(L))
        ms=nn
    out.append(f'=== {n} ===\n'+hd+'\n\n'+'\n\n'.join(ms)+'\n\n')
open(p,'w',encoding='utf8').write(''.join(out).rstrip('\n')+'\n'); print('trocados',ch,'| à mão',len(feito),'| faltou',set(H)-feito)
C=dict(l.split(':') for l in '''HIKER:Mochileiro
TEAM_AQUA:Progresso
PKMN_BREEDER:Criador
COOLTRAINER:Craque
COOLTRAINER_2:Craque
BIRD_KEEPER:Passareiro
COLLECTOR:Colecionador
SWIMMER_M:Nadador
SWIMMER_F:Nadadora
TEAM_MAGMA:Coivara
EXPERT:Veterano
AQUA_ADMIN:Diretoria
BLACK_BELT:Capoeirista
AQUA_LEADER:Doutor
HEX_MANIAC:Benzedeira
AROMA_LADY:Florista
RUIN_MANIAC:Arqueólogo
INTERVIEWER:Repórter
TUBER_F:Banhista
TUBER_M:Banhista
LADY:Madame
BEAUTY:Beldade
RICH_BOY:Mauricinho
POKEMANIAC:PokéManíaco
GUITARIST:Violeiro
KINDLER:Fogueteiro
CAMPER:Escoteiro
PICNICKER:Escoteira
BUG_MANIAC:Entomólogo
PSYCHIC:Vidente
GENTLEMAN:Cavalheiro
ELITE_FOUR:Elite dos 4
LEADER:Líder
SCHOOL_KID:Estudante
SR_AND_JR:Mestre+Aluno
WINSTRATE:Vitória
POKEFAN:PokéFã
YOUNGSTER:Moleque
CHAMPION:Campeão
FISHERMAN:Pescador
TRIATHLETE:Atleta
DRAGON_TAMER:Domador
NINJA_BOY:Traquinas
BATTLE_GIRL:Lutadora
PARASOL_LADY:Sombrinha
TWINS:Gêmeas
SAILOR:Marujo
MAGMA_ADMIN:Capataz
BUG_CATCHER:Pega-Inseto
PKMN_RANGER:Guarda-Mata
MAGMA_LEADER:Coronel
LASS:Menina
YOUNG_COUPLE:Namorados
OLD_COUPLE:Casal Antigo
SIS_AND_BRO:Irmãos
RIVAL:Treinador
PKMN_TRAINER_1:Treinador
PKMN_TRAINER_2:Treinador
RS_PROTAG:Treinador'''.split('\n'))
q=R+'src/battle_main.c'; s=open(q,encoding='utf8').read()
for a,b2 in C.items(): s,k=re.subn(r'(\[TRAINER_CLASS_'+a+r'\]\s*=\s*\{ _\(")[^"]*',lambda m:m[1]+b2,s); assert k==1 and len(b2)<=12,a
open(q,'w',encoding='utf8').write(s)
