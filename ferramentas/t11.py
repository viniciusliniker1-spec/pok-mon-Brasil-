# entra por todas as portas trocadas das nove cidades e fotografa antes/depois
from t2 import *
MP=dict(VERDANTURF_TOWN=[(10,14),(1,14),(17,15)],FALLARBOR_TOWN=[(6,17),(1,6)],LAVARIDGE_TOWN=[(12,15),(16,15)],FORTREE_CITY=[(10,3),(17,3),(25,3),(32,2),(12,13),(37,13)],LILYCOVE_CITY=[(37,24),(23,24),(39,14),(36,6),(42,6),(55,15),(11,22),(12,14)],MOSSDEEP_CITY=[(28,9),(67,25),(49,6),(19,10),(18,16),(36,24)],SOOTOPOLIS_CITY=[(9,6),(45,6),(9,17),(44,17),(9,26),(53,28),(8,35),(48,25),(51,36)],PACIFIDLOG_TOWN=[(16,13),(3,22),(12,24),(2,12),(17,21)],EVER_GRANDE_CITY=[(18,5)])
L=[(m,x,y) for m,v in MP.items() for x,y in v]
if __name__=='__main__':
    corre([(lambda m=m,x=x,y=y,k=k:go(f'd{k}',['0:330','shot:a','64:40','0:260','shot:b'],mapa='MAP_'+m,x=x,y=y+1,party=P)) for k,(m,x,y) in enumerate(L)])
    folha('t11',sum([[f'd{k}_a',f'd{k}_b'] for k in range(len(L))],[]),cols=12)
