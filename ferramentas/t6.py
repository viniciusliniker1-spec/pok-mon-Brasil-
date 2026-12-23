from t2 import *
F=['FLAG_SYS_POKEDEX_GET','FLAG_SYS_POKEMON_GET','FLAG_SYS_B_DASH']
corre([
 lambda:go('dx',['0:300']+tap(ST,60)+tap(A,160)+tap(A,160)+['shot:0']+tap(A,200)+['shot:1']+tap(A,200)+['shot:2']+tap(128,60)+tap(128,60)+tap(A,200)+['shot:3']+tap(R,40)+tap(16,200)+['shot:4']+tap(16,200)+['shot:5'],mapa='MAP_LITTLEROOT_TOWN',x=10,y=12,party=P,flags=F),
 lambda:go('pc',['0:300','64:20','0:20']+tap(A,120)+['shot:0']+tap(A,120)+['shot:1']+tap(A,120)+tap(A,120)+['shot:2']+tap(A,120)+['shot:3']+tap(A,200)+['shot:4']+tap(A,60)+['shot:5'],mapa='MAP_OLDALE_TOWN_POKEMON_CENTER_1F',x=11,y=3,party=P,flags=F),
 lambda:go('seg',['0:300']+['64:40','0:20','128:40','0:20']+tap(A,120)+['shot:0','32:40','0:20','16:40','0:20']+tap(A,120)+['shot:1']+tap(A,60)+tap(2,60)+['shot:2'],mapa='MAP_ROUTE101',x=10,y=12,gender=1,party=P,flags=F),
 lambda:go('novo',['0:900']+tap(ST,200)+['shot:0']+tap(A,120)+['shot:1']+sum([tap(A,110)+[f'shot:{i}'] for i in range(2,16)],[]),mode=0),
])
folha('t6',[f'dx_{i}' for i in range(6)]+[f'pc_{i}' for i in range(6)]+[f'seg_{i}' for i in range(3)]+[f'novo_{i}' for i in range(16)],cols=6)
