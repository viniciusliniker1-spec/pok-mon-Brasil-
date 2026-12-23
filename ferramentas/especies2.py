import re,json,textwrap
R='/home/user/pokemon-brasil/'; S='/tmp/claude-0/s/032453793863/scratchpad/'
rd=lambda p:open(R+p,encoding='utf8').read()
def wr(p,s): open(R+p,'w',encoding='utf8').write(s)
LV=[1,1,5,9,13,17,21,25,29,34,39,44,50,56]
# id|Nome|tipos|stats HP/At/Df/SA/SD/Sp|habilidades|cor|grito|categoria|dm|hg|dex|evo|exp|captura|ovo|pegada|TMs|golpes (na ordem dos níveis LV)
T='''
POMBICHO|Pombicho|POISON,FLYING|42,52,42,40,42,60|KEEN_EYE,NONE,GLUTTONY|GRAY|PIDOVE|Pombo|3|16|Vive de migalhas nas praças. As manchas de tinta em suas penas vêm dos muros onde ele dorme.|20:PICHOMBO|56|220|FLYING|Pidgey|Pidgeotto|PECK,GROWL,POISON_STING,GUST,QUICK_ATTACK,ACID_SPRAY,WING_ATTACK,TAUNT,POISON_JAB,AERIAL_ACE,ROOST,GUNK_SHOT,BRAVE_BIRD,HURRICANE
PICHOMBO|Pichombo|POISON,FLYING|78,92,74,72,72,92|KEEN_EYE,INTIMIDATE,POISON_TOUCH|PURPLE|UNFEZANT|Grafite|9|140|Pinta muros inteiros com as asas. Cada bando tem o seu traço, e disputa os prédios mais altos.||168|90|FLYING|Pidgeot|Pidgeot|PECK,GROWL,POISON_STING,GUST,QUICK_ATTACK,ACID_SPRAY,WING_ATTACK,TAUNT,POISON_JAB,AERIAL_ACE,ROOST,GUNK_SHOT,BRAVE_BIRD,HURRICANE
BOTINHO|Botinho|WATER,FAIRY|55,40,42,60,55,48|CUTE_CHARM,NONE,WATER_ABSORB|PINK|SPHEAL|Botinho|8|240|Nada entre as árvores na época da cheia. Adora música e aparece perto das festas de beira de rio.|28:BOTOLABIA|64|140|WATER_1|Dewgong|Azumarill|WATER_GUN,GROWL,DISARMING_VOICE,SUPERSONIC,CHARM,WATER_PULSE,DRAINING_KISS,CONFUSION,BUBBLE_BEAM,AQUA_RING,DAZZLING_GLEAM,SURF,MOONBLAST,HYDRO_PUMP
BOTOLABIA|Botolábia|WATER,FAIRY|95,65,70,105,95,80|CUTE_CHARM,NONE,WATER_ABSORB|PINK|LAPRAS|Encantado|20|1250|Nas noites de junho, sua marca em forma de chapéu brilha. Ninguém resiste ao seu olhar.||179|45|WATER_1|Dewgong|Primarina|WATER_GUN,GROWL,DISARMING_VOICE,SUPERSONIC,CHARM,WATER_PULSE,DRAINING_KISS,CONFUSION,BUBBLE_BEAM,AQUA_RING,DAZZLING_GLEAM,SURF,MOONBLAST,HYDRO_PUMP
MAPINGOR|Mapingor|DARK,GRASS|115,120,95,55,75,50|INTIMIDATE,NONE,STENCH|BROWN|URSARING|Mapinguari|26|2900|Gigante da mata de Rondônia. Seu urro afasta quem entra na floresta para derrubar árvores.||184|40|MONSTER|Ursaring|Tangrowth|SCRATCH,LEER,ABSORB,BITE,FURY_SWIPES,MEGA_DRAIN,SCARY_FACE,NIGHT_SLASH,SLAM,SEED_BOMB,CRUNCH,BULK_UP,POWER_WHIP,HAMMER_ARM
BOITACHA|Boitacha|FIRE,GHOST|75,65,70,112,85,98|FLASH_FIRE,NONE,CURSED_BODY|BLUE|ARBOK|Fogo-Fátuo|45|380|Serpente que protege os campos do Sul contra queimadas. Seus muitos olhos guardam a luz dos dias.||180|45|DRAGON|Arbok|Chandelure|WRAP,LEER,EMBER,WILL_O_WISP,NIGHT_SHADE,FIRE_SPIN,GLARE,HEX,LAVA_PLUME,COIL,SHADOW_BALL,FLAMETHROWER,DRAGON_PULSE,FIRE_BLAST
BUMBRASA|Bumbrasa|FIRE,FAIRY|90,105,85,75,80,75|FLASH_FIRE,NONE,DANCER|BLACK|TAUROS|Bumba Boi|16|1800|No Maranhão, ele desaparece no fim de cada São João e renasce no ano seguinte ao som das matracas.||178|45|FIELD|Tauros|Tauros|TACKLE,TAIL_WHIP,EMBER,HEADBUTT,DISARMING_VOICE,FLAME_CHARGE,CHARM,PLAY_ROUGH,FIRE_FANG,SWORDS_DANCE,ZEN_HEADBUTT,FLARE_BLITZ,MOONLIGHT,MEGAHORN
BONDIM|Bondim|ELECTRIC,STEEL|45,45,60,50,50,40|STURDY,NONE,LEVITATE|RED|KLINK|Bondinho|6|190|Balança em qualquer fio que encontra. Leva Pokémon pequenos de morro em morro e nunca cobra passagem.|30:BONDACU|64|150|MINERAL|Magnemite|Magneton|TACKLE,HARDEN,THUNDER_SHOCK,METAL_CLAW,CHARGE,SHOCK_WAVE,ROCK_TOMB,SPARK,IRON_DEFENSE,ROCK_SLIDE,THUNDER_PUNCH,HEAVY_SLAM,STONE_EDGE,WILD_CHARGE
BONDACU|Bondaçu|ROCK,ELECTRIC|110,115,120,60,75,30|STURDY,NONE,LIGHTNING_ROD|GRAY|GIGALITH|Morro|42|5200|Morro que acordou para ver o mar. O bondinho entre seus chifres sobe e desce até na hora da luta.||185|45|MINERAL|Golem|Golem|TACKLE,HARDEN,THUNDER_SHOCK,METAL_CLAW,CHARGE,SHOCK_WAVE,ROCK_TOMB,SPARK,IRON_DEFENSE,ROCK_SLIDE,THUNDER_PUNCH,HEAVY_SLAM,STONE_EDGE,WILD_CHARGE
EQUADIM|Equadim|FIRE,ICE|75,55,75,108,85,82|INNER_FOCUS,NONE,FILTER|YELLOW|SOLROCK|Equador|9|270|Nasceu em cima da linha do Equador. Metade é verão, metade é inverno, e as duas brigam pela hora.||173|60|MINERAL|Solrock|Solrock|EMBER,POWDER_SNOW,HARDEN,CONFUSE_RAY,ICY_WIND,FLAME_BURST,HAZE,SUNNY_DAY,FREEZE_DRY,LAVA_PLUME,CALM_MIND,ICE_BEAM,FLAMETHROWER,FIRE_BLAST
LATEXIM|Latexim|GRASS,POISON|50,40,52,50,55,38|STICKY_HOLD,NONE,GOOEY|WHITE|GULPIN|Látex|3|22|Gota de leite de seringa que ganhou vida em uma tigelinha. Quica muito e gruda em quem dá carinho.|26:SERINGOR|58|190|AMORPHOUS|Gulpin|Ivysaur|ABSORB,GROWL,ACID,LEECH_SEED,HEADBUTT,MEGA_DRAIN,STUN_SPORE,SLUDGE,GIGA_DRAIN,ACID_ARMOR,SLUDGE_BOMB,ENERGY_BALL,SYNTHESIS,LEAF_STORM
SERINGOR|Seringor|GRASS,POISON|100,75,90,90,95,45|STICKY_HOLD,NONE,REGENERATOR|BROWN|TREVENANT|Seringueira|21|1450|Seringueira velha do Acre. Anda à noite com sua lamparina e abriga quem defende a floresta.||174|60|GRASS|Torterra|Venusaur|ABSORB,GROWL,ACID,LEECH_SEED,HEADBUTT,MEGA_DRAIN,STUN_SPORE,SLUDGE,GIGA_DRAIN,ACID_ARMOR,SLUDGE_BOMB,ENERGY_BALL,SYNTHESIS,LEAF_STORM
GUAMPARE|Guampare|WATER,GRASS|80,62,78,95,88,87|WATER_ABSORB,NONE,REGENERATOR|GREEN|LUDICOLO|Tereré|8|150|Ninguém passa calor perto dele. Oferece um gole gelado a todos da roda, e recusar é falta de respeito.||172|75|HUMAN_LIKE|Lombre|Ludicolo|WATER_GUN,ABSORB,GROWL,MEGA_DRAIN,WATER_PULSE,HORN_ATTACK,LEECH_SEED,LIFE_DEW,GIGA_DRAIN,BUBBLE_BEAM,AROMATHERAPY,ENERGY_BALL,SURF,HYDRO_PUMP
ACAITO|Açaíto|GRASS,DARK|46,55,45,50,42,52|CHLOROPHYLL,NONE,PRANKSTER|PURPLE|SPIRITOMB|Açaí|3|19|Caroço de açaí com capacete de cuia. Rouba farinha das barracas e deixa tudo manchado de roxo.|27:TUCACAI|58|180|GRASS|Cherubi|Ivysaur|ABSORB,LEER,PURSUIT,RAZOR_LEAF,TAUNT,MAGICAL_LEAF,FEINT_ATTACK,GROWTH,KNOCK_OFF,SEED_BOMB,SNARL,NASTY_PLOT,ENERGY_BALL,DARK_PULSE
TUCACAI|Tucaçaí|GRASS,DARK|78,85,68,102,75,92|CHLOROPHYLL,NONE,PRANKSTER|PURPLE|SHIFTRY|Açaizeiro|24|480|Anda nas pernas compridas acima da várzea do Pará. Usa máscara de tucano e serve açaí na cuia.||175|60|GRASS|Shiftry|Shiftry|ABSORB,LEER,PURSUIT,RAZOR_LEAF,TAUNT,MAGICAL_LEAF,FEINT_ATTACK,GROWTH,KNOCK_OFF,SEED_BOMB,SNARL,NASTY_PLOT,ENERGY_BALL,DARK_PULSE
MANDALOURO|Mandalouro|GRASS,STEEL|70,60,115,95,105,45|LEVITATE,NONE,MIRROR_ARMOR|YELLOW|BRONZONG|Mandala|13|180|Tecido por mãos do Jalapão com fio de capim-dourado. Quem encara seu olho esquece a tristeza.||176|60|MINERAL|Claydol|Bronzong|ABSORB,HARDEN,CONFUSION,METAL_CLAW,MAGICAL_LEAF,LIGHT_SCREEN,REFLECT,MIRROR_SHOT,GYRO_BALL,IRON_DEFENSE,ENERGY_BALL,FLASH_CANNON,PSYCHIC,SOLAR_BEAM
GINGABAU|Gingabau|FIGHTING|68,112,70,60,65,102|TECHNICIAN,NONE,DANCER|BROWN|HITMONTOP|Berimbau|15|170|Toca o próprio corpo enquanto ginga. Nas rodas da Bahia, é ele quem dá o ritmo e o primeiro golpe.||168|75|HUMAN_LIKE|Hitmontop|Hitmontop|LOW_KICK,GROWL,ROLLING_KICK,ROUND,DOUBLE_KICK,DETECT,LOW_SWEEP,TRIPLE_KICK,KNOCK_OFF,BULK_UP,BLAZE_KICK,HYPER_VOICE,HIGH_JUMP_KICK,CLOSE_COMBAT
JANGADIM|Jangadim|WATER,FIGHTING|90,105,92,55,75,63|SWIFT_SWIM,NONE,WIND_RIDER|WHITE|CARRACOSTA|Jangada|14|820|Jangada que cansou de esperar pescador e foi sozinha para o mar. Volta sempre ao pôr do sol.||172|60|WATER_1|Blastoise|Poliwrath|WATER_GUN,LEER,KARATE_CHOP,TAILWIND,WATER_PULSE,ROCK_SMASH,AQUA_JET,BRICK_BREAK,BODY_SLAM,BULK_UP,WATERFALL,ROCK_SLIDE,CLOSE_COMBAT,WAVE_CRASH
CATASSAL|Catassal|ROCK,FLYING|75,85,115,90,75,50|SAND_STREAM,NONE,WIND_POWER|WHITE|SIGILYPH|Salineiro|19|1300|Torre de sal grosso do litoral potiguar. Quando gira suas pás, o vento chega temperado.||172|60|MINERAL|Nosepass|Claydol|GUST,HARDEN,ROCK_THROW,SAND_ATTACK,AIR_CUTTER,ROCK_TOMB,WHIRLWIND,SMACK_DOWN,AIR_SLASH,IRON_DEFENSE,ROCK_SLIDE,POWER_GEM,HURRICANE,STONE_EDGE
BILRENDA|Bilrenda|BUG,ICE|72,60,90,98,95,70|ICE_BODY,NONE,TINTED_LENS|WHITE|ARIADOS|Rendeira|7|95|Tece renda de geada batendo bilros nas madrugadas frias de Santa Catarina. Nenhuma se repete.||171|60|BUG|Ariados|Galvantula|STRING_SHOT,POWDER_SNOW,STRUGGLE_BUG,ICY_WIND,STICKY_WEB,SIGNAL_BEAM,AURORA_BEAM,MIST,BUG_BUZZ,AURORA_VEIL,ICE_BEAM,LEECH_LIFE,QUIVER_DANCE,BLIZZARD
GUERRESPELHO|Guerrespelho|STEEL,FAIRY|65,105,95,70,85,80|MAGIC_BOUNCE,NONE,DANCER|YELLOW|AEGISLASH|Guerreiro|16|210|Folguedo que ganhou alma no Natal de Alagoas. Os espelhos do chapéu devolvem todo mau-olhado.||176|45|HUMAN_LIKE|Gallade|Gallade|METAL_CLAW,GROWL,DISARMING_VOICE,FURY_CUTTER,MIRROR_SHOT,REFLECT,CUT,PLAY_ROUGH,IRON_HEAD,SWORDS_DANCE,DAZZLING_GLEAM,SACRED_SWORD,METEOR_MASH,MOONBLAST
ESTANCHAMA|Estanchama|FIRE,FLYING|65,95,62,100,60,113|FLASH_FIRE,NONE,UNBURDEN|RED|DRIFBLIM|Faísca|11|125|Só navega em arame, soltando faíscas pelas ruas de Estância. Em junho, corre a noite inteira.||172|60|MINERAL|Shuppet|Talonflame|EMBER,GUST,SMOKESCREEN,QUICK_ATTACK,FLAME_WHEEL,AIR_CUTTER,AGILITY,FIRE_SPIN,ACROBATICS,HEAT_WAVE,AIR_SLASH,FLARE_BLITZ,EXPLOSION,FIRE_BLAST
CURUPIRO|Curupyro|FIRE,GRASS|95,125,85,95,80,100|PRESSURE,NONE,INFILTRATOR|RED|ZARUDE|Pés Virados|13|480|Guardião das matas. Seus pés virados para trás enganam quem segue o rastro para fazer mal à floresta.||290|3|NO_EGGS_DISCOVERED|Sceptile|Sceptile|SCRATCH,LEER,EMBER,LEECH_SEED,RAZOR_LEAF,FLAME_CHARGE,CONFUSE_RAY,LEAF_BLADE,FIRE_PUNCH,SWORDS_DANCE,SEED_BOMB,FLARE_BLITZ,EXTREME_SPEED,WOOD_HAMMER
IARAPEMA|Iarapema|WATER,DRAGON|100,80,95,120,110,75|PRESSURE,NONE,MARVEL_SCALE|GREEN|MILOTIC|Mãe do Rio|32|1980|Guardiã das águas doces de Pindorama. Seu canto acalma as cheias e chama os peixes de volta.||290|3|NO_EGGS_DISCOVERED|Milotic|Milotic|WATER_GUN,SING,DRAGON_BREATH,AQUA_RING,WATER_PULSE,DISARMING_VOICE,DRAGON_TAIL,LIFE_DEW,BRINE,CALM_MIND,DRAGON_PULSE,SURF,HYPER_VOICE,HYDRO_PUMP
SACIROL|Sacirol|FLYING,DARK|80,95,75,105,85,140|PRESSURE,NONE,PRANKSTER|BLACK|SABLEYE|Redemoinho|11|130|Guardião dos ventos. Corre dentro de um redemoinho, dá nó em crina e some com as Poké Bolas alheias.||290|3|NO_EGGS_DISCOVERED|Sableye|Sableye|GUST,LEER,TAUNT,THIEF,WHIRLWIND,FEINT_ATTACK,TORMENT,AIR_CUTTER,KNOCK_OFF,NASTY_PLOT,AIR_SLASH,DARK_PULSE,TAILWIND,HURRICANE
RORAIPO|Roraipo|ROCK|85,90,125,45,75,30|STURDY,NONE,SAND_STREAM|BLACK|SEISMITOAD|Tepui|7|960|Vive só no topo do Monte Roraima. Não pula nem nada: caminha devagar, sempre sob uma nuvem.||162|60|MINERAL|Politoed|Golem|TACKLE,HARDEN,ROCK_THROW,MUD_SLAP,ROLLOUT,ROCK_TOMB,SMACK_DOWN,STEALTH_ROCK,BULLDOZE,IRON_DEFENSE,ROCK_SLIDE,BODY_PRESS,EARTHQUAKE,STONE_EDGE
CUPILUZ|Cupiluz|BUG,ELECTRIC|75,65,95,100,85,55|ILLUMINATE,NONE,STATIC|GREEN|VOLBEAT|Cupinzeiro|9|350|Nas noites de Goiás, acende as janelas de seu cupinzeiro. De longe, o cerrado parece uma cidade.||168|75|BUG|Ledian|Ampharos|TACKLE,HARDEN,STRUGGLE_BUG,THUNDER_SHOCK,MUD_SLAP,CHARGE,SHOCK_WAVE,SIGNAL_BEAM,IRON_DEFENSE,DISCHARGE,BUG_BUZZ,TAIL_GLOW,THUNDERBOLT,THUNDER
SOUSINHO|Sousinho|ROCK,DRAGON|50,65,60,35,40,45|ROCK_HEAD,NONE,SHEER_FORCE|BROWN|TYRUNT|Pegada|6|210|Nasceu de uma pegada de Sousa, na Paraíba. Adora pisar na lama só para deixar sua marca.|38:SOUSAURO|60|75|MONSTER|Aron|Aron|TACKLE,LEER,ROCK_THROW,BITE,DRAGON_BREATH,ROCK_TOMB,SCARY_FACE,DRAGON_TAIL,ROCK_SLIDE,DRAGON_DANCE,CRUNCH,DRAGON_CLAW,STONE_EDGE,OUTRAGE
SOUSAURO|Sousauro|ROCK,DRAGON|95,125,100,55,75,85|ROCK_HEAD,NONE,SHEER_FORCE|BROWN|TYRANTRUM|Dinossauro|32|2600|As linhas azuis em seu corpo são rios que já secaram. Onde ele pisa, dizem que a água volta.||187|45|MONSTER|Aggron|Tyranitar|TACKLE,LEER,ROCK_THROW,BITE,DRAGON_BREATH,ROCK_TOMB,SCARY_FACE,DRAGON_TAIL,ROCK_SLIDE,DRAGON_DANCE,CRUNCH,DRAGON_CLAW,STONE_EDGE,OUTRAGE
PINTUVARA|Pintuvara|ROCK,GHOST|95,80,100,85,95,45|STURDY,NONE,CURSED_BODY|RED|CAMERUPT|Rupestre|14|1100|As pinturas em sua pele têm milhares de anos. À noite, os bichos desenhados se mexem.||175|60|MINERAL|Camerupt|Claydol|TACKLE,HARDEN,ROCK_THROW,ASTONISH,NIGHT_SHADE,ANCIENT_POWER,CONFUSE_RAY,ROCK_SLIDE,HEX,CALM_MIND,SHADOW_BALL,POWER_GEM,EARTH_POWER,STONE_EDGE
PANELARO|Panelaro|GROUND,FIRE|85,75,115,90,80,35|FLAME_BODY,NONE,STEAM_ENGINE|BLACK|TORKOAL|Panela|6|780|Moldado à mão com barro capixaba. Sem ele, dizem no Espírito Santo, moqueca vira peixada.||168|75|MINERAL|Baltoy|Torkoal|TACKLE,HARDEN,EMBER,MUD_SLAP,SMOG,FIRE_SPIN,CLEAR_SMOG,LAVA_PLUME,BULLDOZE,IRON_DEFENSE,EARTH_POWER,FLAMETHROWER,ERUPTION,FIRE_BLAST
GUARAZINHO|Guarazinho|NORMAL,PSYCHIC|45,45,42,58,48,62|INNER_FOCUS,NONE,TELEPATHY|RED|FENNEKIN|Lobinho|5|60|Tropeça nas próprias pernas, longas demais para ele. Adivinha onde estão os frutos do cerrado.|30:GUARAPLANO|62|120|FIELD|Poochyena|Girafarig|TACKLE,GROWL,CONFUSION,QUICK_ATTACK,SWIFT,PSYBEAM,REFLECT,LIGHT_SCREEN,EXTRASENSORY,CALM_MIND,PSYCHIC,HYPER_VOICE,FUTURE_SIGHT,EXTREME_SPEED
GUARAPLANO|Guaraplano|NORMAL,PSYCHIC|80,75,72,108,92,103|INNER_FOCUS,NONE,MAGIC_BOUNCE|RED|ABSOL|Planalto|16|320|As curvas em seu pelo lembram as colunas da capital. Vê o futuro, mas prefere não se meter.||180|45|FIELD|Absol|Girafarig|TACKLE,GROWL,CONFUSION,QUICK_ATTACK,SWIFT,PSYBEAM,REFLECT,LIGHT_SCREEN,EXTRASENSORY,CALM_MIND,PSYCHIC,HYPER_VOICE,FUTURE_SIGHT,EXTREME_SPEED
VARGINIX|Varginix|PSYCHIC,STEEL|75,60,100,110,90,55|LEVITATE,NONE,ANALYTIC|BROWN|ELGYEM|Visitante|12|640|Foi visto em um terreno baldio de Minas. É tímido, come minério e já provou pão de queijo.||174|45|HUMAN_LIKE|Kadabra|Metang|CONFUSION,HARDEN,METAL_CLAW,HYPNOSIS,PSYBEAM,MAGNET_BOMB,CONFUSE_RAY,ZEN_HEADBUTT,MIRROR_SHOT,CALM_MIND,PSYCHIC,FLASH_CANNON,RECOVER,METEOR_BEAM
CAPIVARO|Capivaro|NORMAL,WATER|105,60,75,65,90,45|OBLIVIOUS,NONE,UNAWARE|BROWN|BIBAREL|De Boa|10|580|Nada tira sua paz. Todos os Pokémon gostam dele, e brigas acabam quando ele se senta no meio.||150|150|FIELD|Azumarill|Bibarel|TACKLE,GROWL,WATER_GUN,YAWN,HEADBUTT,WATER_PULSE,REST,SLEEP_TALK,BODY_SLAM,AMNESIA,SURF,WISH,HYPER_VOICE,DOUBLE_EDGE
AEROARA|Aeroará|WATER,FLYING|110,90,95,150,130,105|DRIZZLE,NONE,PRESSURE|WHITE|RAYQUAZA|Rio Voador|98|3000|Os rios voadores são seu corpo. Carrega a chuva da Amazônia para o país inteiro desde o começo.||340|3|NO_EGGS_DISCOVERED|Rayquaza|Lugia|GUST,WATER_GUN,TWISTER,ANCIENT_POWER,WATER_PULSE,AIR_SLASH,DRAGON_BREATH,AQUA_RING,AEROBLAST,CALM_MIND,SURF,RECOVER,HURRICANE,WATER_SPOUT
'''
MEGA={'GRALHUCA':('GRASS,FLYING','85,140,145,75,110,75','FILTER','SCEPTILITE',28,1900,'A copa em sua cabeça cresceu até virar uma araucária inteira. Suas quatro asas fazem sombra na mata.'),
'ONCALOR':('FIRE,FIGHTING','80,160,90,95,80,125','TOUGH_CLAWS','BLAZIKENITE',24,1800,'As brasas ficaram azuis de tão quentes. As placas de rocha em seus ombros mal contêm o calor.'),
'MANGUEBIT':('WATER,ELECTRIC','82,82,125,156,105,80','PUNK_ROCK','SWAMPERTITE',20,2200,'Os dois tambores batem juntos e o céu responde. O mangue inteiro vira um palco de raios.')}
ic=json.load(open(S+'icons.json')); D=[l.split('|') for l in T.strip().split('\n')]; cam=lambda i:i.capitalize()
def dex(t):
    L=textwrap.wrap(t,36); assert len(L)<=4,(t,L); return '\n'.join(f'        "{x}'+('\\n"' if k<len(L)-1 else '"),') for k,x in enumerate(L))
def gfx(c,p): return ''.join(f'const {t} gMon{v}_{c}[] = INCGFX_{t.upper()}("graphics/pokemon/{p}/{f}", "{e}");\n' for t,v,f,e in [('u32','FrontPic','front.png','.4bpp.smol'),('u16','Palette','normal.pal','.gbapal'),('u32','BackPic','back.png','.4bpp.smol'),('u16','ShinyPalette','shiny.pal','.gbapal'),('u8','Icon','icon.png','.4bpp.rlfast')])
mv_ok=set(re.findall(r'\bMOVE_(\w+)',rd('include/constants/moves.h'))); ab_ok=set(re.findall(r'ABILITY_(\w+)',rd('include/constants/abilities.h'))); te=rd('src/data/pokemon/teachable_learnsets.h'); cr=rd('include/constants/cries.h')
G=['// Pokémon Brasil: Pokémon dos estados e formas mega\n']; L=['// Pokémon Brasil: golpes dos Pokémon dos estados\n']; P=['// Pokémon Brasil: Pokémon dos estados, guardiões e formas mega\n']; bad=[]
def block(i,c,nm,ty,st,ab,col,cry,cat,h,w,dx,exp,cap,egg,ft,te_,evo,extra='',lv=None,nat=None):
    st=st.split(','); ab=(ab.split(',')+['NONE']*3)[:3]; h=int(h);w=int(w); top=max(range(6),key=lambda q:int(st[q])); ev=['HP','Attack','Defense','SpAttack','SpDefense','Speed'][top]
    if ab[2]=='NONE': ab[2]=ab[0]
    leg=egg.startswith('NO_EGGS'); tot=sum(map(int,st)); yo=0
    return f'''[SPECIES_{i}] =
{{
    .baseHP        = {st[0]},
    .baseAttack    = {st[1]},
    .baseDefense   = {st[2]},
    .baseSpAttack  = {st[3]},
    .baseSpDefense = {st[4]},
    .baseSpeed     = {st[5]},
    .types = MON_TYPES({', '.join('TYPE_'+x for x in ty.split(','))}),
    .catchRate = {cap},
    .expYield = {exp},
    .evYield_{ev} = {3 if tot>=500 else 2 if tot>=420 else 1},
    .genderRatio = {'MON_GENDERLESS' if leg else 'PERCENT_FEMALE(12.5)' if extra else 'PERCENT_FEMALE(50)'},
    .eggCycles = {80 if leg else 20},
    .friendship = {0 if leg else 'STANDARD_FRIENDSHIP'},
    .growthRate = {'GROWTH_SLOW' if leg else 'GROWTH_MEDIUM_SLOW' if extra else 'GROWTH_MEDIUM_FAST'},
    .eggGroups = MON_EGG_GROUPS(EGG_GROUP_{egg}),
    .abilities = {{ ABILITY_{ab[0]}, ABILITY_{ab[1]}, ABILITY_{ab[2]} }},
    .bodyColor = BODY_COLOR_{col},
    .speciesName = _("{nm}"),
    .cryId = CRY_{cry}, // provisório
    .natDexNum = NATIONAL_DEX_{nat or i},
    .categoryName = _("{cat}"),
    .height = {h},
    .weight = {w},
    .description = COMPOUND_STRING(
{dex(dx)}
    .pokemonScale = {366 if h<8 else 300 if h<14 else 256},
    .pokemonOffset = {14 if h<8 else 6 if h<14 else 0},
    .trainerScale = {256 if h<20 else 300 if h<35 else 420},
    .trainerOffset = {0 if h<20 else 3 if h<35 else 8},
    .frontPic = gMonFrontPic_{c},
    .frontPicSize = MON_COORDS_SIZE(64, 64),
    .frontPicYOffset = 0,
    .frontAnimFrames = sAnims_SingleFramePlaceHolder,
    .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
    .backPic = gMonBackPic_{c},
    .backPicSize = MON_COORDS_SIZE(64, 64),
    .backPicYOffset = 0,
    .backAnimId = BACK_ANIM_V_SHAKE,
    .palette = gMonPalette_{c},
    .shinyPalette = gMonShinyPalette_{c},
    .iconSprite = gMonIcon_{c},
    .iconPalIndex = {ic[i.lower()]},
    .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
    FOOTPRINT({ft})
    SHADOW(0, 13, SHADOW_SIZE_{'S' if h<6 else 'M' if h<13 else 'L'})
    .levelUpLearnset = s{lv or c}LevelUpLearnset,
    .teachableLearnset = s{te_}TeachableLearnset, // provisório
{extra}'''+(f'    .evolutions = EVOLUTION({{EVO_LEVEL, {evo.split(":")[0]}, SPECIES_{evo.split(":")[1]}}}),\n' if evo else '')+('    .isRestrictedLegendary = TRUE,\n' if i=='AEROARA' else '    .isSubLegendary = TRUE,\n' if leg else '')+'},\n\n'
fam={}
for d in D:
    i,nm,ty,st,ab,col,cry,cat,h,w,dx,evo,exp,cap,egg,ft,tl,mv=d; c=cam(i); mv=mv.split(',')
    bad+=[m for m in mv if m not in mv_ok]+[a for a in ab.split(',') if a not in ab_ok]; bad+=[] if f's{tl}TeachableLearnset' in te else ['T:'+tl]; bad+=[] if f'CRY_{cry},' in cr else ['C:'+cry]
    G.append(gfx(c,i.lower())); lv=list(zip(LV,mv))
    pre=[x for x in D if x[11].endswith(':'+i)]
    if pre: e=int(pre[0][11].split(':')[0]); lv=[(l if l<=e else l+(l-e)//5+1,m) for l,m in lv]
    L.append(f'static const struct LevelUpMove s{c}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({l:2d}, MOVE_{m}),\n' for l,m in lv)+'    LEVEL_UP_END\n};\n\n')
    P.append(block(i,c,nm,ty,st,ab,col,cry,cat,h,w,dx,exp,cap,egg,ft,tl,evo))
base={'GRALHUCA':('Gralhuca','BLUE','STARAPTOR','Araucária','FLYING','Swellow','Decidueye'),'ONCALOR':('Onçalor','YELLOW','INCINEROAR','Onça Brasa','FIELD','Persian','Incineroar'),'MANGUEBIT':('Manguebit','BLUE','CLAWITZER','Batuque','WATER_3','Kingler','Swampert')}
fc='// Pokémon Brasil: megaevoluções dos iniciais\n'
for b,(ty,st,ab,stone,h,w,dx) in MEGA.items():
    nm,col,cry,cat,egg,ft,tl=base[b]; c=cam(b)+'Mega'; i=b+'_MEGA'; G.append(gfx(c,b.lower()+'/mega')); bad+=[ab] if ab not in ab_ok else []
    P.append(block(i,c,nm,ty,st,ab,col,cry,cat,h,w,dx,310,45,egg,ft,tl,'',extra=f'    .isMegaEvolution = TRUE,\n    .formSpeciesIdTable = s{cam(b)}FormSpeciesIdTable,\n    .formChangeTable = s{cam(b)}FormChangeTable,\n',lv=cam(b),nat=b))
    fc+=f'static const struct FormChange s{cam(b)}FormChangeTable[] =\n{{\n    {{FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM, SPECIES_{i}, ITEM_{stone}}},\n    {{FORM_CHANGE_TERMINATOR}},\n}};\n\nstatic const u16 s{cam(b)}FormSpeciesIdTable[] = {{\n    SPECIES_{b},\n    SPECIES_{i},\n    FORM_SPECIES_END,\n}};\n\n'
if bad: raise SystemExit(('inexistentes',sorted(set(bad))))
wr('src/data/graphics/pokemon_brasil2.h',''.join(G)); wr('src/data/pokemon/level_up_learnsets/brasil2.h',''.join(L)); wr('src/data/pokemon/species_info/brasil2.h',''.join(P)); wr('src/data/pokemon/brasil_formas.h',fc)
ids=[d[0] for d in D]; meg=[b+'_MEGA' for b in MEGA]
def once(p,a,b,key):
    s=rd(p)
    if key in s: return
    assert s.count(a)==1,(p,a,s.count(a)); wr(p,s.replace(a,b))
once('include/constants/species.h','    SPECIES_MANGUEBIT,\n','    SPECIES_MANGUEBIT,\n'+''.join(f'    SPECIES_{i},\n' for i in ids+meg),'SPECIES_AEROARA')
once('include/constants/pokedex.h','    NATIONAL_DEX_MANGUEBIT,\n','    NATIONAL_DEX_MANGUEBIT,\n'+''.join(f'    NATIONAL_DEX_{i},\n' for i in ids),'NATIONAL_DEX_AEROARA')
s=rd('include/constants/pokedex.h'); wr('include/constants/pokedex.h',s.replace('NATIONAL_DEX_COUNT  NATIONAL_DEX_MANGUEBIT','NATIONAL_DEX_COUNT  NATIONAL_DEX_'+ids[-1]))
once('src/data/graphics/pokemon.h','#include "pokemon_brasil.h"\n','#include "pokemon_brasil.h"\n#include "pokemon_brasil2.h"\n','pokemon_brasil2.h')
once('src/pokemon.c','#include "data/pokemon/level_up_learnsets/brasil.h"\n','#include "data/pokemon/level_up_learnsets/brasil.h"\n#include "data/pokemon/level_up_learnsets/brasil2.h"\n#include "data/pokemon/brasil_formas.h"\n','brasil2.h')
once('src/data/pokemon/species_info.h','    #include "species_info/brasil.h"\n','    #include "species_info/brasil.h"\n    #include "species_info/brasil2.h"\n','brasil2.h')
s=rd('src/data/pokemon/species_info/brasil.h')
for b in MEGA:
    if f's{cam(b)}FormChangeTable' not in s: s=s.replace(f'    .levelUpLearnset = s{cam(b)}LevelUpLearnset,',f'    .formSpeciesIdTable = s{cam(b)}FormSpeciesIdTable,\n    .formChangeTable = s{cam(b)}FormChangeTable,\n    .levelUpLearnset = s{cam(b)}LevelUpLearnset,')
wr('src/data/pokemon/species_info/brasil.h',s)
s=rd('src/data/pokemon/pokedex_orders.h')
if 'AEROARA' not in s:
    def tab(name,fn):
        global s
        a=s.index(name); b=s.index('};',a); s=s[:a]+fn(s[a:b])+s[b:]
    def alpha(t):
        for i in ids:
            for m in re.finditer(r'    NATIONAL_DEX_(\w+),\n',t):
                if m[1]>i: t=t[:m.start()]+f'    NATIONAL_DEX_{i},\n'+t[m.start():]; break
            else: t=t+f'    NATIONAL_DEX_{i},\n'
        return t
    def phys(ix,unit):
        def f(t):
            for d in D:
                v=int(d[ix])/10
                for m in re.finditer(r'    // [^\n]*?([\d.]+) ?'+unit+r'\b[^\n]*\n',t):
                    if float(m[1])>v: t=t[:m.start()]+f'    // {v}{unit}\n    NATIONAL_DEX_{d[0]},\n'+t[m.start():]; break
                else: raise SystemExit(('ordem',d[0]))
            return t
        return f
    tab('gPokedexOrder_Alphabetical',alpha); tab('gPokedexOrder_Weight',phys(9,'kg')); tab('gPokedexOrder_Height',phys(8,'m')); wr('src/data/pokemon/pokedex_orders.h',s)
# pedras mega: reaproveita as dos iniciais de Hoenn, que saem do jogo
s=rd('src/data/items.h')
for k,n,f in [('SCEPTILITE','Gralhucita','Gralhuca'),('BLAZIKENITE','Onçalorita','Onçalor'),('SWAMPERTITE','Manguebita','Manguebit')]:
    a=s.index(f'[ITEM_{k}]'); b=s.index('\n    },',a); t=s[a:b]; t=re.sub(r'ITEM_NAME\("[^"]*"\)|\.name = _\("[^"]*"\)',lambda m:re.sub(r'"[^"]*"',f'"{n}"',m[0]),t); s=s[:a]+t+s[b:]; print(t[:700])
wr('src/data/items.h',s)
s=rd('src/data/pokemon/form_change_tables.h')
for k in ('SCEPTILITE','BLAZIKENITE','SWAMPERTITE'): s=re.sub(r'\n[^\n]*ITEM_'+k+r'\},','',s)
wr('src/data/pokemon/form_change_tables.h',s); print('ok',len(ids))
