# robo.py: joga uma conversa até o fim lendo a memória do jogo e devolve a transcrição
import subprocess,re,os,sys
import cen
from cen import S,G,roda
def syms():
    d={}
    for l in subprocess.run(['arm-none-eabi-nm',G+'pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines():
        a,_,n=l.partition(' ')[0],0,l.split()[-1]; d[n]=a
    return ' '.join(d[k] for k in ('sGlobalScriptContextStatus','gTasks','Task_HandleScrollingMultichoiceInput','Task_HandleYesNoInput','gStringVar4','gSpecialVar_0x8008','gSpecialVar_0x8009','gBattleTypeFlags','Task_HandleMultichoiceInput'))
os.environ['SYM']=syms(); inv={}
for l in open('/home/user/pokemon-brasil/charmap.txt',encoding='utf8'):
    m=re.match(r"'(.|\\')'\s*=\s*([0-9A-F]{2})\s*(@.*)?$",l.strip())
    if m: inv.setdefault(int(m[2],16),m[1][-1])
def dec(h):
    b=bytes.fromhex(h); o='';i=0
    while i<len(b):
        c=b[i]
        if c==0xFC: i+=3; continue
        if c==0xFA: o+='¶'; i+=1; continue
        if c==0xFB: o+=' / '
        elif c==0xFE: o+='¶'
        else: o+=inv.get(c,'?')
        i+=1
    return o
def joga(nome,passos,**k):
    import struct
    saida=[]; real=subprocess.run
    class P:                       # desvia só a chamada do emulador desta conversa
        @staticmethod
        def run(a,**kw):
            r=real([S+'h2']+a[1:],capture_output=True,text=True,timeout=170); saida.append(r.stdout); return r
    ns=dict(roda.__globals__); ns['subprocess']=P; import types
    types.FunctionType(roda.__code__,ns,'roda',roda.__defaults__)(nome,passos,**k)
    out=[]
    for l in saida[0].splitlines(): out.append(dec(l[1:]) if l[0]=='T' and l[:5]!='TEMPO' else {'M':'  >> opção ','Y':'  >> sim/não ','F':'[','t':'','E':''}.get(l[0],'')+l[1:] if l[0] in 'MY' else '['+l+']')
    return '\n'.join(out)
