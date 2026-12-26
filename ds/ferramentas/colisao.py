"""colisao.py: acha um quadrado livre e alcançável para um personagem novo num mapa do DS (lê os mapas já montados em build/)"""
import struct,json,re,os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def narc(p):
    d=open(p,'rb').read(); o=16; n=struct.unpack_from('<I',d,o+8)[0]; t=[struct.unpack_from('<II',d,o+12+8*i) for i in range(n)]
    o+=struct.unpack_from('<I',d,o+4)[0]; o+=struct.unpack_from('<I',d,o+4)[0]; return [d[o+8+a:o+8+b] for a,b in t]
L=narc(D+'build/res/field/mapmodels/data/land_data.narc'); G=json.load(open(D+'res/field/maps/groups.json')); C={}
def celas(m):
    """quadrados do mapa: {(x,z): valor}"""
    if m in C: return C[m]
    g=json.load(open(D+f'res/field/maps/{m}/header.json'))['mapGroup']; g=next(x for x in G if x['id']==g); h='MAP_HEADER_'+m.upper(); r={}
    for i,l in enumerate(g['maps']):
        for j,k in enumerate(l):
            if g['headers'] and g['headers'][i][j]!=h: continue
            n=re.search(r'(\d+)$',str(k))
            if not n or int(n[1])>=len(L): continue
            b=struct.unpack_from('<1024H',L[int(n[1])],16)
            for q in range(1024): r[(j*32+q%32,i*32+q//32)]=b[q]
    assert r,m; C[m]=r; return r
def anda(v): return not v&0x8000 and v&255 in (0,2,3,8,0xB,0xC,0x21,0xA0,0xA1,0xA4,0xA8,0xA9)
def ilha(m):
    c=celas(m); liv={p for p,v in c.items() if anda(v)}; best=set()
    while liv:
        f=[liv.pop()]; s=set(f)
        while f:
            x,z=f.pop()
            for q in((x+1,z),(x-1,z),(x,z+1),(x,z-1)):
                if q in liv: liv.discard(q); s.add(q); f.append(q)
        if len(s)>len(best): best=s
    return best
I={}
def ocupa(J): return [(o['x'],o['z']) for o in J['object_events']],[(w['x'],w['z']) for w in J.get('warp_events',[])]+[(b['x'],b['z']) for b in J.get('bg_events',[])],[(c['x'],c['z'],c.get('width',1),c.get('length',1)) for c in J.get('coord_events',[])]
def bom(m,J,x,z,dist,chao,folga):
    c=celas(m); i=I.setdefault(m,ilha(m)); ob,wp,co=ocupa(J)
    if (x,z) not in i or c[(x,z)]&255 not in chao: return False
    if folga and not all((x+a,z+b) in i for a in(-1,0,1) for b in(-1,0,1)): return False
    return all(abs(x-a)+abs(z-b)>dist for a,b in ob) and all(abs(x-a)+abs(z-b)>2 for a,b in wp) and not any(a-1<=x<=a+w and b-1<=z<=b+l for a,b,w,l in co)
CHAO=(0,0x21,8,0xC,0xA8)
def lugar(m,J,fx,fz,chao=None,livre=1):
    c=celas(m); X=[p[0] for p in c]; Z=[p[1] for p in c]; x0=min(X)+fx*(max(X)-min(X)); z0=min(Z)+fz*(max(Z)-min(Z))
    for folga in(True,False):
        for x,z in sorted(c,key=lambda p:(p[0]-x0)**2+(p[1]-z0)**2):
            if bom(m,J,x,z,3,chao or CHAO,folga): return x,z
    raise SystemExit('sem lugar em '+m)
def perto(m,J,x0,z0):
    for x,z in sorted(celas(m),key=lambda p:abs(p[0]-x0)+abs(p[1]-z0)):
        if bom(m,J,x,z,0,CHAO+(2,),False): return x,z
def ve(m,J=None):
    c=celas(m); X=[p[0] for p in c]; Z=[p[1] for p in c]; ob=dict(((o['x'],o['z']),o.get('id','LOCALID_?')[8:9]) for o in (J or {'object_events':[]})['object_events'])
    for z in range(min(Z),max(Z)+1): print('%4d '%z+''.join(ob.get((x,z),'?') if (x,z) in ob else ' ' if (x,z) not in c else '.' if anda(c[(x,z)]) and c[(x,z)]&255!=2 else 'g' if c[(x,z)]&255==2 and not c[(x,z)]&0x8000 else '#' for x in range(min(X),max(X)+1)))
PEDRAS=(17,7)
if __name__=='__main__':
    import sys; m=sys.argv[1]; J=json.load(open(D+f'res/field/maps/{m}/events.json')); ve(m,J)
