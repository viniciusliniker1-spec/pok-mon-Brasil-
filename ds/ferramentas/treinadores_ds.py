"""treinadores_ds.py: mescla os Pokémon brasileiros nos times (líderes, Elite, vilões e Craudin à mão; os demais por troca coerente)."""
import json,glob,os,re,subprocess,collections
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; T=D+'res/trainers/data/'
esp=open(D+'generated/species.txt').read().split(); BR=esp[esp.index('SPECIES_ARCEUS')+1:esp.index('SPECIES_EGG')]
DT={s:json.load(open(D+f'res/pokemon/{s[8:].lower()}/data.json')) for s in esp if os.path.exists(D+f'res/pokemon/{s[8:].lower()}/data.json')}
PRE={}
for s,j in DT.items():
    for e in j['evolutions']:
        if e[0]=='EVO_LEVEL': PRE[e[2]]=(s,e[1])
def ev(s,l):
    while s in PRE and l<PRE[s][1]: s=PRE[s][0]
    while DT[s]['evolutions'] and DT[s]['evolutions'][0][0]=='EVO_LEVEL' and s in BR and l>=DT[s]['evolutions'][0][1]: s=DT[s]['evolutions'][0][2]
    return s
MV={}
for f in glob.glob(D+'res/moves/*/data.json'):
    MV['MOVE_'+os.path.basename(os.path.dirname(f)).upper()]=json.load(open(f))
def golpes(s,l):
    # até 4: os dois ataques mais fortes do próprio tipo, cobertura e o último de efeito
    L=[m for n,m in DT[s]['learnset']['by_level'] if n<=l]; t=DT[s]['types']; at=[m for m in L if (MV.get(m,{}).get('power') or 0)>1]; at.sort(key=lambda m:-(MV[m]['power']*(1.5 if MV[m]['type'] in t else 1)))
    r=[]; tp=set()
    for m in at:
        if MV[m]['type'] not in tp and len(r)<3: r.append(m); tp.add(MV[m]['type'])
    st=[m for m in L if m not in at][::-1]; r+=st[:1]
    for m in at+st:
        if len(r)<4 and m not in r: r.append(m)
    return r
def poe(p,s,item=None):
    s='SPECIES_'+s if not s.startswith('SPECIES_') else s; s=ev(s,p['level']); p['species']=s; p['form']=0
    if 'moves' in p and p['moves']: p['moves']=golpes(s,p['level'])
    if item: p['item']='ITEM_'+item
MAO='''leader_roark:0=QUEIJIM 2=SOUSINHO
leader_roark_rematch:1=CANDANGOLEM@PEDRA_CANDANGOLEM 2=QUEIJORRO 3=SOUSAURO
leader_gardenia:0=LATEXIM 1=REDENGO
leader_gardenia_rematch:0=VITOREGIA 2=CAIPORCO 3=SERINGOR@PEDRA_SERINGOR
leader_fantina:0=BOLETREVAS 1=COADORZAO
leader_fantina_rematch:0=CORPISSECO 1=BOITACHA@PEDRA_BOITACHA 2=PINTUVARA
leader_maylene:0=GINGABAU 1=FREVOLIM
leader_maylene_rematch:0=GINGABAU 2=BERIMICO 3=FREVOLIM 4=LUCARIO@PEDRA_LUCARIO
leader_wake:1=JANGADIM 2=GUAMPARE
leader_wake_rematch:0=PIRARUBI 1=GUAMPARE 3=BOTOLABIA@PEDRA_BOTOLABIA
leader_byron:0=BONDACU 2=GUERRESPELHO
leader_byron_rematch:1=MANDALOURO 2=TRIOELTRO 4=AGGRON@PEDRA_AGGRON
leader_candice:0=EQUADIM 1=BILRENDA
leader_candice_rematch:1=FRANCALEIA 2=ABOMASNOW@PEDRA_ABOMASNOW 3=BILRENDA
leader_volkner:0=CUPILUZ 1=GATONET 3=TRIOELTRO@PEDRA_TRIOELTRO
leader_volkner_rematch:0=NOION 1=ORELHUDO 4=TRIOELTRO@PEDRA_TRIOELTRO
leader_volkner_fight_area:1=TRIOELTRO@PEDRA_TRIOELTRO
elite_four_aaron:0=FORROBLETA 1=SCIZOR@PEDRA_SCIZOR 2=FUSCARAVELHO
elite_four_aaron_rematch:0=FORROBLETA 1=SCIZOR@PEDRA_SCIZOR 2=FUSCARAVELHO
elite_four_bertha:0=MARAJOAR 2=CALANGACO 3=CANDANGOLEM@PEDRA_CANDANGOLEM
elite_four_bertha_rematch:0=MARAJOAR 2=CALANGACO 3=CANDANGOLEM@PEDRA_CANDANGOLEM
elite_four_flint:0=PANELARO 1=ESTANCHAMA 3=BUMBRASA@PEDRA_BUMBRASA
elite_four_flint_fight_area:0=PANELARO 1=BUMBRASA@PEDRA_BUMBRASA
elite_four_flint_rematch:0=PANELARO 1=ESTANCHAMA 3=BUMBRASA@PEDRA_BUMBRASA
elite_four_lucian:0=GUARANOLHO 1=GUARAPLANO 2=VARGINIX 3=ALAKAZAM@PEDRA_ALAKAZAM
elite_four_lucian_rematch:0=GUARANOLHO 1=GUARAPLANO 2=VARGINIX 3=ALAKAZAM@PEDRA_ALAKAZAM
champion_cynthia:0=MATINTUBA 1=SERINGOR 2=GUERRESPELHO 5=GARCHOMP@PEDRA_GARCHOMP
champion_cynthia_rematch:0=MATINTUBA 1=SERINGOR 2=GUERRESPELHO 5=GARCHOMP@PEDRA_GARCHOMP
commander_mars_valley_windworks:0=NOION
commander_mars_lake_verity:0=TUIUVENTO 1=GATONET
commander_mars_spear_pillar:0=TUIUVENTO 1=GATONET
commander_mars_stark_mountain:0=TUIUVENTO 1=GATONET
commander_jupiter_team_galactic_eterna_building:0=GALOCAMPO
commander_jupiter_spear_pillar:0=GALOCAMPO 1=PANELARO
commander_jupiter_stark_mountain:0=GALOCAMPO 1=PANELARO
commander_saturn_valor_cavern:0=CAPIVARO 1=ASSALTOMON
commander_saturn_galactic_hq:0=CAPIVARO 1=ASSALTOMON@PEDRA_ASSALTOMON
galactic_boss_cyrus_celestic_town_ruins:1=CALANGACO
galactic_boss_cyrus_galactic_hq:0=CALANGACO 1=TUCACAI
galactic_boss_cyrus_distortion_world:0=TUCACAI 2=CARRANCUDO 3=GYARADOS@PEDRA_GYARADOS
buck_battleground:0=ESTANCHAMA 4=PANELARO
buck_stark_mountain:0=PANELARO
cheryl_battleground:0=REDENGO@PEDRA_REDENGO 1=UIRAPURO
marley_battleground:0=PICHOMBO 1=ORELHUDO
mira_battleground:0=VARGINIX 4=ALAKAZAM@PEDRA_ALAKAZAM
mira_wayward_cave:0=GUARAZINHO
riley_battleground:0=MAPINGOR 1=MANDALOURO 4=LUCARIO@PEDRA_LUCARIO
dawn_veilstone_city_chimchar:0=CUPILUZ
dawn_veilstone_city_piplup:0=CUPILUZ
dawn_veilstone_city_turtwig:0=CUPILUZ
lucas_veilstone_city_chimchar:0=REDENGO
lucas_veilstone_city_piplup:0=REDENGO
lucas_veilstone_city_turtwig:0=REDENGO'''
feito=set(); tot=0
def carrega(n):
    f=T+n+'.json'; j=json.load(open(f)); o=json.loads(subprocess.run(['git','-C',D,'show',f'bc6b55d3:res/trainers/data/{n}.json'],capture_output=True,text=True).stdout); j['party']=o['party']; return f,j
def grava(f,j): open(f,'w').write(json.dumps(j,ensure_ascii=False,indent=4)+'\n')
for l in MAO.split('\n'):
    n,b=l.split(':'); f,j=carrega(n); feito.add(n)
    for x in b.split():
        i,s=x.split('='); s,_,it=s.partition('@'); poe(j['party'][int(i)],s,it or None); tot+=1
    grava(f,j)
# Craudin: Pombicho no lugar do Starly, Caramelim fiel escudeiro, e o inicial com a pedra a partir da Liga
CR=dict(STARLY='POMBICHO',STARAVIA='PICHOMBO',STARAPTOR='PICHOMBO',MUNCHLAX='CARAMELORD',SNORLAX='CARAMELORD',BUIZEL='BOTINHO',FLOATZEL='BOTOLABIA',PONYTA='COXINHOTO',RAPIDASH='COXINHAO',ROSELIA='FOLHAPO',ROSERADE='KAMBOLHA')
for f in glob.glob(T+'rival_*.json'):
    n=os.path.basename(f)[:-5]; f,j=carrega(n); feito.add(n)
    for p in j['party']:
        s=p['species'][8:]
        if s in CR: poe(p,CR[s]); tot+=1
        if s in('GRALHUCA','ONCALOR','MANGUEBIT'):
            if re.search('league|fight|survival',n): p['item']='ITEM_PEDRA_'+s
            if p.get('moves'): p['moves']=golpes(p['species'],p['level'])
    grava(f,j)
# os demais: por tipo, um ou dois por time, sem repetir
GR='''BIDOOF BIBAREL RATTATA RATICATE LICKITUNG BUNEARY GLAMEOW PURUGLY AIPOM AMBIPOM SENTRET STANTLER MILTANK PERSIAN MEOWTH EEVEE GIRAFARIG:CARAMELIM COXINHOTO GUARAZINHO CAPIVARO MARAJOAR CAIPORCO GATONET
STARLY STARAVIA STARAPTOR PIDGEY PIDGEOTTO SPEAROW FEAROW HOOTHOOT NOCTOWL CHATOT SWABLU MURKROW HONCHKROW NATU XATU DODUO DODRIO WINGULL PELIPPER SWELLOW TAILLOW:POMBICHO PASTELVENTO PIPACEROL CORDELIRIO QUEROQUENTE UIRAPURO MATINTUBA GALOCAMPO TUIUVENTO
KRICKETOT KRICKETUNE WURMPLE SILCOON CASCOON BEAUTIFLY DUSTOX BURMY MOTHIM WORMADAM COMBEE VESPIQUEN YANMA ILLUMISE VOLBEAT PINSIR LEDIAN MASQUERAIN:SANFOLAGARTA CUPILUZ FUSCARAVELHO BILRENDA
SHINX LUXIO LUXRAY PIKACHU PACHIRISU MAGNEMITE MAGNETON VOLTORB ELECTRODE ELEKID ELECTABUZ RAICHU PLUSLE MINUN:BONDIM NOION GATONET ORELHUDO TRIOELTRO CUPILUZ
BUDEW ROSELIA CHERUBI CHERRIM TANGELA ODDISH GLOOM BELLSPROUT WEEPINBEL HOPPIP SKIPLOOM CARNIVINE SUNFLORA SNOVER TROPIUS BRELOOM ROSERADE:LATEXIM FOLHAPO ACAITO REDENGO PEQUIZOURO GUARANOLHO MANDACABRA VINHEDOR
MACHOP MACHOKE MACHAMP MEDITITE MEDICHAM CROAGUNK TOXICROAK HITMONCHAN HITMONLEE HITMONTOP HERACROSS:GINGABAU BERIMICO FREVOLIM GALOCAMPO
GEODUDE GRAVELER GOLEM ONIX RHYHORN RHYDON CRANIDOS SHIELDON NOSEPASS SUDOWOODO DIGLETT DUGTRIO SANDSHREW SANDSLASH HIPPOPOTAS HIPPOWDON:SOUSINHO QUEIJIM RORAIPO CALANGACO CANDANGOLEM MARAJOAR CATASSAL PINTUVARA
PONYTA RAPIDASH HOUNDOUR MAGMAR MAGBY VULPIX NINETALES CAMERUPT NUMEL SLUGMA GROWLITHE ARCANINE TORKOAL:PANELARO ESTANCHAMA BUMBRASA FOGUEIRIM COXINHOTO
MAGIKARP GOLDEEN SEAKING BARBOACH WHISCASH REMORAID OCTILLERY FINNEON LUMINEON TENTACOOL TENTACRUEL SHELLOS GASTRODON BUIZEL FLOATZEL PSYDUCK GOLDUCK MARILL AZUMARILL WOOPER QUAGSIRE STARYU STARMIE CORSOLA MANTYKE LANTURN CHINCHOU WAILMER POLIWHIRL GYARADOS:BOTINHO CAMARSAL GUAIAZUL JANGADIM TACACAO VITOREGIA PIRARUBI FRANCALEIA SUCURIACO POROROCACO GUAMPARE
GASTLY HAUNTER DRIFLOON DRIFBLIM MISDREAVUS DUSKULL DUSCLOPS SHUPPET BANETTE:BOLETREVAS COADORZAO CORPISSECO BOITACHA PINTUVARA
ABRA KADABRA RALTS KIRLIA MR_MIME MIME_JR CHINGLING CHIMECHO BRONZOR SLOWPOKE JYNX UNOWN SOLROCK LUNATONE:GUARAZINHO VARGINIX ORELHUDO GUARANOLHO EQUADIM
ZUBAT GOLBAT CROBAT STUNKY SKUNTANK GRIMER MUK KOFFING WEEZING EKANS ARBOK SNEASEL WEAVILE:ASSALTOMON ACAITO CALANGACO POMBICHO NOION CARRANCUDO
CLEFAIRY CLEFFA JIGGLYPUFF IGGLYBUFF CHANSEY HAPPINY TOGEPI TOGETIC SNUBBULL:BOTINHO QUEIJIM UIRAPURO GUERRESPELHO FORROBLETA
SWINUB PILOSWINE GLALIE SNORUNT SEALEO SPHEAL DEWGONG SEEL:EQUADIM BILRENDA FRANCALEIA'''
MIN=dict(TACACAO=18,PIRARUBI=28,VITOREGIA=18,POROROCACO=35,SUCURIACO=26,FREVOLIM=15,CARRANCUDO=22,GATONET=12,CAIPORCO=20,CALANGACO=12,PIPACEROL=10,QUEROQUENTE=14,CORDELIRIO=11,UIRAPURO=22,CANDANGOLEM=30,MARAJOAR=18,MANDACABRA=14,FOGUEIRIM=14,PEQUIZOURO=13,GUARANOLHO=20,VINHEDOR=19,BOLETREVAS=12,CORPISSECO=18,MATINTUBA=22,ORELHUDO=14,TRIOELTRO=32,FUSCARAVELHO=11,GUERRESPELHO=22,CATASSAL=15,PINTUVARA=16,BUMBRASA=18,ESTANCHAMA=16,BOITACHA=20,VARGINIX=14,EQUADIM=14,BILRENDA=18,FRANCALEIA=28,GINGABAU=12,BERIMICO=14,GALOCAMPO=8,TUIUVENTO=16,PANELARO=14,CUPILUZ=8,JANGADIM=14,GUAMPARE=8,CAPIVARO=3,ASSALTOMON=12,RORAIPO=8,REDENGO=10,CAMARSAL=12,GUAIAZUL=12,NOION=9,COADORZAO=14)
TR={}
for l in GR.split('\n'):
    a,b=l.split(':')
    for x in a.split(): TR[x]=b.split()
uso=collections.Counter(); times=0
for f in sorted(glob.glob(T+'*.json')):
    n=os.path.basename(f)[:-5]
    if n in feito or 'dummy' in n or n=='none' or re.match('dawn|lucas|marley_victory|riley_iron|cheryl_eterna|leader|elite|champion',n): continue
    f,j=carrega(n); P=j['party']; q=max(1,(len(P)+1)//2) if P else 0; k=0; tem={p['species'] for p in P}
    for p in sorted(P,key=lambda p:-p['level']):
        s=p['species'][8:]
        if k>=q or s not in TR: continue
        # Capangas de baixo nível mantêm alguns Zubat
        op=[x for x in TR[s] if MIN.get(x,1)<=p['level'] and ev('SPECIES_'+x,p['level']) not in tem]
        if not op: continue
        x=min(op,key=lambda x:uso[x]); poe(p,x); uso[x]+=1; tem.add(p['species']); k+=1; tot+=1
    times+=k>0; grava(f,j)
print(tot,'trocas',times,'times;',len({json.load(open(f))['party'][i]['species'] for f in glob.glob(T+'*.json') for i in range(len(json.load(open(f))['party']))}&set(BR)),'espécies nossas em uso;',dict(uso.most_common(8)),dict(uso.most_common()[-5:]))
