# mapa.py: desenha mapas/metatiles do jogo em PNG
import json,struct,re,sys,numpy as np
from PIL import Image
import os; G=os.environ.get('JOGO','/home/user/pokemon-brasil').rstrip('/')+'/'; LY={l['id']:l for l in json.load(open(G+'data/layouts/layouts.json'))['layouts'] if l}
def pal(p):
    L=open(p).read().split('\n')[3:19]; return np.array([list(map(int,l.split())) for l in L],dtype=np.uint8)
def tsdir(n,sec):
    x=re.sub(r'(?<!^)(?=[A-Z])','_',n[9:]).lower(); return G+f'data/tilesets/{"secondary" if sec else "primary"}/{x}/'
def tiles(d):
    a=np.array(Image.open(d+'tiles.png').convert('P')) if Image.open(d+'tiles.png').mode=='P' else np.array(Image.open(d+'tiles.png'))
    a=a&15; h,w=a.shape; return a.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8)
class TS:
    def __init__(s,prim,sec):
        s.dp,s.ds=tsdir(prim,0),tsdir(sec,1); a,b=tiles(s.dp),tiles(s.ds)
        s.t=np.zeros((1024,8,8),np.uint8); s.t[:min(512,len(a))]=a[:512]; s.t[512:512+min(512,len(b))]=b[:512]
        s.p=[pal(s.dp+f'palettes/{i:02d}.pal') for i in range(6)]+[pal(s.ds+f'palettes/{i:02d}.pal') for i in range(6,13)]+[np.zeros((16,3),np.uint8)]*3
        ma=np.fromfile(s.dp+'metatiles.bin','<u2').reshape(-1,8); mb=np.fromfile(s.ds+'metatiles.bin','<u2').reshape(-1,8)
        s.m=np.zeros((1024,8),np.uint16); s.m[:len(ma)]=ma; s.m[512:512+len(mb)]=mb; s.nb=len(mb); s.na=len(ma); s.c={}
    def mt(s,i):
        if i in s.c: return s.c[i]
        o=np.zeros((16,16,3),np.uint8)+s.p[0][0]
        for k,v in enumerate(s.m[i]):
            t=s.t[v&1023]; 
            if v&1024: t=t[:,::-1]
            if v&2048: t=t[::-1]
            y,x=(k%4)//2*8,k%2*8; q=s.p[v>>12][t]; mk=t>0; o[y:y+8,x:x+8][mk]=q[mk]
        s.c[i]=o; return o
def layout(id):
    l=LY[id]; return l,np.fromfile(G+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])
def desenha(id,g=None,num=False):
    l,m=layout(id); m=m if g is None else g; ts=TS(l['primary_tileset'],l['secondary_tileset'])
    return Image.fromarray(np.vstack([np.hstack([ts.mt(int(v)&1023) for v in r]) for r in m]))
def folha_mt(ts,ids,cols=16,z=2):
    from PIL import ImageDraw
    rows=-(-len(ids)//cols); W=Image.new('RGB',(cols*(16*z+4),rows*(16*z+12)),'black'); d=ImageDraw.Draw(W)
    for k,i in enumerate(ids):
        x,y=k%cols*(16*z+4),k//cols*(16*z+12); W.paste(Image.fromarray(ts.mt(i)).resize((16*z,16*z),0),(x,y+10)); d.text((x,y-1),f'{i:x}',fill='yellow')
    return W
