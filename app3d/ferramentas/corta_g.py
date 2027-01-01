import sys,numpy as np; S='/tmp/claude-0/s/032453793863/scratchpad/'; sys.path.insert(0,S); sys.path.insert(0,'/home/user/pindorama-ds/ferramentas')
from PIL import Image; import importlib.util as iu
sp=iu.spec_from_file_location('rg','/home/user/pindorama-ds/ferramentas/recorte.py'); rg=iu.module_from_spec(sp); sp.loader.exec_module(rg)
AP='/home/user/pindorama-ds/ferramentas/arte_personagens/'
v=lambda im:np.asarray(im.convert('RGB').resize((64,36),Image.BOX)).astype(float)
H={i:v(Image.open(S+f'hi/t/{i}.png')) for i in range(44,63)}
T={k:v(Image.open(AP+f't{k}.png')) for k in range(1,20)}
import json; par={}
for k in T:
    e=sorted((abs(H[i]-T[k]).mean(),i) for i in H); par[k]=e[0][1]; print(k,[(round(a,1),i) for a,i in e[:2]],Image.open(AP+f't{k}.png').size)
json.dump(par,open(S+'tri/par_g.json','w'))
