# encontros5.py: espalha os Pokémon do lote 5, trocando só espécies repetidas do mesmo mapa (nenhuma nativa some)
import json,re,collections
p='/home/user/pokemon-brasil/src/data/wild_encounters.json'; d=json.load(open(p)); E={e['base_label'][1:]:e for e in d['wild_encounter_groups'][0]['encounters']}
sai=[]
def bota(sp,tab,mapas,ini=0,n=1):
    for m in mapas.split():
        L=E[m][tab]['mons']; S=[x['species'][8:] for x in L]
        if sp in S: continue
        f=0
        for i in range(ini,len(L)):
            if collections.Counter(S)[S[i]]>1: S[i]=sp; L[i]['species']='SPECIES_'+sp; f+=1
            if f==n: break
        if not f: sai.append((sp,m))
l,w,f='land_mons','water_mons','fishing_mons'
bota('COXINHOTO',l,'Route103 Route104 Route110'.replace(' Route110',''),5); bota('COXINHAO',l,'SafariZone_Northwest',5)
bota('PASTELVENTO',l,'Route104 Route115 NewMauville_Entrance'.replace(' NewMauville_Entrance',''),6); bota('PASTELVENTO',l,'Route113',5)
bota('QUEIJIM',l,'Route112 RusturfTunnel GraniteCave_1F MeteorFalls_1F_1R',4); bota('QUEIJORRO',l,'VictoryRoad_B1F VictoryRoad_B2F MeteorFalls_B1F_1R',4)
bota('COADORZAO',l,'MtPyre_1F MtPyre_2F MtPyre_3F MtPyre_4F MtPyre_5F MtPyre_6F MtPyre_Summit',4); bota('COADORZAO',l,'Route112',5)
bota('FOLHAPO',l,'Route102 Route119 SafariZone_North',5)
bota('BERIMICO',l,'Route118',5); bota('GALOCAMPO',l,'Route111 MirageTower_1F MirageTower_2F MirageTower_3F MirageTower_4F Route104',4)
bota('TUIUVENTO',l,'Route114',5); bota('TUIUVENTO',f,'Route117 Route120',5)
bota('FRANCALEIA',w,'Route125 Route126 Route127 Route124 Route131 Route132 Route133 Route134',0); bota('FRANCALEIA',f,'Route129 Route130 MossdeepCity',5)
bota('CAMARSAL',f,'Route105 Route106 Route107 Route108 Route109 Route115 Route118 DewfordTown SlateportCity LilycoveCity',1); bota('GUAIAZUL',f,'Route103 Route104 Route110 Route121 Route122 Route123 Route119 PacifidlogTown EverGrandeCity',1)
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n'); print('sem vaga:',sai)
