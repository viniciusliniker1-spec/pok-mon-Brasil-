# bonecos.py [pasta]: liga os bonecos novos ao jogo (paletas, Craudin, Lucrecia, El Tanque, Tição, retrato do rival, professor)
import re,json,os,sys
import npcs
from PIL import Image
R=npcs.R; O=R+'src/data/object_events/'; rd=lambda f:open(R+f,encoding='utf8').read()
def wr(f,t): open(R+f,'w',encoding='utf8').write(t)
NOVOS={'craudin':('Craudin','CRAUDIN'),'lucrecia':('Lucrecia','LUCRECIA'),'el_tanque':('ElTanque','EL_TANQUE'),'ticao':('Ticao','TICAO')}
g=rd('src/data/object_events/object_event_graphics.h'); t=rd('src/data/object_events/object_event_pic_tables.h'); i=rd('src/data/object_events/object_event_graphics_info.h'); p=rd('src/data/object_events/object_event_graphics_info_pointers.h'); e=rd('include/constants/event_objects.h')
molde=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Boy1 = \{.*?\n\};\n',i,re.S)[0]
for f,(n,c) in NOVOS.items():
    if f'gObjectEventPic_{n}[]' in g: continue
    a='const u32 gObjectEventPic_Boy1[]'; l=next(x for x in g.split('\n') if x.startswith(a)); g=g.replace(l,l+'\n'+l.replace('Boy1',n).replace('boy_1',f),1)
    b=re.search(r'static const struct SpriteFrameImage sPicTable_Boy1\[\] = \{.*?\n\};\n',t,re.S)[0]; t=t.replace(b,b+'\n'+b.replace('Boy1',n),1)
    i=i.replace(molde,molde+'\n'+molde.replace('Boy1',n),1)
    p=p.replace('extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Boy1;',f'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Boy1;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{n};',1)
    l=next(x for x in p.split('\n') if '[OBJ_EVENT_GFX_BOY_1]' in x); p=p.replace(l,l+f'\n    [OBJ_EVENT_GFX_{c}] = &gObjectEventGraphicsInfo_{n},',1)
    e=e.replace('    NUM_OBJ_EVENT_GFX,',f'    OBJ_EVENT_GFX_{c},\n    NUM_OBJ_EVENT_GFX,',1)
# cada boneco usa a paleta com que foi pintado
n=0
for f,v in npcs.N.items():
    for pic in re.findall(r'(gObjectEventPic_\w+)\[\] = INCGFX_U32\("graphics/object_events/pics/people/'+re.escape(f)+r'\.png"',g):
        for tab in re.findall(r'(sPicTable_\w+)\[\] = \{[^}]*?\b'+pic+r'\b[^}]*\}',t):
            def r(m):
                global n
                b=m[0]
                if not re.search(r'\.images = '+tab+r',',b): return b
                n+=1; k=v[0]
                b=re.sub(r'OBJ_EVENT_PAL_TAG_NPC_\d_REFLECTION',f'OBJ_EVENT_PAL_TAG_NPC_{k}_REFLECTION',b); b=re.sub(r'\.paletteTag = OBJ_EVENT_PAL_TAG_\w+',f'.paletteTag = OBJ_EVENT_PAL_TAG_NPC_{k}',b); return re.sub(r'\.paletteSlot = PALSLOT_NPC_\d',f'.paletteSlot = PALSLOT_NPC_{k}',b)
            i=re.sub(r'const struct ObjectEventGraphicsInfo \w+ = \{.*?\n\};',r,i,flags=re.S)
wr('src/data/object_events/object_event_graphics.h',g); wr('src/data/object_events/object_event_pic_tables.h',t); wr('src/data/object_events/object_event_graphics_info.h',i); wr('src/data/object_events/object_event_graphics_info_pointers.h',p); wr('include/constants/event_objects.h',e)
# rival
s=rd('data/scripts/rival_graphics.inc').split('\n')
for k,l in enumerate(s):
    if 'VAR_OBJ_GFX_ID_3, OBJ_EVENT_GFX_RIVAL' in l or ('VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL' in l and k<14): s[k]=re.sub(r'OBJ_EVENT_GFX_RIVAL\w+','OBJ_EVENT_GFX_CRAUDIN',l)
wr('data/scripts/rival_graphics.inc','\n'.join(s))
def mapa(m,cond,gfx):
    f=f'data/maps/{m}/map.json'; d=json.loads(rd(f)); k=0
    for o in d.get('object_events',[]):
        if cond(o): o['graphics_id']=gfx; k+=1
    if k: wr(f,json.dumps(d,indent=2,ensure_ascii=False)+'\n')
    else: print('nada em',m)
for m in ('LittlerootTown_BrendansHouse_1F','LittlerootTown_BrendansHouse_2F','LittlerootTown_MaysHouse_1F','LittlerootTown_MaysHouse_2F'): mapa(m,lambda o:'GFX_RIVAL' in o['graphics_id'] or 'CRAUDIN' in o['graphics_id'],'OBJ_EVENT_GFX_CRAUDIN')
for m,s,c in (('Route119_WeatherInstitute_2F','Shelly','LUCRECIA'),('SeafloorCavern_Room3','Shelly','LUCRECIA'),('AquaHideout_B2F','_Matt','EL_TANQUE'),('MtChimney','Tabitha','TICAO'),('MagmaHideout_4F','Tabitha','TICAO'),('MossdeepCity_SpaceCenter_2F','Tabitha','TICAO')): mapa(m,lambda o:s in o['script'],'OBJ_EVENT_GFX_'+c)
x=rd('src/data/trainers.party'); x=re.sub(r'(Name: Craudin\nClass: [^\n]*\nPic: )(Brendan|May)\n(Gender: )\w+',r'\1RS Brendan\n\3Male',x); wr('src/data/trainers.party',x); print('rival com retrato próprio:',len(re.findall(r'Name: Craudin\nClass: [^\n]*\nPic: RS Brendan',x)))
pr=npcs.AQ+'treino/professor.png'
if os.path.exists(pr): Image.open(pr).save(R+'graphics/birch_speech/birch.png',bits=4)
print('paletas ligadas:',n)
