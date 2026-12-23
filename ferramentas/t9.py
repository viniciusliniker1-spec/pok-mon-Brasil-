from t2 import *
F=['FLAG_SYS_POKEDEX_GET','FLAG_SYS_POKEMON_GET','FLAG_SYS_B_DASH']
P3=['SPECIES_REDENGO','SPECIES_NOION','SPECIES_ASSALTOMON']; M='MAP_MAUVILLE_CITY'; J='MAP_DEWFORD_TOWN'; S_='MAP_SLATEPORT_CITY'
def m(n,mp,x,y,ks): return lambda:go(n,['0:300','shot:0']+ks+['0:60','shot:1'],mapa=mp,x=x,y=y,party=P3,flags=F)
def porta(n,mp,x,y): return m(n,mp,x,y,['64:20','0:220'])
A_=[porta('q1',M,8,14),porta('q2',M,35,6),porta('q3',M,19,15),porta('q4',M,32,15),porta('q5',J,3,4),porta('q6',J,8,9),porta('q7',J,17,15),porta('q8',J,2,11),
 m('u1',M,2,13,['64:20','0:20']+tap(A,120)),m('u2',M,27,8,['64:20','0:20']+tap(A,120)),m('u3',J,2,16,['64:20','0:20']+tap(A,120)),m('u4',J,12,17,['16:20','0:20']+tap(A,120))]
B=[m('w1',M,16,1,['64:80']),m('w2',M,16,18,['128:80']),m('w3',M,1,9,['32:80']),m('w4',M,38,9,['16:80']),m('w5',M,17,2,['64:70','0:10']),m('w6','MAP_ROUTE117',58,9,['16:60']),m('w7','MAP_ROUTE118',1,9,['32:60']),m('w8','MAP_ROUTE110',16,1,['64:60']),
 m('w9',J,8,1,['64:80']),m('w10',M,18,9,[]),m('w11',S_,19,20,['64:30','0:300','128:60','0:260']),m('w12',M,22,7,['64:30','0:300','128:60','0:260'])]
def fil(n,mp,x,y,k,gap=6,q=8): return lambda:go(n,['0:300',f'{k}:12']+sum([[f'{k}:{gap}',f'shot:{i}'] for i in range(q)],[]),mapa=mp,x=x,y=y,party=P3,flags=F)
C=[fil('x1',M,1,9,32),fil('x2',M,16,18,128),m('x3','MAP_ROUTE134',1,24,['0:20']),m('x4','MAP_RUSTBORO_CITY',16,1,['64:90'])]
if __name__=='__main__':
    import sys
    if sys.argv[1]=='a': corre(A_); folha('t9a',[f'{n}_{i}' for n in['q%d'%k for k in range(1,9)]+['u%d'%k for k in range(1,5)] for i in(0,1)],cols=6)
    elif sys.argv[1]=='c': corre(C); folha('t9c',[f'x{k}_{i}' for k in(1,2) for i in range(8)]+['x3_0','x3_1','x4_0','x4_1'],cols=4)
    else: corre(B); folha('t9b',[f'w{k}_{i}' for k in range(1,13) for i in(0,1)],cols=6)
