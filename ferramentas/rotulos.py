# metatiles citados pelo código/roteiros do jogo: diz quais mudaram de desenho em relação ao original
from cid import *
import re
T=open(G+'include/constants/metatile_labels.h').read(); R=collections.defaultdict(dict)
for n,v in re.findall(r'#define (METATILE_\w+)\s+(0x[0-9A-Fa-f]+)',T): R[n.split('_')[1].lower()][n]=int(v,16)
PAST=dict(mauville=['mauville','faisca_rotas'],sootopolis=['sootopolis'],lilycove=['lilycove'],fortree=['fortree'],fallarbor=['fallarbor'],lavaridge=['lavaridge'],mossdeep=['mossdeep'],pacifidlog=['pacifidlog'],evergrande=['ever_grande'],rustboro=['rustboro'],slateport=['slateport'],dewford=['dewford'],petalburg=['petalburg'])
def pede(k): return {i for i in R[k].values() if i>=512}
def bl(f): a=np.array(Image.open(f))&15; h,w=a.shape; return a.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8)
if __name__=='__main__':
    for k,ds in PAST.items():
        if k not in R: print(k,'sem rótulos'); continue
        o='data/tilesets/secondary/%s/'%dict(evergrande='ever_grande').get(k,k); t0=bl(io.BytesIO(g0(o+'tiles.png'))); m0=np.frombuffer(g0(o+'metatiles.bin'),'<u2').reshape(-1,8); a0=np.frombuffer(g0(o+'metatile_attributes.bin'),'<u2')
        for d in ds:
            D=G+f'data/tilesets/secondary/{d}/'; t1=bl(D+'tiles.png'); m1=np.fromfile(D+'metatiles.bin','<u2').reshape(-1,8); a1=np.fromfile(D+'metatile_attributes.bin','<u2'); ruim=[]
            for n,i in R[k].items():
                j=i-512
                if j<0: continue
                ok=j<len(m1) and a0[j]==a1[j]
                for u,v in zip(m0[j],m1[j]) if ok else ():
                    p,q=int(u)&1023,int(v)&1023; ok&=(u>>12==v>>12) and (p==q if p<512 or q<512 else (p-512<len(t0) and q-512<len(t1) and (t0[p-512]==t1[q-512]).all()))
                if not ok: ruim.append((n[9:],hex(i)))
            print(d,len(R[k]),'rótulos; mudaram:',ruim)
