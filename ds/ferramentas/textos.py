"""textos.py: aplica ferramentas/textos/*.txt em res/text/*.json e confere tudo.
formato: '## arquivo' e depois 'Id = texto'. ¶ = nova caixa, | = quebra forçada, {0}{1} = nome (jogador/rival, conforme a cena)
A quebra de linha é automática, pela largura real da fonte."""
import json,glob,re,os,sys
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
W=json.load(open(D+'res/fonts/font_message.json'))['glyphWidths']; M={}
for l in open(D+'tools/msgenc/charmap.txt',encoding='utf8'):
    m=re.match(r'([0-9A-F]{4})=(.)\n?$',l)
    if m: M.setdefault(m[2],int(m[1],16))
M[' ']=M.get(' ',0x1DE)
LIM=int(os.environ.get('LIM',216))
def larg(s):
    s=re.sub(r'\{STRVAR[^}]*\}','MMMMMMM',s); s=re.sub(r'\{[^}]*\}','',s); t=0
    for c in s:
        if c not in M: raise SystemExit(f'letra fora da fonte: {c!r} em {s!r}')
        t+=W[M[c]-1]
    return t
def var(s): return re.sub(r'\{(\d)\}',r'{STRVAR_1 3, \1, 0}',s).replace('{P}','{STRVAR_1 0, 2, 0}')
def quebra(s,lim):
    cx=[]
    for c in s.split('¶'):
        L=[]
        for ln in c.split('|'):
            a=''
            for p in re.findall(r'(?:\{[^}]*\}|[^\s{])+',ln.strip()):
                if a and larg(a+' '+p)>lim: L.append(a); a=p
                else: a=(a+' '+p).strip()
            L.append(a)
        cx.append(L)
    return cx
def monta(s,orig,livre):
    o=''.join(orig) if isinstance(orig,list) else orig
    cx=quebra(var(s),LIM); r=''
    for i,L in enumerate(cx):
        for k,l in enumerate(L): r+=('' if k==0 else '\n' if (k==1 or livre) else '\f')+l
        if i<len(cx)-1: r+='\r'
    if o.endswith('\r'): r+='\r'
    a=lambda x:sorted(set(re.findall(r'\{(?:STRVAR|YESNO|SIZE)[^}]*\}',x)))
    if a(o)!=a(r): print('AVISO variáveis:',a(o),a(r),r[:50])
    return r if isinstance(orig,str) else re.findall(r'[^\n\r\f]*[\n\r\f]|[^\n\r\f]+',r)
def main():
    tot=0
    for f in sorted(glob.glob(D+'ferramentas/textos/*.txt')):
        arq=None
        def fecha():
            if arq: open(D+f'res/text/{arq}.json','w',encoding='utf8').write(json.dumps(J,ensure_ascii=False,indent=2)+'\n')
        for l in open(f,encoding='utf8'):
            l=l.rstrip('\n')
            if l.startswith('## '):
                fecha(); arq=l[3:].strip(); J=json.load(open(D+f'res/text/{arq}.json')); X={m['id'].split('_Text_')[-1]:m for m in J['messages']}; X.update({m['id']:m for m in J['messages']}); X.update({m['id'].split('_')[-1]:m for m in J['messages'] if m['id'].startswith('pl_msg')}); continue
            if ' = ' not in l: continue
            k,v=l.split(' = ',1); m=X[k]; b='en_US' if 'en_US' in m else next(iter(set(m)-{'id'}))
            livre=v.startswith('!'); m[b]=monta(v[1:] if livre else v,m[b],livre); tot+=1
        fecha()
    print(tot,'textos aplicados')
if __name__=='__main__': main()
