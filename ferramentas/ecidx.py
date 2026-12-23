import re,glob,unicodedata,subprocess
G='/home/user/pokemon-brasil/'
key=lambda t:unicodedata.normalize('NFD',re.sub(r'\{.*?\}','',t).lower()).encode('ascii','ignore').decode()
for a,b,c in [('people','I','eu'),('people','ME','mim'),('misc','A','a')]:
    p=G+f'src/data/easy_chat/easy_chat_group_{a}.h'; s=open(p).read()
    s=re.sub(r'(\[EC_INDEX\(EC_WORD_%s\)\] =\s*\{\s*\.text = COMPOUND_STRING\(")[^"]*'%b,lambda m:m[1]+c,s); open(p,'w').write(s)
T={}
for p in glob.glob(G+'src/data/easy_chat/easy_chat_group_*.h'):
    s=open(p).read()
    R=re.compile(r'\[EC_INDEX\((EC_WORD_\w+)\)\] =\s*\{\s*\.text = COMPOUND_STRING\("(.*?)"\),\s*\.alphabeticalOrder = EC_INDEX\((\w+)\)')
    L=R.findall(s)
    if not L: continue
    t={a:b for a,b,_ in L}; T.update(t)
    vals=[c for *_,c in L]
    assert all(v in t for v in vals),p
    it=iter(sorted(vals,key=lambda v:key(t[v])))
    s=R.sub(lambda m:m[0][:m[0].rindex('EC_INDEX(')]+f'EC_INDEX({next(it)})',s); open(p,'w').write(s)
print('palavras',len(T))
mv=open(G+'src/data/moves_info.h').read()
MV=dict(re.findall(r'\[MOVE_(\w+)\] =\s*\{\s*\.name = COMPOUND_STRING\("(.*?)"\)',mv))
p=G+'src/data/easy_chat/easy_chat_words_by_letter.h'; s=open(p).read()
P=re.compile(r'const u16 gEasyChatWordsByLetter_(Others|[A-Z])\[\] = \{\n(.*?)\};\n',re.S)
B={}; falt=[]; n0=0
for l,body in P.findall(s):
    ls=[x.strip() for x in body.split('\n') if x.strip()]; i=0
    while i<len(ls):
        if '#' in ls[i]: print('PRE',ls[i])
        n=1
        if ls[i]=='DOUBLE_SPECIES_NAME': n=3
        item=ls[i:i+n]; e=item[-1].rstrip(','); i+=n; n0+=1
        m=re.match(r'EC_MOVE2?\((\w+)\)',e); q=re.match(r'EC_POKEMON(?:_NATIONAL)?\((\w+)\)',e)
        if m: t=MV.get(m[1])
        elif q: t=q[1]
        else: t=T.get(e)
        if t is None: falt.append(e); t=e.split('_',2)[-1].strip('()')
        k=key(t); c=k[0].upper() if k and k[0].isalpha() else 'Others'
        B.setdefault(c,[]).append((k,item))
print('itens',n0,'sem texto',falt[:20],len(falt))
def rep(m):
    b=sorted(B.get(m[1],[]),key=lambda x:x[0])
    return f'const u16 gEasyChatWordsByLetter_{m[1]}[] = {{\n'+''.join('    '+l+'\n' for _,it in b for l in it)+'};\n'
s=P.sub(rep,s); open(p,'w').write(s)
print({k:len(v) for k,v in sorted(B.items())})
