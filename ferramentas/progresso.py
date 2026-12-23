# progresso.py [pasta]: a organização da água vira El Progresso, da Argentina (sobras de nome, classe, treinadores)
import re,glob,sys,importlib.util
G=(sys.argv[1] if len(sys.argv)>1 else '/home/user/pokemon-brasil').rstrip('/')+'/'
P=[('da Progresso S.A.','do El Progresso'),('na Progresso S.A.','no El Progresso'),('A Progresso S.A.','El Progresso'),('a Progresso S.A.','El Progresso'),('Progresso S.A.','El Progresso'),('Doutor Valério','Don Valerio'),('Valério','Valerio'),('Lucrécia','Lucrecia')]
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.append('/home/user/pok-mon-brasil-/ferramentas'); import pt
n=0
for f in glob.glob(G+'data/**/*.inc',recursive=True):
    t=open(f,encoding='utf8').read(); o=t
    def r(m):
        s=''.join(re.findall(r'\.string "(.*?)"[ \t]*$',m[2],re.M))
        s=re.sub(r'\\[nl]',' ',s).replace('\\p',' / ').rstrip('$'); z=s
        for a,b in P: z=z.replace(a,b)
        global n
        if z==s: return m[0]
        n+=1; return m[1]+pt.render(z)
    t=re.sub(r'^(\w+::?[^\n]*\n)((?:[ \t]*\.string[^\n]*\n)+)',r,t,flags=re.M)
    if t!=o: open(f,'w',encoding='utf8').write(t)
def tro(f,*prs):
    t=open(G+f,encoding='utf8').read()
    for a,b in prs: t=t.replace(a,b)
    open(G+f,'w',encoding='utf8').write(t)
tro('src/strings.c',*P)
tro('src/battle_main.c',('_("Progresso")','_("El Progresso")'),('TRAINER_CLASS_AQUA_ADMIN] = { _("Diretoria")','TRAINER_CLASS_AQUA_ADMIN] = { _("Craque")'),('_("Doutor")','_("Don")'))
for f in ('src/data/trainers.party','src/data/trainers.h'):
    if os.path.exists(G+f): tro(f,('Turbina','El Tanque'),('Lucrécia','Lucrecia'),('Valério','Valerio'))
print('sobras trocadas:',n)
