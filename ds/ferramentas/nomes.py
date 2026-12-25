"""nomes.py JOGO_GBA: traz para o Platinum os nomes e descrições em português de golpes, itens, habilidades e naturezas."""
import re,sys,os,json,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import textos as T
D=T.D; G=sys.argv[1].rstrip('/')+'/'; ler=lambda p:open(G+p,encoding='utf8').read()
def limpa(s): return re.sub(r'\s+',' ',''.join(re.findall(r'"((?:[^"\\]|\\.)*)"',s)).replace('\\n',' ').replace('\\l',' ').replace('\\p',' ')).replace('…','...').replace("'",'’').replace('{POKEBLOCK}','Poffin').strip()
def blocos(src,pre):
    r={}; p=[(m.start(),m[1]) for m in re.finditer(r'^    \[(%s_\w+)\] ?='%pre,src,re.M)]
    for i,(a,k) in enumerate(p): r[k]=src[a:p[i+1][0] if i+1<len(p) else len(src)]
    return r
comp={k:limpa(v) for f in glob.glob(G+'src/data/*.h') for k,v in re.findall(r'(\w+)\[\] = _\(([^;]*?)\);',open(f,encoding='utf8').read())}
def campo(b,c):
    m=re.search(r'\.%s\s*=\s*([^=]*?)(?=,\s*(?:\n\s*[.}#]|$))'%c,b,re.S)
    if not m: return None
    return limpa(m[1]) or comp.get(m[1].strip())
def caixa(txt,orig):
    lim=max(T.larg(l.strip('\n')) for l in orig)+4; n=len(orig)
    L=T.quebra(txt,lim)[0]
    if len(L)>max(n,LMAX): L=T.quebra(txt,LARG)[0]
    return [l+('\n' if i<len(L)-1 else '') for i,l in enumerate(L)],len(L)
ALIAS=dict(MOVE_VICE_GRIP='MOVE_VISE_GRIP',MOVE_SOFTBOILED='MOVE_SOFT_BOILED',MOVE_HI_JUMP_KICK='MOVE_HIGH_JUMP_KICK',MOVE_SELFDESTRUCT='MOVE_SELF_DESTRUCT',MOVE_SMELLING_SALT='MOVE_SMELLING_SALTS',MOVE_FAINT_ATTACK='MOVE_FEINT_ATTACK',MOVE_SMOKE_SCREEN='MOVE_SMOKESCREEN',ITEM_SILVERPOWDER='ITEM_SILVER_POWDER',ITEM_BRIGHTPOWDER='ITEM_BRIGHT_POWDER',ITEM_DEEPSEASCALE='ITEM_DEEP_SEA_SCALE',ITEM_DEEPSEATOOTH='ITEM_DEEP_SEA_TOOTH',ITEM_STICK='ITEM_LEEK',ITEM_THUNDERSTONE='ITEM_THUNDER_STONE',ITEM_TINYMUSHROOM='ITEM_TINY_MUSHROOM',ITEM_TWISTEDSPOON='ITEM_TWISTED_SPOON',ITEM_X_SPECIAL='ITEM_X_SP_ATK',ITEM_BLACKGLASSES='ITEM_BLACK_GLASSES',ITEM_ENERGYPOWDER='ITEM_ENERGY_POWDER',ITEM_PARLYZ_HEAL='ITEM_PARALYZE_HEAL',ITEM_NEVERMELTICE='ITEM_NEVER_MELT_ICE',ITEM_S_S_TICKET='ITEM_SS_TICKET')
EXTRA={}
for l in open(D+'ferramentas/itens_ds.txt',encoding='utf8'):
    k,n,d=l.rstrip('\n').split(' = '); EXTRA['ITEM_'+k]='.name = X("%s"),\n .description = X("%s"),\n}'%(n,d)
CARTA=dict(FLAME='Brasa',AIR='Vento',BLOOM='Flor',GRASS='Mato',BRICK='Tijolo',SNOW='Neve',STEEL='Aço',HEART='Coração',TUNNEL='Túnel',MOSAIC='Mosaico',SPACE='Espaço',BUBBLE='Bolha')
for k,v in CARTA.items(): EXTRA[f'ITEM_{k}_MAIL']='.name = X("Carta %s"),\n .description = X("Papel de carta decorado. Dê para um Pokémon segurar e entregar."),\n}'%v
MT=re.search(r'sTMHMMoves\[\][^{]*\{(.*?)\};',open(D+'build/res/items/item_tm_move_map.h').read(),re.S); MT=re.findall(r'MOVE_\w+',MT[1]) if MT else []
sem=[]; grande=[]
M=blocos(ler('src/data/moves_info.h'),'MOVE'); LMAX,LARG=5,110
for f in glob.glob(D+'res/moves/*/data.json'):
    j=json.load(open(f)); k='MOVE_'+os.path.basename(os.path.dirname(f)).upper(); b=M.get(ALIAS.get(k,k))
    n=b and campo(b,'name')
    if not n or n=='-': sem.append(k); continue
    j['name']=n; d=campo(b,'description')
    if T.larg(n)>84: grande.append((k,n))
    if d and j['description']:
        j['description'],q=caixa(d,j['description'])
        if q>5: grande.append((k,d))
    open(f,'w').write(json.dumps(j,ensure_ascii=False,indent=4))
I=blocos(ler('src/data/items.h'),'ITEM'); LMAX,LARG=3,214
for f in glob.glob(D+'res/items/data/*.json'):
    j=json.load(open(f)); k='ITEM_'+os.path.basename(f)[:-5].upper(); b=EXTRA.get(k) or I.get(ALIAS.get(k,k)); mt=re.match(r'ITEM_(TM|HM)(\d\d)$',k)
    if mt and MT:
        mv=MT[int(mt[2])-1+(92 if mt[1]=='HM' else 0)]; b='.name = X("%s%s"),\n .description = X("%s"),\n}'%('MT' if mt[1]=='TM' else 'MO',mt[2],campo(M[ALIAS.get(mv,mv)],'description'))
    n=b and campo(b,'name')
    if not n or '?' in n: sem.append(k); continue
    j['name']=n; j['plural']=campo(b,'pluralName') or (n if ' de ' not in n and ' do ' not in n and ' da ' not in n and n.count(' ')==0 and False else n if n.endswith('s') else n+'s'); p=n.split()[0].lower()
    j['article']='uma' if re.search(r'(a|ã|ção|são|ade|gem)$',p) and p not in('mapa','amuleto','cola') else 'um'
    d=campo(b,'description')
    if d and j['description']:
        j['description'],q=caixa(d,j['description'])
        if q>3: grande.append((k,d))
    if T.larg(n)>100: grande.append((k,n))
    open(f,'w').write(json.dumps(j,ensure_ascii=False,indent=2))
A=blocos(ler('src/data/abilities.h'),'ABILITY'); ids=open(D+'generated/abilities.txt').read().split(); LMAX,LARG=2,214
for arq,c,up in (('ability_names','name',0),('ability_names_uppercase','name',1),('ability_descriptions','description',0)):
    p=D+f'res/text/{arq}.json'; j=json.load(open(p))
    for i,m in enumerate(j['messages']):
        if not i or ids[i] not in A: continue
        t=campo(A[ids[i]],c)
        if not t: sem.append((arq,ids[i])); continue
        if c=='name': m['en_US']=t.upper() if up else t
        else:
            m['en_US'],q=caixa(t,m['en_US'] if isinstance(m['en_US'],list) else [m['en_US']])
            if q>2: grande.append((ids[i],t))
    open(p,'w').write(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
N=blocos(ler('src/pokemon.c'),'NATURE'); p=D+'res/text/nature_names.json'; j=json.load(open(p)); ns=open(D+'generated/natures.txt').read().split() if os.path.exists(D+'generated/natures.txt') else list(N)
for i,m in enumerate(j['messages']): m['en_US']=campo(N[ns[i]],'name')
open(p,'w').write(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
print('sem tradução',len(sem),sem); print('grandes',len(grande),grande[:40])
