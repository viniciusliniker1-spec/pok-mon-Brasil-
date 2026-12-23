from concurrent.futures import ThreadPoolExecutor as X
from cen import roda,folha
t=lambda k,g:[f'{k}:5',f'0:{g}']
def a(n,party,nada,extra):
    roda(n,['0:400']+t(8,60)+t(1,200)+['shot:0']+extra,mapa='MAP_OLDALE_TOWN',x=9,y=14,party=party,nada=nada,flags=['FLAG_SYS_POKEDEX_GET','FLAG_SYS_POKEMON_GET'],lvl=40)
P=['SPECIES_LOBISERIO','SPECIES_TUIUVENTO','SPECIES_CAMARSAL']
sel=sum([t(16,25) for _ in range(60)],[])
with X(3) as e:
    r=[e.submit(a,'D1',P,0,sel+['shot:1']+t(1,250)+['shot:2']+t(64,20)+t(2,150)+t(64,30)+t(1,250)+['shot:3']),e.submit(a,'D2',P,9,['16:900','0:60','shot:1']+t(1,250)+['shot:2']),e.submit(a,'D3',['SPECIES_COXINHAO','SPECIES_QUEIJORRO','SPECIES_FRANCALEIA','SPECIES_BERIMICO','SPECIES_GUAIAZUL','SPECIES_KAMBOLHA'],0,t(2,200)+['0:60']+t(2,100)+t(8,60)+t(128,20)+t(1,200)+['shot:1'])]; [q.result() for q in r]
folha('t35',['D1_0','D1_1','D1_2','D1_3','D2_0','D2_1','D2_2','D3_1'],cols=4)
