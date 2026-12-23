from t2 import *
# portas trancadas na crise, vizinhança das cidades e a borda da Rota 134 / Porto Maré
F=['FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN']
L=[('tr',dict(mapa='MAP_SOOTOPOLIS_CITY',x=9,y=36-0,flags=F)),('tr2',dict(mapa='MAP_SOOTOPOLIS_CITY',x=9,y=27,flags=F)),('r117',dict(mapa='MAP_ROUTE117',x=3,y=8)),('r118',dict(mapa='MAP_ROUTE118',x=3,y=8)),('r111',dict(mapa='MAP_ROUTE111',x=20,y=60)),('r113',dict(mapa='MAP_ROUTE113',x=3,y=8)),('r114',dict(mapa='MAP_ROUTE114',x=35,y=8)),('r112',dict(mapa='MAP_ROUTE112',x=5,y=33)),('r119',dict(mapa='MAP_ROUTE119',x=30,y=5)),('r120',dict(mapa='MAP_ROUTE120',x=4,y=12)),('r121',dict(mapa='MAP_ROUTE121',x=74,y=9)),('r124',dict(mapa='MAP_ROUTE124',x=5,y=15)),('r134',dict(mapa='MAP_ROUTE134',x=5,y=20)),('por',dict(mapa='MAP_SLATEPORT_CITY',x=37,y=30)),('pac',dict(mapa='MAP_PACIFIDLOG_TOWN',x=8,y=22)),('for',dict(mapa='MAP_FORTREE_CITY',x=20,y=14))]
corre([(lambda n=n,k=k:go('w'+n,['0:330','shot:a','64:40','0:200','shot:b'],party=P,**k)) for n,k in L])
folha('t12',sum([[f'w{n}_a',f'w{n}_b'] for n,_ in L],[]),cols=8)
