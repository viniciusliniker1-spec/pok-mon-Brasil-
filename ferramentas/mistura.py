# mistura.py: originais e brasileiros juntos nos encontros e nos times; lendários originais no pós-jogo; chefes com mega
import json,re,subprocess,zlib,collections
R='/home/user/pokemon-brasil/'
rd=lambda f:open(R+f,encoding='utf8').read()
def wr(f,t): open(R+f,'w',encoding='utf8').write(t)
old=lambda f:subprocess.run(['git','show','09791b20:'+f],cwd=R,capture_output=True,text=True).stdout
prev=lambda f:subprocess.run(['git','show','b403c11f:'+f],cwd=R,capture_output=True,text=True).stdout
BL=[(k,x) for f in('','2','3') for k,x in re.findall(r'\[SPECIES_(\w+)\]\s*=\s*\{(.*?)\n\},',rd(f'src/data/pokemon/species_info/brasil{f}.h'),re.S)]
BR={k for k,_ in BL}; NOME={re.search(r'speciesName = _\("([^"]+)',x)[1]:k for k,x in BL}
norm=lambda s:re.sub(r'[^A-Z0-9]','',s.upper())
# ---- encontros: tabela original, com os brasileiros entrando nas vagas repetidas
def enc():
    f='src/data/wild_encounters.json'; o=json.loads(old(f)); n=json.loads(prev(f)); KT=lambda e:e['base_label'].endswith(('FireRed','LeafGreen')); O=[e for e in o['wild_encounter_groups'][0]['encounters'] if not KT(e)]; Nn={e['base_label']:e for e in n['wild_encounter_groups'][0]['encounters']}
    base=collections.Counter(m['species'] for e in O for v in e.values() if isinstance(v,dict) for m in v['mons'])
    rate=dict(land_mons=[20,20,10,10,10,10,5,5,4,4,1,1],water_mons=[60,30,5,4,1],rock_smash_mons=[60,30,5,4,1],fishing_mons=[70,30,60,20,20,40,40,15,4,1])
    out=collections.Counter(); falta=set()
    for e in O:
        h=Nn[e['base_label']]
        for k,v in e.items():
            if not isinstance(v,dict): continue
            a=v['mons']; b=h[k]['mons']; want=[s for s in dict.fromkeys(m['species'] for m in b) if s[8:] in BR]
            if not want: continue
            cnt=collections.Counter(m['species'] for m in a); r=rate[k]; tot=0; wi=0; org=[dict(m) for m in a]
            T=sum(r[:len(a)]); lim=T*.42; ok=lambda i:a[i]['species'][8:] not in BR and base[a[i]['species']]>1
            while tot<lim or wi<len(want):
                c=[i for i in range(len(a)) if ok(i) and (tot+r[i]<=lim*1.25 or tot==0 or wi<len(want))]
                if not c: falta|=set(want[wi:]); break
                i=max(c,key=lambda i:(cnt[a[i]['species']]>1,r[i] if tot<lim else -r[i])); cnt[a[i]['species']]-=1; base[a[i]['species']]-=1; a[i]['species']=want[wi%len(want)]; wi+=1; tot+=r[i]
    # iniciais clássicos, raros
    for lab,sp in (('gPetalburgWoods','TREECKO'),('gRoute112','TORCHIC'),('gRoute117','MUDKIP')):
        e=next(x for x in O if x['base_label']==lab); a=e['land_mons']['mons']; c=collections.Counter(m['species'] for m in a); 
        i=next((i for i in (11,10,9,8,7,6) if a[i]['species'][8:] not in BR and base[a[i]['species']]>1),11); a[i]['species']='SPECIES_'+sp
    pre={}
    for k,x in BL:
        for l,z in re.findall(r'EVO_LEVEL, (\d+), SPECIES_(\w+)',x): pre[z]=(int(l),k)
    for e in O:
        for v in e.values():
            if isinstance(v,dict):
                for m in v['mons']:
                    while m['species'][8:] in pre and m['max_level']<pre[m['species'][8:]][0]-3: m['species']='SPECIES_'+pre[m['species'][8:]][1]
    s={m['species'] for e in O for v in e.values() if isinstance(v,dict) for m in v['mons']}; b0={m['species'] for e in json.loads(old(f))['wild_encounter_groups'][0]['encounters'] if not KT(e) for v in e.values() if isinstance(v,dict) for m in v['mons']}; n0={m['species'] for e in Nn.values() if not KT(e) for v in e.values() if isinstance(v,dict) for m in v['mons'] if m['species'][8:] in BR}
    print('encontros: originais que faltam',sorted(b0-s),'| brasileiros que faltam',sorted(n0-s))
    p=q=0
    for e in O:
        for k,v in e.items():
            if isinstance(v,dict):
                for m,x in zip(v['mons'],rate[k]): p+=x; q+=x*(m['species'][8:] in BR)
    print('peso dos brasileiros no mato: %d%%'%(100*q/p)); o['wild_encounter_groups'][1:]=n['wild_encounter_groups'][1:]; wr(f,json.dumps(o,indent=2,ensure_ascii=False)+'\n')
# ---- treinadores
CH='ROXANNE BRAWLY WATTSON FLANNERY NORMAN WINONA TATE_AND_LIZA JUAN SIDNEY PHOEBE GLACIA DRAKE WALLACE STEVEN ARCHIE MAXIE'.split()
def tre():
    f='src/data/trainers.party'; t=rd(f); o=old(f)
    def blocos(t): p=re.split(r'(?m)^(?==== TRAINER_)',t); return p[0],p[1:]
    H,B=blocos(t); O={re.match(r'=== TRAINER_(\w+)',x)[1]:x for x in blocos(o)[1]}; out=[]; st=collections.Counter()
    mon=lambda b:[x for x in b.strip('\n').split('\n\n')]
    sp=lambda m:m.split('\n')[0].split('@')[0].split('(')[0].strip()
    eb=lambda m:sp(m) in NOME or norm(sp(m)) in BR
    for b in B:
        k=re.match(r'=== TRAINER_(\w+)',b)[1]; p=mon(b); q=mon(O.get(k,b)); hd,ms=p[0],p[1:]; os_=q[1:]
        chefe=any(k.startswith(c) for c in CH)
        if not chefe and ms and len(os_)==len(ms) and not any(eb(m) for m in os_):
            z=zlib.crc32(k.encode()); bri=[i for i,m in enumerate(ms) if eb(m)]
            ini=None
            if k.startswith(('BRENDAN','MAY')): ini=len(ms)-1   # o inicial do rival fica
            alvo=len(ms)//2 if len(ms)%2==0 else len(ms)//2+(z&1)
            ordem=sorted((i for i in bri if i!=ini),key=lambda i:zlib.crc32(f'{k}{i}'.encode()))
            for i in ordem[:max(0,len(bri)-alvo)]: ms[i]=os_[i]
        n=sum(eb(m) for m in ms); st['mons']+=len(ms); st['br']+=n; st['só br' if ms and n==len(ms) else 'misto' if n else 'só orig']+=1
        out.append('\n\n'.join([hd]+ms)+'\n\n')
    t=H+''.join(out)
    def pedra(k,esp,it):
        nonlocal t
        a=t.index(f'=== TRAINER_{k} ==='); e=t.find('\n=== ',a+5); b=t[a:e]; r=re.search(rf'(?m)^{esp}( @ [^\n]*)?$',b); assert r,(k,esp); b=b[:r.start()]+f'{esp} @ {it}'+b[r.end():]; t=t[:a]+b+t[e:]
    for x in (('SIDNEY','Absol','Absolite'),('PHOEBE','Boitacha','ITEM_BOITACHAITA'),('GLACIA','Glalie','Glalitite'),('DRAKE','Salamence','Salamencite'),('WALLACE','Bumbrasa','ITEM_BUMBRASAITA'),('STEVEN','Metagross','Metagrossite'),('WINONA_1','Altaria','Altarianite'),('ARCHIE','Sharpedo','Sharpedonite'),('MAXIE_MAGMA_HIDEOUT','Camerupt','Cameruptite')): pedra(*x)
    wr(f,t.rstrip('\n')+'\n'); print('treinadores',dict(st))
# ---- Groudon, Kyogre e Rayquaza originais depois da Liga
LEN=[('GROUDON','MagmaHideout_4F',16,20,'0x020','A terra racha e uma voz antiga\\nacorda!'),('KYOGRE','SeafloorCavern_Room9',17,38,'0x021','O mar inteiro parece respirar!'),('RAYQUAZA','SkyPillar_Top',14,4,'0x022','O céu se abre num clarão verde!')]
def lend():
    fl=rd('include/constants/flags.h'); ng=rd('data/scripts/new_game.inc'); hf=rd('data/maps/EverGrandeCity_HallOfFame/scripts.inc'); inc='@ lendários originais no pós-jogo (mistura.py)\n'
    for s,m,x,y,u,tx in LEN:
        F=f'FLAG_BR_HIDE_{s}'; fl=re.sub(rf'FLAG_UNUSED_{u} +',F+'  ',fl)
        f=f'data/maps/{m}/map.json'; d=json.loads(rd(f)); d['object_events']=[o for o in d['object_events'] if not o['script'].startswith('BR_EventScript_')]
        d['object_events'].append(dict(graphics_id=f'OBJ_EVENT_GFX_SPECIES({s})',x=x,y=y,elevation=3,movement_type='MOVEMENT_TYPE_FACE_DOWN',movement_range_x=0,movement_range_y=0,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script=f'BR_EventScript_{s}',flag=F)); wr(f,json.dumps(d,indent=2,ensure_ascii=False)+'\n')
        if F not in ng: i=ng.index('\tsetflag '); ng=ng[:i]+f'\tsetflag {F}\n'+ng[i:]
        if F not in hf: hf=hf.replace('\tspecial GameClear',f'\tclearflag {F}\n\tspecial GameClear')
        inc+=f'''BR_EventScript_{s}::
	lockall
	msgbox BR_Text_{s}, MSGBOX_DEFAULT
	closemessage
	waitse
	playmoncry SPECIES_{s}, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_{s}, 70
	special BattleSetup_StartLegendaryBattle
	waitstate
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_EventScript_{s}_Some
	releaseall
	end

BR_EventScript_{s}_Some::
	setflag {F}
	removeobject VAR_LAST_TALKED
	releaseall
	end

BR_Text_{s}:
	.string "{tx}$"

'''
    wr('include/constants/flags.h',fl); wr('data/scripts/new_game.inc',ng); wr('data/maps/EverGrandeCity_HallOfFame/scripts.inc',hf); wr('data/scripts/brasil_lendarios.inc',inc)
    t=rd('data/event_scripts.s'); a='\t.include "data/scripts/wild_encounter.inc"\n'
    if 'brasil_lendarios' not in t: assert a in t; wr('data/event_scripts.s',t.replace(a,a+'\t.include "data/scripts/brasil_lendarios.inc"\n'))
if __name__=='__main__': enc(); tre(); lend()
