# csx.py NOME < trad : acrescenta pausas finais do original e aplica por cs.py
import sys,json,re,subprocess
n=sys.argv[1]; f,u=json.load(open(f'cs_{n}.json')); o=[]
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l.strip(): continue
    i,t=l.split(' ',1); m=re.search(r'(\{PAUSE[^}]*\})+$',u[int(i)])
    t=t.replace('{V}','{STR_VAR_1}').replace('{W}','{STR_VAR_2}').replace('{X}','{STR_VAR_3}').replace('|','\\n')
    lim=int(sys.argv[2]) if len(sys.argv)>2 else 99
    for p in t.split('\\n'):
        if len(re.sub(r'\{[^}]*\}','XXXXXXXXXX',p))>lim: print('LONGO',i,len(p),p)
    o.append(f'{i} {t}{m[0] if m else ""}')
print(subprocess.run(['python3','cs.py','aplica',n],input='\n'.join(o)+'\n',text=True,capture_output=True).stdout)
