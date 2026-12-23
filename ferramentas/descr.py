import re
C=re.compile(r'\.description = COMPOUND_STRING\((?:\s*(?:"[^"]*"|[A-Z_]\w*))+\)')
V=re.compile(r'\.description = \w+(?=,)')
I=re.compile(r'\.description = (?:COMPOUND_STRING\()?\s*#if.*?#endif\)?[^\n]*(?:\n\s*"[^\n]*)*',re.S)
def troca(b,novo):
    for R in (C,V):
        m=R.search(b)
        if m: return b[:m.start()]+'.description = '+novo+b[m.end():]
    m=re.search(r'\.description = ',b); r=b[m.start():]
    # descrição com #if: vai até a próxima linha de campo com #if/#endif equilibrado
    L=r.split('\n'); n=0
    for k,l in enumerate(L):
        if k and n==0 and (re.match(r'\s*\.\w',l) or re.match(r'\s*#if',l) and re.match(r'\s*\.\w',L[k+1])): break
        t=l.strip()
        if t.startswith('#if'): n+=1
        elif t.startswith('#endif'): n-=1
    return b[:m.start()]+'.description = '+novo+',\n'+'\n'.join(L[k:])
