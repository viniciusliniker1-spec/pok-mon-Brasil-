# golpes_z.py: nomes dos Golpes Z e dos cristais em português
import re,os
G=os.environ.get('JOGO','/home/user/pokemon-brasil')+'/'
M=dict(BREAKNECK_BLITZ="Arrancada Total",ALL_OUT_PUMMELING="Pancadaria Geral",SUPERSONIC_SKYSTRIKE="Rasante Supersônico",ACID_DOWNPOUR="Temporal Ácido",TECTONIC_RAGE="Fúria do Sertão",CONTINENTAL_CRUSH="Pedreira Abaixo",SAVAGE_SPIN_OUT="Casulo Selvagem",NEVER_ENDING_NIGHTMARE="Pesadelo sem Fim",CORKSCREW_CRASH="Broca de Aço",INFERNO_OVERDRIVE="Queimada Final",HYDRO_VORTEX="Pororoca",BLOOM_DOOM="Mata Fechada",GIGAVOLT_HAVOC="Apagão Nacional",SHATTERED_PSYCHE="Mente em Pedaços",SUBZERO_SLAMMER="Geada Negra",DEVASTATING_DRAKE="Dragão Arrasador",BLACK_HOLE_ECLIPSE="Eclipse Total",TWINKLE_TACKLE="Encanto da Iara",CATASTROPIKA="Catastropika",STOKED_SPARKSURFER="Surfe Elétrico",EXTREME_EVOBOOST="Evolução Extrema",PULVERIZING_PANCAKE="Barrigada Suprema",GENESIS_SUPERNOVA="Supernova Gênese",SINISTER_ARROW_RAID="Chuva de Flechas",MALICIOUS_MOONSAULT="Mortal Malvado",OCEANIC_OPERETTA="Ópera do Mar",SPLINTERED_STORMSHARDS="Estilhaços da Serra",LETS_SNUGGLE_FOREVER="Abraço Eterno",CLANGOROUS_SOULBLAZE="Alma Retumbante",SEARING_SUNRAZE_SMASH="Impacto do Sol",MENACING_MOONRAZE_MAELSTROM="Turbilhão da Lua",SOUL_STEALING_7_STAR_STRIKE="Golpe Sete Estrelas",GUARDIAN_OF_ALOLA="Guardião de Alola",LIGHT_THAT_BURNS_THE_SKY="Luz que Queima o Céu")
M['10000000_VOLT_THUNDERBOLT']="Trovão de 10.000.000 V"
T=dict(NORMALIUM="Normal",FIRIUM="Fogo",WATERIUM="Água",ELECTRIUM="Elétrico",GRASSIUM="Planta",ICIUM="Gelo",FIGHTINIUM="Lutador",POISONIUM="Veneno",GROUNDIUM="Terra",FLYINIUM="Voador",PSYCHIUM="Psíquico",BUGINIUM="Inseto",ROCKIUM="Pedra",GHOSTIUM="Fantasma",DRAGONIUM="Dragão",DARKINIUM="Sombrio",STEELIUM="Aço",FAIRIUM="Fada")
f=G+'src/data/moves_info.h'; t=open(f,encoding='utf8').read()
for k,n in M.items():
    t,q=re.subn(r'(\[MOVE_'+k+r'\]\s*=\s*\{\s*\.name = COMPOUND_STRING\()[^)]*\)',lambda m:m[1]+f'"{n}")',t,count=1); assert q,k
open(f,'w',encoding='utf8').write(t)
f=G+'src/data/items.h'; t=open(f,encoding='utf8').read()
for k,n in T.items():
    t,q=re.subn(r'(\[ITEM_'+k+r'_Z\]\s*=\s*\{\s*\.name = ITEM_NAME\()"[^"]*"(\),\s*\.pluralName = ITEM_PLURAL_NAME\()"[^"]*"',lambda m:f'{m[1]}"Cristal Z {n}"{m[2]}"Cristais Z {n}"',t); assert q,k
open(f,'w',encoding='utf8').write(t); print(len(M),len(T))
