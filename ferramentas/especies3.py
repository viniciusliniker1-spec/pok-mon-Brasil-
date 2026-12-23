# especies3.py: Assaltomon e Nóion (pedidos pelo criador do jogo)
import re
s=open('especies2.py').read(); a=s.index("T='''"); b=s.index("'''",a+5)+3; fim=s.index("base={'GRALHUCA'")
T2="""T='''
ASSALTOMON|Assaltomon|DARK,STEEL|70,108,75,55,65,122|PICKPOCKET,NONE,UNBURDEN|BROWN|REVAVROOM|Arrastão|15|1300|Dois quatis e uma moto viva. Quando a garupa levanta a mão, segure bem o celular e a marmita.||170|60|FIELD|Linoone|Mightyena|TACKLE,LEER,THIEF,QUICK_ATTACK,SMOG,PURSUIT,FLAME_CHARGE,METAL_CLAW,KNOCK_OFF,AGILITY,NIGHT_SLASH,IRON_HEAD,U_TURN,HEAD_SMASH
NOION|Nóion|ELECTRIC,DARK|62,70,58,96,64,115|ANTICIPATION,NONE,RUN_AWAY|GRAY|PAWMO|Paranoico|11|98|Não dorme há dias e jura que está sendo seguido. Troca tudo o que tem por um rolo de fio de cobre.||158|90|FIELD|Linoone|Manectric|ASTONISH,LEER,THUNDER_SHOCK,THIEF,CONFUSE_RAY,CHARGE,FEINT_ATTACK,SHOCK_WAVE,TORMENT,SPARK,SNARL,THUNDERBOLT,DARK_PULSE,THUNDER
REDENGO|Redengo|GRASS,NORMAL|125,88,92,60,85,20|THICK_FAT,NONE,REGENERATOR|BROWN|KOMALA|Rede|9|320|Vive deitado entre seus dois coqueiros, na Bahia. Quando resolve levantar, ninguém o segura.||165|75|FIELD|Slaking|Ludicolo|SCRATCH,YAWN,ABSORB,ENCORE,FURY_SWIPES,MEGA_DRAIN,SLEEP_TALK,BODY_SLAM,REST,SEED_BOMB,SLACK_OFF,GIGA_DRAIN,SYNTHESIS,WOOD_HAMMER
'''"""
s=s[:a]+T2+s[b:fim]
exec(s); assert not bad,bad
wr('src/data/graphics/pokemon_brasil3.h',''.join(G)); wr('src/data/pokemon/level_up_learnsets/brasil3.h',''.join(L)); wr('src/data/pokemon/species_info/brasil3.h',''.join(P))
def once(p,a,b,key):
    s=rd(p)
    if key in s: return
    assert s.count(a)==1,(p,a,s.count(a)); wr(p,s.replace(a,b))
ids=[d[0] for d in D]; ant='MANGUEBIT_MEGA'; an2='AEROARA'; an3='BONDACU'
for i in ids:
    t=rd('include/constants/species.h')
    if f'SPECIES_{i},' not in t: wr('include/constants/species.h',t.replace(f'    SPECIES_{ant},\n',f'    SPECIES_{ant},\n    SPECIES_{i},\n'))
    t=rd('include/constants/pokedex.h')
    if f'NATIONAL_DEX_{i},' not in t:
        t=t.replace(f'    NATIONAL_DEX_{an2},\n',f'    NATIONAL_DEX_{an2},\n    NATIONAL_DEX_{i},\n').replace(f'NATIONAL_DEX_COUNT  NATIONAL_DEX_{an2}',f'NATIONAL_DEX_COUNT  NATIONAL_DEX_{i}')
        dep='GINGABAU' if i=='REDENGO' else an3; t=t.replace(f'    F({dep}) \\\n',f'    F({dep}) \\\n    F({i}) \\\n'); wr('include/constants/pokedex.h',t)
    ant=an2=an3=i
once('src/data/graphics/pokemon.h','#include "pokemon_brasil2.h"\n','#include "pokemon_brasil2.h"\n#include "pokemon_brasil3.h"\n','brasil3')
once('src/pokemon.c','#include "data/pokemon/level_up_learnsets/brasil2.h"\n','#include "data/pokemon/level_up_learnsets/brasil2.h"\n#include "data/pokemon/level_up_learnsets/brasil3.h"\n','brasil3')
once('src/data/pokemon/species_info.h','    #include "species_info/brasil2.h"\n','    #include "species_info/brasil2.h"\n    #include "species_info/brasil3.h"\n','brasil3')
o=open('especies2.py').read(); i=o.index("s=rd('src/data/pokemon/pokedex_orders.h')"); j=o.index('# pedras mega'); ids=[d[0] for d in D]
s_=rd('src/data/pokemon/pokedex_orders.h'); D0=D; D=[d for d in D if 'NATIONAL_DEX_'+d[0]+',' not in s_]; ids=[d[0] for d in D]
exec(o[i:j].replace("if 'AEROARA' not in s","if D"))
# encontros: ruas de Porto Maré a Nova Faísca, e a Rota 116 bem raro
import json
p=R+'src/data/wild_encounters.json'; d=json.load(open(p))
E={'gRoute110':{2:'ASSALTOMON',3:'NOION',6:'ASSALTOMON',7:'NOION'},'gRoute117':{6:'NOION',7:'ASSALTOMON'},'gRoute118':{4:'ASSALTOMON',5:'NOION',1:'REDENGO'},'gNewMauville_Inside':{6:'NOION',7:'NOION'},'gNewMauville_Entrance':{6:'NOION',7:'NOION'},'gRoute116':{8:'NOION'},'gPetalburgWoods':{8:'REDENGO',9:'REDENGO'},'gRoute115':{7:'REDENGO'},'gRoute121':{4:'REDENGO'}}
for e in d['wild_encounter_groups'][0]['encounters']:
    for k,v in E.get(e['base_label'],{}).items(): e['land_mons']['mons'][k]['species']='SPECIES_'+v
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
t=rd('src/data/trainers.party')
def troca(tr,de,para,n=1):
    global t
    a=t.index(f'=== TRAINER_{tr} ==='); b=t.find('\n=== ',a+5); x=t[a:b]; t=t[:a]+x.replace('\n'+de+'\n','\n'+para+'\n',n)+t[b:]
if '\nAssaltomon\n' not in t: troca('ANTHONY','Bondim','Assaltomon'); troca('BENJAMIN_1','Bondim','Assaltomon'); troca('JACOB','Bondim','Nóion' if 0 else 'Noion')
wr('src/data/trainers.party',t); print('ok')
