import re
R='/home/user/pokemon-brasil/'
rd=lambda p:open(R+p,encoding='utf8').read()
def wr(p,s): open(R+p,'w',encoding='utf8').write(s)
def sub(p,a,b):
    s=rd(p)
    if b in s: return
    assert s.count(a)==1,(p,a,s.count(a)); wr(p,s.replace(a,b))
# id, nome, tipos, stats HP/At/Df/SA/SD/Sp, habilidades, cor, cry, categoria, alt, peso, dex, evo, exp, ev, foot, shadow, yo, teach
D=[
('PINHAPIO','Pinhapio','GRASS,FLYING',(50,60,58,42,58,50),'OVERGROW,BATTLE_ARMOR','BLUE','TAILLOW','Broto',4,42,["Usa meia casca de semente de","araucária como capacete. Quando","fica bravo, ergue as asas e o broto","de sua cabeça se agita."],(16,'GRALPINHA'),62,'Attack',1,'Taillow',(0,-1,'S'),11,'Rowlet'),
('GRALPINHA','Gralpinha','GRASS,FLYING',(65,78,72,52,68,70),'OVERGROW,BATTLE_ARMOR','BLUE','SWELLOW','Semeador',9,184,["Enterra sementes por toda a mata e","esquece onde deixou metade delas.","Florestas inteiras nasceram dessa","sua falta de memória."],(36,'GRALHUCA'),142,'Attack',2,'Taillow',(0,3,'M'),6,'Dartrix'),
('GRALHUCA','Gralhuca','GRASS,FLYING',(85,110,105,65,90,75),'OVERGROW,BATTLE_ARMOR','BLUE','STARAPTOR','Araucária',19,985,["Guarda as matas frias do Sul. Sua","armadura de pinha resiste a golpes","de machado, e novas árvores brotam","por onde ela caminha."],None,265,'Attack',3,'Swellow',(0,7,'L'),0,'Decidueye'),
('FILHONCA','Filhonça','FIRE',(48,68,45,50,40,67),'BLAZE,IRON_FIST','YELLOW','LITTEN','Filhote',5,76,["Treina socos contra troncos desde","que abre os olhos. A faixa em sua","testa esquenta quando ele encontra","um rival à altura."],(16,'BRASONCA'),62,'Attack',1,'Persian',(0,2,'S'),11,'Litten'),
('BRASONCA','Brasonça','FIRE,FIGHTING',(63,88,58,60,50,86),'BLAZE,IRON_FIST','YELLOW','TORRACAT','Emboscada',12,412,["Cobre o rosto para esconder a luz","das brasas e caça em silêncio. As","manchas de seu pelo acendem um","instante antes do ataque."],(36,'ONCALOR'),142,'Speed',2,'Persian',(0,6,'M'),6,'Torracat'),
('ONCALOR','Onçalor','FIRE,FIGHTING',(80,125,75,75,70,105),'BLAZE,IRON_FIST','YELLOW','INCINEROAR','Onça Brasa',20,1240,["O rugido de Onçalor aquece o ar do","Pantanal. Ele só usa toda a força","de suas garras contra quem ameaça","os mais fracos."],None,265,'Attack',3,'Persian',(0,7,'L'),0,'Incineroar'),
('MANGUECO','Mangueco','WATER',(50,48,62,65,50,43),'TORRENT,PUNK_ROCK','BLUE','KRABBY','Mangue',3,58,["Vive na lama do mangue. A antena em","sua cabeça capta ritmos distantes,","e ele batuca com as garras para","acompanhar."],(16,'PARABOLEJO'),62,'SpAttack',1,'Krabby',(0,-1,'S'),14,'Mudkip'),
('PARABOLEJO','Parabolejo','WATER,ELECTRIC',(65,58,80,83,64,55),'TORRENT,PUNK_ROCK','BLUE','KINGLER','Antena',8,265,["Finca suas antenas na lama para","captar sons do mundo inteiro. Os","sinais que recebe viram descargas","elétricas."],(36,'MANGUEBIT'),142,'SpAttack',2,'Krabby',(0,5,'M'),4,'Marshtomp'),
('MANGUEBIT','Manguebit','WATER,ELECTRIC',(82,72,105,116,85,70),'TORRENT,PUNK_ROCK','BLUE','CLAWITZER','Batuque',16,1420,["O tambor em sua garra ecoa como a","tempestade. Quando ele toca, todo o","manguezal treme e os raios caem no","ritmo da batida."],None,265,'SpAttack',3,'Kingler',(0,6,'L'),2,'Swampert'),
]
MV={'PINHAPIO':"1 PECK,1 GROWL,4 LEAFAGE,7 HARDEN,10 QUICK_ATTACK,13 LEECH_SEED,16 RAZOR_LEAF,20 AERIAL_ACE,24 HEADBUTT,28 SEED_BOMB,32 ROOST,36 DRILL_PECK,41 SWORDS_DANCE,46 WOOD_HAMMER",
'FILHONCA':"1 SCRATCH,1 LEER,4 EMBER,7 FOCUS_ENERGY,10 MACH_PUNCH,13 BITE,16 FLAME_CHARGE,20 LOW_SWEEP,24 FIRE_FANG,28 BULK_UP,32 FIRE_PUNCH,36 BRICK_BREAK,41 CRUNCH,46 FLARE_BLITZ",
'MANGUECO':"1 WATER_GUN,1 HARDEN,4 THUNDER_SHOCK,7 SUPERSONIC,10 BUBBLE_BEAM,13 CHARGE,16 SHOCK_WAVE,20 MUD_SHOT,24 ROUND,28 WATER_PULSE,32 DISCHARGE,36 HYPER_VOICE,41 SURF,46 THUNDERBOLT"}
EXTRA={'GRALHUCA':"0 HAMMER_ARM,52 BRAVE_BIRD",'ONCALOR':"0 CLOSE_COMBAT,52 CLOSE_COMBAT",'MANGUEBIT':"0 THUNDERBOLT,52 HYDRO_PUMP"}
cam=lambda i:i.capitalize()
lines=[D[0:3],D[3:6],D[6:9]]
gfx=['// Pokémon Brasil: gráficos das espécies próprias\n']; lv=['// Pokémon Brasil: golpes por nível\n']; sp=['// Pokémon Brasil: espécies próprias\n']
for L in lines:
    base=L[0][0]
    for st,d in enumerate(L):
        i,nm,ty,s,ab,col,cry,cat,h,w,dex,evo,exp,ev,evn,ft,sh,yo,te=d; c=cam(i); p='graphics/pokemon/'+i.lower()
        for t,v,f,e in [('u32','FrontPic','front.png','.4bpp.smol'),('u16','Palette','normal.pal','.gbapal'),('u32','BackPic','back.png','.4bpp.smol'),('u16','ShinyPalette','shiny.pal','.gbapal'),('u8','Icon','icon.png','.4bpp.rlfast')]:
            gfx.append(f'const {t} gMon{v}_{c}[] = INCGFX_{t.upper()}("{p}/{f}", "{e}");\n')
        mv=[m.split() for m in MV[base].split(',')]
        if st: # evoluções aprendem os golpes mais tarde
            mv=[(int(l) if int(l)<=16 else int(l)+(int(l)-16)//(8 if st==1 else 5),m) for l,m in mv]
        if i in EXTRA: mv+=[(int(l)+(6 if int(l) else 0),m) for l,m in (x.split() for x in EXTRA[i].split(','))]
        mv=sorted(((int(l),m) for l,m in mv),key=lambda x:x[0])
        lv.append(f'static const struct LevelUpMove s{c}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({l:2d}, MOVE_{m}),\n' for l,m in mv)+'    LEVEL_UP_END\n};\n\n')
        a1,a2=ab.split(',')
        assert all(len(x)<=36 for x in dex) and len(nm)<=12
        ims=__import__('PIL.Image',fromlist=['x']).open(R+p+'/front.png'); bb=ims.point(lambda v:255 if v else 0).getbbox(); H=bb[3]-bb[1]; assert bb[3]==64
        sp.append(f'''[SPECIES_{i}] =
{{
    .baseHP        = {s[0]},
    .baseAttack    = {s[1]},
    .baseDefense   = {s[2]},
    .baseSpAttack  = {s[3]},
    .baseSpDefense = {s[4]},
    .baseSpeed     = {s[5]},
    .types = MON_TYPES({', '.join('TYPE_'+x for x in ty.split(','))}),
    .catchRate = 45,
    .expYield = {exp},
    .evYield_{ev} = {evn},
    .genderRatio = PERCENT_FEMALE(12.5),
    .eggCycles = 20,
    .friendship = STANDARD_FRIENDSHIP,
    .growthRate = GROWTH_MEDIUM_SLOW,
    .eggGroups = MON_EGG_GROUPS({ {'PINHAPIO':'EGG_GROUP_FLYING','FILHONCA':'EGG_GROUP_FIELD','MANGUECO':'EGG_GROUP_WATER_3'}[base] }),
    .abilities = {{ ABILITY_{a1}, ABILITY_NONE, ABILITY_{a2} }},
    .bodyColor = BODY_COLOR_{col},
    .noFlip = {'TRUE' if base=='MANGUECO' else 'FALSE'},
    .speciesName = _("{nm}"),
    .cryId = CRY_{cry}, // provisório
    .natDexNum = NATIONAL_DEX_{i},
    .categoryName = _("{cat}"),
    .height = {h},
    .weight = {w},
    .description = COMPOUND_STRING(
'''+'\n'.join(f'        "{x}'+('\\n"' if k<3 else '"),') for k,x in enumerate(dex))+f'''
    .pokemonScale = {[366,300,256][st]},
    .pokemonOffset = {[14,6,0][st]},
    .trainerScale = {[256,256,300][st]},
    .trainerOffset = {[0,0,3][st]},
    .frontPic = gMonFrontPic_{c},
    .frontPicSize = MON_COORDS_SIZE(64, 64),
    .frontPicYOffset = 0,
    .frontAnimFrames = sAnims_SingleFramePlaceHolder,
    .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
    .backPic = gMonBackPic_{c}, // provisório: frente espelhada
    .backPicSize = MON_COORDS_SIZE(64, 64),
    .backPicYOffset = 0,
    .backAnimId = BACK_ANIM_V_SHAKE,
    .palette = gMonPalette_{c},
    .shinyPalette = gMonShinyPalette_{c},
    .iconSprite = gMonIcon_{c},
    .iconPalIndex = {__import__('json').load(open('/tmp/claude-0/s/032453793863/scratchpad/icons.json'))[i.lower()]},
    .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
    FOOTPRINT({ft})
    SHADOW({sh[0]}, 13, SHADOW_SIZE_{sh[2]})
    .levelUpLearnset = s{c}LevelUpLearnset,
    .teachableLearnset = s{te}TeachableLearnset, // provisório
'''+(f'    .evolutions = EVOLUTION({{EVO_LEVEL, {evo[0]}, SPECIES_{evo[1]}}}),\n' if evo else '')+'},\n\n')
wr('src/data/graphics/pokemon_brasil.h',''.join(gfx)); wr('src/data/pokemon/level_up_learnsets/brasil.h',''.join(lv)); wr('src/data/pokemon/species_info/brasil.h',''.join(sp))
ids=[d[0] for d in D]
sub('include/constants/species.h','    // Add any custom species between here and SPECIES_CUSTOM_END\n','    // Add any custom species between here and SPECIES_CUSTOM_END\n'+''.join(f'    SPECIES_{i},\n' for i in ids))
s=rd('include/constants/pokedex.h')
if 'NATIONAL_DEX_PINHAPIO' not in s:
    s=s.replace('    NATIONAL_DEX_PECHARUNT,\n','    NATIONAL_DEX_PECHARUNT,\n    // Brasil\n'+''.join(f'    NATIONAL_DEX_{i},\n' for i in ids),1).replace('NATIONAL_DEX_COUNT  NATIONAL_DEX_PECHARUNT','NATIONAL_DEX_COUNT  NATIONAL_DEX_MANGUEBIT'); wr('include/constants/pokedex.h',s)
sub('src/data/graphics/pokemon.h','    const u32 gMonFrontPic_Egg[]','#include "pokemon_brasil.h"\n\n    const u32 gMonFrontPic_Egg[]')
sub('src/pokemon.c','#include "data/pokemon/species_info.h"','#include "data/pokemon/level_up_learnsets/brasil.h"\n#include "data/pokemon/species_info.h"')
s=rd('src/data/pokemon/species_info.h')
if 'species_info/brasil.h' not in s:
    k=s.index('[SPECIES_EGG]'); k=s.rfind('\n',0,k)+1; wr('src/data/pokemon/species_info.h',s[:k]+'    #include "species_info/brasil.h"\n'+s[k:])
for t,o,n in [('GRASS','SPECIES_TREECKO)','SPECIES_PINHAPIO)'),('FIRE','SPECIES_TORCHIC)','SPECIES_FILHONCA)'),('WATER','SPECIES_MUDKIP )','SPECIES_MANGUECO)')]: 
    s=rd('src/starter_choose.c'); wr('src/starter_choose.c',s.replace(o,n))
# ordens da Pokédex
s=rd('src/data/pokemon/pokedex_orders.h')
if 'PINHAPIO' not in s:
    def tab(name,fn):
        global s
        a=s.index(name); b=s.index('};',a); s=s[:a]+fn(s[a:b])+s[b:]
    def alpha(t):
        for i in ids:
            for m in re.finditer(r'    NATIONAL_DEX_(\w+),\n',t):
                if m[1]>i: t=t[:m.start()]+f'    NATIONAL_DEX_{i},\n'+t[m.start():]; break
        return t
    def phys(ix,unit):
        def f(t):
            for d in D:
                v=d[ix]/10
                for m in re.finditer(r'    // [^\n]*?([\d.]+) ?'+unit+r'\b[^\n]*\n',t):
                    if float(m[1])>v: t=t[:m.start()]+f'    // {v}{unit}\n    NATIONAL_DEX_{d[0]},\n'+t[m.start():]; break
                else: raise SystemExit(('ordem',d[0]))
            return t
        return f
    tab('gPokedexOrder_Alphabetical',alpha); tab('gPokedexOrder_Weight',phys(9,'kg')); tab('gPokedexOrder_Height',phys(8,'m')); wr('src/data/pokemon/pokedex_orders.h',s)
print('ok')
