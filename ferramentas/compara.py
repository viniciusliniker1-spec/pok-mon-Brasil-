"""compara.py JOGO CLONE: confere se o clone reconstruído é igual ao jogo, arquivo por arquivo."""
import os,sys,subprocess
import numpy as np
from PIL import Image
J,W=[x.rstrip('/')+'/' for x in sys.argv[1:3]]; d=[]
for f in subprocess.run(['git','-C',J,'ls-files'],capture_output=True,text=True).stdout.splitlines():
    if not os.path.isfile(J+f) or f=='BRASIL.md': continue
    if not os.path.isfile(W+f): d.append('falta '+f); continue
    if open(J+f,'rb').read()!=open(W+f,'rb').read():
        if f.endswith('.png'):
            p,q=Image.open(J+f),Image.open(W+f)
            if p.size==q.size and (np.array(p)==np.array(q)).all() and p.getpalette()==q.getpalette(): continue
        d.append(f)
print(len(d),'diferentes',d[:15]); sys.exit(bool(d))
