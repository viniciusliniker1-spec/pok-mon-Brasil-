from t2 import *
F=['FLAG_SYS_POKEMON_GET','FLAG_SYS_POKEDEX_GET','FLAG_SYS_B_DASH','FLAG_SYS_NATIONAL_DEX']
P=['SPECIES_TREECKO','SPECIES_WURMPLE','SPECIES_SILCOON','SPECIES_RALTS','SPECIES_CURUPIRO','SPECIES_KYOGRE']
def m(n,mp,x,y,p=(),g=0): return lambda:go(n,['0:300']+list(p)+['0:30','shot:0'],mapa=mp,x=x,y=y,party=P,flags=F,gender=g)
if __name__=='__main__':
    U4=['64:40','0:20']
    corre([m('c0','MAP_PETALBURG_CITY_HOUSE1',3,7,U4),m('c1','MAP_DEWFORD_TOWN_HOUSE1',3,6,U4),m('c2','MAP_LAVARIDGE_TOWN_HOUSE',3,6,U4),
    m('c3','MAP_FORTREE_CITY_HOUSE1',3,4),m('c4','MAP_SOOTOPOLIS_CITY_HOUSE1',3,5),m('c5','MAP_RUSTBORO_CITY_HOUSE1',5,6),m('c6','MAP_LILYCOVE_CITY_HOUSE2',2,6),
    m('c7','MAP_LITTLEROOT_TOWN_BRENDANS_HOUSE_1F',8,7),m('c8','MAP_LITTLEROOT_TOWN_MAYS_HOUSE_1F',2,7,g=1),m('c9','MAP_ROUTE109',24,20),m('c10','MAP_ROUTE109',27,33),m('c11','MAP_ROUTE109',22,9),
    lambda:go('tb',['0:900','shot:0'],mode=4,trainer='TRAINER_LOLA_1',party=P),
    lambda:go('dx',['0:300']+tap(ST,60)+tap(A,250)+['16:4','0:60']*0+['shot:0']+tap(A,250)+['shot:1']+tap(D,250)+['shot:2']+tap(D,250)+['shot:3']+tap(D,250)+['shot:4']+tap(D,250)+['shot:5'],mapa='MAP_ROUTE109',x=24,y=20,party=P,flags=F)])
    folha('t22',[f'c{i}_0' for i in range(12)]+['tb_0']+[f'dx_{i}' for i in range(6)],cols=4)
