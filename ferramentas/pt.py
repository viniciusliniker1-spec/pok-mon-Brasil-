# Uso: pt.py arquivo.txt... | Formato: "@Rotulo" e texto corrido; " / " = nova caixa; "|" = quebra de linha
import re,sys,glob
R='/home/user/pokemon-brasil/'
f=open(R+'src/fonts.c',encoding='utf8').read(); W={}
def tab(n):
    m=re.search(n+r'\[\]\s*=\s*\{(.*?)\};',f,re.S); return [int(x) for x in re.findall(r'\b\d+\b',re.sub(r'//.*','',m[1]))]
wt=tab('gFontNormalLatinGlyphWidths'); cm={}
for l in open(R+'charmap.txt',encoding='utf8'):
    m=re.match(r"'(.|\\')'\s*=\s*([0-9A-F]{2})\s*(@.*)?$",l.strip())
    if m: cm.setdefault(m[1][-1],int(m[2],16))
VAR={'PLAYER':42,'RIVAL':30,'KUN':0}
def wid(s):
    t=0
    for p in re.split(r'(\{[^}]*\})',s):
        if p.startswith('{'): t+=VAR.get(p[1:-1],60 if 'STR_VAR' in p or 'B_' in p else 8 if 'BUTTON' in p or 'EMOJI' in p else 0)
        else:
            for c in p:
                if c not in cm: raise SystemExit(f'caractere fora da fonte: {c!r} em {s[:60]}')
                t+=wt[cm[c]]
    return t
def wrap(par,mx):
    out=[]
    for seg in par.split('|'):
        cur=''
        for w in re.sub(r'\{[^}]*\}',lambda m:m[0].replace(' ','\x00'),seg).split():
            w=w.replace('\x00',' ')
            n=(cur+' '+w).strip()
            if cur and wid(n)>mx: out.append(cur); cur=w
            else: cur=n
        out.append(cur)
    return out
def render(txt,mx=206,ind='\t'):
    L=[]; txt=txt.strip(); fimp=txt.endswith(' /'); txt=txt[:-2] if fimp else txt; ps=[p.strip() for p in re.split(r'\s+/\s+',txt.strip())]
    for i,p in enumerate(ps):
        ls=wrap(p,mx)
        for k,l in enumerate(ls):
            e=(('\\p$' if fimp else '$') if i==len(ps)-1 else '\\p') if k==len(ls)-1 else ('\\n' if k==0 else '\\l'); L.append(f'{ind}.string "{l}{e}"\n')
    return ''.join(L)
if __name__=='__main__':
    idx={}; src={}
    for p in glob.glob(R+'data/**/*.inc',recursive=True)+glob.glob(R+'data/*.s'):
        src[p]=open(p,encoding='utf8').read()
        for m in re.finditer(r'^(\w+)::?[^\n]*\n((?:[ \t]*(?:\.string[^\n]*|@[^\n]*)?\n)+)',src[p],re.M):
            if '.string' in m[2]: idx.setdefault(m[1],p)
    n=0; ch=set(); ps=lambda t:sorted(set(re.findall(r'\{(STR_VAR_\d|PLAYER|RIVAL)\}',t)))
    for a in sys.argv[1:]:
        for b in re.split(r'^@',open(a,encoding='utf8').read(),flags=re.M)[1:]:
            lab,_,t=b.partition('\n'); lab=lab.strip(); t=' '.join(t.split())
            if lab not in idx: print('SEM ROTULO',lab); continue
            p=idx[lab]
            def r(m):
                if [x for x in ps(t) if 'VAR' in x]!=[x for x in ps(m[2]) if 'VAR' in x] and '\\p' not in '': 
                    if lab+'!' not in sys.argv: print('VAR DIFERENTE',lab,ps(m[2]),ps(t))
                tail=re.search(r'(\n[ \t]*)*$',m[2])[0]; return m[1]+render(t)+'\n'
            src[p],k=re.subn(r'^('+lab+r'::?[^\n]*\n)((?:[ \t]*(?:\.string[^\n]*|@[^\n]*)?\n)+)',r,src[p],count=1,flags=re.M); n+=k; ch.add(p)
    for p in ch: open(p,'w',encoding='utf8').write(src[p])
    print('textos aplicados:',n,'em',len(ch),'arquivos')
