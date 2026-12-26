"""encontros_ds.py: espalha os Pokémon brasileiros pelos mapas de Pindorama, na mesma ideia do jogo de GBA. Nenhum nativo some do jogo."""
import json,os,glob,subprocess,sys
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; M=D+'res/field/maps/'
def base(m): return json.loads(subprocess.run(['git','-C',D,'show',f'fe02bc64:res/field/maps/{m}/encounters.json'],capture_output=True,text=True,check=True).stdout)
# mato: do mais comum ao mais raro -> vagas 0,4,5,6,8,3,2,10 (2 e 3 também mudam de dia/noite)
V=[0,4,5,6,8,1,10]
MATO='''route_201:pombicho caramelim acaito
lake_verity lake_verity_low_water:pombicho caramelim botinho
route_202:capivaro latexim guarazinho sanfolagarta
route_203:guarazinho pombicho caramelim coxinhoto acaito
route_204_south:latexim acaito sanfolagarta folhapo galocampo
route_204_north:folhapo pastelvento sanfolagarta latexim bondim
oreburgh_gate_1f oreburgh_gate_b1f:sousinho queijim bondim roraipo
oreburgh_mine_b1f oreburgh_mine_b2f:sousinho bondim queijim
ravaged_path:queijim roraipo sousinho
valley_windworks_outside:cupiluz bondim noion pipacerol
route_205_south:guampare coxinhoto cupiluz pastelvento
route_205_north:latexim folhapo cordelirio fuscaravelho
eterna_forest:latexim redengo folhapo cordelirio acaito
old_chateau old_chateau_back_east_room old_chateau_back_middle_east_room old_chateau_back_middle_room old_chateau_back_middle_west_room old_chateau_back_west_room old_chateau_corridor old_chateau_dining_area old_chateau_side_rooms:boletrevas coadorzao gatonet
route_206:catassal galocampo mandacabra calangaco
route_207:sousinho calangaco mandacabra
wayward_cave_1f wayward_cave_b1f:orelhudo sousinho pintuvara roraipo
route_208:guarazinho queroquente pequizouro redengo
mt_coronet_1f_north_room_1 mt_coronet_1f_south:varginix queijim gingabau pintuvara
route_209:assaltomon noion fuscaravelho gatonet marajoar
route_209_lost_tower_1f route_209_lost_tower_2f:boletrevas coadorzao
route_209_lost_tower_3f route_209_lost_tower_4f:corpisseco boletrevas coadorzao
route_209_lost_tower_5f:corpisseco boitacha matintuba
route_210_south:mandalouro queroquente gingabau vinhedor
route_210_north:mapingor uirapuro cordelirio vinhedor
route_211_west:gingabau varginix equadim
route_211_east:equadim guerrespelho gingabau mandalouro
route_212_north:bumbrasa redengo guaranolho caramelim
route_212_south:guampare sucuriaco tuiuvento folhapo
route_213:assaltomon tacacao coxinhoto berimico
route_214:panelaro estanchama fogueirim berimico
route_215:frevolim cupiluz berimico pipacerol guerrespelho
trophy_garden:vitoregia forrobleta uirapuro guaranolho
valor_lakefront:carrancudo cordelirio queroquente
great_marsh_1 great_marsh_2:capivaro tuiuvento marajoar
great_marsh_3 great_marsh_4:capivaro guampare vitoregia
great_marsh_5 great_marsh_6:sucuriaco tuiuvento guampare
fuego_ironworks_outside:panelaro fogueirim estanchama
route_218:assaltomon pichombo camarsal tacacao
route_221:pequizouro marajoar guaranolho pichombo
iron_island_1f iron_island_b1f_left_room iron_island_b1f_right_room:bondacu mandalouro roraipo
iron_island_b2f_left_room iron_island_b2f_right_room iron_island_b3f:guerrespelho bondacu orelhudo candangolem
route_216:bilrenda equadim
route_217 acuity_lakefront:bilrenda equadim francaleia
lake_acuity:bilrenda francaleia equadim
lake_valor:botolabia carrancudo redengo pichombo
mt_coronet_outside_north mt_coronet_outside_south:catassal equadim varginix
mt_coronet_1f_north_room_2 mt_coronet_b1f mt_coronet_1f_tunnel_room mt_coronet_2f mt_coronet_3f:pintuvara varginix roraipo queijorro
mt_coronet_4f_rooms_1_and_2 mt_coronet_4f_room_3 mt_coronet_5f mt_coronet_6f:varginix guerrespelho queijorro candangolem
route_222:trioeltro noion gatonet bondacu cupiluz
victory_road_1f victory_road_2f victory_road_b1f:candangolem trioeltro sousauro queijorro pintuvara
victory_road_1f_room_1 victory_road_1f_room_2 victory_road_1f_room_3:candangolem sousauro bondacu
sendoff_spring:mapingor corpisseco matintuba
turnback_cave_entrance turnback_cave_pillar_1_room_1 turnback_cave_pillar_1_room_2 turnback_cave_pillar_1_room_3 turnback_cave_pillar_1_room_4 turnback_cave_pillar_1_room_5 turnback_cave_pillar_1_room_6:pintuvara boletrevas
turnback_cave_giratina_room turnback_cave_pillar_room:boitacha corpisseco mapingor
route_224:seringor caiporco vitoregia tucacai uirapuro
route_225:gingabau berimico caramelord
route_226:pichombo tacacao caramelord
route_227 stark_mountain_outside:estanchama panelaro bumbrasa queroquente
stark_mountain_room_1 stark_mountain_room_2:estanchama panelaro coxinhao fogueirim
route_228:mandacabra calangaco sousauro cordelirio
route_229:forrobleta caiporco carrancudo cupiluz
route_230:seringor tucacai mapingor caiporco'''
AGUA={'rio':('capivaro guampare botolabia','botinho','vitoregia guampare botinho','pirarubi sucuriaco tuiuvento'),'mar':('jangadim botolabia pororocaco','botinho','camarsal guaiazul tacacao','francaleia jangadim pororocaco')}
SAL='tentacool wingull tentacruel pelipper shellos mantyke sealeo'.upper().split()
NIV={}
for f in glob.glob(D+'res/pokemon/*/data.json'):
    j=json.load(open(f))
    for e in j['evolutions']:
        if e[0]=='EVO_LEVEL': NIV[e[2]]=e[1]
def nat(js):
    r=set()
    for j in js.values():
        r|={x['species'] for k in('land_encounters',) for x in j[k]}
        for k in('day','night','swarms','radar'): r|=set(j[k])
        for k in('surf_encounters','old_rod_encounters','good_rod_encounters','super_rod_encounters'): r|={x['species'] for x in j[k]}
    return r
ms=[os.path.basename(os.path.dirname(f)) for f in glob.glob(M+'*/encounters.json')]; B={m:base(m) for m in ms}; J=json.loads(json.dumps(B)); feito=set(); av=[]
for l in MATO.split('\n'):
    a,b=l.split(':')
    for m in a.split():
        j=J[m]; feito.add(m); L=j['land_encounters']; assert L[0]['level'],m
        for v,s in zip(V,b.split()):
            s='SPECIES_'+s.upper(); n=NIV.get(s,0)
            if n>L[v]['level']: av.append((m,s,L[v]['level'],n))
            L[v]['species']=s
        # radar: raridade extra
        j['radar'][0]='SPECIES_'+b.split()[-1].upper()
for m,j in J.items():
    if not j['surf_rate'] and not j['old_rod_rate']: continue
    k='mar' if any(x['species'][8:] in SAL for x in j['surf_encounters']) else 'rio'; s,o,g,p=[['SPECIES_'+x.upper() for x in y.split()] for y in AGUA[k]]
    if any('UNOWN' in x['species'] for x in j['surf_encounters']): continue
    for v,x in zip((0,2,3),s):
        if j['surf_rate']: j['surf_encounters'][v]['species']=x
    if j['old_rod_rate']: j['old_rod_encounters'][1]['species']=o[0]
    for t,q in(('good_rod_encounters',g),('super_rod_encounters',p)):
        for v,x in zip((0,2,3),q):
            if j[t][v]['species']!='SPECIES_NONE': j[t][v]['species']=x
some=nat(B)-nat(J)-{'SPECIES_NONE'}
# nada some: cada nativo que saiu volta em uma vaga rara do primeiro mapa em que vivia
for s in sorted(some):
    ok=0
    for m in ms:
        for k in('land_encounters','surf_encounters','old_rod_encounters','good_rod_encounters','super_rod_encounters'):
            for i,x in enumerate(B[m][k]):
                if x['species']==s and not ok:
                    q=J[m][k]; livre=[v for v in(range(11,-1,-1) if len(q)==12 else (4,1,3)) if sum(y['species']==q[v]['species'] for y in q)>1 and q[v]['species'][8:] in {z[8:] for z in nat(B)}]
                    if livre: q[livre[0]]['species']=s; ok=1
J['eterna_forest']['land_encounters'][9]['species']='SPECIES_BUNEARY'; J['route_230']['surf_encounters'][1]['species']='SPECIES_SEALEO'
for m in ms:
    if any(x['species']=='SPECIES_CRAWDAUNT' for x in B[m]['super_rod_encounters']): J[m]['super_rod_encounters'][4]['species']='SPECIES_CRAWDAUNT'
print('somem',nat(B)-nat(J)-{'SPECIES_NONE'}); print('evoluído cedo',av)
for m in ms: json.dump(J[m],open(M+m+'/encounters.json','w'),indent=4); open(M+m+'/encounters.json','a').write('\n')
esp=open(D+'generated/species.txt').read().split(); BR=set(esp[esp.index('SPECIES_ARCEUS')+1:esp.index('SPECIES_EGG')]); achou=nat(J)&BR; print(len(achou),'brasileiros no mato/água; fora:',sorted(x[8:] for x in BR-achou)); print('mapas sem troca:',[m for m in ms if m not in feito and B[m]['land_rate']])
