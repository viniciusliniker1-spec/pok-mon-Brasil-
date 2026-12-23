from cen import *; from concurrent.futures import ThreadPoolExecutor as X
import json
G2='/home/user/pokemon-brasil/data/maps/'
# lugar jogável com mato: usa um treinador/item do mapa como referência de posição
P=[('Route116','MAP_ROUTE116'),('Route102','MAP_ROUTE102'),('Route117','MAP_ROUTE117'),('NewMauville_Inside','MAP_NEW_MAUVILLE_INSIDE'),('Route119','MAP_ROUTE119'),('Route101','MAP_ROUTE101')]
def f(a):
    (m,mp),k=a; o=json.load(open(G2+m+'/map.json'))['object_events']; o=[z for z in o if z['x']<120 and z['y']<120]; o=o[(k*3+1)%len(o)]
    roda(f'W{m}{k}',[f'0:{400+k*7}','shot:0','0:500','shot:1','64:120','32:90','0:500','shot:2'],mapa=mp,x=o['x'],y=o['y']+1,party=['SPECIES_BLASTOISE'],lvl=90,flags=['FLAG_SYS_POKEMON_GET'])
L=[(p,k) for p in P for k in range(4)]
with X(3) as e: list(e.map(f,L))
folha('t41',[f'W{p[0]}{k}_{q}' for p,k in L for q in (1,2)],cols=8)
