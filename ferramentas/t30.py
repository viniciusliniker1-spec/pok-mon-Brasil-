# t30.py: joga as tramas das lendas, cada estado de cada pessoa
import sys,json
from concurrent.futures import ThreadPoolExecutor as X
from robo import joga
G='/home/user/pokemon-brasil/'; FT=['SPECIES_BLASTOISE','SPECIES_VENUSAUR','SPECIES_GENGAR']
def onde(m,sc):
    J=json.load(open(G+f'data/maps/{m}/map.json')); o=next(o for o in J['object_events'] if o['script']=='BR_Lenda_'+sc); return o['x'],o['y']+1
def c(n,m,sc,q,v,ops,lvl=90,mv='MOVE_SURF',fr=4000,**k):
    x,y=onde(m,sc); p=['0:330','64:20','0:20','shot:a']
    for i,o in enumerate(ops): p+=[f'robo:{o}:{fr}',f'shot:{i}','0:30']
    return n,p,dict(mapa='MAP_'+__import__('re').sub(r'(?<=[a-z])(?=[A-Z])','_',m).upper(),x=x,y=y,party=k.pop('party',FT),lvl=lvl,moves=[mv],vars={**({q:v} if q else {}),**k.pop('vars',{})},flags=k.pop('flags',[]))
V=lambda i:f'VAR_BR_LENDA_{i}'
T=[c('S0','OldaleTown','Sinha',None,0,['']),c('S0b','OldaleTown','Sinha',None,0,['',''],flags=['FLAG_BADGE02_GET']),c('S4','OldaleTown','Sinha',V(1),4,['','']),c('S5','OldaleTown','Sinha',V(1),5,['',''],vars={V(2):4,V(3):4,V(4):4,V(5):4}),c('S5x','OldaleTown','Sinha',V(1),5,[''],vars={V(2):4,V(3):4,V(4):1}),c('S6','OldaleTown','Sinha',V(1),5,[''],vars={V(6):2}),
c('Ga','Route102','Garimpo',V(1),1,['0','1','']),c('Zi','PetalburgCity','Zica',V(1),2,['0','']),c('Sa','Route101','Saci',V(1),3,['1'],fr=9000,mv='MOVE_ICE_BEAM'),
c('B0','FallarborTown','Brigada',None,0,['','']),c('B3','FallarborTown','Brigada',V(2),3,['','']),c('Cp','Route113','Capanga',V(2),1,[''],fr=9000),c('Bo','Route114','Boita',V(2),2,['0','2'],fr=9000),
c('N0','VerdanturfTown','Nha',None,0,['','']),c('N3','VerdanturfTown','Nha',V(3),3,['','']),c('Gd','Route117','Galdino',V(3),1,['1','0',''],fr=5000),c('Lo','Route117','Lobi',V(3),2,[''],fr=9000),c('St','Route117','Setinho',V(3),2,['']),
c('R0','FortreeCity','Raimundo',None,0,['','']),c('R3','FortreeCity','Raimundo',V(4),3,['','']),c('Cu','Route120','Curica',V(4),1,['0','1']),c('Le','Route120','Lenha',V(4),2,[''],fr=16000,mv='MOVE_ICE_BEAM'),
c('M0','LilycoveCity','Marlene',None,0,['','']),c('Z1','LilycoveCity','Zeca',V(5),1,['0','2']),c('Z3','LilycoveCity','Zeca',V(5),3,['',''],fr=6000),c('Fe','SlateportCity','Feira',V(5),2,['0','1','']),
c('Co','Route101','ConB',V(6),1,[''],fr=12000,mv='MOVE_ICE_BEAM')]
if __name__=='__main__':
    q=[t for t in T if len(sys.argv)<2 or t[0] in sys.argv[1:]]
    with X(4) as e: r=list(e.map(lambda t:(t[0],joga('L'+t[0],t[1],**t[2])),q))
    for n,s in r: print('=====',n); print(s)
