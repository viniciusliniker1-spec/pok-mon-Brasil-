import sys,numpy as np; sys.path.insert(0,'/tmp/claude-0/s/032453793863/scratchpad')
from PIL import Image
sys.argv=['x']; import arte6 as A
from concurrent.futures import ProcessPoolExecutor as E
S='/tmp/claude-0/s/032453793863/scratchpad/'
def um(k):
    v=A.F[k]; fr,bk=A.corta(S+f'flow/{k:02d}.jpg',len(v),2576); o=[]
    for j,(nm,H,sh) in enumerate(v):
        for c,l in((fr[j],'f'),(bk[j],'c')):
            a,z=A.ajusta(nm,c,l=='c') if nm=='vitoregia' else c
            if nm=='cordelirio':
                z=z.copy(); w=z.sum(1); y=np.where(z.any(1))[0]; q=[i for i in y if w[i]>30][0]; z[:max(0,q-60)]=False
            ys,xs=np.where(z); im=np.dstack([np.clip(a,0,255),z*255.]).astype('uint8')[ys.min():ys.max()+1,xs.min():xs.max()+1]; Image.fromarray(im).save(S+f'tri/arte/{nm}_{l}.png'); o.append((nm+l,im.shape[:2]))
    return o
if __name__=='__main__':
    with E(3) as e: R=[x for r in e.map(um,A.F) for x in r]
    print(len(R),sorted(R,key=lambda t:max(t[1]))[:4]); W=Image.new('RGB',(2000,1680),(150,160,150))
    for i,(n,_) in enumerate(R):
        im=Image.open(S+f'tri/arte/{n[:-1]}_{n[-1]}.png'); im.thumbnail((195,205)); W.paste(im,(i%10*200,i//10*210),im)
    W.save(S+'tri/arte.png')
