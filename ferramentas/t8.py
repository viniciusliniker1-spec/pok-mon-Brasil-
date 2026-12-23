from t2 import *
F=['FLAG_SYS_POKEDEX_GET','FLAG_SYS_POKEMON_GET','FLAG_SYS_B_DASH']
P3=['SPECIES_REDENGO','SPECIES_NOION','SPECIES_ASSALTOMON']
def m(n,mp,x,y,ks=['0:20'],**k): return lambda:go(n,['0:300']+ks+['0:60','shot:0'],mapa=mp,x=x,y=y,party=P3,flags=F,**k)
def b(n,p,**k): return lambda:go(n,['0:700']+tap(A,200)+tap(A,200)+['shot:0']+tap(A,300)+['shot:1'],lvl=25,party=[p],**k)
if __name__=='__main__':
    corre([b('n','SPECIES_NOION',mode=1,enemy='SPECIES_REDENGO',elvl=20),b('d','SPECIES_REDENGO',mode=1,enemy='SPECIES_NOION',elvl=20),
     lambda:go('rv',['0:260','shot:0','0:200','shot:1']+tap(A,200)+['shot:2'],mode=4,trainer='TRAINER_BRENDAN_ROUTE_103_MUDKIP',lvl=25,party=['SPECIES_REDENGO']),
     m('e1','MAP_RUSTBORO_CITY',16,57),m('e2','MAP_RUSTBORO_CITY',22,2),m('e3','MAP_RUSTBORO_CITY',35,10),
     m('e4','MAP_SLATEPORT_CITY',17,2),m('e5','MAP_SLATEPORT_CITY',18,57),m('e6','MAP_SLATEPORT_CITY',36,14),
     lambda:go('sm',['0:300']+tap(ST,60)+tap(D,20)+tap(A,160)+['shot:0']+tap(A,60)+tap(A,200)+['shot:1']+tap(B_,150)+tap(D,20)+tap(A,60)+tap(A,200)+['shot:2'],mapa='MAP_SLATEPORT_CITY',x=18,y=20,party=P3,flags=F)])
    folha('t8',['n_0','n_1','d_0','d_1','rv_0','rv_1','rv_2','sm_0','sm_1','sm_2']+[f'e{i}_0' for i in range(1,7)],cols=4)
