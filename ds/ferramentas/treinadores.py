"""treinadores.py extrai : lista as falas dos treinadores (do original no git), por lugar, em ferramentas/falas_treinadores.en
treinadores.py : aplica falas_treinadores.pt ('número texto'; ¶ caixa nova, | quebra forçada) em res/trainers/data"""
import sys,os,json,re,subprocess,glob,tarfile,io
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import textos as T
D=T.D; A=D+'ferramentas/falas_treinadores'; P=D+'res/trainers/data/'
j=lambda m:''.join(m.get('en_US') or [])
def original():
    b=subprocess.run(['git','-C',D,'archive','fe02bc64','res/trainers/data'],capture_output=True,check=True).stdout; t=tarfile.open(fileobj=io.BytesIO(b)); r={}
    for m in t:
        if m.name.endswith('.json'): r[os.path.basename(m.name)[:-5]]=json.loads(t.extractfile(m).read())
    return r
base=lambda n:re.sub(r'(_rematch)?_\d+$|_rematch$','',n)
def chave(s): return re.sub(r'\s+',' ',s.rstrip('\r\n').replace('\r','¶')).strip()
O=original()
def lugares():
    mp={}
    for ln in subprocess.run(['grep','-roE','TRAINER_[A-Z0-9_]+','res/field/maps','res/field/scripts'],cwd=D,capture_output=True,text=True).stdout.split('\n'):
        if ':' in ln:
            a,b=ln.split(':'); a=a.split('/'); mp.setdefault(b[8:].lower(),a[3] if a[2]=='maps' else re.sub(r'^scripts_|\.s$','',a[-1]))
    return mp
if len(sys.argv)>1 and sys.argv[1]=='extrai':
    mp=lugares(); L={}
    for n,d in sorted(O.items()):
        if n.startswith('dummy_') or '_unused' in n: continue
        for m in d.get('messages') or []:
            if re.search('[A-Za-z]{2}',j(m)): L.setdefault(mp.get(n) or mp.get(base(n),'outros'),{}).setdefault((base(n),d['class'][14:]),[]).append((m['type'][6:],chave(j(m))))
    k=0; s=''; v=set()
    for a in sorted(L):
        s+=f'## {a}\n'
        for (t,c),ms in L[a].items():
            q=f'# {t} [{c}]\n'
            for ty,x in ms:
                if (t,x) in v: continue
                v.add((t,x)); s+=q+f'{k} {x}\n'; q=''; k+=1
    open(A+'.en','w').write(s); print(k,'falas',len(s)); sys.exit()
K={}; t=None
for l in open(A+'.en'):
    if l[0]=='#': t=l.split()[1] if l[1]!='#' else t
    else: n,x=l.rstrip('\n').split(' ',1); K[int(n)]=(t,x)
TR={}
for l in open(A+'.pt'):
    m=re.match(r'([\d,]+) (.+)',l.rstrip('\n'))
    for n in m[1].split(',') if m else []: TR[K[int(n)]]=m[2]
falta=[n for n,k in K.items() if k not in TR]; print('faltam',len(falta),falta[:15]); tot=0
for n,d in O.items():
    p=P+n+'.json'; J=json.load(open(p)); mud=False
    for a,m in zip(d.get('messages') or [],J.get('messages') or []):
        k=(base(n),chave(j(a)))
        if k not in TR: continue
        s=TR[k]; o=j(a); cx=T.quebra(s,216); r=''
        if re.findall(r'\{.*?\}',s)!=re.findall(r'\{.*?\}',o): print('códigos',n,o,s)
        if 'HALF_HP' in a['type'] or 'LAST_B' in a['type'] or 'FIRST' in a['type'] or 'DEFEAT' in a['type']:
            if any(len(c)>2 for c in cx): print('comprida',n,s)
        for i,c in enumerate(cx): r+=''.join(('' if q==0 else '\n' if q==1 else '\f')+x for q,x in enumerate(c))+('\r' if i<len(cx)-1 else '')
        r+='\r' if o.endswith('\r') else '\n' if o.endswith('\n') else ''
        q=re.findall(r'[^\n\r\f]*[\n\r\f]|[^\n\r\f]+',r); m['en_US']=q if len(q)>1 else q[0]; mud=True; tot+=1
    if mud: open(p,'w').write(json.dumps(J,ensure_ascii=False,indent=4)+'\n')
print(tot,'falas aplicadas')
