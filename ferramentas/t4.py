from t2 import *
def lut(*mv): return sum([list(m) for m in mv],[])
IT=['ITEM_POTION']; FL=['FLAG_SYS_POKEMON_GET','FLAG_SYS_POKEDEX_GET','FLAG_SYS_NATIONAL_DEX']
b=dict(mapa='MAP_LITTLEROOT_TOWN',x=10,y=9,party=P,flags=FL,vars={'VAR_LITTLEROOT_INTRO_STATE':7})
corre([
lambda:go('dex',['0:400']+tap(ST)+tap(A,160)+['shot:0']+tap(A,160)+['shot:1']+tap(R,100)+['shot:2']+tap(R,100)+['shot:3']+tap(R,100)+['shot:4'],**b),
lambda:go('sul',['0:300']+tap(U)+tap(A)+shots('',4,220)+['0:500']+tap(A,200)+['shot:4'],mapa='MAP_SOUTHERN_ISLAND_INTERIOR',x=13,y=12,party=P,flags=['FLAG_ENABLE_SHIP_SOUTHERN_ISLAND','FLAG_HIDE_SOUTHERN_ISLAND_EON_STONE','FLAG_HIDE_SOUTHERN_ISLAND_UNCHOSEN_EON_DUO_MON']),
lambda:go('evo',['0:120','shot:0','0:200']+tap(A)+['0:400','shot:1','0:500','shot:2','0:400','shot:3']+tap(A,100)+['shot:4'],mode=3,party=['SPECIES_GRALPINHA'],enemy='SPECIES_GRALHUCA',lvl=36),
lambda:go('lid',['0:500','shot:0','0:300']+tap(A,300)+['shot:1']+tap(A,260)+tap(A,200)+['shot:2']+tap(A,60)+['shot:3']+tap(ST,60)+['shot:4']+tap(A,60)+tap(A,200)+['shot:5','0:200','shot:6','0:300','shot:7','0:300','shot:8','0:400','shot:9'],mode=4,party=P,trainer='TRAINER_ROXANNE_1',held='ITEM_SCEPTILITE',items=['ITEM_MEGA_RING'],lvl=30,flags=['FLAG_BADGE0%d_GET'%k for k in range(1,9)]),
lambda:go('cam',['0:500','shot:0','0:300']+tap(A,300)+['shot:1']+tap(A,260)+tap(A,200)+['shot:2'],mode=4,party=P,trainer='TRAINER_WALLACE',lvl=60),
])
N={'dex':5,'sul':5,'evo':5,'lid':10,'cam':3}
folha('t4',[f'{k}_{i}' for k,n in N.items() for i in range(n)],cols=6)
