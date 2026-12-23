# cs.py lista NOME arquivo.c [regex-exclui]   |  cs.py aplica NOME <<E (n texto)
import re,sys,json
G='/home/user/pokemon-brasil/'; S='/tmp/claude-0/s/032453793863/scratchpad/'
R=re.compile(r'(?:COMPOUND_STRING|_)\(\s*((?:"(?:[^"\\]|\\.)*"\s*)+)\)')
K={'A':'ATK_NAME_WITH_PREFIX','D':'DEF_NAME_WITH_PREFIX','S':'SCR_NAME_WITH_PREFIX','E':'EFF_NAME_WITH_PREFIX','1':'BUFF1','2':'BUFF2','3':'BUFF3','I':'LAST_ITEM','M':'CURRENT_MOVE','SA':'SCR_ABILITY','DA':'DEF_ABILITY','AA':'ATK_ABILITY','EA':'EFF_ABILITY','LA':'LAST_ABILITY','AT1':'ATK_TEAM1','AT2':'ATK_TEAM2','DT1':'DEF_TEAM1','DT2':'DEF_TEAM2','ET1':'EFF_TEAM1','ET2':'EFF_TEAM2','O1':'OPPONENT_MON1_NAME','O2':'OPPONENT_MON2_NAME','P1':'PLAYER_MON1_NAME','P2':'PLAYER_MON2_NAME','TR1':'TRAINER1_NAME_WITH_CLASS','TR2':'TRAINER2_NAME_WITH_CLASS','PT':'PARTNER_NAME_WITH_CLASS','L1':'LINK_OPPONENT1_NAME','L2':'LINK_OPPONENT2_NAME','LM1':'LINK_OPPONENT_MON1_NAME','LM2':'LINK_OPPONENT_MON2_NAME','LP':'LINK_PARTNER_NAME','LPM1':'LINK_PLAYER_MON1_NAME','LPM2':'LINK_PLAYER_MON2_NAME','PN':'PLAYER_NAME','DN':'DEF_NAME','AN':'ATK_TRAINER_NAME','AC':'ATK_TRAINER_NAME_WITH_CLASS','SP':'SCR_PARTNER_NAME','AP':'ATK_PARTNER_NAME','LS':'LINK_SCR_TRAINER_NAME'}
def txt(m): return ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"',m))
if sys.argv[1]=='lista':
    n,f=sys.argv[2:4]; s='\n'.join(open(G+x).read() for x in f.split(',')); u=[]
    for m in R.finditer(s):
        t=txt(m[1])
        if re.search(r'[A-Za-z]{2}',re.sub(r'\{[^}]*\}','',t)) and t not in u: u.append(t)
    json.dump([f,u],open(S+f'cs_{n}.json','w'))
    for i,t in enumerate(u): print(i,t)
else:
    n=sys.argv[2]; f,u=json.load(open(S+f'cs_{n}.json')); d={}
    for l in sys.stdin:
        l=l.rstrip('\n')
        if l.strip():
            i,t=l.split(' ',1); i=int(i)
            for k,v in K.items(): t=t.replace('{'+k+'}','{B_'+v+'}')
            d[u[i]]=t
            a=sorted(re.findall(r'\{[^}]*\}',u[i])); b=sorted(re.findall(r'\{[^}]*\}',t))
            strip=lambda L:sorted(x.replace('PREFIX2','PREFIX') for x in L)
            if strip(a)!=strip(b): print('VAR',i,set(a)^set(b),t[:70])
    c=0
    def r(m):
        global c
        t=txt(m[1])
        if t in d: c+=1; return m[0].replace(m[1],'"'+d[t]+'"',1)
        return m[0]
    for x in f.split(','):
        s=open(G+x).read(); s=R.sub(r,s); open(G+x,'w').write(s)
    print('trocados',c,'faltam',[i for i,t in enumerate(u) if t not in d])
