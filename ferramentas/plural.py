import re
P='/home/user/pokemon-brasil/src/data/items.h'; s=open(P).read()
INV={'Super','Hiper','Ultra','Poké','Mega','X','Mais','Exp.','Esp.','Atq.','Def.','MT','MO','Antiparalisia'}
STOP={'de','do','da','dos','das','a','à','contra','PS','PP'}
def w(x):
    if x in INV or re.search(r'\d',x): return x
    if x in('Despertar','Antigelo'): return {'Despertar':'Despertares','Antigelo':'Antigelos'}[x]
    for a,b in (('ão','ões'),('el','éis'),('al','ais'),('ol','óis'),('il','is'),('m','ns')):
        if x.endswith(a): return x[:-len(a)]+b
    if x[-1] in 'rz': return x+'es'
    if x[-1] in 'sx': return x
    return x+'s'
def pl(n):
    L=n.split(' '); o=[]; st=False
    if L[0] in('Fruta','Bola','Anel'): return ' '.join([w(L[0])]+L[1:])
    for x in L:
        if x in STOP: st=True
        o.append(x if st else w(x))
    return ' '.join(o)
s=re.sub(r'\n        \.pluralName = [^\n]*','',s)
c=0; big=[]
def f(m):
    global c
    n=m[2]; p=pl(n)
    if '{' in n or p==n: return m[0]
    if len(p)>22: big.append(p); p=n
    c+=1; return m[0]+f'\n        .pluralName = ITEM_PLURAL_NAME("{p}"),'
s=re.sub(r'(\.name = (?:ITEM_NAME|_)\(")([^"]*)("\)),',f,s); open(P,'w').write(s); print(c,big)
print([pl(x) for x in ['Poção','Super Poção','Fruta Oran','Grande Bola','Bola Rede','Repelente Máximo','Restaurador Total','Corda de Fuga','Anel Z','Carta do Porto','Cogumelão','Pedra da Lua','Sal da Maré','Defesa X','PP Mais','Doce Raro','Antiqueimadura']])
