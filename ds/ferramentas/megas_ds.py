"""megas_ds.py JOGO_GBA PASTA_ARTE80: 44 megaevoluções (17 brasileiras + 27 oficiais): dados, desenhos, pedras, cristais Z e anéis."""
import sys,os,re,json,glob,shutil,copy
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
G,A=[p.rstrip('/')+'/' for p in sys.argv[1:3]]; D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; P=D+'res/pokemon/'; M=P+'megas/'; os.makedirs(M,exist_ok=True)
sys.argv=['x']; sys.path.insert(0,D+'ferramentas'); import textos as T
BR='GRALHUCA ONCALOR MANGUEBIT BOITACHA BUMBRASA BOTOLABIA CAPIVARO SERINGOR ASSALTOMON REDENGO SOUSAURO CARAMELORD TRIOELTRO MULACEFA CUCABRA BUIUNA CANDANGOLEM'.split()
PED=dict(zip(BR,'Gralhucita Onçalorita Manguebita Boitachita Bumbrasita Botolabita Capivarita Seringorita Assaltita Redenguita Sousaurita Caramelita Trioeltrita Mulacefita Cucabrita Buiunita Candanguita'.split()))
OF='SCEPTILE BLAZIKEN SWAMPERT ALAKAZAM GYARADOS GARDEVOIR SABLEYE MAWILE AGGRON MEDICHAM MANECTRIC SHARPEDO CAMERUPT ALTARIA BANETTE ABSOL GLALIE SALAMENCE METAGROSS LUCARIO GARCHOMP ABOMASNOW GALLADE GENGAR SCIZOR HERACROSS STEELIX'.split()
PED.update(zip(OF,'Sceptilita Blazikenita Swampertita Alakazita Gyaradosita Gardevoirita Sablenita Mawilita Aggronita Medichamita Manectricita Sharpedonita Cameruptita Altarita Banettita Absolita Glalita Salamencita Metagrossita Lucarionita Garchompita Abomasita Galladita Gengarita Scizorita Heracronita Steelixita'.split()))
HAB=dict(PUNK_ROCK='SOUNDPROOF',REGENERATOR='NATURAL_CURE',SAP_SIPPER='LEAF_GUARD',WIND_RIDER='SPEED_BOOST',CURSED_BODY='PRESSURE',MAGIC_BOUNCE='SYNCHRONIZE',MOXIE='HYPER_CUTTER',DEFIANT='ANGER_POINT',PRANKSTER='SUPER_LUCK',SHEER_FORCE='ROCK_HEAD',TOUGH_CLAWS='TECHNICIAN',PIXILATE='SERENE_GRACE',REFRIGERATE='SNOW_WARNING',AERILATE='INTIMIDATE',STRONG_JAW='ADAPTABILITY',INFILTRATOR='NO_GUARD',GALVANIZE='MOTOR_DRIVE',STAMINA='SOLID_ROCK',GRASSY_SURGE='LEAF_GUARD',MISTY_SURGE='MAGIC_GUARD',SAND_FORCE='SAND_STREAM',SHADOW_TAG='SHADOW_TAG',PARENTAL_BOND='SKILL_LINK',DRAGONS_MAW='ADAPTABILITY',QUEENLY_MAJESTY='SERENE_GRACE',CORROSION='POISON_POINT',MIRROR_ARMOR='FILTER',STEAM_ENGINE='SPEED_BOOST',TERAVOLT='MOLD_BREAKER',STALWART='UNAWARE',BEAST_BOOST='SPEED_BOOST',SAND_RUSH='SAND_VEIL')
HABS=set(open(D+'generated/abilities.txt').read().split())
src='\n'.join(open(f,encoding='utf8').read() for f in glob.glob(G+'src/data/pokemon/species_info/*.h'))
def info(n):
    m=re.search(r'\[SPECIES_%s_MEGA\]\s*=\s*\{(.*?)\n\s*\},'%n,src,re.S); assert m,n
    return m[1]
def pal(p): return [tuple(map(int,l.split())) for l in open(p).read().split('\n')[3:19]]
def folha(a,p,dst):
    im=Image.fromarray(np.hstack([a,a])); im.putpalette(sum(map(list,p),[])); im.save(dst,bits=4)
def jasc(p,c): open(p,'w',newline='\r\n').write('JASC-PAL\n0100\n16\n'+'\n'.join('%d %d %d'%tuple(x) for x in c)+'\n')
def grande(a):
    # 64 -> 78: amplia por votação (sem inventar cor nem borrar)
    ys,xs=np.where(a>0); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; f=min(1.22,80/max(a.shape)); H,W=[max(1,round(s*f)) for s in a.shape]
    b=a.repeat(8,0).repeat(8,1); o=np.zeros((H,W),'u1'); lz=None
    for y in range(H):
        for x in range(W):
            q=b[int(y*b.shape[0]/H):int((y+1)*b.shape[0]/H),int(x*b.shape[1]/W):int((x+1)*b.shape[1]/W)].ravel(); o[y,x]=np.bincount(q).argmax()
    z=np.zeros((80,80),'u1'); x=(80-W)//2; z[80-H:,x:x+W]=o; return z
F=[]; fol=Image.new('RGB',(11*164,4*84),(120,150,120)); hab=set()
for i,n in enumerate(BR+OF):
    l=n.lower(); d=M+l+'/'; os.makedirs(d,exist_ok=True); b=info(n); g=G+f'graphics/pokemon/{l}/mega/'; pn,ps=pal(g+'normal.pal'),pal(g+'shiny.pal')
    if n in BR: z=np.load(A+l+'_mega.npz'); fr,bk=z['f'],z['b']
    else:
        fr=grande(np.array(Image.open(g+('front.png' if os.path.exists(g+'front.png') else 'anim_front.png')))[:64]&15); bk=grande(np.array(Image.open(g+'back.png'))[:64]&15)
    for a,k in((fr,'front'),(bk,'back')): folha(a,pn,d+f'male_{k}.png'); shutil.copy(P+f'turtwig/male_{k}.png.key',d+f'male_{k}.png.key')
    jasc(d+'normal.pal',pn); jasc(d+'shiny.pal',ps)
    e=json.load(open(P+f'{l}/data.json')); c=lambda k,x=None:(lambda m:m[1].strip() if m else x)(re.search(r'\.%s\s*=\s*(.*?),\n'%k,b))
    for k,v in dict(attack='Attack',defense='Defense',speed='Speed',special_attack='SpAttack',special_defense='SpDefense').items(): e['base_stats'][k]=int(re.findall(r'\d+',c('base'+v))[-1])
    t=[x.replace('FAIRY','MYSTERY') for x in re.findall(r'TYPE_\w+',c('types'))]; e['types']=(t*2)[:2]
    h=re.findall(r'ABILITY_(\w+)',re.search(r'\.abilities = \{(.*?)\}',b)[1])[0]; h=HAB.get(h,h); 
    if 'ABILITY_'+h not in HABS: hab.add(h); h='PRESSURE'
    e['abilities']=['ABILITY_'+h]*2; e.pop('pokedex_data',0); e.pop('catching_show',0); json.dump(e,open(d+'data.json','w'),indent=2)
    F.append(l); fol.paste(Image.open(d+'male_front.png').crop((0,0,80,80)).convert('RGB'),(i%11*164,i//11*84)); fol.paste(Image.open(d+'male_back.png').crop((0,0,80,80)).convert('RGB'),(i%11*164+82,i//11*84))
fol.save(os.environ.get('FOLHA','/dev/null') if os.environ.get('FOLHA') else os.devnull,'PNG'); print('habilidades sem par:',hab)
open(M+'lista.txt','w').write('\n'.join(F)+'\n')
item=lambda n:'ITEM_PEDRA_'+n
open(D+'include/megas_lista.h','w').write('// gerado por ferramentas/megas_ds.py: MEGA(espécie, pedra, pasta)\n'+''.join(f'MEGA(SPECIES_{n}, {item(n)}, "{n.lower()}")\n' for n in BR+OF))
# itens: anéis, pedras e cristais
TZ=[('NORMAL','Normal',(168,168,152)),('FIRE','Fogo',(240,96,48)),('WATER','Água',(80,144,248)),('ELECTRIC','Elétrico',(248,208,40)),('GRASS','Planta',(96,200,80)),('ICE','Gelo',(136,216,232)),('FIGHTING','Lutador',(200,56,56)),('POISON','Veneno',(168,72,176)),('GROUND','Terra',(216,176,88)),('FLYING','Voador',(152,176,248)),('PSYCHIC','Psíquico',(248,88,144)),('BUG','Inseto',(160,184,40)),('ROCK','Pedra',(184,152,72)),('GHOST','Fantasma',(112,88,160)),('DRAGON','Dragão',(104,72,248)),('DARK','Sombrio',(104,80,72)),('STEEL','Aço',(168,176,200)),('MYSTERY','Fada',(248,152,200))]
I=[('MEGA_ANEL','Mega Anel','Mega Anéis','um','Acorda as Megapedras. Aperte SELECT ou toque em MEGA na luta.','anel_mega',1),('ANEL_Z','Anel Z','Anéis Z','um','Acorda os Cristais Z. Aperte SELECT ou toque em Z na luta.','anel_z',1)]
nomeP=lambda n:json.load(open(P+n.lower()+'/data.json'))['pokedex_data']['en']['name']
for n in BR+OF: I.append(('PEDRA_'+n,PED[n],PED[n]+'s','uma',f'Com ela, {nomeP(n)} megaevolui na batalha.','pedra_'+n.lower(),0))
for k,n,_ in TZ: I.append(('CRISTAL_'+k,'Cristal Z '+n,'Cristais Z '+n,'um',f'Solta um Golpe Z do tipo {n} uma vez por batalha.','cristal_'+k.lower(),0))
f=D+'generated/items.txt'; L=open(f).read().split(); k=L.index('MAX_ITEMS'); L[k:k]=['ITEM_'+x[0] for x in I if 'ITEM_'+x[0] not in L]; open(f,'w').write('\n'.join(L)+'\n')
chave=json.load(open(D+'res/items/data/vs_seeker.json')); solto=json.load(open(D+'res/items/data/nugget.json'))
for k,n,pl,a,d,ic,ch in I:
    q=T.quebra(d,200)[0]; assert len(q)<=3,(k,q)
    j=dict(chave if ch else solto,name=n,plural=pl,article=a,description=[x+('\n' if i<len(q)-1 else '') for i,x in enumerate(q)],icon=dict(sprite=ic+'_NCGR',palette=ic+'_NCLR'),gbaID='GBA_ITEM_NONE')
    if ch: j['fieldUseFunc']='ITEM_USE_FUNC_NONE'; j['canRegister']=False
    else: j['price']=0
    json.dump(j,open(D+f'res/items/data/{k.lower()}.json','w'),ensure_ascii=False,indent=2)
FU=(164,222,106)
def tons(c): 
    c=np.array(c,float); return [tuple(int(v) for v in np.clip(x,0,255)) for x in (c*.35,c*.6,c*.8,c,c+(255-c)*.4,c+(255-c)*.75)]
def icone(ic,p,des):
    pal=[FU,(41,33,41)]+p; im=Image.new('P',(32,32),0); im.putpalette(sum(map(list,pal+[(0,0,0)]*(256-len(pal))),[])); d=ImageDraw.Draw(im); des(d); a=np.array(im); m=a>0; a[nd.binary_dilation(m)&~m]=1; im=Image.fromarray(a); im.putpalette(sum(map(list,pal+[(0,0,0)]*(256-len(pal))),[])); im.save(D+f'res/items/icons/{ic}.png',bits=4)
    open(D+f'res/items/icons/{ic}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n256\r\n'+''.join('%d %d %d\r\n'%t for t in pal+[(0,0,0)]*(256-len(pal)))); return im
def pedra(d):
    d.ellipse((6,6,25,25),fill=2); d.ellipse((6,6,23,23),fill=3); d.ellipse((7,7,21,21),fill=4); d.ellipse((8,8,17,17),fill=5)
    d.line([(15,24),(12,19),(17,15),(13,10),(16,7)],fill=8,width=3); d.line([(14,23),(11,19),(16,15),(12,10),(15,8)],fill=9,width=1); d.ellipse((9,9,12,12),fill=7)
def cristal(d):
    d.polygon([(16,3),(25,11),(23,24),(16,29),(9,24),(7,11)],fill=3); d.polygon([(16,3),(16,29),(9,24),(7,11)],fill=5); d.polygon([(16,3),(12,11),(7,11)],fill=6); d.polygon([(16,3),(20,11),(25,11)],fill=4); d.polygon([(12,12),(20,12),(13,20),(20,20),(20,22),(11,22),(11,20),(18,14),(12,14)],fill=7)
def anel(d):
    d.ellipse((5,11,27,28),outline=3,width=4); d.arc((5,11,27,28),180,330,fill=6,width=2); d.ellipse((10,3,22,15),fill=8); d.ellipse((11,4,20,13),fill=9); d.ellipse((13,5,16,8),fill=7)
IC=[]; med=lambda n:pal(M+n.lower()+'/normal.pal')
def corde(n):
    p=np.array(med(n)[1:],float); a=np.array(Image.open(M+n.lower()+'/male_front.png'))[:, :80]; w=np.bincount(a.ravel(),minlength=16)[1:16]; s=p.max(1)-p.min(1); o=(s*np.sqrt(w)).argsort()[::-1]; return p[o[0]],p[next((i for i in o[1:] if abs(p[i]-p[o[0]]).sum()>150),o[1])]
IC.append(icone('anel_mega',tons((120,120,150))+[(222,90,190),(255,190,240)],anel)); IC.append(icone('anel_z',tons((70,70,80))+[(240,180,30),(255,240,150)],anel))
for n in BR+OF:
    a,b=corde(n); IC.append(icone('pedra_'+n.lower(),tons(a)+[tuple(int(v) for v in b*.75),tuple(int(v) for v in b)],pedra))
for k,_,c in TZ: IC.append(icone('cristal_'+k.lower(),tons(c),cristal))
mb=D+'res/items/icons/meson.build'; s=open(mb).read(); od=D+'res/items/item_icon.order'; o=open(od).read()
for x in I:
    for ext in('png','pal'):
        if f"'{x[5]}.{ext}'" not in s: s=s.replace(f"    'vs_seeker.{ext}',\n",f"    'vs_seeker.{ext}',\n    '{x[5]}.{ext}',\n")
    if x[5]+'.NCGR' not in o: o=o.rstrip('\n')+f'\n{x[5]}.NCGR\n{x[5]}.NCLR\n'
open(mb,'w').write(s); open(od,'w').write(o)
if os.environ.get('FOLHA'):
    w=Image.new('RGB',(16*66,4*66),FU)
    for i,im in enumerate(IC): w.paste(im.convert('RGB').resize((64,64),0),(i%16*66,i//16*66))
    w.save(os.environ['FOLHA']+'i.png','PNG')
print(len(F),'megas',len(I),'itens')
