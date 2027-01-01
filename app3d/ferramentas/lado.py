import sys; sys.path.insert(0,'/tmp/claude-0/s/032453793863/scratchpad/tri'); from exporta import giro; import json,subprocess,numpy as np; from PIL import Image,ImageDraw
S='/tmp/claude-0/s/032453793863/scratchpad/'; o,ns=sys.argv[1],sys.argv[2:]; ID={n:i for i,n in json.load(open(S+'app3d/t/especies.json'))}; L=230; C=2 if len(ns)>5 else 1
import os; AJ=json.load(open(S+'tri/ajustes.json')) if os.path.exists(S+'tri/ajustes.json') else {}
subprocess.run('npx esbuild src/vitrine.js --bundle --format=esm --outfile='+S+'app3d/t/vit/v.js --log-level=error',shell=True,cwd=S+'app3d/app',check=True); it=[]
for n in ns:
    z=np.load(S+f'tri/pronto/{n}.npz',allow_pickle=True); g=giro(n,z,AJ.get(n,{})); it+=[[ID[n],float(-np.radians(z['cf'][0]+g))],[ID[n],float(-np.radians(z['ck'][0]+g))],[ID[n],float(np.radians(40))]]
json.dump(it,open(S+'app3d/t/it.json','w')); subprocess.run(['node',S+'app3d/t/vit2.mjs',o+'_r',str(3*C),str(L),S+'app3d/t/it.json'],check=True); R=Image.open(S+f'app3d/t/{o}_r.png')
W=Image.new('RGB',(5*L*C,L*((len(ns)+C-1)//C)),(157,183,165)); D=ImageDraw.Draw(W)
for k,n in enumerate(ns):
    X,Y=(k%C)*5*L,(k//C)*L; rx,ry=(k%C)*3*L,(k//C)*L
    for j,l in((0,'f'),(2,'c')):
        a=Image.open(S+f'tri/arte/{n}_{l}.png'); a.thumbnail((L-30,L-30)); W.paste(a,(X+j*L+(L-a.width)//2,Y+(L-a.height)//2),a)
    for j,q in((1,0),(3,1),(4,2)): W.paste(R.crop((rx+q*L,ry,rx+q*L+L,ry+L)),(X+j*L,Y))
    D.text((X+4,Y+2),n,fill=(0,0,0))
W.save(S+f'app3d/t/{o}.png')
