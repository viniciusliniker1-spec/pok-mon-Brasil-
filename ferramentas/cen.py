# cen.py: aplica um cenário na ROM de teste e roda o emulador
import re,struct,subprocess,sys,os,json
S='/tmp/claude-0/s/032453793863/scratchpad/'; G=S+'testrom/'
_c={}
def const(n):
    if isinstance(n,int): return n
    if n[0]=="-": return 0x8000|C[n[1:]]
    return C[n]
def carrega():
    cache=S+'const.json'
    if os.path.exists(cache) and os.path.getmtime(cache)>os.path.getmtime(G+'pokeemerald.gba'): return json.load(open(cache))
    src='\n'.join(f'#include "constants/{x}.h"' for x in ('species','items','flags','vars','moves','map_groups','opponents'))
    p=subprocess.run(['arm-none-eabi-cpp','-dM','-iquote',G+'include','-I',G+'build/emerald','-DMODERN=1','-DEMERALD','-'],input='#include "global.h"\n'+src,text=True,capture_output=True,cwd=G)
    names=[m[1] for m in re.finditer(r'#define ((?:FLAG|VAR|ITEM|SPECIES|MOVE|MAP|TRAINER)_\w+) ',p.stdout)]
    q=subprocess.run(['arm-none-eabi-cpp','-P','-iquote',G+'include','-DMODERN=1','-DEMERALD','-'],input='#include "global.h"\n'+src,text=True,capture_output=True,cwd=G).stdout
    en=[]
    for e in re.findall(r'enum[^{;]*\{([^}]*)\}',q): en+=re.findall(r'\b((?:FLAG|VAR|ITEM|SPECIES|MOVE|MAP|TRAINER)_\w+)\b\s*(?:=|,|$)',e)
    names=sorted(set(names+en))
    t='#include "global.h"\n'+src+'\n'+'\n'.join(f'const int Z_{n} __attribute__((section(".z"))) = (int)({n});' for n in names)
    open(S+'z.c','w').write(t)
    for _ in range(6):
        r=subprocess.run(['arm-none-eabi-gcc','-fmax-errors=0','-w','-c','-mthumb','-mcpu=arm7tdmi','-mabi=aapcs-linux','-fno-toplevel-reorder','-iquote',G+'include','-DMODERN=1','-DEMERALD','-o',S+'z.o',S+'z.c'],capture_output=True,text=True,cwd=G)
        if not r.returncode: break
        bad=set(int(x) for x in re.findall(r'z\.c:(\d+):\d+: error',r.stderr)); t='\n'.join(l for k,l in enumerate(t.split('\n'),1) if k not in bad); open(S+'z.c','w').write(t)
    else: print(r.stderr[:800]); sys.exit(1)
    subprocess.run(['arm-none-eabi-objcopy','-O','binary','-j','.z',S+'z.o',S+'z.bin'],check=True)
    d=open(S+'z.bin','rb').read(); ns=re.findall(r'const int Z_(\w+)',t); v=struct.unpack(f'<{len(ns)}i',d)
    c=dict(zip(ns,v)); json.dump(c,open(cache,'w')); return c
C=carrega()
def roda(nome,passos,mode=2,mapa=None,x=0,y=0,gender=0,lvl=50,elvl=50,party=(),enemy=0,held=0,flags=(),vars={},items=(),moves=(),trainer=0,nada=0):
    r=bytearray(open(G+'pokeemerald.gba','rb').read()); o=r.index(b'BRCFG01\0')
    g=n=0
    if mapa: m=const(mapa); g,n=m>>8,m&255
    L=lambda a,k:[const(z) for z in a]+[0]*(k-len(a))
    vv=sum([[const(a),b] for a,b in vars.items()],[]); vv+=[0]*(40-len(vv))
    b=struct.pack('<8sBBbbbbBB',b'BRCFG01\0',mode,gender,g,n,x,y,lvl,elvl)
    b+=struct.pack('<6H4H40H40H12H4H',*L(party,6),const(enemy),const(held),const(trainer),nada,*L(flags,40),*vv,*L(items,12),*L(moves,4))
    r[o:o+len(b)]=b; p=f'{S}v/{nome}.gba'; open(p,'wb').write(r)
    subprocess.run([S+'h',p,f'{S}v/{nome}_']+passos,timeout=110); os.remove(p)
def folha(nome,fs,cols=4):
    from PIL import Image
    W=Image.new('RGB',(240*cols,160*(-(-len(fs)//cols))))
    for i,f in enumerate(fs): W.paste(Image.open(f'{S}v/{f}.ppm'),(i%cols*240,i//cols*160))
    W.save(f'{S}v/{nome}.png')
