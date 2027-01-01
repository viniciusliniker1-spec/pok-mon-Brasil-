# corta2.py: recorta as 63 artes que vieram do Canva/estúdio em tri/arte/<nome>_f|c.png
import sys,numpy as np; S='/tmp/claude-0/s/032453793863/scratchpad/'; sys.path.insert(0,S)
from PIL import Image; from concurrent.futures import ProcessPoolExecutor as E
sys.argv=['x']; import recorte as r
t=lambda i:S+f'hi/t/{i}.png'; X=None
L=[(5,18,'botinho botolabia francaleia'),(6,27,'mapingor boitacha bumbrasa'),(7,24,'iarapema lobiserio sacirol'),(9,17,'folhapo kambolha roraipo'),(11,28,'berimico galocampo cupiluz'),(12,19,'sousinho sousauro pintuvara'),(13,23,'camarsal guaiazul panelaro'),(14,25,'guarazinho guaraplano tuiuvento'),(15,22,'varginix capivaro aeroara'),(33,35,'bondim bondacu equadim'),(32,40,'latexim seringor guampare'),(34,38,'acaito tucacai mandalouro'),(31,36,'gingabau jangadim catassal'),(30,39,'bilrenda guerrespelho estanchama'),(29,37,'pombicho pichombo curupiro'),(41,42,'assaltomon noion'),
(S+'novos/g1_f.png',S+'novos/g1_c.png','coxinhoto coxinhao pastelvento'),(S+'novos/g2_f.png',S+'novos/g2_c.png','queijim queijorro coadorzao'),(S+'art/gralhuca.png',1,'pinhapio gralpinha gralhuca'),(S+'art/micobrasa.png',0,'filhonca brasonca oncalor'),(S+'art/manguebit.png',2,'mangueco parabolejo manguebit')]
def um(a):
    p,l,ns=a; ns=ns.split(); o=[]
    try: R=r.separa(t(p) if isinstance(p,int) else p,len(ns))
    except Exception as e: return [(ns,l,repr(e)[:90])]
    for n,(A,z) in zip(ns,R):
        ys,xs=np.where(z); im=np.dstack([np.clip(A,0,255),z*255.]).astype('uint8')[ys.min():ys.max()+1,xs.min():xs.max()+1]; Image.fromarray(im).save(S+f'tri/arte/{n}_{l}.png'); o.append(f'{n}_{l}')
    return o
if __name__=='__main__':
    T=[(a,'f',n) for a,b,n in L]+[(b,'c',n) for a,b,n in L]
    with E(3) as e: R=[x for q in e.map(um,T) for x in q]
    print([x for x in R if not isinstance(x,str)]); R=sorted(x for x in R if isinstance(x,str)); print(len(R)); W=Image.new('RGB',(14*150,10*160),(150,160,150))
    for i,n in enumerate(R):
        im=Image.open(S+f'tri/arte/{n}.png'); im.thumbnail((146,150)); W.paste(im,(i%14*150,i//14*160),im)
    W.save(S+'tri/arte2.png')
