"""grupo.py extrai NOME arq1 arq2... : lista frases inglesas únicas em ferramentas/grupos/NOME.en (do original no git)
grupo.py : aplica todos os grupos (NOME.pt: 'número texto') em res/text. ¶ caixa nova, | quebra forçada, ~ no fim = rolagem não permitida"""
import sys,os,json,re,subprocess,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import textos as T
D=T.D; G=D+'ferramentas/grupos/'; os.makedirs(G,exist_ok=True)
V=r'\{STRVAR_1 (\d+), (\d+), (\d+)\}'
def en(arq): return json.loads(subprocess.run(['git','-C',D,'show',f'fe02bc64:res/text/{arq}.json'],capture_output=True,check=True).stdout)
def junta(t): return ''.join(t) if isinstance(t,list) else (t or '')
def chave(t):
    k=re.sub(V,r'{\2}',t.rstrip('\r')).replace('\r','¶'); return re.sub(r'[\n\f ]+',' ',k).strip()
def util(k): return re.search(r'[A-Za-zé]{2}',re.sub(r'\{[^}]*\}','',k))
if len(sys.argv)>2 and sys.argv[1]=='extrai':
    ks=[]
    for a in sys.argv[3:]:
        for m in en(a)['messages']:
            k=chave(junta(m.get('en_US')))
            if util(k) and k not in ks: ks.append(k)
    open(G+sys.argv[2]+'.en','w',encoding='utf8').write('# '+' '.join(sys.argv[3:])+'\n'+'\n'.join(ks)+'\n')
    print(len(ks),sum(map(len,ks))); sys.exit()
tot=0
GERAL={}
for f in sorted(glob.glob(G+'*.pt')):
    K=open(f[:-3]+'.en',encoding='utf8').read().split('\n')[1:]
    for l in open(f,encoding='utf8'):
        m=re.match(r'(\d+) (.+)',l.rstrip('\n'))
        if m: GERAL.setdefault(K[int(m[1])],m[2])
for f in sorted(glob.glob(G+'*.pt')):
    L=open(f[:-3]+'.en',encoding='utf8').read().split('\n'); arqs=L[0][2:].split(); ks=L[1:-1]; tr={}
    for l in open(f,encoding='utf8'):
        m=re.match(r'(\d+) (.+)',l.rstrip('\n'))
        if m: tr[ks[int(m[1])]]=m[2]
    for k in ks:
        if k not in tr and k in GERAL: tr[k]=GERAL[k]
    falta=[i for i,k in enumerate(ks) if k not in tr]
    if falta: print(os.path.basename(f),'faltam',len(falta),falta[:20])
    for a in arqs:
        E=en(a); P=D+f'res/text/{a}.json'; J=json.load(open(P))
        for e,m in zip(E['messages'],J['messages']):
            o=junta(e.get('en_US')); k=chave(o)
            if k not in tr: continue
            tipo={b:(x,z) for x,b,z in re.findall(V,o)}; s=tr[k]
            if set(re.findall(r'\{(\d+)\}',s))!=set(tipo): print('variáveis',a,k[:60],'=>',s[:60])
            if sorted(re.findall(r'\{[A-Z][^}]*\}',s))!=sorted(re.findall(r'\{[A-Z][^}]*\}',re.sub(V,'',o))): print('códigos',a,k[:60],'=>',s[:60])
            s=re.sub(r'\{(\d+)\}',lambda x:'{STRVAR_1 %s, %s, %s}'%(tipo[x[1]][0],x[1],tipo[x[1]][1]) if x[1] in tipo else x[0],s)
            linhas=[l for l in re.split(r'[\n\r\f]',o)]; larg=max(T.larg(l) for l in linhas); rola='\f' in o or '\r' in o or len(linhas)<=2 and larg>150 or len(linhas)==2 and larg>60 and '|' not in s and '_Text_' in m['id'] and not re.match('menu_|bag|start_|pokemon_s|main_menu|common_s|pokemon_center_2f|trainer_c|naming',a)
            lim=216 if rola else max(larg+6,60); r=''
            if not rola and (len(linhas)==1 or '|' in s and '¶' not in s and len(linhas)==s.count('|')+1):
                r=s.replace('|','\n')
                if len(linhas)>1:
                    for l in r.split('\n'):
                        if T.larg(l)>larg*1.25+12: T.larg(l)>200 or not re.search('Sign|Welcome',m['id']) and print('largo',a,m['id'],T.larg(l),larg,l[:50])
            else:
                cx=T.quebra(s,lim)
                for i,c in enumerate(cx):
                    r+=''.join(('' if n==0 else '\n' if n==1 or not rola else '\f')+x for n,x in enumerate(c))+('\r' if i<len(cx)-1 else '')
                if not rola and max(map(len,cx))>len(linhas): print('linhas+',a,m['id'],repr(r)[:90])
            if len(linhas)==1 and not rola and max(map(T.larg,r.split('\n')))>larg*1.35+12: print('largo',a,m['id'],T.larg(r.split('\n')[0]),larg,r[:50])
            if o.endswith('\r'): r+='\r'
            m['en_US']=re.findall(r'[^\n\r\f]*[\n\r\f]|[^\n\r\f]+',r) if isinstance(m['en_US'],list) else r; tot+=1
        open(P,'w',encoding='utf8').write(json.dumps(J,ensure_ascii=False,indent=2)+'\n')
print(tot,'mensagens')
