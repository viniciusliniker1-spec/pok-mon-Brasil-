from concurrent.futures import ThreadPoolExecutor as X
from t30 import c,V,joga
from cen import roda,folha
from t2 import tap,A,ST
T=[c('Cu1','RusturfTunnel','Cuca',V(8),2,['1'],fr=5000,mv='MOVE_ICE_BEAM'),c('Cu2','RusturfTunnel','Cuca',V(8),2,['0'],fr=9000,mv='MOVE_ICE_BEAM'),c('Cu3','RusturfTunnel','Cuca',V(8),3,['1',''],fr=9000,mv='MOVE_ICE_BEAM'),c('Jo1','Route119','Josue',V(9),1,['1']),c('Jo2','Route119','Josue',V(9),1,['2']),c('Lu3','MtPyre_Exterior','Lua',V(11),3,[''],fr=9000,mv='MOVE_SLUDGE_BOMB')]
M=dict(CARAMELORD='RACA_PURA_RUA',TRIOELTRO='PAREDAO_DE_SOM',MULACEFA='GALOPE_EM_CHAMAS',CUCABRA='NANA_NENEM',BUIUNA='FAROL_NO_BREU',CANDANGOLEM='CURVA_DE_ARCO')
def mega(n):
    roda('G'+n,['0:500','0:300']+tap(A,300)+tap(A,260)+tap(A,200)+tap(ST,60)+['shot:1']+tap(A,60)+tap(A,120)+sum([['0:70',f'shot:m{i}'] for i in range(9)],[]),mode=4,party=['SPECIES_'+n],trainer='TRAINER_ROXANNE_1',held=f'ITEM_{n}ITA',items=['ITEM_MEGA_RING'],lvl=60,flags=[f'FLAG_BADGE0{k}_GET' for k in range(1,9)])
if 1:
  e=X(4)
  a=[e.submit(mega,n) for n in M]; r=list(e.map(lambda t:(t[0],joga('L'+t[0],t[1],**t[2])),T)); [x.result() for x in a]
for n,s in r: print('=====',n); print(s[:900])
folha('t38',[f'G{n}_{i}' for n in M for i in ('1','m2','m3','m4','m5','m6','m7','m8')],cols=8)
folha('t37',['LCuc_a','LMu_a','LBui_a','LSol_a','LLua_a','LTro_a','LNe_a','LJo_a','LTi0_a','LCi0_a','LSo0_a','LCh_a'],cols=4)
