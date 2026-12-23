import json,re
G='/home/user/pokemon-brasil/'; J=lambda p:json.load(open(G+p))
def W(p,d): open(G+p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
import os
def ob(g,x,y,mv,scr,t='TRAINER_TYPE_NONE',s='0',flag='0'): return {"graphics_id":"OBJ_EVENT_GFX_"+g,"x":x,"y":y,"elevation":3,"movement_type":"MOVEMENT_TYPE_"+mv,"movement_range_x":1,"movement_range_y":1,"trainer_type":t,"trainer_sight_or_berry_tree_id":s,"script":scr,"flag":flag}
o=J('data/maps/OldaleTown/map.json')
if not any(c['map']=='MAP_SERTAO' for c in o['connections']): o['connections'].append({"map":"MAP_SERTAO","offset":0,"direction":"right"})
W('data/maps/OldaleTown/map.json',o)
N='TRAINER_TYPE_NORMAL'
m={"id":"MAP_SERTAO","name":"Sertao","layout":"LAYOUT_SERTAO","music":"MUS_DESERT","region":"REGION_HOENN","region_map_section":"MAPSEC_SERTAO","requires_flash":False,"weather":"WEATHER_SUNNY","map_type":"MAP_TYPE_ROUTE","allow_cycling":True,"allow_escaping":False,"allow_running":True,"show_map_name":True,"battle_scene":"MAP_BATTLE_SCENE_NORMAL",
"connections":[{"map":"MAP_OLDALE_TOWN","offset":0,"direction":"left"}],
"object_events":[ob('HIKER',12,10,'FACE_DOWN','Sertao_EventScript_Severino',N,'3'),ob('LASS',20,11,'FACE_LEFT','Sertao_EventScript_Rosinha',N,'3'),ob('MANIAC',26,10,'FACE_LEFT','Sertao_EventScript_Fossilino',N,'3'),
 ob('OLD_MAN',18,9,'LOOK_AROUND','Sertao_EventScript_Vaqueiro'),ob('LITTLE_BOY',28,8,'FACE_UP','Sertao_EventScript_Menino'),
 ob('ITEM_BALL',31,14,'LOOK_AROUND','Common_EventScript_FindItem',s='ITEM_FIRE_STONE',flag='FLAG_ITEM_SERTAO_FIRE_STONE'),ob('ITEM_BALL',7,3,'LOOK_AROUND','Common_EventScript_FindItem',s='ITEM_ORAN_BERRY',flag='FLAG_ITEM_SERTAO_ORAN')],
"warp_events":[{"x":15,"y":7,"elevation":0,"dest_map":"MAP_SERTAO_CASA_DO_CORDEL","dest_warp_id":"0"}],"coord_events":[],
"bg_events":[{"type":"sign","x":17,"y":8,"elevation":0,"player_facing_dir":"BG_EVENT_PLAYER_FACING_ANY","script":"Sertao_EventScript_Placa"}]}
m['object_events'][5]['trainer_sight_or_berry_tree_id']='ITEM_SUPER_POTION'
for p in('Sertao','Sertao_CasaDoCordel'): os.makedirs(G+'data/maps/'+p,exist_ok=True)
W('data/maps/Sertao/map.json',m)
h=J('data/maps/OldaleTown_House1/map.json'); h.update(id='MAP_SERTAO_CASA_DO_CORDEL',name='Sertao_CasaDoCordel',music='MUS_DESERT',region_map_section='MAPSEC_SERTAO')
h['object_events']=[ob('EXPERT_M',6,4,'FACE_DOWN','Sertao_CasaDoCordel_EventScript_Cordelista')]
for w in h['warp_events']: w['dest_map']='MAP_SERTAO'
W('data/maps/Sertao_CasaDoCordel/map.json',h)
g=J('data/maps/map_groups.json')
for n in('Sertao','Sertao_CasaDoCordel'):
    if n not in g['gMapGroup_TownsAndRoutes']: g['gMapGroup_TownsAndRoutes'].append(n)
W('data/maps/map_groups.json',g)
r=J('src/data/region_map/region_map_sections.json'); k='map_sections'
if not any(s['id']=='MAPSEC_SERTAO' for s in r[k]): r[k].append({"id":"MAPSEC_SERTAO","name":"SERTÃO","x":5,"y":9,"width":1,"height":1})
W('src/data/region_map/region_map_sections.json',r)
def sub(p,a,b):
    t=open(G+p).read()
    if b in t: return
    assert a in t,(p,a); open(G+p,'w').write(t.replace(a,b))
sub('src/map_name_popup.c','    [MAPSEC_TRAINER_HILL - KANTO_MAPSEC_COUNT] = MAPPOPUP_THEME_MARBLE,\n','    [MAPSEC_TRAINER_HILL - KANTO_MAPSEC_COUNT] = MAPPOPUP_THEME_MARBLE,\n    [MAPSEC_SERTAO - KANTO_MAPSEC_COUNT] = MAPPOPUP_THEME_WOOD,\n')
sub('src/map_name_popup.c','    [MAPSEC_TRAINER_HILL - KANTO_MAPSEC_COUNT] = MAPPOPUP_THEME_BW_DEFAULT,\n','    [MAPSEC_TRAINER_HILL - KANTO_MAPSEC_COUNT] = MAPPOPUP_THEME_BW_DEFAULT,\n    [MAPSEC_SERTAO - KANTO_MAPSEC_COUNT] = MAPPOPUP_THEME_BW_DEFAULT,\n')
sub('include/constants/opponents.h','854\n','854\n#define TRAINER_SEVERINO                    855\n#define TRAINER_ROSINHA                     856\n#define TRAINER_FOSSILINO                   857\n') if 'TRAINER_SEVERINO' not in open(G+'include/constants/opponents.h').read() else 0
t=open(G+'include/constants/opponents.h').read(); open(G+'include/constants/opponents.h','w').write(re.sub(r'(TRAINERS_COUNT_EMERALD +)855\b',r'\g<1>858',t))
t=open(G+'include/constants/flags.h').read()
for n,f in(('272','FLAG_RECEBEU_CORDEL'),('273','FLAG_ITEM_SERTAO_FIRE_STONE'),('274','FLAG_ITEM_SERTAO_ORAN')):
    f=f.replace('FIRE_STONE','POTION'); t=t.replace('FLAG_UNUSED_0x'+n+' ',f+' ')
open(G+'include/constants/flags.h','w').write(t)
p=G+'data/maps/Sertao/map.json'; t=open(p).read().replace('SERTAO_FIRE_STONE','SERTAO_POTION'); open(p,'w').write(t)
T=open(G+'src/data/trainers.party').read()
def tr(id,n,c,gen,mus,ps): return f'\n=== {id} ===\nName: {n}\nClass: {c}\nPic: {c}\nGender: {gen}\nMusic: {mus}\nDouble Battle: No\nAI: Basic Trainer\n'+''.join(f'\n{a}\nLevel: {l}\nIVs: 0 HP / 0 Atk / 0 Def / 0 SpA / 0 SpD / 0 Spe\n' for a,l in ps)
if 'TRAINER_SEVERINO' not in T:
    T=T.rstrip('\n')+'\n'+tr('TRAINER_SEVERINO','Severino','Hiker','Male','Hiker',[('Sousinho',6)])+tr('TRAINER_ROSINHA','Rosinha','Lass','Female','Girl',[('Pombicho',5),('Sousinho',6)])+tr('TRAINER_FOSSILINO','Fossilino','Ruin Maniac','Male','Hiker',[('Pintuvara',7)])
    open(G+'src/data/trainers.party','w').write(T)
e=J('src/data/wild_encounters.json')
for grp in e['wild_encounter_groups']:
    en=grp['encounters']
    b=[x for x in en if x.get('map')=='MAP_ROUTE102']
    if b and not any(x.get('map')=='MAP_SERTAO' for x in en):
        import copy; c=copy.deepcopy(b[0]); c['map']='MAP_SERTAO'; c['base_label']='gSertao'
        sp='SOUSINHO POMBICHO SOUSINHO POMBICHO SOUSINHO ESTANCHAMA CATASSAL GINGABAU PINTUVARA BUMBRASA PINTUVARA GUERRESPELHO'.split()
        for q,(s,l) in enumerate(zip(sp,(4,4,5,5,6,5,5,6,6,6,7,7))): c['land_mons']['mons'][q]={"min_level":l,"max_level":l,"species":'SPECIES_'+s}
        en.insert(en.index(b[0])+1,c); print([x['base_label'] for x in b])
W('src/data/wild_encounters.json',e)
def bat(n,a,b,c): return f'''Sertao_EventScript_{n}::
	trainerbattle_single TRAINER_{n.upper()}, Sertao_Text_{n}Intro, Sertao_Text_{n}Derrota
	msgbox Sertao_Text_{n}Depois, MSGBOX_AUTOCLOSE
	end

'''
tx=lambda n,s: f'{n}:\n'+''.join(f'\t.string "{l}"\n' for l in re.findall(r'.*?(?:\\n|\\l|\\p|\$)',s))+'\n'
B={'Severino':(r'Severino: Tá vendo esse gibão de\ncouro? Aguenta espinho e pancada!$',r'Severino: Mas não aguentou você!$',r'Severino: No Sertão tudo parece seco,\nmas basta uma chuva e floresce.$'),
'Rosinha':(r'Rosinha: Fui buscar água no açude e\nachei foi uma batalha!$',r'Rosinha: Oxente! Que força!$',r'Rosinha: Os Sousinho gostam de lama.\nPor isso vivem perto do açude.$'),
'Fossilino':(r'Fossilino: Procuro pegadas e pinturas\nantigas. E encontrei um rival!$',r'Fossilino: Virei peça de museu…$',r'Fossilino: Pintuvara é raro. Os bichos\npintados nele contam histórias de\lmilhares de anos.$')}
s='Sertao_MapScripts::\n\t.byte 0\n\n'+''.join(bat(n,*B[n]) for n in B)+'''Sertao_EventScript_Vaqueiro::
	msgbox Sertao_Text_Vaqueiro, MSGBOX_NPC
	end

Sertao_EventScript_Menino::
	msgbox Sertao_Text_Menino, MSGBOX_NPC
	end

Sertao_EventScript_Placa::
	msgbox Sertao_Text_Placa, MSGBOX_SIGN
	end

'''+''.join(tx(f'Sertao_Text_{n}{k}',v) for n in B for k,v in zip(('Intro','Derrota','Depois'),B[n]))
s+=tx('Sertao_Text_Vaqueiro',r'Vaqueiro: Eita, visita! Entre na casa\ndo Mestre Raimundo.\pEle faz cordel de tudo o que acontece\nem Pindorama.$')
s+=tx('Sertao_Text_Menino',r'O açude encheu! Fazia três anos que\neu não via tanta água.\pMinha avó disse que foi um rio que\npassou voando.$')
s+=tx('Sertao_Text_Placa',r'SERTÃO\n“Quem bebe desta água, volta.”$')
open(G+'data/maps/Sertao/scripts.inc','w').write(s)
s='''Sertao_CasaDoCordel_MapScripts::
	.byte 0

Sertao_CasaDoCordel_EventScript_Cordelista::
	lock
	faceplayer
	goto_if_set FLAG_RECEBEU_CORDEL, Sertao_CasaDoCordel_EventScript_JaRecebeu
	msgbox Sertao_CasaDoCordel_Text_Cordel, MSGBOX_DEFAULT
	giveitem ITEM_SOFT_SAND
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEBEU_CORDEL
	msgbox Sertao_CasaDoCordel_Text_Presente, MSGBOX_DEFAULT
	release
	end

Sertao_CasaDoCordel_EventScript_JaRecebeu::
	msgbox Sertao_CasaDoCordel_Text_Depois, MSGBOX_DEFAULT
	release
	end

'''
s+=tx('Sertao_CasaDoCordel_Text_Cordel',r'Mestre Raimundo: Puxe um banco!\nEsse cordel é novinho:\p“No céu corre um rio inteiro\nque ninguém sabe nadar.\p“Sai da mata, cruza a serra,\nvem no Sertão desaguar.\p“Se prenderem essa serpente\npara a água alguém comprar,\p“nem o mandacaru valente\nvai ter força de aguentar.”\pBonito e triste, não é? Tome, leve um\npunhado deste chão com você.$')
s+=tx('Sertao_CasaDoCordel_Text_Presente',r'Mestre Raimundo: Essa areia dá força\naos golpes do tipo Terra.$')
s+=tx('Sertao_CasaDoCordel_Text_Depois',r'Mestre Raimundo: Vá viver sua\nhistória. Depois volte aqui, que eu\lfaço um cordel com ela!$')
open(G+'data/maps/Sertao_CasaDoCordel/scripts.inc','w').write(s)
sub('data/event_scripts.s','\t.include "data/maps/OldaleTown/scripts.inc"\n','\t.include "data/maps/OldaleTown/scripts.inc"\n\t.include "data/maps/Sertao/scripts.inc"\n\t.include "data/maps/Sertao_CasaDoCordel/scripts.inc"\n')
sub('data/maps/OldaleTown/scripts.inc','	.string "Só falta par para a quadrilha!$"','	.string "Só falta par para a quadrilha!\\p"\n	.string "Os músicos vêm do Sertão. É logo\\n"\n	.string "ali, seguindo para o leste.$"')
