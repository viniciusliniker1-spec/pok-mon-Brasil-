# acha pontos abertos perto de mato/água/caverna
import json,re,struct,sys,numpy as np
G='/home/user/pokemon-brasil/'
L={l['id']:l for l in json.load(open(G+'data/layouts/layouts.json'))['layouts'] if l.get('id')}
hd=open(G+'src/data/tilesets/headers.h').read(); mt=open(G+'src/data/tilesets/metatiles.h').read()
def at(ts):
    a=re.search(re.escape(ts)+r' =\s*\{.*?metatileAttributes = (\w+)',hd,re.S)[1]; f=re.search(re.escape(a)+r'\[\] = INC\w+\("([^"]+)"',mt)[1]
    return np.fromfile(G+f,'<u2')&255
def info(m):
    j=json.load(open(G+f'data/maps/{m}/map.json')); l=L[j['layout']]; w,h=l['width'],l['height']; d=np.fromfile(G+l['blockdata_filepath'],'<u2').reshape(h,w); a,b=at(l['primary_tileset']),at(l['secondary_tileset'])
    t=d&1023; bh=np.array([[a[x] if x<512 and x<len(a) else b[x-512] if x-512<len(b) else 0 for x in r] for r in t]); return j,bh,(d>>10)&3
if __name__=='__main__':
    for m in sys.argv[1:]:
        j,bh,c=info(m); best=[]
        for y in range(5,bh.shape[0]-5):
            for x in range(7,bh.shape[1]-7):
                q=(slice(y-4,y+5),slice(x-6,x+7)); r=c[y,x-5:x+6]
                if (r==0).all() and all(abs(o['x']-x)+abs(o['y']-y)>5 for o in j['object_events'] or []): best.append((int(np.isin(bh[q],(2,3)).sum()),x,y,int(bh[y,x])))
        print(m,j['id'],sorted(best)[-3:], 'compor.',np.unique(bh)[:12])
