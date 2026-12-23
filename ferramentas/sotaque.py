# sotaque.py: dá à fala dos moradores o sotaque da região. Regras aqui; as falas de rua vêm escritas à mão em 17_sotaques.txt
import re,sys,glob,subprocess,zlib,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from falas import G,textos,FORA,NARR
AQ=os.path.dirname(os.path.abspath(__file__))+'/17_sotaques.txt'
if not os.path.exists(AQ): AQ=os.path.dirname(os.path.abspath(__file__))+'/../textos/17_sotaques.txt'
I=re.I
COM=[(r'\bpara os\b','pros'),(r'\bpara o\b','pro'),(r'\bpara as\b','pras'),(r'\bpara a\b','pra'),(r'\bpara\b(?! ?[.!?])','pra'),(r'\bestá\b','tá'),(r'\bestou\b','tô'),(r'\bestava\b','tava'),(r'\bestamos\b','tamo'),(r'\bnão é\?','né?'),(r'\bescute\b','escuta'),(r'\bOlhe\b','Olha')]
PREP=r'(?<!\bpra )(?<!\bpro )(?<!\bde )(?<!\bcom )(?<!\bem )(?<!\bpor )(?<!\baté )(?<!\bentre )(?<!\bsobre )(?<!\bo )(?<!\ba )(?<!\bcontra )(?<!\bque nem )'
CE=[(PREP+r'\bvocê\b(?= [a-zà-ú])','cê')]
OCE=[(r'\bpra você\b(?! \w+r\b)','procê'),(r'\bde você\b','docê'),(PREP+r'\bvocê\b(?= [a-zà-ú])','ocê')]
TU=[(r'(?<=[aei]r )você\b','vosmecê'),(r'\bcom você\b','contigo'),(r'\bde você\b','de tu'),(r'\bpra você\b(?! \w+r\b)','pra tu'),(PREP+r'\bvocê\b(?= [a-zà-ú])','tu')]
TI=[(r'\bcom você\b','contigo'),(r'\bde você\b','de ti'),(r'\bpra você\b(?! \w+r\b)','pra ti'),(PREP+r'\bvocê\b(?= [a-zà-ú])','tu')]
NUM=[(r'\bnão (?=[a-zà-ú])(?!é\b|sei\b|foi\b|há\b)','num ')]
MERMO=[(r'\bmesmo\b','mermo'),(r'\bmesma\b','merma')]
# região: regras, aberturas, fechos de frase
R={
 'caipira':(OCE+NUM+[(r'\bmulher\b','muié'),(r'\bolhar\b','oiar'),(r'\bvelho\b','véio'),(r'\btrabalho\b','trabaio'),(r'\btrabalhar\b','trabaiar'),(r'\bmilho\b','mio'),(r'\bqualquer\b','quarquer'),(r'\balto\b','arto'),(r'\bmelhor\b','mió'),(r'\bbom\b','bão')],['Ê, trem!','Eita, sô!','Ô, sô!'],['sô']),
 'mineiro':(CE+NUM+[(r'\bbom\b','bão'),(r'\bpouquinho\b','cadim'),(r'\bnegócio\b','trem'),(r'\bcoisa\b','trem')][:3],['Uai!','Nó!','Ô, sô!'],['sô','uai']),
 'paraibano':(TU,['Oxente!','Vixe!','Eita!','Oxe!'],['visse?']),
 'cearense':(TU+NUM+MERMO+[(r'\bmenino\b','bichim')],['Arre égua!','Armaria!','Marminino!'],['macho','viu?']),
 'baiano':([(r'\blegal\b','massa')],['Oxe!','Ó paí, ó!','Colé!'],['viu?','meu rei']),
 'paulistano':([(r'\blegal\b','da hora'),(r'\btrabalho\b','trampo'),(r'\bamigos\b','parças')],['Meu!','Mano!','Ô, loco, meu!'],['meu','mano','tá ligado?']),
 'cuiabano':(NUM,['Vôte!','Tchá por Deus!','Aguaceiro!'][:2],['guri','xômano']),
 'goiano':(CE+NUM+[(r'\bbom\b','bão'),(r'\bdemais\b','dimais')],['Uai!','Nu!','Ê, trem bão!'],['uai','sô']),
 'amazonense':(TU+MERMO,['Olha já!','Égua!'],['maninho','mano']),
 'carioca':(TU+MERMO+[(r'\blegal\b','maneiro')],['Caraca!','Aí!','Qual é!'],['mermão','tá ligado?','morô?']),
 'maranhense':(TI,['Éguas!','Hem-hem!','Ê, pequeno!'],['pequeno','viu?']),
 'gaucho':(TI+[(r'\blegal\b','tri'),(r'\bmenino\b','guri'),(r'\bmenina\b','guria'),(r'\bbriga\b','peleia')],['Bah!','Barbaridade!','Mas bah!'],['tchê']),
 'paraense':(TU+MERMO+[(r'\blegal\b','pai d’égua')],['Égua!','Olha!','Tu é doido!'],['mano','tá?']),
 'brasiliense':([(r'\blegal\b','massa')],['Véi!','Oxe, véi!'],['véi']),
 'sertanejo':(TU+NUM+MERMO,['Oxente!','Vixe Maria!','Eita!'],['visse?','cabra']),
}
MAPAS=[('LittlerootTown|OldaleTown|Route10[123]','caipira'),('PetalburgCity|PetalburgWoods|Route104','mineiro'),('RustboroCity|Route11[56]|RusturfTunnel','paraibano'),('DewfordTown|Route10[67]|GraniteCave','cearense'),
 ('SlateportCity|Route10[89]|AbandonedShip','baiano'),('MauvilleCity|Route11[078]|NewMauville','paulistano'),('VerdanturfTown','cuiabano'),('FallarborTown|LavaridgeTown|Route11[34]|MtChimney|JaggedPass|MeteorFalls','goiano'),
 ('Route11[12]|Sertao|MirageTower','sertanejo'),('FortreeCity|Route119|Route12[03]','amazonense'),('LilycoveCity|Route12[124]|MtPyre|SafariZone|ShoalCave','carioca'),('MossdeepCity|Route12[57]','maranhense'),
 ('SootopolisCity|Route126|Route128','gaucho'),('PacifidlogTown|Route129|Route13[0-4]','paraense'),('EverGrandeCity|VictoryRoad','brasiliense')]
def regiao(m):
    return next((r for p,r in MAPAS if re.match(f'(?:{p})(?:_|$)',m)),None)
def troca(t,regras):
    for p,s in regras:
        t=re.sub(p,lambda m:s[0].upper()+s[1:] if m[0][0].isupper() else s,t,flags=I)
    return t.replace('vosmecê','você')
# quem tem voz própria (gente de fora, vilões, família) ou é máquina/sistema
FALANTE=re.compile(r"^(\{RIVAL\}|\{PLAYER\}|Ciro|Damião|Cosme|Painho|Mainha|Olavo|Valério|Iberê|Craudin|Mestre Raimundo|Prof\. Jacarandá|Jacarandá|Seu Dorival|Pipa|Zigzagoon|Skitty|Wingull|Azurill|Azumarill|Kecleon|Apresentador|Jurado|João|Gabi|Lucas|Dan|[A-Z]{2,}): ")
PULA=re.compile(r'Progresso S\.A\.|Coivara|^“|Doutor\b')
MAQ=re.compile(r'Aqua|Magma|Archie|Maxie|Grunt|Matt|Shelly|Tabitha|Courtney|Steven|Wallace|Mom|Dad|Rival|May|Brendan|Birch|Trick|Gabby|Ty[A-Z]|GymStatue|Regi|Braille|PC|Elevator|Floor|Roulette|Slot|Prize|Quiz|TV|Contest|Judge|Winstrate(?!s)|Name.?Rater|Lottery|Blender|Linda$|Pokenav|MatchCall|Rematch|Register|Kanto|Which|Question|Nickname|NoSpace|Scott|TrainerTips|Placa|Tale$|House$|Entering|HM0|Explosion')
def curta(t): return len(t)<14 or re.search(r'…\s*$',t)
def sotaque(lab,t,r):
    reg,ab,fe=R[r]; h=zlib.crc32(lab.encode()); u=troca(t,COM+reg)
    cx=u.split(' / '); intro=re.search(r'Defeat|Intro',lab)
    if any(w.strip('!?,').lower() in u.lower() for w in ab+fe if len(w)>3): return u           # já tem o tempero
    m=h%10
    if m<4 and re.match(r'^[A-ZÀ-Ú]',cx[0]) and not FALANTE.match(cx[0]) and not re.match(r"^[\wÀ-ú. ]{2,20}: |^(Uau|Ah|Oh|Ei|Opa|Eita|Oi|Nossa|Hã|Quê|Hum|Olá|Uai|Bah|Ai|Ih|Salve)\b",cx[0]) and '?' not in cx[0][:25]:
        cx[0]=ab[h//10%len(ab)]+' '+cx[0]
    elif m<8:
        k=len(cx)-1; f=fe[h//10%len(fe)]; q=re.match(r'^(.*[a-zà-ú0-9])([.!?])$',cx[k])
        fim=q and re.split(r'[.!?…]\s+',q[1])[-1]
        if q and 10<=len(fim)<=60 and not re.search(r', \w+$',fim) and (q[2]!='?' or not f.endswith('?')):
            cx[k]=q[1]+', '+(f if f.endswith('?') else f+q[2])
    return ' / '.join(cx)
def tudo():
    out={}; placa=set()                                                     # placas e objetos não têm sotaque
    for f in glob.glob(G+'data/**/*.inc',recursive=True): placa|=set(re.findall(r'msgbox (\w+), MSGBOX_SIGN',open(f,encoding='utf8').read()))
    fs=[(f[len(G):],f.split('/')[-2]) for f in sorted(glob.glob(G+'data/maps/*/scripts.inc')) if 'Frlg' not in f]+[('data/text/trainers.inc',None)]
    for f,m in fs:
        if m and not regiao(m): continue
        for l,t in textos(f):
            r=regiao(m or l); s=l.split('_Text_')[-1]
            if not r or l in placa or re.search('PlayersHouse|BrendansHouse|MaysHouse|MirageTower|EverGrandeCity_(Sidney|Phoebe|Glacia|Drake|Champion|Hall)',l) or FORA.search(l) or NARR.search(t) or FALANTE.match(t) or PULA.search(t) or MAQ.search(s) or not t or re.search(r'\{(COLOR|FONT|PAUSE|PLAY|CLEAR|SHADOW)',t) or not re.search('[a-z]',t): continue
            n=sotaque(l,t,r)
            if n!=t: out[l]=(r,t,n)
    cur=None
    for ln in open(AQ,encoding='utf8'):
        ln=ln.strip()
        if ln.startswith('#'): cur=ln[1:]
        elif ln:
            a,b=ln.split('|',1); l=f'{cur}_Text_{a}'; out[l]=(regiao(cur),out.get(l,('','',''))[1],b)
    return out
if __name__=='__main__':
    o=tudo()
    if len(sys.argv)>1: open(sys.argv[1],'w',encoding='utf8').write('\n'.join(f'@{l}\n{n}\n' for l,(r,t,n) in o.items()))
    import collections; print(len(o),collections.Counter(r for r,_,_ in o.values()))
