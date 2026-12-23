from t2 import *
IT=['ITEM_POTION','ITEM_POKE_BALL','ITEM_ORAN_BERRY','ITEM_TM_BULK_UP','ITEM_MEGA_RING','ITEM_SCEPTILITE','ITEM_MACH_BIKE','ITEM_REPEL']
FL=['FLAG_SYS_POKEMON_GET','FLAG_SYS_POKEDEX_GET','FLAG_SYS_POKENAV_GET','FLAG_BADGE01_GET','FLAG_BADGE02_GET','FLAG_BADGE03_GET','FLAG_VISITED_LITTLEROOT_TOWN','FLAG_VISITED_OLDALE_TOWN']
b=dict(mapa='MAP_LITTLEROOT_TOWN',x=10,y=9,party=P,flags=FL,vars={'VAR_LITTLEROOT_INTRO_STATE':7},items=IT)
F=['FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN','-FLAG_HIDE_SOOTOPOLIS_CITY_GROUDON','-FLAG_HIDE_SOOTOPOLIS_CITY_KYOGRE']
def menu(n): return ['0:400']+tap(ST)+sum([tap(D,10) for _ in range(n)],[])+tap(A,120)
corre([
lambda:go('dex',menu(0)+['shot:0']+tap(A,150)+['shot:1']+tap(R,80)+['shot:2']+tap(R,80)+['shot:3'],**b),
lambda:go('par',menu(1)+['shot:0']+tap(A,30)+['shot:1']+tap(A,150)+['shot:2']+tap(R,60)+['shot:3']+tap(R,60)+['shot:4'],**b),
lambda:go('bag',menu(2)+['shot:0']+tap(A,30)+['shot:1']+tap(B_,20)+tap(R,60)+['shot:2']+tap(R,60)+['shot:3']+tap(R,60)+['shot:4']+tap(R,60)+['shot:5'],**b),
lambda:go('nav',menu(3)+['shot:0']+tap(A,150)+['shot:1']+tap(B_,60)+tap(D,20)+['shot:2'],**b),
lambda:go('car',menu(4)+['shot:0','0:60','shot:1'],**b),
lambda:go('sav',menu(5)+['shot:0']+tap(A,60)+['shot:1']+tap(A,300)+['shot:2'],**b),
lambda:go('so2',['0:900']+shots('',10,60),mapa='MAP_SOOTOPOLIS_CITY',x=43,y=32,party=P,vars={'VAR_SOOTOPOLIS_CITY_STATE':5,'VAR_SKY_PILLAR_STATE':1},flags=F),
lambda:go('sul',['0:300']+tap(U)+tap(A)+shots('',6,170),mapa='MAP_SOUTHERN_ISLAND_INTERIOR',x=13,y=13,party=P,flags=['FLAG_ENABLE_SHIP_SOUTHERN_ISLAND']),
])
import glob
N={'dex':4,'par':5,'bag':6,'nav':3,'car':2,'sav':3,'so2':10,'sul':6}
folha('t3',[f'{k}_{i}' for k,n in N.items() for i in range(n)],cols=6)
