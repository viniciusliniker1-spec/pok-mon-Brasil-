import re,glob
t='\n'.join(open(f).read() for f in sorted(glob.glob('v/anda_*.txt'))); R=re.split(r'(?m)^===== ',t)[1:]
en=re.compile(r"\b(the|you|your|is|are|this|that|with|and|have|what|it's|my|for|was|will|from|here|there|not|can|want|which|would|please|of|to)\b",re.I)
v=0; seen=set(); st={}
for r in R:
    h,_,b=r.partition('\n'); b2='\n'.join(l for l in b.split('\n') if l.strip()); 
    if re.match(r'^\[FIM\]$',b2.strip()) or not b2.strip(): v+=1; st.setdefault('vazio',[]).append(h); continue
    for l in b2.split('\n'):
        w=en.findall(l)
        if len(w)>=2 and l not in seen: seen.add(l); print('INGLES',h,'|',l[:200])
        if '?'*3 in l and l not in seen: seen.add(l); print('SIMBOLO',h,l[:150])
    if 'ERRO' in b2 or 'SEM ACESSO' in b2: st.setdefault('erro',[]).append((h,b2[:120]))
    m=re.findall(r'TEMPO status=(\d) batalha=(\w+)',b2)
    if m and 'O que faz' not in b2: st.setdefault('tempo',[]).append((h,b2[-230:].replace('\n',' | ')))
print(len(R),'conversas; vazias',v); print('erro',st.get('erro')); print('tempo',len(st.get('tempo',[])));
for x in st.get('tempo',[]): print('  ',x)
open('v/anda_vazios.txt','w').write('\n'.join(st.get('vazio',[])))
