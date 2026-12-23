import sys
from concurrent.futures import ThreadPoolExecutor as X
from robo import joga
from t2 import P
I=['0:330','64:20','0:20']; FT=['SPECIES_BLASTOISE','SPECIES_VENUSAUR','SPECIES_GENGAR']
def c(n,ops,mapa,x,y,rep=1,fr=9000,**k):
    o=ops if isinstance(ops,list) else [ops]; p=list(I)
    for i,q in enumerate(o): p+=[f'robo:{q}:{fr}',f'shot:{i}','0:30']
    k.setdefault('party',P); k['flags']=list(k.get('flags',[]))+['FLAG_BADGE08_GET'] if n in('G8','P1','P2','P3','P4','P5','P6') else k.get('flags',[]); return n,p,dict(mapa=mapa,x=x,y=y,**k)
A=[f'FLAG_BR_PASTEL_{q}' for q in 'ABC']+['FLAG_BR_COMECOU_3']; B=[f'FLAG_BR_PENA_{q}' for q in 'ABC']+['FLAG_BR_COMECOU_6']
T=[c('G1',['011','x'],'MAP_RUSTBORO_CITY_GYM',3,19),c('G1erro',['1n'],'MAP_RUSTBORO_CITY_GYM',3,19),
c('G2',['bbbb','0'],'MAP_DEWFORD_TOWN_GYM',5,25),c('G3',['','' ],'MAP_MAUVILLE_CITY_GYM',7,21),c('G3fim',['',''],'MAP_MAUVILLE_CITY_GYM',7,21,flags=A),
c('G4',['120',''],'MAP_LAVARIDGE_TOWN_GYM_1F',12,17),c('G5',['0a0b',''],'MAP_PETALBURG_CITY_GYM',3,110,flags=['-FLAG_HIDE_PETALBURG_GYM_GREETER'],vars={'VAR_PETALBURG_GYM_STATE':6}),c('G5b',['1a2b'],'MAP_PETALBURG_CITY_GYM',3,110,flags=['-FLAG_HIDE_PETALBURG_GYM_GREETER'],vars={'VAR_PETALBURG_GYM_STATE':6}),
c('G6',['',''],'MAP_FORTREE_CITY_GYM',15,22),c('G6fim',['',''],'MAP_FORTREE_CITY_GYM',15,22,flags=B),c('G7',['a',''],'MAP_MOSSDEEP_CITY_GYM',5,34),c('G7erro',['0000n'],'MAP_MOSSDEEP_CITY_GYM',5,34),
c('G8',['',''],'MAP_SOOTOPOLIS_CITY_GYM_1F',7,25,lvl=70,party=FT,moves=['MOVE_SURF']),
c('P1',['1',''],'MAP_DEWFORD_TOWN',14,16,lvl=60,party=FT[::-1],moves=['MOVE_ENERGY_BALL']),c('P2',['0',''],'MAP_SLATEPORT_CITY',14,18,lvl=70,party=FT,moves=['MOVE_EARTHQUAKE']),c('P3',['1',''],'MAP_ROUTE109',30,13,lvl=70,party=FT,moves=['MOVE_ICE_BEAM']),
c('P4',['1',''],'MAP_LILYCOVE_CITY',41,30,lvl=90,party=FT,moves=['MOVE_SURF']),c('P5',['0',''],'MAP_MOSSDEEP_CITY',36,15,lvl=90,party=FT,moves=['MOVE_SURF']),c('P6',['1',''],'MAP_PACIFIDLOG_TOWN',4,14,lvl=90,party=FT[1:],moves=['MOVE_ENERGY_BALL']),
c('L1',['','' ],'MAP_RUSTBORO_CITY_GYM',5,3,flags=['FLAG_BR_DESAFIO_1'],fr=700),c('L5',[''],'MAP_PETALBURG_CITY_GYM',4,3,flags=['FLAG_BR_DESAFIO_5'],vars={'VAR_PETALBURG_GYM_STATE':6},fr=700),c('L7',[''],'MAP_MOSSDEEP_CITY_GYM',23,8,flags=['FLAG_BR_DESAFIO_7'],fr=900),c('L1v',[''],'MAP_RUSTBORO_CITY_GYM',5,3,flags=['FLAG_DEFEATED_RUSTBORO_GYM'],fr=700),
c('Lx',[''],'MAP_RUSTBORO_CITY_GYM',5,3,fr=900)]
if __name__=='__main__':
    q=[t for t in T if len(sys.argv)<2 or t[0] in sys.argv[1:]]
    with X(4) as e: r=list(e.map(lambda t:(t[0],joga('w'+t[0],t[1],**t[2])),q))
    for n,s in r: print('=====',n); print(s)
