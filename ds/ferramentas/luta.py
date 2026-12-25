"""luta.py: traduz battle_strings a partir de ferramentas/luta.txt (uma linha por frase; variantes selvagem/inimigo são montadas)."""
import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import textos as T
D=T.D; P=D+'res/text/battle_strings.json'; BASE=D+'ferramentas/luta_en.json'
def junta(t): return ''.join(t) if isinstance(t,list) else (t or '')
V=r'\{STRVAR_1 (\d+), (\d), 0\}'
def chave(t):
    t=re.sub(r'[\s]+',' ',t.replace('\x0c',' ')); qual={}
    for m in re.finditer(r'(?:([Tt]he) (wild|foe’s) )?'+V,t):
        if m[2]: qual[m[4]]=m[2]
    k=re.sub(r'(?:[Tt]he) (?:wild|foe’s) (?='+V+')','',t); k=re.sub(V,r'{\2}',k); k=re.sub(r'\{(WAIT|YESNO)[^}]*\}','',k).strip()
    return k,qual
def carrega():
    if not os.path.exists(BASE):
        J=json.load(open(P)); json.dump({m['id']:junta(m.get('en_US')) for m in J['messages']},open(BASE,'w'),ensure_ascii=False,indent=0)
    return json.load(open(BASE))
if __name__=='__main__':
    B=carrega(); K={}
    for i,t in B.items():
        if t.strip(): K.setdefault(chave(t)[0],[]).append(i)
    ks=list(K)
    if len(sys.argv)>1:
        for n,k in enumerate(ks): print(n,k)
        sys.exit()
    tr={}
    for l in open(D+'ferramentas/luta.txt',encoding='utf8'):
        m=re.match(r'(\d+) (.*)',l.rstrip('\n'))
        if m: tr[ks[int(m[1])]]=m[2]
    J=json.load(open(P)); n=0; falta=0; grande=[]
    for m in J['messages']:
        t=B[m['id']]
        if not t.strip(): continue
        k,q=chave(t)
        if k not in tr: falta+=1; continue
        tipo={b:a for a,b in re.findall(V,t)}; s=tr[k]
        a=set(re.findall(r'\{(\d)\}',s)); 
        if a!=set(tipo): print('variáveis',k,'=>',s)
        s=re.sub(r'\{(\d)\}',lambda x:'{'+x[1]+'}'+({'wild':' selvagem','foe’s':' inimigo'}.get(q.get(x[1]),'')),s)
        s=re.sub(r'\{(\d)\}',lambda x:'{STRVAR_1 %s, %s, 0}'%(tipo[x[1]],x[1]),s)
        cx=[]
        for c in s.split('¶'):
            cx.append(T.quebra(c,216)[0])
        o=''
        for i,L in enumerate(cx):
            o+=''.join(('' if a==0 else '\n' if a==1 else '\f')+l for a,l in enumerate(L))+('\r' if i<len(cx)-1 else '')
            if len(L)>2: grande.append(m['id'])
        o+=''.join(re.findall(r'\{(?:WAIT|YESNO)[^}]*\}',t))
        if t.endswith('\r'): o+='\r'
        m['en_US']=re.findall(r'[^\n\r\f]*[\n\r\f]|[^\n\r\f]+',o) if isinstance(m['en_US'],list) else o; n+=1
    open(P,'w',encoding='utf8').write(json.dumps(J,ensure_ascii=False,indent=2)+'\n'); print(n,'traduzidas; faltam',falta,'; com 3 linhas',len(grande),grande[:10])
