# t37.py: tramas 7 a 12
import sys
from concurrent.futures import ThreadPoolExecutor as X
from t30 import c,V,joga
v=lambda **k:{V(int(a[1:])):b for a,b in k.items()}
IB='MOVE_ICE_BEAM'
T=[c('Ti0','LavaridgeTown','Tiao',None,0,['','']),c('Ti3','LavaridgeTown','Tiao',V(7),3,['','']),c('Ch','Route112','Chico',V(7),1,['0','1','']),c('Mu','Route112','Mula',V(7),2,['',''],fr=9000),
c('Ci0','MauvilleCity','Cida',None,0,['','']),c('Ci4','MauvilleCity','Cida',V(8),4,['','']),c('Ne','Route117','Nestor',V(8),1,['0','2']),c('Cuc','RusturfTunnel','Cuca',V(8),2,['1','0'],fr=9000,mv=IB),
c('So0','FortreeCity','Socorro',None,0,['','']),c('So3','FortreeCity','Socorro',V(9),3,['','']),c('Jo','Route119','Josue',V(9),1,['1','0']),c('Bui','Route119','Buiuna',V(9),2,[''],fr=9000,mv=IB),
c('Si2','OldaleTown','Sinha',V(6),2,[''],vars=v(_1=5,_7=5,_8=5,_9=3)),c('Si3','OldaleTown','Sinha',V(6),2,['',''],vars=v(_1=5,_7=5,_8=6,_9=5)),c('Si4','OldaleTown','Sinha',V(6),3,['',''],vars=v(_1=5,_7=5,_8=6,_9=5,_10=3,_11=4,_12=3)),
c('Sol','Route111','Sol',V(10),2,['1','0'],fr=12000),c('Lua','MtPyre_Exterior','Lua',V(11),2,['0','1'],fr=12000,mv='MOVE_SLUDGE_BOMB'),c('Tro','JaggedPass','Trovao',V(12),2,['0','2'],fr=12000)]
if __name__=='__main__':
    q=[t for t in T if len(sys.argv)<2 or t[0] in sys.argv[1:]]
    with X(4) as e: r=list(e.map(lambda t:(t[0],joga('L'+t[0],t[1],**t[2])),q))
    open('v/t37.txt','w').write('\n'.join('===== '+n+'\n'+str(s) for n,s in r)); print(len(r))
