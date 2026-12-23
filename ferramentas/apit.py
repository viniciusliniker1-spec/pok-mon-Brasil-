import re,textwrap
from descr import troca
S='/tmp/claude-0/s/032453793863/scratchpad/'; G='/home/user/pokemon-brasil/src/data/'
s=open(G+'items.h').read(); mv=open(G+'moves_info.h').read()
d={l.split(' ',1)[0]:l.strip().split(' ',1)[1] for l in open(S+'itd.txt')}
def md(k):
    m=re.search(r'\[MOVE_%s\] =\s*\{\s*\.name = [^\n]*\n\s*\.description = COMPOUND_STRING\(([^)]*)\)'%k,mv)
    return ''.join(re.findall(r'"([^"]*)"',m[1])).replace('\\n',' ') if m else None
def w(t):
    for n in (19,20,21,22,24):
        L=textwrap.wrap(t.replace('{POKEBLOCK}','POKEBLOCK'),n,break_long_words=False)
        if len(L)<=3: break
    else: print('longo',t)
    if n>21: print(n,L)
    return 'COMPOUND_STRING(\n            '+'\n            '.join(f'"{x}'.replace('POKEBLOCK','{POKEBLOCK}')+('\\n"' if k<len(L)-1 else '"') for k,x in enumerate(L))+')'
c=0
def f(m):
    global c
    k=m[1][5:]; t=d.pop(k,None)
    if not t and k[:3] in('TM_','HM_'): t=md(k[3:])
    if not t: return m[0]
    c+=1
    return troca(m[0],w(t))
s=re.sub(r'\n    \[(ITEM_\w+)\] =\s*\{(.*?)\n    \},',f,s,flags=re.S); open(G+'items.h','w').write(s); print(c,'sobraram',list(d))
