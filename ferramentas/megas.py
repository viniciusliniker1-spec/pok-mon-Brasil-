# megas.py: 8 megas brasileiras novas + pedras próprias (as de Hoenn voltam aos donos), vendedora de pedras e chefes que usam mega
import re,os,json,sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
import sheets as s
S=s.S; R='/home/user/pokemon-brasil/'; G=R+'graphics/'
rd=lambda f:open(R+f,encoding='utf8').read()
def wr(f,t): open(R+f,'w',encoding='utf8').write(t)
cam=lambda x:x.capitalize()
# espécie: (folha, coluna, altura), bônus HP/At/Df/AE/DE/Ve, tipos ou None, habilidade, pedra, escala, texto da Pokédex
N={'BOITACHA':((1,0),(0,10,20,43,17,10),None,'INTIMIDATE','Boitachita','Boitachitas','Veste o crânio dos bichos que assustou. Cada escama virou um olho aceso que nunca pisca.'),
'BUMBRASA':((1,1),(0,40,25,0,25,10),None,'REGENERATOR','Bumbrasita','Bumbrasitas','A festa inteira cabe em seu couro. Enquanto alguém dançar em volta, ele nunca cai de vez.'),
'BOTOLABIA':((1,2),(0,0,20,45,20,15),None,'PIXILATE','Botolabita','Botolabitas','Trocou o chapéu por uma capa de rio. Onde passa, até a correnteza para e suspira.'),
'CAPIVARO':((1,3),(0,20,30,20,40,-10),None,'THICK_FAT','Capivarita','Capivaritas','Uma fonte termal nasceu em suas costas. A calma dele é tão forte que virou defesa.'),
'SERINGOR':((2,0),(0,35,40,20,20,-15),None,'STAMINA','Seringorita','Seringoritas','O látex dos cortes brilha à noite. Suas lamparinas guiam os perdidos para fora da mata.'),
'ASSALTOMON':((2,1),(0,32,15,20,10,23),'DARK, TYPE_FIRE','SPEED_BOOST','Assaltita','Assaltitas','A moto pegou fogo e ganhou vontade própria. Quando se ouve o ronco, o celular já foi.'),
'REDENGO':((2,2),(0,62,18,10,10,0),'GRASS, TYPE_FIGHTING','SHEER_FORCE','Redenguita','Redenguitas','Levantou da rede, e isso nunca é bom sinal. Arrancou os coqueiros só para não ir a pé.'),
'SOUSAURO':((2,3),(0,40,30,0,20,10),None,'SAND_STREAM','Sousaurita','Sousauritas','Os rios antigos voltaram a correr em sua vela. As pegadas do vale acordam quando ele ruge.')}
I3={'GRALHUCA':('Gralhucita','Gralhucitas'),'ONCALOR':('Onçalorita','Onçaloritas'),'MANGUEBIT':('Manguebita','Manguebitas')}
import textwrap
def quatro(p):
    a=np.array(Image.open(p).convert('RGB')).astype(float); c=np.median(np.concatenate([a[:4].reshape(-1,3),a[-4:].reshape(-1,3)]),0)
    d=np.sqrt(((a-c)**2).sum(-1)); lab,k=nd.label(d<60); e=set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])-{0}; bg=np.isin(lab,list(e))|(d<45)
    if c[1]<60 and c[0]>200: bg|=(a[...,0]>120)&(a[...,2]>120)&(a[...,1]<.45*np.minimum(a[...,0],a[...,2]))   # magenta puro: buracos entre galhos e rodas
    near=nd.binary_dilation(bg,iterations=2)&~bg; hue=c-c.mean(); hn=hue/np.linalg.norm(hue); ch=a-a.mean(-1,keepdims=True); t=np.clip((ch@hn)/np.linalg.norm(hue),0,.75)*near
    a=np.where(near[...,None],np.clip((a-t[...,None]*c)/(1-t[...,None]),0,255),a); bg|=near&(t>.5); m=~bg
    # partes soltas perto do corpo ficam (lanternas, chamas); cada componente vai para o vizinho de coluna
    lab,k=nd.label(m,np.ones((3,3))); fo=nd.find_objects(lab); ar=nd.sum(m,lab,range(1,k+1)); big=sorted(np.argsort(ar)[-4:],key=lambda q:fo[q][1].start); box=[fo[q] for q in big]; o=[]
    dist=[nd.distance_transform_edt(lab!=q+1) for q in big]; own=np.argmin(dist,0); dm=np.min(dist,0)
    for j in range(4): z=np.zeros_like(m); 
    for j in range(4):
        z=np.zeros_like(m)
        for q in range(k):
            sl=fo[q]; M=lab[sl]==q+1
            if ar[q]<3: continue
            if np.bincount(own[sl][M],minlength=4).argmax()==j and dm[sl][M].min()<14: z[sl]|=M
        o.append((a,z))
    return o
def arte():
    F={k:quatro(S+f'mega/f{k}.png') for k in(1,2)}; Bk={k:quatro(S+f'mega/b{k}.png') if os.path.exists(S+f'mega/b{k}.png') else None for k in(1,2)}
    W=Image.new('RGB',(8*132,3*132),(232,240,224)); ics={}
    for q,(n,v) in enumerate(N.items()):
        k,j=v[0]; d=G+f'pokemon/{n.lower()}/mega'; os.makedirs(d,exist_ok=True); P,op=s.small(*F[k][j],64); X=P[op]; bk=Bk[k]
        if bk: B,bo=s.small(*bk[j],64); X=np.vstack([X,B[bo]])
        pal=s.quant(X); f=s.put(P,op,pal); b=s.put(B,bo,pal) if bk else f[:,::-1].copy()
        s.save(f,pal,d+'/front.png'); s.save(b,pal,d+'/back.png'); s.jasc(d+'/normal.pal',pal); s.jasc(d+'/shiny.pal',s.shiny(pal,[.45,.3,.6][q%3]))
        P,op=s.small(*F[k][j],31); best=min((((P[...,None,:]-pp[None,None,1:])**2).sum(-1).min(-1)[op].mean(),pi) for pi,pp in enumerate(s.icp))[1]; pp=s.icp[best]; ics[n]=best
        ix=np.where(op,((P[...,None,:]-pp[None,None,1:])**2).sum(-1).argmin(-1)+1,0).astype('u1'); h,w=ix.shape; ic=np.zeros((64,32),'u1'); x=(32-w)//2; ic[31-h:31,x:x+w]=ix; ic[64-h:64,x:x+w]=ix; s.save(ic,pp,d+'/icon.png')
        for r,(z,pl) in enumerate(((f,pal),(b,pal),(f,s.shiny(pal,[.45,.3,.6][q%3])))):
            im=Image.fromarray(z); im.putpalette([int(t) for c in pl for t in c]); im.info['transparency']=0; im=im.convert('RGBA').resize((128,128),0); W.paste(im,(q*132+2,r*132+2),im)
    W.save(S+'mega/megas.png'); json.dump(ics,open(S+'mega/icons.json','w')); return ics
def dex(t):
    L=textwrap.wrap(t,36); assert len(L)<=4,t; return 'COMPOUND_STRING(\n'+'\n'.join(f'        "{x}'+('\\n"' if k<len(L)-1 else '"),') for k,x in enumerate(L))
def main():
    ics=arte(); sp=rd('include/constants/species.h')
    if 'BOITACHA_MEGA' not in sp: wr('include/constants/species.h',sp.replace('    SPECIES_REDENGO,\n','    SPECIES_REDENGO,\n'+''.join(f'    SPECIES_{n}_MEGA,\n' for n in N)))
    gf='// Pokémon Brasil: megas novas\n'; bl=gf; fc=gf; fs=[f'src/data/pokemon/species_info/brasil{x}.h' for x in('','2','3')]
    for n,(_,bo,ty,ab,_,_,tx) in N.items():
        c=cam(n); M=c+'Mega'; f=next(x for x in fs if f'[SPECIES_{n}] =' in rd(x)); t=rd(f); a=t.index(f'[SPECIES_{n}] ='); e=t.index('\n},',a)+4; b=t[a:e]
        if 'formChangeTable' not in b:
            b2=b.replace('\n},\n',f'\n    .formSpeciesIdTable = s{c}FormSpeciesIdTable,\n    .formChangeTable = s{c}FormChangeTable,\n}},\n'); t=t[:a]+b2+t[e:]; wr(f,t); b=b2
        for k,d in zip(('HP','Attack','Defense','SpAttack','SpDefense','Speed'),bo): b=re.sub(rf'(\.base{k}\s*= )(\d+)',lambda q:q[1]+str(int(q[2])+d),b)
        b=b.replace(f'[SPECIES_{n}]',f'[SPECIES_{n}_MEGA]').replace('},\n','    .isMegaEvolution = TRUE,\n},\n') if 0 else b.replace(f'[SPECIES_{n}]',f'[SPECIES_{n}_MEGA]')[:-3]+'    .isMegaEvolution = TRUE,\n},\n'
        b=re.sub(r'(gMon(?:FrontPic|BackPic|Palette|ShinyPalette|Icon)_)'+c,r'\1'+M,b)
        if ty: b=re.sub(r'\.types = .*?,\n',f'.types = MON_TYPES(TYPE_{ty}),\n',b)
        b=re.sub(r'\.abilities = .*?,\n',f'.abilities = {{ ABILITY_{ab}, ABILITY_NONE, ABILITY_{ab} }},\n',b); b=re.sub(r'\.iconPalIndex = \d',f'.iconPalIndex = {ics[n]}',b)
        b=re.sub(r'\.expYield = \d+','.expYield = 300',b); b=re.sub(r'\.evolutions = .*\n','',b)
        b=re.sub(r'\.(height|weight) = (\d+)',lambda q:f'.{q[1]} = {int(int(q[2])*1.4)}',b); b=re.sub(r'\.description = COMPOUND_STRING\(.*?"\),',lambda q:'.description = '+dex(tx),b,flags=re.S)
        bl+=b+'\n'
        gf+=''.join(f'const {t} gMon{v}_{M}[] = INCGFX_{t.upper()}("graphics/pokemon/{n.lower()}/mega/{f}", "{e}");\n' for t,v,f,e in [('u32','FrontPic','front.png','.4bpp.smol'),('u16','Palette','normal.pal','.gbapal'),('u32','BackPic','back.png','.4bpp.smol'),('u16','ShinyPalette','shiny.pal','.gbapal'),('u8','Icon','icon.png','.4bpp.rlfast')])
        fc+=f'static const struct FormChange s{c}FormChangeTable[] =\n{{\n    {{FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM, SPECIES_{n}_MEGA, ITEM_{n}ITA}},\n    {{FORM_CHANGE_TERMINATOR}},\n}};\n\nstatic const u16 s{c}FormSpeciesIdTable[] = {{\n    SPECIES_{n},\n    SPECIES_{n}_MEGA,\n    FORM_SPECIES_END,\n}};\n\n'
    wr('src/data/graphics/pokemon_brasil4.h',gf); wr('src/data/pokemon/species_info/brasil4.h',bl); wr('src/data/pokemon/brasil_formas2.h',fc)
    def once(f,a,b,k):
        t=rd(f)
        if k not in t: assert t.count(a)==1,(f,a,t.count(a)); wr(f,t.replace(a,b))
    def dep(f,p):  # inclui o novo depois do último da mesma família
        t=rd(f); new=p[1]
        if new in t: return
        l=[x for x in t.split('\n') if p[0] in x][-1]; t=t.replace(l,l+'\n'+l.replace(p[0],new)); wr(f,t)
    dep('src/data/graphics/pokemon.h',('pokemon_brasil3.h' if 'pokemon_brasil3.h' in rd('src/data/graphics/pokemon.h') else 'pokemon_brasil2.h','pokemon_brasil4.h'))
    dep('src/data/pokemon/species_info.h',('species_info/brasil3.h','species_info/brasil4.h')); dep('src/pokemon.c',('brasil_formas.h','brasil_formas2.h'))
    # pedras
    al={**{n:(v[4],v[5]) for n,v in N.items()},**I3}; t=rd('src/data/pokemon/brasil_formas.h')
    for n,o in (('GRALHUCA','SCEPTILITE'),('ONCALOR','BLAZIKENITE'),('MANGUEBIT','SWAMPERTITE')): t=t.replace('ITEM_'+o,f'ITEM_{n}ITA')
    wr('src/data/pokemon/brasil_formas.h',t)
    t=rd('data/maps/Route120/scripts.inc')
    for n,o in (('GRALHUCA','SCEPTILITE'),('ONCALOR','BLAZIKENITE'),('MANGUEBIT','SWAMPERTITE')): t=t.replace('ITEM_'+o,f'ITEM_{n}ITA')
    wr('data/maps/Route120/scripts.inc',t)
    t=rd('include/constants/items.h')
    if 'ITEM_BOITACHAITA' not in t: wr('include/constants/items.h',t.replace('\n    ITEMS_COUNT,','\n    // Pedras do Pokémon Brasil\n'+''.join(f'    ITEM_{n}ITA,\n' for n in al)+'\n    ITEMS_COUNT,'))
    t=rd('src/data/items.h'); t=re.sub(r'\n    // pedras do Brasil\n.*?    // fim das pedras\n','\n',t,flags=re.S)
    PT=dict(SCEPTILITE=('Sceptilita','Sceptile'),BLAZIKENITE=('Blazikenita','Blaziken'),SWAMPERTITE=('Swampertita','Swampert'),GARDEVOIRITE=('Gardevoirita','Gardevoir'),SABLENITE=('Sablenita','Sableye'),MAWILITE=('Mawilita','Mawile'),AGGRONITE=('Aggronita','Aggron'),MEDICHAMITE=('Medichamita','Medicham'),MANECTITE=('Manectricita','Manectric'),SHARPEDONITE=('Sharpedonita','Sharpedo'),CAMERUPTITE=('Cameruptita','Camerupt'),ALTARIANITE=('Altarita','Altaria'),BANETTITE=('Banettita','Banette'),ABSOLITE=('Absolita','Absol'),GLALITITE=('Glalita','Glalie'),SALAMENCITE=('Salamencita','Salamence'),METAGROSSITE=('Metagrossita','Metagross'),GYARADOSITE=('Gyaradosita','Gyarados'),ALAKAZITE=('Alakazita','Alakazam'))
    def ent(it,nm,pl,mon,ic): return f'''    [ITEM_{it}] =
    {{
        .name = ITEM_NAME("{nm}"),
        .pluralName = ITEM_PLURAL_NAME("{pl}"),
        .price = 12000,
        .holdEffect = HOLD_EFFECT_MEGA_STONE,
        .description = COMPOUND_STRING(
            "Pedra que dá a\\n"
            "Megaevolução ao\\n"
            "{mon}."),
        .pocket = POCKET_ITEMS,
        .sortType = ITEM_TYPE_MEGA_STONE,
        .type = ITEM_USE_BAG_MENU,
        .fieldUseFunc = ItemUseOutOfBattle_CannotUse,
        .flingPower = 80,
        .iconPic = gItemIcon_{ic},
        .iconPalette = gItemIconPalette_{ic},
    }},
'''
    for it,(nm,mon) in PT.items():
        a=t.index(f'    [ITEM_{it}] ='); e=t.index('\n    },\n',a)+8; ic=re.search(r'gItemIcon_(\w+)',t[a:e])[1]; t=t[:a]+ent(it,nm,nm+'s',mon,ic)+t[e:]
    names={n:re.search(r'speciesName = _\("([^"]+)',rd(next(x for x in fs if f'[SPECIES_{n}] =' in rd(x))).split(f'[SPECIES_{n}] =')[1])[1] for n in al}
    p=t.rindex('\n};'); t=t[:p]+'\n    // pedras do Brasil\n'+'\n'.join(ent(n+'ITA',*al[n],names[n],cam(n)+'ita') for n in al)+'    // fim das pedras'+t[p:]; wr('src/data/items.h',t)
    I='// pedras do Brasil\n'; g=rd('src/data/graphics/items.h').split(I)[0]; h=rd('include/graphics.h'); h=re.sub(re.escape(I)+'(?:extern[^\n]*ita\\[\\];\n)*','',h); eh=I
    base=Image.open(G+'items/icons/sceptilite.png'); bp=[list(map(int,l.split())) for l in open(G+'items/icon_palettes/sceptilite.pal').read().split('\n')[3:19]]
    g+=I
    for n in al:
        k=n.lower()+'ita'; q=[np.array(list(map(int,l.split()))) for l in open(G+f'pokemon/{n.lower()}/mega/normal.pal').read().split('\n')[4:19]]
        sat=lambda c:(max(c)-min(c))*(max(c)>70); v=sorted(q,key=sat)[::-1]; A=v[0]; Bc=max(v[1:8],key=lambda c:np.linalg.norm(c/np.linalg.norm(c+1e-6)-A/np.linalg.norm(A)))
        pal=[]; 
        for z,c in enumerate(bp):
            l=sum(c)/3/160; tint=A if z in(11,12,14) else Bc
            pal.append([255,0,128] if z==0 else c if max(c)-min(c)<12 else [int(min(248,x*l+20*(l>1)))//8*8 for x in tint])
        im=base.copy(); im.putpalette([x for c in pal for x in c]); im.save(G+f'items/icons/{k}.png',bits=4); s.jasc(G+f'items/icon_palettes/{k}.pal',pal)
        g+=f'const u32 gItemIcon_{cam(k)}[] = INCGFX_U32("graphics/items/icons/{k}.png", ".4bpp.smol");\nconst u16 gItemIconPalette_{cam(k)}[] = INCGFX_U16("graphics/items/icon_palettes/{k}.pal", ".gbapal");\n'; eh+=f'extern const u32 gItemIcon_{cam(k)}[];\nextern const u16 gItemIconPalette_{cam(k)}[];\n'
    wr('src/data/graphics/items.h',g); a='extern const u16 gItemIconPalette_Sceptilite[];\n'; wr('include/graphics.h',h.replace(a,a+eh))
    # tabelas de forma de Hoenn como eram
    import subprocess; wr('src/data/pokemon/form_change_tables.h',subprocess.run(['git','show','09791b20:src/data/pokemon/form_change_tables.h'],cwd=R,capture_output=True,text=True).stdout)
    # vendedora na loja de departamentos de Baía Bela, 5º andar
    f='data/maps/LilycoveCity_DepartmentStore_5F/map.json'; d=json.load(open(R+f))
    d['object_events']=[o for o in d['object_events'] if 'Pedras' not in o['script']]
    if 1:
        o=dict(next(x for x in d['object_events'] if 'LittleGirl' in x['script'])); o.pop('local_id',None); o.update(graphics_id='OBJ_EVENT_GFX_HIKER',x=5,y=5,script='LilycoveCity_DepartmentStore_5F_EventScript_Pedras',movement_type='MOVEMENT_TYPE_FACE_DOWN',flag='0'); d['object_events'].append(o); open(R+f,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
    f='data/maps/LilycoveCity_DepartmentStore_5F/scripts.inc'; t=rd(f).split('@ pedras mega\n')[0]; L=[x+'ITA' for x in al]+list(PT)
    t+=f'''@ pedras mega
LilycoveCity_DepartmentStore_5F_EventScript_Pedras::
	lock
	faceplayer
	goto_if_unset FLAG_RECEIVED_DEVON_SCOPE, LilycoveCity_DepartmentStore_5F_EventScript_PedrasSemAnel
	msgbox LilycoveCity_DepartmentStore_5F_Text_Pedras, MSGBOX_DEFAULT
	message gText_HowMayIServeYou
	waitmessage
	pokemart LilycoveCity_DepartmentStore_5F_Pokemart_Pedras
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

LilycoveCity_DepartmentStore_5F_EventScript_PedrasSemAnel::
	msgbox LilycoveCity_DepartmentStore_5F_Text_PedrasSemAnel, MSGBOX_DEFAULT
	release
	end

	.align 2
LilycoveCity_DepartmentStore_5F_Pokemart_Pedras:
'''+''.join(f'\t.2byte ITEM_{x}\n' for x in L)+'''	pokemartlistend

LilycoveCity_DepartmentStore_5F_Text_Pedras:
	.string "Ô minha joia, chega mais!\\p"
	.string "Garimpei essas pedras do Oiapoque\\n"
	.string "ao Chuí. Cada uma acorda a mega de\\l"
	.string "um Pokémon só, visse?$"

LilycoveCity_DepartmentStore_5F_Text_PedrasSemAnel:
	.string "Tenho umas pedras de mega aqui, mas\\n"
	.string "sem o Mega Anel não servem de nada.\\p"
	.string "Quando arrumar um, volte!$"
'''
    wr(f,t); print(len(L),'pedras na loja')
if __name__=='__main__': main()
