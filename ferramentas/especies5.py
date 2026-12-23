# especies5.py: segunda geração de Pindorama (lote 5). Mesmo formato do especies2.py
import re,sys,json
s=open('especies2.py').read(); a=s.index("T='''"); b=s.index("'''",a+5)+3; fim=s.index("base={'GRALHUCA'")
T2="""T='''
COXINHOTO|Coxinhoto|NORMAL,FIRE|48,52,45,50,42,58|GLUTTONY,NONE,FLASH_FIRE|YELLOW|TORCHIC|Salgadinho|4|45|Pintinho empanado que nasceu em uma padaria de São Paulo. Sai do óleo quentinho e pede carinho.|26:COXINHAO|60|190|FLYING|Torchic|Torchic|PECK,GROWL,EMBER,SAND_ATTACK,BITE,FLAME_CHARGE,TAKE_DOWN,WORK_UP,HEADBUTT,FLAME_WHEEL,ROOST,BODY_SLAM,FLARE_BLITZ,DOUBLE_EDGE
COXINHAO|Coxinhão|NORMAL,FIRE|92,110,82,68,72,86|GLUTTONY,NONE,FLASH_FIRE|YELLOW|BLAZIKEN|Boteco|15|680|Galo dono de boteco. Rega os golpes com pimenta e só fecha a conta depois da última luta.||177|60|FLYING|Torchic|Blaziken|PECK,GROWL,EMBER,SAND_ATTACK,BITE,FLAME_CHARGE,TAKE_DOWN,WORK_UP,HEADBUTT,FLAME_WHEEL,ROOST,BODY_SLAM,FLARE_BLITZ,DOUBLE_EDGE
PASTELVENTO|Pastelvento|FLYING,FIRE|66,70,60,96,65,108|RUN_AWAY,NONE,WIND_RIDER|YELLOW|SWELLOW|Feira Livre|8|32|Voa de barraca em barraca nas feiras de domingo. Por dentro é puro vento, e um pouco de queijo.||165|90|FLYING|Pidgey|Swellow|GUST,LEER,EMBER,QUICK_ATTACK,WING_ATTACK,SMOKESCREEN,AIR_CUTTER,TAILWIND,FLAME_BURST,ROOST,AIR_SLASH,HEAT_WAVE,AGILITY,HURRICANE
QUEIJIM|Queijim|ROCK,FAIRY|52,48,62,45,58,35|OBLIVIOUS,NONE,STURDY|WHITE|MILTANK|Queijinho|4|90|Matuto e desconfiado, espia tudo de debaixo do chapéu. Fica mais forte a cada dia de cura.|30:QUEIJORRO|62|180|MINERAL|Geodude|Geodude|TACKLE,DEFENSE_CURL,ROCK_THROW,DISARMING_VOICE,ROLLOUT,CHARM,ROCK_TOMB,SWEET_KISS,HEADBUTT,ANCIENT_POWER,SLACK_OFF,PLAY_ROUGH,ROCK_SLIDE,BODY_PRESS
QUEIJORRO|Queijorro|ROCK,FAIRY|108,100,125,58,88,38|OBLIVIOUS,NONE,STURDY|YELLOW|GOLEM|Canastra|17|2100|Curado por anos na Serra da Canastra. Seu escudo é a tábua de frios, e ninguém sai sem provar.||184|45|MINERAL|Golem|Golem|TACKLE,DEFENSE_CURL,ROCK_THROW,DISARMING_VOICE,ROLLOUT,CHARM,ROCK_TOMB,SWEET_KISS,HEADBUTT,ANCIENT_POWER,SLACK_OFF,PLAY_ROUGH,ROCK_SLIDE,BODY_PRESS
COADORZAO|Coadorzão|GHOST,WATER|76,58,82,108,94,60|INSOMNIA,NONE,CURSED_BODY|BROWN|DUSCLOPS|Cafezinho|9|65|Coador de pano assombrado. Aparece às três da tarde e não deixa ninguém dormir, nem de noite.||173|60|AMORPHOUS|Shuppet|Dusclops|ASTONISH,LEER,WATER_GUN,CONFUSE_RAY,NIGHT_SHADE,SMOKESCREEN,WATER_PULSE,WILL_O_WISP,HEX,SCALD,RECOVER,SHADOW_BALL,CALM_MIND,HYDRO_PUMP
FRANCALEIA|Francaleia|WATER,ICE|140,82,88,85,80,48|THICK_FAT,NONE,ICE_BODY|BLUE|WAILORD|Baleia Mansa|65|9800|Todo inverno vem ao Sul ter filhote. Quando canta, a geada desce da serra até a areia da praia.||181|45|FIELD|Wailord|Wailord|WATER_GUN,GROWL,POWDER_SNOW,ROLLOUT,WATER_PULSE,SING,ICY_WIND,BODY_SLAM,AURORA_BEAM,DIVE,REST,ICE_BEAM,WATER_SPOUT,BLIZZARD
FOLHAPO|Folhapo|GRASS,POISON|50,46,48,52,50,54|CHLOROPHYLL,NONE,POISON_TOUCH|GREEN|BULBASAUR|Sapinho|3|20|Esconde-se debaixo de uma folha nas matas do Acre. Se alguém pisa perto, finge que é salada.|28:KAMBOLHA|58|190|WATER_1|Politoed|Ivysaur|ABSORB,GROWL,POISON_STING,LEECH_SEED,BUBBLE,MEGA_DRAIN,ACID,TOXIC,RAZOR_LEAF,VENOSHOCK,GIGA_DRAIN,SLUDGE_BOMB,BOUNCE,LEAF_STORM
KAMBOLHA|Kambolha|GRASS,POISON|82,78,72,104,82,98|CHLOROPHYLL,NONE,POISON_TOUCH|GREEN|VENUSAUR|Kambô|13|360|O leite em suas costas dá coragem, dizem os antigos da floresta. Mexer sem respeito faz mal.||178|60|WATER_1|Politoed|Venusaur|ABSORB,GROWL,POISON_STING,LEECH_SEED,BUBBLE,MEGA_DRAIN,ACID,TOXIC,RAZOR_LEAF,VENOSHOCK,GIGA_DRAIN,SLUDGE_BOMB,BOUNCE,LEAF_STORM
BERIMICO|Berimico|FIGHTING,NORMAL|70,102,66,58,64,114|LIMBER,NONE,SCRAPPY|YELLOW|AIPOM|Mico-Leão|7|70|Mico de juba dourada do sul da Bahia. Aprendeu capoeira pendurado nos pés de cacau.||168|75|FIELD|Aipom|Primeape|SCRATCH,TAIL_WHIP,LOW_KICK,FURY_SWIPES,QUICK_ATTACK,ROCK_SMASH,ACROBATICS,TAUNT,BRICK_BREAK,SLASH,BULK_UP,U_TURN,CROSS_CHOP,CLOSE_COMBAT
GALOCAMPO|Galocampo|FLYING,FIGHTING|74,108,76,52,68,106|KEEN_EYE,NONE,DEFIANT|RED|HAWLUCHA|Galo-Campina|9|110|Canta no alto do mandacaru para avisar que a chuva vem. Peita qualquer um que duvide dele.||171|70|FLYING|Fearow|Swellow|PECK,LEER,WING_ATTACK,ROCK_SMASH,FURY_ATTACK,AERIAL_ACE,FOCUS_ENERGY,BRICK_BREAK,ROOST,DRILL_PECK,BULK_UP,ACROBATICS,CLOSE_COMBAT,BRAVE_BIRD
CAMARSAL|Camarsal|WATER,ROCK|70,95,108,72,70,62|SHELL_ARMOR,NONE,SWIFT_SWIM|RED|CRAWDAUNT|Camarão|10|180|Criado nas salinas potiguares, usa placas de sal como colete. Foge de quem aparece com limão.||171|70|WATER_3|Kingler|Crawdaunt|WATER_GUN,HARDEN,VISE_GRIP,ROCK_THROW,BUBBLE_BEAM,METAL_CLAW,PROTECT,ROCK_TOMB,CRABHAMMER,IRON_DEFENSE,ROCK_SLIDE,SWORDS_DANCE,LIQUIDATION,STONE_EDGE
GUAIAZUL|Guaiazul|WATER,GROUND|82,112,105,50,65,56|HYPER_CUTTER,NONE,SHEER_FORCE|BLUE|KINGLER|Guaiamum|7|340|Caranguejo azul do mangue de Aracaju. Guarda a toca e só sai para batucar com as pinças.||172|70|WATER_3|Kingler|Kingler|BUBBLE,LEER,VISE_GRIP,MUD_SLAP,METAL_CLAW,BUBBLE_BEAM,PROTECT,MUD_SHOT,CRABHAMMER,BULLDOZE,KNOCK_OFF,SWORDS_DANCE,EARTHQUAKE,GUILLOTINE
TUIUVENTO|Tuiuvento|WATER,FLYING|88,72,70,102,84,90|KEEN_EYE,NONE,WIND_RIDER|WHITE|PELIPPER|Tuiuiú|16|85|Ave símbolo do Pantanal. Abre as asas na vazante e o vento leva a chuva para onde falta.||175|60|WATER_1|Doduo|Pelipper|PECK,GROWL,WATER_GUN,GUST,WING_ATTACK,WATER_PULSE,AIR_CUTTER,RAIN_DANCE,ROOST,BUBBLE_BEAM,AIR_SLASH,AGILITY,SURF,HURRICANE
LOBISERIO|Lobisério|DARK,FIRE|85,122,78,92,78,115|INTIMIDATE,NONE,FLASH_FIRE|BROWN|HOUNDOOM|Lobisomem|17|780|Sétimo filho de sete irmãos. Na lua cheia, corre sete cemitérios antes de o galo cantar.||240|20|FIELD|Mightyena|Houndoom|BITE,LEER,EMBER,HOWL,SCARY_FACE,FLAME_WHEEL,CRUNCH,THUNDER_FANG,FIRE_FANG,TAUNT,NIGHT_SLASH,FLAMETHROWER,PLAY_ROUGH,FLARE_BLITZ
'''"""
s=s[:a]+T2+s[b:fim]
exec(s); assert not bad,bad
wr('src/data/graphics/pokemon_brasil5.h',''.join(G)); wr('src/data/pokemon/level_up_learnsets/brasil5.h',''.join(L)); wr('src/data/pokemon/species_info/brasil5.h',''.join(P))
def once(p,a,b,key):
    s=rd(p)
    if key in s: return
    assert s.count(a)==1,(p,a,s.count(a)); wr(p,s.replace(a,b))
ids=[d[0] for d in D]
ORD='''COXINHOTO COXINHAO PASTELVENTO QUEIJIM QUEIJORRO COADORZAO FRANCALEIA FOLHAPO KAMBOLHA BERIMICO GALOCAMPO CAMARSAL GUAIAZUL TUIUVENTO LOBISERIO'''.split(); assert ids[:len(ORD)]==ORD
ant=re.findall(r'    SPECIES_(\w+),\n    SPECIES_CUSTOM_END',rd('include/constants/species.h'))[0]; t=rd('include/constants/pokedex.h'); an2=re.search(r'NATIONAL_DEX_COUNT  NATIONAL_DEX_(\w+)',t)[1]; m=re.findall(r'    F\((\w+)\) \\\n',t); an3='REDENGO'
an3=next(x for x in reversed(re.search(r'F\(REDENGO\) \\\n(?:    F\(\w+\) \\\n)*',t)[0].replace('F(','').replace(')','').replace('\\','').split()) if x in ('REDENGO',*ids))
for i in ids:
    t=rd('include/constants/species.h')
    if f'SPECIES_{i},' not in t: wr('include/constants/species.h',t.replace(f'    SPECIES_{ant},\n    SPECIES_CUSTOM_END',f'    SPECIES_{ant},\n    SPECIES_{i},\n    SPECIES_CUSTOM_END')); ant=i
    t=rd('include/constants/pokedex.h')
    if f'NATIONAL_DEX_{i},' not in t:
        t=t.replace(f'    NATIONAL_DEX_{an2},\n',f'    NATIONAL_DEX_{an2},\n    NATIONAL_DEX_{i},\n').replace(f'NATIONAL_DEX_COUNT  NATIONAL_DEX_{an2}\n',f'NATIONAL_DEX_COUNT  NATIONAL_DEX_{i}\n')
        t=t.replace(f'    F({an3}) \\\n',f'    F({an3}) \\\n    F({i}) \\\n'); wr('include/constants/pokedex.h',t); an2=an3=i
u=4 if 'brasil4' in rd('src/data/graphics/pokemon.h') else 3
once('src/data/graphics/pokemon.h',f'#include "pokemon_brasil{u}.h"\n',f'#include "pokemon_brasil{u}.h"\n#include "pokemon_brasil5.h"\n','brasil5')
once('src/pokemon.c','#include "data/pokemon/level_up_learnsets/brasil3.h"\n','#include "data/pokemon/level_up_learnsets/brasil3.h"\n#include "data/pokemon/level_up_learnsets/brasil5.h"\n','brasil5')
once('src/data/pokemon/species_info.h','    #include "species_info/brasil4.h"\n','    #include "species_info/brasil4.h"\n    #include "species_info/brasil5.h"\n','brasil5')
o=open('especies2.py').read(); i=o.index("s=rd('src/data/pokemon/pokedex_orders.h')"); j=o.index('# pedras mega')
s_=rd('src/data/pokemon/pokedex_orders.h'); D=[d for d in D if 'NATIONAL_DEX_'+d[0]+',' not in s_]; ids=[d[0] for d in D]
exec(o[i:j].replace("if 'AEROARA' not in s","if D")); print('ok',len(ids),ant,an2,an3)
