"""aplicar.py BASE REPO: aplica jogo/mudancas.json e jogo/arquivos sobre um clone limpo da base (commit 09791b20)."""
import sys,os,json,shutil
B,R=sys.argv[1:3]; m=json.load(open(f'{R}/jogo/mudancas.json'))['texto']
for f,d in m.items():
    p=f'{B}/{f}'
    if d is None: os.remove(p); continue
    a=open(p,encoding='utf-8',errors='surrogateescape',newline='').read().split('\n'); d=d.split('\n'); o=[]; pos=0; i=0
    while i<len(d) and d[i]:
        c=d[i][0]; n,k=map(int,d[i][1:].split()); i+=1
        if c=='d': o+=a[pos:n-1]; pos=n-1+k
        else: o+=a[pos:n]; pos=n; o+=d[i:i+k]; i+=k
    o+=a[pos:]; open(p,'w',encoding='utf-8',errors='surrogateescape',newline='').write('\n'.join(o))
shutil.copytree(f'{R}/jogo/arquivos',B,dirs_exist_ok=True); print('ok',len(m))

import subprocess,tempfile
base=tempfile.mkdtemp()+'/'
for x in('relva.py','mapas_br.py','pedra.py','porto.py','ilha.py','faisca.py','nove2.py','cifrao.py'): subprocess.run([sys.executable,x],cwd=f'{R}/ferramentas',env={**os.environ,'JOGO':os.path.abspath(B),'JOGO_BASE':base},check=True)
for x in('npcs.py','bonecos.py','selos.py','jaci.py','criancas.py','casas.py'): subprocess.run([sys.executable,x,os.path.abspath(B)],cwd=f'{R}/ferramentas',env={**os.environ,'JOGO':os.path.abspath(B)},check=True)
import numpy as np
from PIL import Image
z=np.load(f'{R}/jogo/pixels.npz')
for f in {k[:-2] for k in z.files}:
    a=np.array(Image.open(f'{B}/{f}')); s=tuple(z[f+'|s'])
    if a.shape!=s: h=np.zeros(s,a.dtype); m=tuple(slice(0,min(p,q)) for p,q in zip(a.shape,s)); h[m]=a[m]; a=h
    a.reshape(-1)[z[f+'|i']]=z[f+'|v']; n=Image.fromarray(a); p=z[f+'|p'].tolist()
    if p: n=Image.fromarray(a,'P'); n.putpalette(p); n.save(f'{B}/{f}',bits=next(b for b in(1,2,4,8) if a.max()<2**b and len(p)//3<=2**b))
    else: n.save(f'{B}/{f}')
