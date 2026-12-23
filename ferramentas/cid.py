# cid.py: base para redesenhar cidades. Reaproveita os espaços de tiles/metatiles que só a cidade usava,
# sem mexer no que outros mapas do mesmo cenário precisam. Sempre parte do original no git.
from cen_br import *
import collections
hx=lambda c:[int(c[k:k+2],16) for k in(0,2,4)]
class Cid:
    def __init__(s,layout_id,ts,dirname,anim,portas,livres):
        s.D=f'data/tilesets/secondary/{dirname}/'; s.dn=dirname; s.id=layout_id; s.l=LY[layout_id]; s.livres=livres
        im=Image.open(io.BytesIO(g0(s.D+'tiles.png'))); a=np.array(im)&15; h,w=a.shape
        s.t0=a.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8)
        s.m0=np.frombuffer(g0(s.D+'metatiles.bin'),'<u2').reshape(-1,8); s.a0=np.frombuffer(g0(s.D+'metatile_attributes.bin'),'<u2')
        s.pm=np.fromfile(G+'data/tilesets/primary/general/metatiles.bin','<u2').reshape(-1,8); s.pa=np.fromfile(G+'data/tilesets/primary/general/metatile_attributes.bin','<u2')
        s.g=np.frombuffer(g0(s.l['blockdata_filepath']),'<u2').reshape(s.l['height'],s.l['width']).copy(); s.h,s.w=s.g.shape; s.orig=s.g.copy()
        s.fixos=set(portas)
        for l in LY.values():
            if l.get('secondary_tileset')!=ts: continue
            for f in('blockdata_filepath','border_filepath'):
                if l['id']==layout_id and f[0]=='b' and 'blockdata' in f: continue
                d=subprocess.run(['git','-C',G,'show','09791b20:'+l[f]],capture_output=True).stdout
                s.fixos|=set(int(x) for x in np.frombuffer(d,'<u2')&1023 if x&1023>=512)
        s.anim=set(anim)|set(range(504,512))   # 504-511: o jogo usa para animar portas
        s.novos={}; s.lista=[]; s.pals={}
        s.v=[[None]*s.w for _ in range(s.h)]       # metatile novo por célula: (8 entradas, atributo); None = original
    def ent(s,i): return [int(v) for v in (s.pm[i] if i<512 else s.m0[i-512])]
    def atr(s,i): return int(s.pa[i] if i<512 else s.a0[i-512])
    def cel(s,x,y): return s.v[y][x] or (s.ent(int(s.g[y,x])&1023),s.atr(int(s.g[y,x])&1023))
    def tn(s,b,p):
        """tile novo (matriz 8x8) -> entrada simbólica"""
        if not b.any(): return 0
        for f,q in((0,b),(1024,b[:,::-1]),(2048,b[::-1]),(3072,b[::-1,::-1])):
            k=q.tobytes()
            if k in s.novos: return ('n',s.novos[k],f,p)
        s.novos[b.tobytes()]=len(s.lista); s.lista.append(b.copy()); s.pt=getattr(s,'pt',[])+[p]; return ('n',len(s.lista)-1,0,p)
    def fatia(s,a,p): return [s.tn(a[i:i+8,j:j+8],p) for i in(0,8) for j in(0,8)]
    def troca_chao(s,mapa):
        """mapa: função (x,y,k,entrada)->entrada nova ou None, aplicada à camada de baixo"""
        for y in range(s.h):
            for x in range(s.w):
                e,at=s.cel(x,y); n=[(mapa(x,y,k,v) if k<4 else None) for k,v in enumerate(e)]
                if any(q is not None for q in n): s.v[y][x]=([v if q is None else q for v,q in zip(e,n)],at)
    def chao(s,x,y,e,at=0,livre=None):
        s.v[y][x]=(list(e)+[0]*4,at)
        if livre is not None: s.g[y,x]=s.g[y,x]&0x3ff|(0x3000 if livre else 0x3400)
    def base(s,x,y): return s.cel(x,y)[0][:4]
    def poe(s,a,p,x,y,porta=(),frente=0,solido=None):
        """desenha a (múltiplo de 16) a partir da célula x,y. frente = nº de linhas que passam na frente do jogador
        solido: None mantém a colisão original; True bloqueia as partes que não são de frente"""
        h,w=a.shape
        for j in range(h//16):
            for i in range(w//16):
                b=a[j*16:j*16+16,i*16:i*16+16]; X,Y=x+i,y+j
                if not b.any() or not(0<=X<s.w and 0<=Y<s.h): continue
                f=j<frente or (solido is None and not(s.g[Y,X]>>10&3))
                e=s.fatia(b,p); c=s.base(X,Y) if (b==0).any() else [0]*4
                if any(q==0 for q in e) is False and (b!=0).all(): c=[0]*4
                at=(0x1069 if (i,j) in porta else (0 if f else 0x1000))
                s.v[Y][X]=(list(c)+e,at)
                if solido and not f: s.g[Y,X]=s.g[Y,X]&0x3ff|0x3400
    def grava(s,saida=None,extra=(),forca=None,filtro=None,mapa=True,restr=()):
        '''saida: outro diretório de cenário; extra: metatiles que não podem ser usados; forca: ids já decididos em outro cenário;
        filtro(x,y): só estas células precisam existir aqui; mapa: grava também o mapa'''
        D=f'data/tilesets/secondary/{saida}/' if saida else s.D; dn=saida or s.dn; V=[[c if filtro is None or filtro(x,y) else None for x,c in enumerate(l)] for y,l in enumerate(s.v)]+[getattr(s,'vb',[])]
        usados=set(s.fixos)
        for y in range(s.h):
            for x in range(s.w):
                i=int(s.g[y,x])&1023
                if s.v[y][x] is None and i>=512: usados.add(i)
        ti=set(range(0)); 
        for i in usados:
            if i-512<len(s.m0): ti|={int(v)&1023 for v in s.m0[i-512] if int(v)&1023>=512}
        for l in V:
            for c in l:
                if c: ti|={v&1023 for v in c[0] if isinstance(v,int) and v&1023>=512}
        ti|={512+i for i in s.anim}; tl=[i for i in range(512,1024) if i not in ti]
        T=np.zeros((512,8,8),np.uint8); T[:len(s.t0)]=s.t0
        for i in tl: T[i-512]=0
        us=set()
        for l in V:
            for c in l:
                if c: us|={v[1] for v in c[0] if not isinstance(v,int)}
        # junta peças quase iguais (poucos pixels de diferença) até caber
        jt=0; lim=1; troca={}
        while len(us)>len(tl)-2 and lim<=24:
            U=sorted(us); X=np.array([s.lista[k] for k in U]).reshape(len(U),-1); PT=np.array([s.pt[k] for k in U])
            PL={p:np.array([hx(c) for c in s.pals[p]]) if p in s.pals else pal(G+s.D+f'palettes/{p:02d}.pal').astype(int) for p in set(PT.tolist())}; Y=np.array([PL[p][x] for p,x in zip(PT,X)]).astype(float)
            cnt=collections.Counter(v[1] for l in V for c in l if c for v in c[0] if not isinstance(v,int))
            for i in range(len(U)):
                if len(us)<=len(tl)-2: break
                if U[i] not in us: continue
                d=np.sqrt(((Y-Y[i])**2).sum(2)).sum(1)/80+((X==0)!=(X[i]==0)).sum(1)*20+(PT!=PT[i])*999; d[i]=999
                for j in np.argsort(d):
                    if d[j]>lim: break
                    if U[j] in us:
                        a_,b_=(U[i],U[j]) if cnt[U[i]]<=cnt[U[j]] else (U[j],U[i]); troca[a_]=b_; us.discard(a_); jt+=1; break
            lim+=1
        def raiz(k):
            while k in troca: k=troca[k]
            return k
        if troca:
            print('peças juntadas',jt,'até',lim-1,'(medida de diferença)')
            for l in V:
                for i,c in enumerate(l):
                    if c: l[i]=([v if isinstance(v,int) else (v[0],raiz(v[1]),v[2],v[3]) for v in c[0]],c[1])
            assert filtro is None,'faixa sem espaço'
            s.v=V[:s.h]
        assert len(us)<=len(tl),('tiles',len(us),len(tl)); nm={}
        for k,i in zip(sorted(us),tl): T[i-512]=s.lista[k]; nm[k]=i
        M=np.zeros((512,8),np.uint16); M[:len(s.m0)]=s.m0; A=np.zeros(512,np.uint16); A[:len(s.a0)]=s.a0
        ml=[i for i in range(512,1024) if i not in usados and i not in extra]; tot=len(ml); C={}; g=s.g.copy()
        if restr:       # faixas vistas de outros cenários: escolhe antes os ids que estão livres lá também
            pr={}
            for y in range(s.h):
                for x in range(s.w):
                    if V[y][x]: k=(tuple(V[y][x][0]),V[y][x][1]); pr.setdefault(k,set()).update(*[fx for f,fx in restr if f(x,y)])
            forca={}
            for k in sorted(pr,key=lambda k:-len(pr[k])): i=next(i for i in ml if i not in pr[k]); ml.remove(i); forca[k]=i
        def mete(c):
            k=(tuple(c[0]),c[1])
            if k not in C:
                e=[v if isinstance(v,int) else nm[v[1]]|v[2]|v[3]<<12 for v in c[0]]
                if forca is None: assert ml,'metatiles'; C[k]=ml.pop(0)
                else: C[k]=forca[k]
                M[C[k]-512]=e; A[C[k]-512]=c[1]
            return C[k]
        for y in range(s.h):
            for x in range(s.w):
                if V[y][x]: g[y,x]=g[y,x]&0xfc00|mete(V[y][x])
        if V[-1]: np.array([mete(c)|0x400 for c in V[-1]],'<u2').tofile(G+s.l['border_filepath'])
        n=max([i-512 for i in ti]+[i-512 for i in nm.values()])+1; n=max(n,len(s.t0) if 0 else n); rows=-(-n//16); a=np.zeros((rows*8,128),np.uint8)
        for i in range(n): a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=T[i]
        im=Image.fromarray(a,'P'); im.putpalette(sum([[i*17]*3 for i in range(16)],[])+[0]*720); im.save(G+D+'tiles.png',bits=4)
        q=max([len(s.m0)]+[i-511 for i in C.values()]); M[:q].astype('<u2').tofile(G+D+'metatiles.bin'); A[:q].astype('<u2').tofile(G+D+'metatile_attributes.bin')
        for i,p in s.pals.items():
            assert i in s.livres and len(p)==16,(i,len(p)); open(G+D+f'palettes/{i:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(hx(c)) for c in p))
        p=G+'src/data/tilesets/graphics.h'; t=open(p).read(); t=re.sub('('+dn+r'/tiles\.png", "\.4bpp[^"]*", "-num_tiles )\d+',lambda m:m[1]+str(n),t); open(p,'w').write(t)
        if mapa: g.astype('<u2').tofile(G+s.l['blockdata_filepath'])
        print(s.id,dn,'tiles novos',len(us),'de',len(tl),'| metatiles novos',len(C),'de',tot,'| total tiles',n); return C
