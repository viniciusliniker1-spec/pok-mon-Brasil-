import re,textwrap
p='/home/user/pokemon-brasil/src/data/moves_info.h'; t=open(p).read(); n=0
for l in open('trp/mv.txt'):
    k,x=l.rstrip().split(' ',1); ls=textwrap.wrap(x,27)
    if len(ls)>2: print('longo',k,ls)
    i=t.index('[MOVE_'+k+']'); s='\n'.join('            "'+y+('\\n"' if j<len(ls)-1 else '"') for j,y in enumerate(ls))
    m=re.compile(r'\.description = COMPOUND_STRING\((?:\s*"[^"]*")+\)').search(t,i)
    if m.start()-i>900: print('longe',k); continue
    t=t[:m.start()]+'.description = COMPOUND_STRING(\n'+s+')'+t[m.end():]; n+=1
open(p,'w').write(t); print(n)
L='FlowerShop:FLORICULTURA|PetalburgWoods:MATA DE OURO VELHO|MrBrineysCottage:CASA DO ESTRELA|AbandonedShip:NAVIO ABANDONADO|SeashoreHouse:CASA DE PRAIA|SlateportBeach:PRAIA DE PORTO MARÉ|CyclingRoad:CICLOVIA|NewMauville:|TrickHouse:CASA DOS TRUQUES|OldLadysRestShop:DESCANSO DA VOVÓ|Desert:DESERTO|WinstrateFamily:FAMÍLIA VITÓRIA|CableCar:BONDINHO|GlassWorkshop:OFICINA DE VIDRO|WeatherInstitute:INSTITUTO DO CLIMA|MeteorFalls:|TunnelersRestHouse:CASA DO ESCAVADOR|RusturfTunnel:|PokemonDayCare:CRECHE POKéMON|SafariZoneEntrance:ENTRADA DO SAFÁRI|MtPyre:|ShoalCave:|SeafloorCavern:|GraniteCave:|OceanCurrent:CORRENTEZA|LanettesHouse:CASA DA JANETE|FieryPath:|JaggedPass:|BerryMastersHouse:CASA DAS FRUTAS|IslandCave:|DesertRuins:|ScorchedSlab:|AncientTomb:|SealedChamber:CÂMARA SELADA|FossilManiacsHouse:CASA DOS FÓSSEIS|HuntersHouse:CASA DO CAÇADOR|SkyPillar:|MirageTower:|AlteringCave:|DesertUnderpass:|TrainerHill:'
import json
R={re.sub('[^A-Z]','',s['id'][7:]):s['name'] for s in json.load(open('/home/user/pokemon-brasil/src/data/region_map/region_map_sections.json'))['map_sections'] if 'name' in s}
p='/home/user/pokemon-brasil/src/landmark.c'; t=open(p).read()
for a in L.split('|'):
    k,v=a.split(':'); k2=k.upper()
    if not v or k=='PetalburgWoods':
        v=R.get(k2,'')
        if not v: print('sem nome',k); continue
    t=re.sub(r'(Landmark_'+k+r' = \{COMPOUND_STRING\()"[^"]*"',lambda m:m[1]+'"'+v+'"',t)
open(p,'w').write(t)
