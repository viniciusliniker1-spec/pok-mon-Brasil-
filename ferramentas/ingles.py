import re,subprocess,collections
G='/home/user/pokemon-brasil/'
EN=re.compile(r"\b(the|you|your|is|are|was|have|with|this|that|it's|don't|of|to|and|what|here|for|my|can't|will)\b",re.I)
PT=re.compile(r"\b(que|não|uma?|de|do|da|os?|você|para|com|é|em|no|na|meu|seu|se)\b",re.I)
fs=subprocess.check_output(['git','ls-files','data','src'],cwd=G,text=True).split()
c=collections.Counter(); ex={}
for f in fs:
    if not re.search(r'\.(inc|s|c|h)$',f) or re.search(r'frlg|debug|_rs\b',f,re.I): continue
    t=open(G+f,errors='replace').read()
    for m in re.finditer(r'((?:\.string\s*"[^"\n]*"\s*)+|(?:COMPOUND_STRING|_)\(\s*(?:"[^"\n]*"\s*)+\))',t):
        s=' '.join(re.findall(r'"([^"]*)"',m[0])); s2=re.sub(r'\\[nlp]|\{[^}]*\}',' ',s)
        if len(EN.findall(s2))>len(PT.findall(s2)): c[f]+=len(s2); ex.setdefault(f,[]).append((t[:m.start()].count('\n')+1,s))
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        for f in sys.argv[1:]:
            for l,s in ex.get(f,[]): print(f'{f}:{l}: {s}')
    else:
        for f,n in c.most_common(75): print(n,len(ex[f]),f,ex[f][0][1][:60])
