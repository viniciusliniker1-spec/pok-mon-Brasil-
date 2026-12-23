from t2 import *
F=['FLAG_SYS_POKEDEX_GET','FLAG_SYS_POKEMON_GET','FLAG_SYS_B_DASH']
P3=['SPECIES_REDENGO','SPECIES_ASSALTOMON','SPECIES_NOION']
def cid(n,m,x,y,ks): return lambda:go(n,['0:300','shot:0']+ks+['0:60','shot:1'],mapa=m,x=x,y=y,party=P3,flags=F)
def porta(n,m,x,y): return lambda:go(n,['0:300','shot:0','64:20','0:260','shot:1'],mapa=m,x=x,y=y,party=P3,flags=F)
if __name__=='__main__':
    R_='MAP_RUSTBORO_CITY'; S_='MAP_SLATEPORT_CITY'
    corre([cid('r1',R_,20,30,['64:200']),cid('r2',R_,25,51,['16:20','0:20']+tap(A,120)),cid('r3',R_,28,41,['64:20','0:20']+tap(A,120)),
     porta('p1',R_,11,16),cid('s1',S_,18,20,['64:120']),cid('s2',S_,18,44,['128:60']),
     porta('p2',S_,28,13),porta('p3',S_,5,20),porta('p4',S_,30,27),porta('p5',S_,26,39),porta('p6',S_,21,45),porta('p7',S_,4,27)])
    folha('t7',[f'{n}_{i}' for n in('r1','r2','r3','p1','s1','s2','p2','p3','p4','p5','p6','p7') for i in(0,1)],cols=6)
    corre([lambda e=e,n=n:go(n,['0:700','shot:0']+tap(A,200)+tap(A,200)+['shot:1']+tap(A,300)+['shot:2'],mode=1,enemy=e,elvl=20,lvl=25,party=[p]) for n,e,p in(('b1','SPECIES_ASSALTOMON','SPECIES_NOION'),('b2','SPECIES_NOION','SPECIES_REDENGO'),('b3','SPECIES_REDENGO','SPECIES_ASSALTOMON'))])
    folha('t7b',[f'{n}_{i}' for n in('b1','b2','b3') for i in range(3)],cols=3)
