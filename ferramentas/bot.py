import subprocess,struct,re,json,os,collections
S='/tmp/claude-0/s/032453793863/scratchpad/'; G=S+'testrom/'
TAM,OFF=0x24,0x10
A,B,SEL,ST,R_,L_,U,D=1,2,4,8,16,32,64,128
SY={}
for l in open(G+'pokeemerald.map'):
    m=re.match(r'\s+0x([0-9a-f]{8})\s+(\w+)$',l)
    if m: SY.setdefault(m[2],int(m[1],16))
_g=json.load(open(G+'data/maps/map_groups.json')); GN=_g['group_order']
def mapa_nome(g,n): return _g[GN[g]][n]
class Bot:
    def __init__(s,rom=G+'pokeemerald.gba'):
        s.p=subprocess.Popen([S+'h2',rom],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); s.log=[]
    def c(s,t): s.p.stdin.write(t+'\n'); s.p.stdin.flush(); return s.p.stdout.readline().strip()
    def k(s,k,n=1): s.c(f'k {k} {n}')
    def tap(s,k,w=12): s.k(k,4); s.k(0,w)
    def shot(s,n): s.c(f's {S}v/{n}.ppm')
    def rd(s,a,n): return bytes.fromhex(s.c(f'r {a} {n}'))
    def u32(s,a): return struct.unpack('<I',s.rd(a,4))[0]
    def pos(s):
        b=s.u32(SY['gSaveBlock1Ptr']); d=s.rd(b,6); x,y=struct.unpack('<hh',d[:4]); return x,y,d[4],d[5]
    def mapa(s): x,y,g,n=s.pos(); return mapa_nome(g,n)
    def cb2(s): return s.u32(SY['gMain']+4)&~1
    def campo(s): return s.cb2()==SY['CB2_Overworld']
    def luta(s): return s.cb2()==SY['BattleMainCB2']
    def objs(s):
        d=s.rd(SY['gObjectEvents'],TAM*16); r=[]
        for i in range(16):
            o=d[i*TAM:i*TAM+TAM]
            if o[0]&1: r.append((i,)+struct.unpack('<hh',o[OFF:OFF+4])+(o[0]>>5&1,))
        return r
    def grade(s):
        a=SY['gBackupMapLayout']; w,h,p=struct.unpack('<iiI',s.rd(a,12)); d=s.rd(p,w*h*2)
        return w,h,struct.unpack(f'<{w*h}H',d)
    def rota(s,dest,evita=()):
        w,h,g=s.grade(); x,y,*_=s.pos(); oc={(a-7,b-7) for i,a,b,_ in s.objs() if (a-7,b-7)!=(x,y)}|set(evita)
        q=collections.deque([(x,y)]); pr={(x,y):None}
        while q:
            c=q.popleft()
            if c==dest: break
            for k,dx,dy in ((U,0,-1),(D,0,1),(L_,-1,0),(R_,1,0)):
                n=(c[0]+dx,c[1]+dy); X,Y=n[0]+7,n[1]+7
                if n in pr or not(0<=X<w and 0<=Y<h): continue
                m=g[X+Y*w]; e0=g[c[0]+7+(c[1]+7)*w]>>12; e=m>>12
                if n!=dest and (m>>10&3 or n in oc): continue
                if e0 and e and e0!=e and 15 not in (e,e0): continue
                pr[n]=(c,k); q.append(n)
        if dest not in pr: return None
        r=[]; c=dest
        while pr[c]: r.append(pr[c][1]); c=pr[c][0]
        return r[::-1]
    def passo(s,k):
        a=s.pos()
        for _ in range(24):
            s.k(k,1)
            if s.pos()!=a: break
        else: s.k(0,2); return False
        s.k(0,16); return True
    def ate(s,x,y,max=60,A_=True):
        """anda até (x,y) no mapa atual; passa diálogos e lutas"""
        m0=s.pos()[2:]; falha=0
        for _ in range(max*6):
            if s.pos()[2:]!=m0: return True
            if s.pos()[:2]==(x,y): return True
            if not s.campo(): s.resolve(); continue
            r=s.rota((x,y))
            if not r: s.tap(A if A_ else B,20); falha+=1
            elif s.passo(r[0]): falha=0
            else: s.tap(A if falha%2 else B,20); falha+=1
            if falha>max: return False
        return False
    def resolve(s,n=400):
        for i in range(n):
            if s.campo(): s.k(0,30); 
            if s.campo(): return
            s.tap(A,14)
    def fala(s,n=12,k=A):
        for _ in range(n): s.tap(k,24)
    def vira(s,k): s.k(k,3); s.k(0,12)
    def info(s): return s.mapa(),s.pos()[:2],'campo' if s.campo() else 'luta' if s.luta() else hex(s.cb2())
