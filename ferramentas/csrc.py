# csrc.py: textos em inglês dentro de arquivos C. "lista ARQ SAIDA" gera arq de tradução; "aplica ARQ TRAD LARG" escreve de volta com quebra de linha
import re,sys,ingles,json
G=ingles.G; pat=re.compile(r'((?:COMPOUND_STRING|_)\(\s*)((?:"[^"\n]*"\s*)+)\)')
def achar(t):
    o=[]
    for m in pat.finditer(t):
        s=''.join(re.findall(r'"([^"]*)"',m[2])); s2=re.sub(r'\\[nlp]|\{[^}]*\}',' ',s)
        if len(ingles.EN.findall(s2))>len(ingles.PT.findall(s2)): o.append((m,s))
    return o
def quebra(d,L,mx):
    w=d.split(); o=['']
    for x in w:
        if len(o[-1])+len(x)+1>L and o[-1]: o.append(x)
        else: o[-1]=(o[-1]+' '+x).strip()
    return o
if __name__=='__main__':
    if sys.argv[1]=='lista':
        vis={}
        for a in sys.argv[2:]:
            for m,s in achar(open(G+a,encoding='utf8').read()): vis.setdefault(' '.join(s.replace('\\n',' ').split()),0)
        for k in vis: print(k)
    if sys.argv[1]=='aplica':
        T=dict(l.rstrip('\n').split('|',1) for l in open(sys.argv[3],encoding='utf8') if '|' in l); L,mx=int(sys.argv[4]),int(sys.argv[5]); p=G+sys.argv[2]; t=open(p,encoding='utf8').read(); n=0
        for m,s in achar(t)[::-1]:
            k=' '.join(s.replace('\\n',' ').split())
            if k not in T: continue
            q=quebra(T[k],L,mx)
            if len(q)>mx: print('longo',len(q),q); q=quebra(T[k],L+2,mx)
            ind=re.match(r'\s*',m[2])[0]; a=re.search(r'\n( *)"',m[0]); sp='\n'+(a[1] if a else '            ')
            t=t[:m.start()]+m[0][:m[0].index('(')+1]+''.join(f'{sp}"{x}'+('\\n"' if i<len(q)-1 else '"') for i,x in enumerate(q))+')'+t[m.end():]; n+=1
        open(p,'w',encoding='utf8').write(t); print(n,'textos')
