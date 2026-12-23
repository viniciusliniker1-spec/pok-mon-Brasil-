from t22 import *
E=['0:300']+tap(ST,60)+tap(A,250)
def dx(n,mv): return lambda:go(n,E+mv+['shot:0']+tap(A,300)+['shot:1']+sum([tap(D,250)+[f'shot:{i}'] for i in range(2,8)],[]),mapa='MAP_ROUTE109',x=24,y=20,party=P,flags=F,nada=9)
if __name__=='__main__':
    corre([dx('d0',[]),dx('d1',['16:60','0:60']),dx('d2',['16:200','0:60']),dx('d3',['16:400','0:60']),m('c1','MAP_DEWFORD_TOWN_HOUSE1',3,6,['64:40','0:20']),m('c2','MAP_LAVARIDGE_TOWN_HOUSE',3,6),m('c3','MAP_FORTREE_CITY_HOUSE1',3,4),m('c4','MAP_SOOTOPOLIS_CITY_HOUSE1',3,5)])
    folha('t23',[f'c{i}_0' for i in range(1,5)]+[f'd{j}_{i}' for j in range(4) for i in (0,1,3,5)],cols=4)
