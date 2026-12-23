from cen import *; from t2 import tap,A,ST,D,B_; from t30 import onde; from concurrent.futures import ThreadPoolExecutor as X
MG=['TRIOELTRO','MULACEFA','CUCABRA','CANDANGOLEM']; BG=[f'FLAG_BADGE0{k}_GET' for k in range(1,9)]
def mega(n): roda('G'+n,['0:500','0:300']+tap(A,300)+tap(A,320)+tap(ST,60)+['shot:0']+tap(A,60)+tap(A,120)+sum([['0:70',f'shot:m{i}'] for i in range(5)],[]),mode=4,party=['SPECIES_'+n],trainer='TRAINER_ROXANNE_1',held=f'ITEM_{n}ITA',items=['ITEM_MEGA_RING'],lvl=60,flags=BG)
def err(m,sc,q,v,mp,k): 
    x,y=onde(m,sc); roda('Q'+sc,['0:330','64:20','0:20']+['1:5','0:120']*k+tap(D,20)+['shot:0']+['1:5','0:200','shot:1'],mapa=mp,x=x,y=y,vars={q:v},party=['SPECIES_BLASTOISE'],lvl=90)
def loja(): roda('Loja',['0:330','64:20','0:20']+['1:5','0:200']*6+['shot:0']+tap(D,15)*11+['0:30','shot:1']+tap(D,15)*5+['0:30','shot:2'],mapa='MAP_LILYCOVE_CITY_DEPARTMENT_STORE_5F',x=5,y=6,party=['SPECIES_BLASTOISE'],flags=['FLAG_RECEIVED_DEVON_SCOPE'])
with X(3) as e: f=[e.submit(mega,n) for n in MG]+[e.submit(err,'Route119','Josue','VAR_BR_LENDA_9',1,'MAP_ROUTE119',2),e.submit(err,'RusturfTunnel','Cuca','VAR_BR_LENDA_8',2,'MAP_RUSTURF_TUNNEL',4),e.submit(loja)]; [z.result() for z in f]
folha('t40',[f'G{n}_{i}' for n in MG for i in ('0','m0','m2','m3','m4')]+['QJosue_0','QJosue_1','QCuca_0','QCuca_1']+['Loja_0','Loja_1','Loja_2'],cols=9)
