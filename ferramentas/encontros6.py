# encontros6.py: espalha os 37 finais. Troca primeiro espécies repetidas do mapa; se não houver, uma que more em 5 ou mais mapas (nada some do jogo)
import json,collections
p='/home/user/pokemon-brasil/src/data/wild_encounters.json'; d=json.load(open(p)); H=[e for e in d['wild_encounter_groups'][0]['encounters'] if not e['base_label'].endswith(('_FireRed','_LeafGreen'))]; E={e['base_label'][1:]:e for e in H}
TB=('land_mons','water_mons','fishing_mons','rock_smash_mons')
def mapas(sp): return {e['base_label'] for e in H for t in TB if t in e for x in e[t]['mons'] if x['species']=='SPECIES_'+sp}
antes={x['species'] for e in H for t in TB if t in e for x in e[t]['mons']}; NOVOS=set(); sai=[]
def bota(sp,tab,ms,ini=4):
    NOVOS.add(sp)
    for m in ms.split():
        L=E[m][tab]['mons']; S=[x['species'][8:] for x in L]
        if sp in S: continue
        c=collections.Counter(S); r=[i for i in range(ini,len(L)) if c[S[i]]>1]
        if not r:
            r=[i for i in range(ini,len(L)) if S[i] not in NOVOS and len(mapas(S[i]))>=5]; r=sorted(r,key=lambda i:-len(mapas(S[i])))
        if not r: sai.append((sp,m)); continue
        L[r[0]]['species']='SPECIES_'+sp
l,w,f=TB[:3]; PY=' '.join(f'MtPyre_{i}F' for i in(1,2,3)); PZ=' '.join(f'MtPyre_{i}F' for i in(4,5,6)); MT=' '.join(f'MirageTower_{i}F' for i in(1,2,3,4))
bota('CARAMELIM',l,'Route101 Route103 Route110'); bota('CARAMELORD',l,'Route121 Route123')
bota('GATONET',l,'NewMauville_Entrance NewMauville_Inside Route118'); bota('BOLETREVAS',l,PY); bota('ORELHUDO',l,'NewMauville_Inside Route110'); bota('FUSCARAVELHO',l,'Route117 JaggedPass')
bota('MANDACABRA',l,'Route111 '+MT); bota('CALANGACO',l,'Route111 DesertUnderpass'); bota('SANFOLAGARTA',l,'Route102 Route104 Route116'); bota('FORROBLETA',l,'Route113 Route115')
bota('FOGUEIRIM',l,'Route113 FieryPath MagmaHideout_1F MagmaHideout_2F_1R MagmaHideout_4F'); bota('PIPACEROL',l,'Route114 Route118')
bota('PIRARUBI',f,'Route119 Route120 Route123',7); bota('VITOREGIA',f,'Route114 Route117 Route120 PetalburgCity',3); bota('GUARANOLHO',l,'Route119 Route120'); bota('TACACAO',f,'SlateportCity Route109 Route118 LilycoveCity',4)
bota('MARAJOAR',l,'Route120 SafariZone_Southwest'); bota('QUEROQUENTE',l,'Route114 Route115'); bota('VINHEDOR',l,'Route115 SafariZone_South'); bota('CORPISSECO',l,PZ+' MtPyre_Exterior'); bota('CAIPORCO',l,'SafariZone_North Route119')
bota('MATINTUBA',l,'MtPyre_Exterior MtPyre_Summit Route121'); bota('UIRAPURO',l,'SafariZone_Northwest Route120',8); bota('FREVOLIM',l,'Route116 Route115',8); bota('CANDANGOLEM',l,'VictoryRoad_1F VictoryRoad_B1F MeteorFalls_StevensCave')
bota('PEQUIZOURO',l,'Route112 JaggedPass Route117'); bota('SUCURIACO',f,'Route119 Route120 MeteorFalls_B1F_1R',6); bota('CARRANCUDO',l,'Route118 Route123'); bota('TRIOELTRO',l,'VictoryRoad_1F ',5); bota('TRIOELTRO',l,'NewMauville_Inside',8)
bota('CORDELIRIO',l,'Route116 '+MT); bota('POROROCACO',w,'Route122 Route129 Route130 EverGrandeCity',2); bota('POROROCACO',f,'Route121 Route122',7)
dep={x['species'] for e in H for t in TB if t in e for x in e[t]['mons']}; print('sumiram:',antes-dep,'sem vaga:',sai,'novos:',len({x for x in dep-antes}))
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
