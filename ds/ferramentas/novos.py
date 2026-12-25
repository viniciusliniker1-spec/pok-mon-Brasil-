"""novos.py: leva os Pokémon brasileiros do jogo de GBA para o Platinum (dados, sprites, gritos).
uso: python3 ferramentas/novos.py JOGO_GBA REPO_ARTE"""
import re,os,sys,json,glob,shutil,textwrap,copy
import numpy as np
from PIL import Image, ImageFilter
G,R=[p.rstrip('/')+'/' for p in sys.argv[1:3]]; D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; P=D+'res/pokemon/'
ORDEM='pinhapio gralpinha gralhuca filhonca brasonca oncalor mangueco parabolejo manguebit'.split()
# arte original: arquivo, fundo, posição na folha, tamanho no DS
FOLHAS={'gralhuca.png':('m',['pinhapio','gralpinha','gralhuca']),'oncalor.jpg':('g',['filhonca','brasonca','oncalor']),'manguebit.png':('a',['mangueco','parabolejo','manguebit'])}
TAM=dict(zip(ORDEM,[54,72,80,56,70,80,50,68,80]))
# golpes que não existem no Platinum -> equivalente provisório
TROCA=dict(LEAFAGE='ABSORB',BR_PINHAO='BULLET_SEED',BR_ARAUCARIA='LEAF_STORM',FLAME_CHARGE='FLAME_WHEEL',BR_BOTE_DA_ONCA='FAINT_ATTACK',LOW_SWEEP='LOW_KICK',BR_ESTURRO='HEAT_WAVE',BR_MARACATU='METAL_SOUND',ROUND='UPROAR',BR_BATIDA_DO_MANGUE='MUDDY_WATER')
DEX={'pinhapio':'Usa casca de pinhão como capacete.\nBravo, ergue as asas e agita o\nbroto da cabeça.','gralpinha':'Enterra pinhões no Sul do Brasil.\nOnde ela esquece um, nasce uma\naraucária.','gralhuca':'Guardião das matas de araucária.\nSua armadura de pinha aguenta\naté tempestade.',
'filhonca':'Treina socos em troncos desde\nfilhote. A faixa esquenta quando\nencontra um rival à altura.','brasonca':'Corre pelo Pantanal sem fazer\nbarulho. As patas em brasa deixam\npegadas de fumaça.','oncalor':'Seu rugido aquece o Pantanal. Só\nusa toda a força contra quem\nameaça os mais fracos.',
'mangueco':'Vive na lama do mangue. A antena\ncapta ritmos distantes, e ele\nbatuca com as garras.','parabolejo':'Suas parabólicas pegam qualquer\nrádio do mundo e misturam tudo\ncom maracatu.','manguebit':'Do tambor sai um som que faz a\nmaré subir. Suas raízes seguram\no mangue inteiro.'}
FORMA=dict(zip(ORDEM,['WINGED','WINGED','WINGED']+['BIPEDAL_TAILED']*3+['INSECTOID']*3))
src='\n'.join(open(f).read() for f in glob.glob(G+'src/data/pokemon/species_info/brasil*.h'))
lv='\n'.join(open(f).read() for f in glob.glob(G+'src/data/pokemon/level_up_learnsets/brasil*.h'))
existe=set(open(D+'generated/moves.txt').read().split())
def info(n):
    b=re.search(r'\[SPECIES_%s\] =\n\{(.*?)\n\},'%n.upper(),src,re.S)[1]
    c=lambda k,d=None:(lambda m:m[1].strip() if m else d)(re.search(r'\.%s\s*=\s*(.*?),\n'%k,b,re.S))
    return b,c
def pal(n,k): return [tuple(map(int,l.split())) for l in open(f'{G}graphics/pokemon/{n}/{k}.pal').read().split('\n')[3:19]]
def frente(n):
    for f,(bg,ns) in FOLHAS.items():
        if n in ns: break
    im=np.array(Image.open(R+'arte/iniciais/originais/'+f).convert('RGBA')).astype('f4'); X=im[...,:3]
    if bg=='a': al=im[...,3]/255
    elif bg=='m': al=1-np.clip((np.minimum(X[...,0],X[...,2])-X[...,1]-60)/90,0,1)
    else: al=1-np.clip((X[...,1]-np.maximum(X[...,0],X[...,2])-50)/80,0,1)
    from scipy import ndimage as nd
    L,q=nd.label(nd.binary_dilation(al>.5,iterations=6)); t=nd.sum(al>.5,L,range(1,q+1)); g=sorted(np.argsort(t)[-3:]+1,key=lambda i:nd.center_of_mass(L==i)[1])
    m=L==g[ns.index(n)]; al=al*m; ys,xs=np.where(al>.5); s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]; al=al[s]; X=X[s]
    if bg=='m': X=X.copy(); X[...,0]=np.where(al<.98,np.minimum(X[...,0],X[...,1]+40),X[...,0]); X[...,2]=np.where(al<.98,np.minimum(X[...,2],X[...,1]+60),X[...,2])
    if bg=='g': X=X.copy(); X[...,1]=np.where(al<.98,np.minimum(X[...,1],X[...,0]),X[...,1])
    f=TAM[n]/max(al.shape); T=(max(1,round(al.shape[1]*f)),max(1,round(al.shape[0]*f)))
    rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(T,Image.LANCZOS))
    A=rz(al); C=np.clip(np.stack([rz(X[...,k]*al) for k in range(3)],-1)/np.maximum(A,1e-2)[...,None],0,255)
    return A>.5,C
def poe(a,chao=True):
    o=np.zeros((80,80),'u1'); h,w=a.shape; y=80-h; x=(80-w)//2; o[y:,x:x+w]=a; return o
def folha(a,p,dst):
    im=Image.fromarray(np.hstack([a,a])); im.putpalette(sum(map(list,p),[])); im.save(dst,bits=4)
def jasc(p,c): open(p,'w',newline='\r\n').write('JASC-PAL\n0100\n16\n'+'\n'.join('%d %d %d'%tuple(x) for x in c)+'\n')
IP=np.array([list(map(int,l.split())) for l in open(P+'.shared/pl_poke_icon.pal').read().split('\n')[3:] if l.strip()],'f4')
base=json.load(open(P+'turtwig/data.json')); spr=json.load(open(P+'turtwig/sprite_data.json'))
for n in ORDEM:
    d=P+n+'/'; os.makedirs(d,exist_ok=True); b,c=info(n); N=int; pn,ps=pal(n,'normal'),pal(n,'shiny')
    m,C=frente(n); q=np.array(pn[1:],'f4'); w=np.array([.9,1.2,.8]); a=(((C[:,:,None]-q)*w)**2).sum(-1).argmin(-1)+1; a=np.where(m,a,0).astype('u1')
    # contorno: borda usa a cor mais escura
    from scipy import ndimage as nd
    esc=int(np.array(pn[1:]).sum(1).argmin())+1; borda=m&~nd.binary_erosion(m,border_value=0); luz=C.mean(-1); a[borda&(luz<150)]=esc
    fr=poe(a); bk=np.array(Image.open(f'{G}graphics/pokemon/{n}/back.png')); ys,xs=np.where(bk>0); bk=poe(bk[ys.min():ys.max()+1,xs.min():xs.max()+1])
    for s in 'male','female':
        folha(fr,pn,f'{d}{s}_front.png'); folha(bk,pn,f'{d}{s}_back.png')
        for k in 'front','back': shutil.copy(f'{P}turtwig/{s}_{k}.png.key',f'{d}{s}_{k}.png.key')
    jasc(d+'normal.pal',pn); jasc(d+'shiny.pal',ps)
    e=copy.deepcopy(base); st=dict(hp='HP',attack='Attack',defense='Defense',speed='Speed',special_attack='SpAttack',special_defense='SpDefense')
    e['base_stats']={k:N(c('base'+v)) for k,v in st.items()}; e['ev_yields']={k:N(c('evYield_'+v,'0')) for k,v in st.items()}
    t=re.findall(r'TYPE_\w+',c('types')); e['types']=(t*2)[:2]; e['catch_rate']=N(c('catchRate')); e['base_exp_reward']=min(255,N(c('expYield')))
    g=re.findall(r'EGG_GROUP_\w+',c('eggGroups')); g=[x for x in g if x in open(D+'generated/egg_groups.txt').read().split()] or ['EGG_GROUP_FIELD']; e['egg_groups']=(g*2)[:2]
    ab=re.findall(r'ABILITY_\w+',c('abilities'))[:2]; e['abilities']=ab; e['body_color']='MON_COLOR_'+c('bodyColor').split('_')[-1]
    ls=re.search(r's%sLevelUpLearnset\[\] = \{(.*?)\};'%n.capitalize(),lv,re.S)[1]; ls=[[max(1,int(x)),y] for x,y in re.findall(r'\(\s*(\d+), MOVE_(\w+)\)',ls) if int(x)]
    vis=set(); L=[]
    for x,y in ls:
        y='MOVE_'+TROCA.get(y,y); assert y in existe,(n,y)
        if y not in vis: vis.add(y); L.append([x,y])
    e['learnset']['by_level']=L[:20]
    e['learnset']['egg_moves']=[]
    ev=re.search(r'EVOLUTION\(\{EVO_LEVEL, (\d+), (SPECIES_\w+)\}',b); e['evolutions']=[['EVO_LEVEL',int(ev[1]),ev[2]]] if ev else []
    e['offspring']='SPECIES_'+ORDEM[ORDEM.index(n)//3*3].upper()
    x=e['pokedex_data']; x.pop('height_inches',0); x.pop('weight_pounds',0); x['height_meters']=N(c('height'))/10; x['weight_kilograms']=N(c('weight'))/10; x['body_shape']='SHAPE_'+FORMA[n]
    nome=re.search(r'speciesName = _\("(.*?)"',b)[1]; cat=re.search(r'categoryName = _\("(.*?)"',b)[1]
    for l in ('en','fr','de','it','es','jp'):
        x[l]={'name':nome,'category':'Pokémon '+cat,'entry_text':DEX[n].splitlines(True)}
    json.dump(e,open(d+'data.json','w'),ensure_ascii=False,indent=4)
    s=copy.deepcopy(spr); s['front']['y_offset']={'male':0,'female':0}; s['back']['y_offset']={'male':0,'female':0}; s['front']['addl_y_offset']=0; s['shadow']['size']='SHADOW_SIZE_'+('SMALL','MEDIUM','LARGE')[ORDEM.index(n)%3]
    json.dump(s,open(d+'sprite_data.json','w'),indent=4)
    # ícone: 32x32 -> dois quadros; paletas dos ícones do Platinum
    gi=Image.open(f'{G}graphics/pokemon/{n}/icon.png'); gp=np.array([list(map(int,l.split())) for l in open(f"{G}graphics/pokemon/icon_palettes/pal{c('iconPalIndex')}.pal").read().split('\n')[3:19]],'f4')
    ga=np.array(gi)&15; best=None
    for k in range(len(IP)//16):
        q=IP[k*16+1:k*16+16]; cr=lambda v:np.concatenate([v.mean(-1,keepdims=True)*1.2,(v-v.mean(-1,keepdims=True))*1.8],-1); mp=((cr(gp)[:,None]-cr(q))**2).sum(-1); z=mp.argmin(1)+1; z[0]=0; er=mp.min(1)[ga[ga>0]].sum()
        if best is None or er<best[0]: best=(er,k,z)
    e['icon_palette']=best[1]; im=Image.fromarray(best[2][ga].astype('u1')); im.putpalette([int(v) for v in IP[best[1]*16:best[1]*16+16].ravel()]); im.save(d+'icon.png',bits=4)
    json.dump(e,open(d+'data.json','w'),ensure_ascii=False,indent=4)
    shutil.copy(P+'turtwig/footprint.png',d+'footprint.png'); shutil.copy(P+'turtwig/meson.build',d+'meson.build'); shutil.copy(P+'turtwig/cry.txt',d+'cry.txt')
    from scipy.io import wavfile; from scipy.signal import resample_poly
    r,z=wavfile.read(f'{G}sound/direct_sound_samples/cries/br_{n}.wav'); z=z.astype('f4'); z=(z-128)/128 if z.min()>=0 and z.max()>1.5 and z.max()<=255 else z/32768
    if r!=13379: z=resample_poly(z,13379,r)
    z=z/max(1e-6,abs(z).max())*.85; wavfile.write(d+'cry.wav',13379,(z*32767).astype('i2'))
# registro: lista de espécies e tabela de sons (índice do grito = número da espécie)
f=D+'generated/species.txt'; L=open(f).read().split(); novos=['SPECIES_'+n.upper() for n in ORDEM if 'SPECIES_'+n.upper() not in L]; k=L.index('SPECIES_EGG'); L[k:k]=novos; open(f,'w').write('\n'.join(L)+'\n')
f=D+'res/sound/pl_sound_data.json'; t=open(f).read(); j=json.loads(t)
for lista,pre,ext in (('bankInfo','BANK_BR_','sbnk'),('wavarcInfo','WAVE_ARC_BR_','swar')):
    v=j[lista]; tem={x.get('name') for x in v}; q=[n for n in ORDEM if pre+n.upper() not in tem]
    if not q: continue
    i=[x.get('name') for x in v].index(('BANK' if ext=='sbnk' else 'WAVE_ARC')+'_PV516_SKY'); assert i==L.index(novos[0]),(i,L.index(novos[0]))
    assert all(not x['name'] for x in v[i+1:i+1+len(q)]); del v[i+1:i+1+len(q)]
    v[i:i]=[dict(name=pre+n.upper(),fileName=f'{n}/cry.{ext}',**({'waves':['WAVE_ARC_BR_'+n.upper(),'','','']} if ext=='sbnk' else {})) for n in q]
json.dump(j,open(f,'w'),indent='\t',ensure_ascii=False)
print('ok')
