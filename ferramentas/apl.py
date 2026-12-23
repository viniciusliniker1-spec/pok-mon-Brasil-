# apl.py NOME < texto ("n fala" por linha) -> textos/NOME.txt e aplica
import sys,re,json,subprocess
n=sys.argv[1]; reg=json.load(open('/tmp/claude-0/s/032453793863/scratchpad/lote_'+n+'.json')); d={}
for l in sys.stdin:
    a=re.match(r'(\d+) (.*)',l.rstrip('\n'))
    if a: d[int(a.group(1))]=a.group(2)
    elif l.strip(): print('linha ruim:',l[:60])
f='/home/user/pok-mon-brasil-/textos/'+n+'.txt'
open(f,'w').write(''.join(f'@{x}\n{d[i]}\n' for i,ls in enumerate(reg) if i in d for x in ls))
print('faltam',[i for i in range(len(reg)) if i not in d],'de',len(reg))
print(subprocess.run(['python3','/home/user/pok-mon-brasil-/ferramentas/pt.py',f],capture_output=True,text=True).stdout)
