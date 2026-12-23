# desc_golpes.py [pasta]: descrições de golpes em português (golpes_pt.txt), 2 linhas
import sys,re,os
R=(sys.argv[1] if len(sys.argv)>1 else '/home/user/pokemon-brasil').rstrip('/')+'/'; P=os.path.dirname(os.path.abspath(__file__))
f=next(x for x in(P+'/golpes_pt.txt',P+'/../textos/golpes_pt.txt') if os.path.exists(x)); p=R+'src/data/moves_info.h'; t=open(p,encoding='utf8').read(); n=0; L=30
for l in open(f,encoding='utf8'):
    k,d=l.rstrip('\n').split('|'); w=d.split(' '); best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]); m=max(len(a),len(b))
        if best is None or m<best[0] or len(a)<=L-2 and len(b)<=L-2: best=(m,a,b)
    if best[0]>L: print('longa',k,best)
    i=t.index(f'    [MOVE_{k}] ='); e=t.index('\n    },',i); b=t[i:e]
    r=re.search(r'\.description = .*?(?=\n        \.\w|\n *#if[^\n]*\n        \.\w)',b,re.S); s=r[0]
    nb=b[:r.start()]+f'.description = COMPOUND_STRING(\n            "{best[1]}\\n"\n            "{best[2]}"),'+b[r.end():]
    # diretivas dentro da descrição antiga têm de estar equilibradas
    if len(re.findall(r'#if',s))!=len(re.findall(r'#endif',s)): print('verificar',k,repr(s[-120:])); continue
    t=t[:i]+nb+t[e:]; n+=1
open(p,'w',encoding='utf8').write(t); print(n)
