from cen import *
import threading,time
A=1;B_=2;SEL=4;ST=8;R=16;L_=32;U=64;D=128
def tap(k,w=40): return [f'{k}:5',f'0:{w}']
def go(*a,**k):
    t=threading.Thread(target=roda,args=a,kwargs=k); t.start(); return t
P=['SPECIES_GRALHUCA','SPECIES_BONDACU','SPECIES_BOTOLABIA','SPECIES_CURUPIRO']
def shots(pre,n,gap): return sum([[f'0:{gap}',f'shot:{pre}{i}'] for i in range(n)],[])
def corre(fs):
    ts=[]
    for f in fs:
        while sum(t.is_alive() for t in ts)>=4: time.sleep(.2)
        ts.append(f())
    for t in ts:t.join()
if __name__=='__main__':
    corre([
    lambda:go('ter',['0:300','64:20']+shots('',4,130)+['0:300','shot:4']+tap(A,400)+['shot:5'],mapa='MAP_TERRA_CAVE_END',x=17,y=27,party=P),
    lambda:go('mar',['0:300','64:20']+shots('',4,130)+['0:300','shot:4']+tap(A,400)+['shot:5'],mapa='MAP_MARINE_CAVE_END',x=9,y=27,party=P),
    lambda:go('so1',shots('',8,220),mapa='MAP_SOOTOPOLIS_CITY',x=43,y=32,party=P,vars={'VAR_SOOTOPOLIS_CITY_STATE':1},flags=['FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN']),
    lambda:go('so2',shots('',8,220),mapa='MAP_SOOTOPOLIS_CITY',x=43,y=32,party=P,vars={'VAR_SOOTOPOLIS_CITY_STATE':5,'VAR_SKY_PILLAR_STATE':1},flags=['FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN']),
    lambda:go('sul',['0:300','64:20']+shots('',5,170),mapa='MAP_SOUTHERN_ISLAND_INTERIOR',x=13,y=13,party=P,flags=['FLAG_ENABLE_SHIP_SOUTHERN_ISLAND']),
    ])
    folha('t2',[f'ter_{i}' for i in range(6)]+[f'mar_{i}' for i in range(6)]+[f'so1_{i}' for i in range(8)]+[f'so2_{i}' for i in range(8)]+[f'sul_{i}' for i in range(5)],cols=6)
