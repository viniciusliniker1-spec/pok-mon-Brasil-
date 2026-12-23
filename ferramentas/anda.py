# anda.py: fala com todos os NPCs e placas de todos os mapas de Pindorama e guarda a transcrição (4 processos)
import json,glob,os,sys,re,struct,time
from concurrent.futures import ThreadPoolExecutor as X
import numpy as np
from robo import joga
from t2 import P
G='/home/user/pokemon-brasil/'; LY={l['id']:l for l in json.load(open(G+'data/layouts/layouts.json'))['layouts'] if l.get('id')}
C=[]
for f in sorted(glob.glob(G+'data/maps/*/map.json')):
    J=json.load(open(f)); m=J['name']
    if m.endswith('_Frlg') or 'Unused' in m or m.startswith(('BattleFrontier','BattlePyramid','SecretBase','RecordCorner','UnionRoom','TradeCenter','BattleColosseum','ContestHall','InsideOfTruck')) : continue
    l=LY.get(J['layout']); 
    if not l: continue
    p=G+l['blockdata_filepath']
    if not os.path.exists(p): continue
    g=np.fromfile(p,'<u2').reshape(l['height'],l['width']); oc={(o['x'],o['y']) for o in J['object_events']}
    al=[(o['x'],o['y'],o['script'],o.get('flag','0')) for o in J['object_events'] if o.get('script') not in('0x0','NULL',None)]+[(b['x'],b['y'],b['script'],'0') for b in J['bg_events'] if b['type']=='sign' and b.get('script') not in('0x0','NULL')]
    for x,y,s,fl in al:
        for dx,dy,k in((0,1,64),(-1,0,16),(1,0,32),(0,-1,128),(0,2,64),(-2,0,16),(2,0,32)):
            a,b=x+dx,y+dy
            if 0<=a<l['width'] and 0<=b<l['height'] and not g[b,a]>>10&3 and (a,b) not in oc: C.append((J['id'],m,a,b,k,s,fl)); break
        else: C.append((J['id'],m,None,0,0,s,fl))
def um(i):
    mid,m,a,b,k,s,fl=C[i]
    if a is None: return i,'SEM ACESSO'
    try: return i,joga(f'an{i%64}',['0:330',f'{k}:18','0:16','robo::2600']+(['shot:e'] if 0 else []),mapa=mid,x=a,y=b,party=P,flags=(['-'+fl] if fl.startswith('FLAG_HIDE') else [])+['FLAG_SYS_POKEDEX_GET','FLAG_SYS_POKEMON_GET','FLAG_BADGE08_GET'],lvl=80)
    except Exception as e: return i,'ERRO '+repr(e)[:200]
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); t0=time.time()
    with X(4) as e: R=list(e.map(um,range(a,min(b,len(C)))))
    with open(f'v/anda_{a:04}.txt','w') as o:
        for i,r in R: o.write(f'===== {i} {C[i][1]} {C[i][5]}\n{r}\n')
    print(len(C),a,b,round(time.time()-t0))
