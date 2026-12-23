import re,textwrap
from descr import troca
S='/tmp/claude-0/s/032453793863/scratchpad/'
P='/home/user/pokemon-brasil/src/data/moves_info.h'; s=open(P).read()
d={int(l.split(' ',1)[0]):l.strip().split(' ',1)[1] for l in open(S+'mdp.txt')}; e={'MOVE_'+l.split(' ',1)[0]:l.strip().split(' ',1)[1] for l in open(S+'mdn.txt')}
q=set(int(l.split()[0]) for l in open(S+'movd.txt')); print('faltam',q-set(d),'sobram',set(d)-q)
i=[-1]
def w(t):
    L=textwrap.wrap(t,24)
    if len(L)>3: L=textwrap.wrap(t,26)
    if len(L)>3: print('longo',t)
    return 'COMPOUND_STRING(\n            '+'\n            '.join(f'"{x}'+('\\n"' if k<len(L)-1 else '"') for k,x in enumerate(L))+')'
def f(m):
    i[0]+=1; b=m[0]
    if i[0] in d: return troca(b,w(d[i[0]]))
    if m[1] in e: return troca(b,w(e[m[1]]))
    return b
n=re.sub(r'\[(MOVE_\w+)\] =\s*\{(.*?)\n    \},',f,s,flags=re.S); open(P,'w').write(n)
