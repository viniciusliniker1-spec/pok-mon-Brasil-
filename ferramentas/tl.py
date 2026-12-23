# tl.py < texto: "## arquivo [largura]" e "linha tradução" ( / = parágrafo, | = quebra )
import sys,re
sys.path.insert(0,'/tmp/claude-0/s/032453793863/scratchpad')
from ingles import G
W0=36
def tam(s): return len(re.sub(r'\{(STR_VAR_\d|DYNAMIC \d|PLAYER)\}','X'*10,s).replace('{POKEBLOCK}','POKéBLOCO')) if '{' in s else len(s)
def quebra(t,w,c):
    out=[]
    for p in t.split(' / '):
        ls=[]
        for q in p.split('|'):
            l=''
            for x in q.split(' '):
                if l and tam(re.sub(r'\{(COLOR|PAUSE|PLAY|RES|LV|UP)[^}]*\}','',l+' '+x))>w: ls.append(l); l=x
                else: l=(l+' '+x) if l else x
            ls.append(l)
        out.append(ls)
    return out
blocos={}; cur=None
for l in sys.stdin:
    l=l.rstrip('\n')
    if l.startswith('## '): a=l.split(); cur=(a[1],int(a[2]) if len(a)>2 else W0); blocos[cur]={}
    elif l.strip(): n,t=l.split(' ',1); blocos[cur][int(n)]=t
for (f,w),d in blocos.items():
    t=open(G+f).read(); us=set(); R=[]
    for m in re.finditer(r'((?:\.string\s*"[^"\n]*"\s*)+|(?:COMPOUND_STRING|_)\(\s*(?:"[^"\n]*"\s*)+\))',t):
        n=t[:m.start()].count('\n')+1
        if n in d: us.add(n); R.append((m,d[n]))
    for m,x in reversed(R):
        ps=quebra(x,w,0); old=m[0]
        if old.startswith('.string'):
            rows=[]
            for i,ls in enumerate(ps):
                for j,l in enumerate(ls):
                    fim=('$' if i==len(ps)-1 else '\\p') if j==len(ls)-1 else ('\\n' if j==0 else '\\l')
                    rows.append(l+fim)
            tail=re.search(r'\s*$',old)[0]
            new='\n\t'.join('.string "'+r+'"' for r in rows)+tail
        else:
            s='\\p'.join(('\\n'.join(ls[:2])+''.join('\\l'+z for z in ls[2:])) for ls in ps)
            olds=''.join(re.findall(r'"([^"]*)"',old))
            if olds.endswith('\\p') : s+='\\p'
            new=re.match(r'\w+\(',old)[0]+'"'+s+'")'
            if len(ps[0])>max(2,olds.count('\\n')+1) and '\\p' not in olds and '\\l' not in olds: print('LONGO',f,s)
        t=t[:m.start()]+new+t[m.end():]
    open(G+f,'w').write(t); print(f,len(us),'faltou' if set(d)-us else '',sorted(set(d)-us))
