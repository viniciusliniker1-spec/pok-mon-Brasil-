import re,glob,subprocess
G='/home/user/pokemon-brasil/'
M={}
for l in open('trp/nomes.txt'):
    for x in l.strip().split(';'):
        a,b=x.split('='); M[a]=b
        if len(b)>10: print('LONGO',b)
# nomes já usados por personagens importantes não entram em textos
p=G+'src/data/trainers.party'; s=open(p).read(); base=set(re.findall(r'^Name: (.+)$',s,re.M))
print('sem mapa',sorted(base-set(M)))
import collections
c=0
def r(m):
    global c; c+=1; return 'Name: '+M.get(m[1],m[1])
s=re.sub(r'^Name: (.+)$',r,s,flags=re.M); open(p,'w').write(s)
ex={'Red','Leaf','Hope','Rose','Dusty','Ed','Chip','Autumn','Daisy','Violet','Pat','Dale','Mark','Lucy','Greta','Spenser','Noland','Tucker','Brandon','Anabel','Grace','Shelby','Stan','Karen','Lola','Steve','Ben','Will','Alan','Alberto','Victor','Vivi','Vicky','Alice','Wade','Lucas'}
q={a:b for a,b in M.items() if a!=b and a not in ex}
rx=re.compile(r'\b('+'|'.join(sorted((re.escape(k) for k in q),key=len,reverse=True))+r')\b'); hits=collections.Counter()
frlg=re.compile(r'_Frlg')
for f in glob.glob(G+'data/maps/*/scripts.inc')+glob.glob(G+'data/text/*.inc')+glob.glob(G+'data/scripts/*.inc'):
    if '_Frlg' in f or 'frlg' in f: continue
    t=open(f).read(); 
    def L(m):
        def z(k): hits[k[1]]+=1; return q[k[1]]
        return rx.sub(z,m[0])
    n=re.sub(r'\.string "[^"]*"',L,t)
    if n!=t: open(f,'w').write(n)
print('trocados',c,'nos textos',sum(hits.values()),dict(hits.most_common(400)))
