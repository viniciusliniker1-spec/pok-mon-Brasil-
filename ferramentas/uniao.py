# textos da sala sem fio (src/data/union_room.h): rotulo=texto
import re
from pt import wrap
p='/home/user/pokemon-brasil/src/data/union_room.h'; t=open(p).read(); n=0; feitos=set()
for l in open('uniao.txt'):
    k,v=l.rstrip('\n').split('=',1)
    ms=list(re.finditer(r'const u8 \w*?[tT]ext_'+k+r'(?:\[[^\]]*\])+ = _\("([^"]*)"\)',t))
    if not ms: print('SEM',k); continue
    m=ms[0]; o=m[1]; fim=re.search(r'((?:\{PAUSE 60\}|\\[pnl])*)$',o)[1]
    if re.sub(r'[^{]','',re.sub(r'\{(?:PAUSE|PLAYER|CLEAR)[^}]*\}','',o))!=re.sub(r'[^{]','',re.sub(r'\{(?:PAUSE|PLAYER|CLEAR)[^}]*\}','',v)): print('VAR',k,o,v)
    q=[]
    for par in v.split(' / '):
        ls=wrap(par,206); q.append(''.join(x+('' if i==len(ls)-1 else '\\n' if i==0 else '\\l') for i,x in enumerate(ls)))
        if '\\n ' in o: q[-1]=q[-1].replace('\\n','\\n')
    s='\\p'.join(q)
    if k in('BButtonCancel','ChooseJoinCancel'): s=v
    t=t[:m.start(1)]+s+fim+t[m.end(1):]; n+=1; feitos.add(m.start())
open(p,'w').write(t); print(n)
