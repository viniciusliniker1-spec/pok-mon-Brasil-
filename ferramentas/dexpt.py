"""dexpt.py: aplicou textos/23_pokedex_*.txt nas descrições e categorias da Pokédex. O resultado já vem em jogo/mudancas.json;
precisa de dexen.json (textos originais extraídos da base), que não fica no repositório. Copie os textos como dexpt1..3.txt e dexcat.txt para rodar."""
import re,json,sys,os,glob
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import pt
J=sys.argv[1] if len(sys.argv)>1 else '/home/user/pokemon-brasil'
T=os.path.join(D,'dex') if os.path.isdir(os.path.join(D,'dex')) else D
en=[t for _,t in json.load(open(T+'/dexen.json'))]
tr={}
for n in '123':
    for l in open(f'{T}/dexpt{n}.txt'):
        i,t=l.rstrip('\n').split('|',1); assert int(i) not in tr,i; tr[int(i)]=t
assert sorted(tr)==list(range(1,len(en)+1))
MAX=222
def quebra(t,m):
    r=[''];
    for p in t.split(' '):
        n=(r[-1]+' '+p).strip()
        if pt.wid(n)<=m: r[-1]=n
        else: r.append(p)
    return r
def linhas(t):
    n=len(quebra(t,MAX))
    if n>4: return None
    for m in range(100,MAX+1,2):       # linhas parelhas
        r=quebra(t,m)
        if len(r)==n and all(pt.wid(x)<=MAX for x in r): return r
mapa={}; ruim=[]
for i,e in enumerate(en,1):
    L=linhas(tr[i])
    if not L: ruim.append((i,tr[i])); continue
    mapa[e]=L
for r in ruim: print('LONGO',*r)
if ruim: sys.exit(1)
pad=re.compile(r'(\.description = COMPOUND_STRING\(|const u8 g\w+PokedexText\[\] = _\()\s*((?:"(?:[^"\\]|\\.)*"\s*)+)\)')
nt=0
def sub(m):
    global nt
    s=''.join(re.findall(r'"((?:[^"\\]|\\.)*)"',m[2])).replace('\\n',' ')
    s=re.sub(r'\s+',' ',s).strip()
    if s not in mapa: return m[0]
    nt+=1; L=mapa[s]; ind=' '*12 if m[1][0]=='.' else ' '*4
    return m[1]+'\n'+'\n'.join(f'{ind}"{x}'+('\\n"' if k<len(L)-1 else '"') for k,x in enumerate(L))+')'
cat={}
if os.path.exists(T+'/dexcat.txt'):
    for l in open(T+'/dexcat.txt'):
        for par in l.strip().split(';'):
            if '=' in par: a,b=par.split('='); cat[a.strip()]=b.strip()
for a,b in cat.items(): assert len(b)<=12,(a,b)
nc=0; falta=set()
def subc(m):
    global nc
    if m[1] in cat: nc+=1; return f'categoryName = _("{cat[m[1]]}")'
    falta.add(m[1]); return m[0]
P=J+'/src/data/pokemon/species_info/'
for f in sorted(glob.glob(P+'gen_*_families.h'))+[P+'shared_dex_text.h']:
    s=open(f).read(); n=pad.sub(sub,s); n=re.sub(r'categoryName = _\("([^"]*)"\)',subc,n)
    if n!=s: open(f,'w').write(n)
print('descricoes',nt,'categorias',nc)
json.dump(sorted(falta),open(D+'/catfalta.json','w'),ensure_ascii=False)
