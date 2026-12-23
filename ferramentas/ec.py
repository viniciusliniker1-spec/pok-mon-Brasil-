import json,re,subprocess,unicodedata
G='/home/user/pokemon-brasil/'; f,u=json.load(open('cs_ec.json')); d={}
for l in open('trp/ec_seq.txt'):
    i,t=l.rstrip('\n').split(' ',1); i=int(i); p=t.split('|')
    d[i]=(p,len(p))
    
ks=sorted(d)+[996]
# limites verificados com o primeiro/último termo de cada bloco
fim={0:77,78:113,114:176,177:245,246:313,314:341,342:410,411:452,453:506,507:551,552:593,594:667,668:727,837:881,882:908,909:941,942:995}
o={}
for a,(p,n) in d.items():
    if n!=fim[a]-a+1: print('BLOCO',a,'tem',n,'quer',fim[a]-a+1,[(u[a+k],p[k]) for k in range(0,min(n,fim[a]-a+1),6)])
    for k,x in enumerate(p[:fim[a]-a+1]): o[a+k]=x
# habilidades e tipos
def nomes(s): return dict(re.findall(r'\[ABILITY_(\w+)\]\s*=\s*\{\s*\.name = _\("(.*?)"\)',s,re.S))
base=subprocess.run(['git','-C',G,'show','09791b20:src/data/abilities.h'],capture_output=True,text=True).stdout
A,B=nomes(base),nomes(open(G+'src/data/abilities.h').read())
n=lambda x:re.sub('[^a-z]','',x.lower()); M={n(v):B[k] for k,v in A.items()}
man={730:0}
T={'DARK':'Sombrio','COLOR':'cor','ALT. COLOR':'cor diferente','ROCK':'Pedra','BEAUTIFUL':'lindo','BEAUTY':'beleza','PSYCHIC':'Psíquico','FIGHTING':'Lutador','SMART':'esperto','SMARTNESS':'esperteza','COOL':'estiloso','COOLNESS':'estilo','CUTE':'fofo','CUTENESS':'fofura','GRASS':'Planta','GHOST':'Fantasma','ICE':'Gelo','GROUND':'Terra','TYPE':'tipo','TOUGH':'durão','TOUGHNESS':'garra','ELECTRIC':'Elétrico','POISON':'Veneno','DRAGON':'Dragão','NORMAL':'Normal','STEEL':'Aço','SHINE':'brilho','FLYING':'Voador','{PK}RS':'{PK}RS','FIRE':'Fogo','WATER':'Água','BUG':'Inseto','PATTERN':'padrão','STATUS':'ESTADO','GREETINGS':'SAUDAÇÕES','PEOPLE':'PESSOAS','VOICES':'VOZES','SPEECH':'CONVERSA','ENDINGS':'LIGAÇÕES','FEELINGS':'SENTIMENTOS','CONDITIONS':'CONDIÇÕES','ACTIONS':'AÇÕES','LIFESTYLE':'DIA A DIA','HOBBIES':'LAZER','MISC.':'DIVERSOS','ADJECTIVES':'ADJETIVOS','MOVE 1':'GOLPES 1','MOVE 2':'GOLPES 2','TRENDY SAYING':'NA MODA','POKéMON2':'POKéMON2'}
for i,t in enumerate(u):
    if i in o: continue
    if t in T: o[i]=T[t]
    elif n(t) in M: o[i]=M[n(t)]
    else: print('??',i,t)
print('longos',[(i,x) for i,x in o.items() if len(x)>13])
json.dump(o,open('ec_o.json','w'))
