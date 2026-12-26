"""bichos_mapa.py JOGO_GBA: bonecos de mapa (32x32, 16 quadros) de todas as espécies, para lendas, companheiro e mato vivo."""
import sys,os,numpy as np
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; G=sys.argv[1].rstrip('/')+'/graphics/pokemon/'; S=D+'res/graphics/field_sprites/'
esp=open(D+'generated/species.txt').read().split(); esp=esp[1:esp.index('SPECIES_EGG')]; falta=[]; nomes=[]
ALT={'NIDORAN_F':'nidoran_f','NIDORAN_M':'nidoran_m','UNOWN':'unown','DEOXYS':'deoxys','BURMY':'burmy/plant','WORMADAM':'wormadam','CHERRIM':'cherrim','SHELLOS':'shellos','GASTRODON':'gastrodon','GIRATINA':'giratina','SHAYMIN':'shaymin','ARCEUS':'arceus','ROTOM':'rotom','CASTFORM':'castform','PORYGON_Z':'porygon_z'}
def acha(n):
    for p in (ALT.get(n,n.lower()),n.lower(),n.lower()+'/normal',n.lower()+'/a',n.lower()+'/altered',n.lower()+'/land',n.lower()+'/west',n.lower()+'/overcast',n.lower()+'/plant',n.lower()+'/west_sea',n.lower()+'/west'):
        if os.path.exists(G+p+'/overworld.png'): return G+p
for i,s in enumerate(esp,1):
    n=s[8:]; nome=f'especie_{i:03d}'; nomes.append(nome); p=acha(n)
    if not p: falta.append(n); p=acha('PIKACHU')
    im=Image.open(p+'/overworld.png'); w,h=im.size; k=w//h; a=np.array(im); 
    # paleta .pal (JASC) manda na cor
    pl=[tuple(map(int,l.split())) for l in open(p+'/overworld_normal.pal').read().split('\n')[3:19] if l.strip()]; pl+=[(0,0,0)]*(16-len(pl))
    Q=[]
    for f in range(k):
        q=a[:,f*h:f*h+h]
        if h!=32:   # grandões cabem no quadro de 32
            m=h//32; r=np.zeros((32,32),'u1')
            for y in range(32):
                for x in range(32):
                    b=q[y*m:y*m+m,x*m:x*m+m].ravel(); c=np.bincount(b,minlength=16)
                    if c[0]<=m*m/2: c[0]=0; r[y,x]=c.argmax()
            q=r
        Q.append(q)
    while len(Q)<6: Q.append(Q[-1])
    b,b2,c,c2,e,e2=Q[0],Q[1],Q[2],Q[3],Q[4],Q[5]
    seq=[c,c2,c,c2,b,b2,b,b2,e,e2,e,e2]; seq+=[x[:,::-1] for x in seq[8:12]]; o=Image.fromarray(np.vstack(seq).astype('u1'),'P'); assert o.size==(32,512) and np.array(o).max()<16,n
    o.putpalette(sum(map(list,pl),[])); o.save(S+'especies/'+nome+'.png',bits=4)
od=[l for l in open(S+'field_sprites.order').read().split('\n') if l and not l.startswith('especie_')]; open(S+'field_sprites.order','w').write('\n'.join(od+[n+'.nsbtx' for n in nomes])+'\n')
print(len(nomes),'bonecos; faltaram:',falta)
