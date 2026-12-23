# t10.py: conversa com moradores de cada cidade para conferir o sotaque no jogo
from t9 import *
import json,numpy as np
G='/home/user/pokemon-brasil/'; LY={l['id']:l for l in json.load(open(G+'data/layouts/layouts.json'))['layouts'] if 'id' in l}
from sotaque import tudo
O=tudo(); L=[]
for c in ['LittlerootTown','OldaleTown','PetalburgCity','RustboroCity','DewfordTown','SlateportCity','MauvilleCity','VerdanturfTown','FallarborTown','LavaridgeTown','FortreeCity','LilycoveCity','MossdeepCity','SootopolisCity','PacifidlogTown','Sertao']:
    j=json.load(open(G+f'data/maps/{c}/map.json')); l=LY[j['layout']]; mp=np.fromfile(G+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']); sc=open(G+f'data/maps/{c}/scripts.inc').read(); oc={(o['x'],o['y']) for o in j['object_events']}; k=0
    for o in j['object_events']:
        i=sc.find('\n'+o['script']+'::'); b=sc[i:i+sc[i+5:].find('\nend')] if i>=0 else ''; b=sc[i:i+500].split('\tend\n')[0]
        t=[x for x in O if x in b]; x,y=o['x'],o['y']
        if i<0 or not t or o['flag'] not in('0',0) or 'WANDER' in o['movement_type'] or 'WALK' in o['movement_type'] or y+1>=l['height']: continue
        for dx,dy,ky in((0,1,64),(-1,0,16),(1,0,32),(0,-1,128)):
            a,d=x+dx,y+dy
            if 0<=a<l['width'] and 0<=d<l['height'] and not(mp[d,a]>>10&3) and (a,d) not in oc: break
        else: continue
        L.append(m(f'y{len(L)}',j['id'],a,d,[f'{ky}:4','0:20']+tap(A,150))); k+=1
        if k==1 and c!='Sertao' or k==2: break
print(len(L)); corre(L); folha('t10',[f'y{i}_1' for i in range(len(L))],cols=5)
