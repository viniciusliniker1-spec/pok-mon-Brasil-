from t2 import *
go('mega',['0:500','0:300']+tap(A,300)+tap(A,260)+tap(A,200)+tap(ST,60)+['shot:0']+tap(A,60)+tap(A,120)+shots('m',7,70),mode=4,party=P,trainer='TRAINER_ROXANNE_1',held='ITEM_SCEPTILITE',items=['ITEM_MEGA_RING'],lvl=30,flags=[f'FLAG_BADGE0{k}_GET' for k in range(1,9)]).join()
folha('t5',['mega_0']+[f'mega_m{i}' for i in range(7)])
