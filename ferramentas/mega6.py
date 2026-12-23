# mega6.py: seis megas novas (folhas do Google Flow), pedras e chefes
import re,os,json,numpy as np
from PIL import Image
import arte6 as z, megas as g
s=z.s; r=z.r; S=s.S; G=s.G; FO={1:['CARAMELORD','TRIOELTRO','MULACEFA'],2:['CUCABRA','BUIUNA','CANDANGOLEM']}
# bônus HP/At/Df/AE/DE/Ve, tipos, habilidade, pedra, texto
N={'CARAMELORD':((0,38,20,0,20,22),None,'GUTS','Caramelita','Caramelitas','O Brasil inteiro cabe em sua capa. Onde ele late, todo vira-lata da rua levanta a cabeça.'),
'TRIOELTRO':((0,10,20,50,20,0),None,'GALVANIZE','Trioeltrita','Trioeltritas','Milhões atrás e nenhum freio à vista. A grade virou boca e canta o hino do bloco sozinha.'),
'MULACEFA':((0,30,10,30,10,20),None,'MAGIC_GUARD','Mulacefita','Mulacefitas','A corrente partiu e o fogo ficou azul. Dizem que agora ela galopa por vontade própria.'),
'CUCABRA':((0,0,30,42,28,0),None,'BAD_DREAMS','Cucabrita','Cucabritas','Entrou no caldeirão e a poção acordou. Quem sente o cheiro sonha com ela a noite inteira.'),
'BUIUNA':((0,20,30,30,20,0),None,'STRONG_JAW','Buiunita','Buiunitas','Navio, cobra e noite ao mesmo tempo. Suas lanternas guiam quem respeita o rio.'),
'CANDANGOLEM':((0,30,40,0,30,0),'ROCK, TYPE_PSYCHIC','SOLID_ROCK','Candanguita','Candanguitas','As costelas viraram catedral. Pelo vitral do peito passa a luz do Cerrado ao entardecer.')}
g.N={k:(None,v[0],v[1],v[2],v[3],v[4],v[5]) for k,v in N.items()}
def arte():
    ics={}; W=Image.new('RGB',(6*132,4*132),(232,240,224)); q=0
    for k,ns in FO.items():
        fr,bk=z.corta(S+f'flow/m{k}.png',3)
        for j,n in enumerate(ns):
            d=G+f'{n.lower()}/mega'; os.makedirs(d,exist_ok=True)
            cs=[]
            for c in (fr[j],bk[j]):   # tira o brilho rosado das lanternas e faróis
                a,m=c; ro=m&(a[...,0]>a[...,1]+45)&(a[...,2]>a[...,1]+35); cs.append((a,m&~ro))
            P,op=r.reduz(*cs[0],62); B,bo=r.reduz(*cs[1],62); pal=s.quant(np.vstack([P[op],B[bo]])); F,K=r.poe(P,op,pal,5),r.poe(B,bo,pal,5); base=Image.open(G+n.lower()+'/front.png')
            s.save(F,pal,d+'/front.png'); s.save(K,pal,d+'/back.png'); s.jasc(d+'/normal.pal',pal); sh=dict((a,c) for v in z.F.values() for a,b,c in v)[n.lower()]; sp=s.shiny(pal,sh); s.jasc(d+'/shiny.pal',sp)
            P,op=s.small(*cs[0],30); b=min(((((P[...,None,:]-pp[None,None,1:])**2).sum(-1).min(-1)[op].mean(),i) for i,pp in enumerate(s.icp)))[1]; s.save(r.icone(P,op,s.icp[b]),s.icp[b],d+'/icon.png'); ics[n]=b
            for y,(im,pl) in enumerate(((F,pal),(K,pal),(F,sp))):
                i=Image.fromarray(im); i.putpalette([int(t) for c in pl for t in c]); i.info['transparency']=0; i=i.convert('RGBA').resize((128,128),0); W.paste(i,(q*132,y*132),i)
            W.paste(Image.open(d+'/icon.png').crop((0,0,32,32)).convert('RGB').resize((96,96),0),(q*132,396)); q+=1
    W.resize((1584,1056),0).save(S+'v/mega6.png'); json.dump(ics,open(S+'mega/icons6.json','w')); return ics

def main():
    rd,wr,cam=g.rd,g.wr,g.cam; ics=arte(); sp=rd('include/constants/species.h')
    if 'CARAMELORD_MEGA' not in sp: assert sp.count('    SPECIES_POROROCACO,\n')==1; wr('include/constants/species.h',sp.replace('    SPECIES_POROROCACO,\n','    SPECIES_POROROCACO,\n'+''.join(f'    SPECIES_{n}_MEGA,\n' for n in N)))
    gf=bl=fc='// Pokémon Brasil: megas do lote 6\n'; F='src/data/pokemon/species_info/brasil6.h'; nomes={}
    for n,(bo,ty,ab,_,_,tx) in N.items():
        c=cam(n); M=c+'Mega'; t=rd(F); a=t.index(f'[SPECIES_{n}] ='); e=t.index('\n},',a)+4; b=t[a:e]; nomes[n]=re.search(r'speciesName = _\("([^"]+)',b)[1]
        if 'formChangeTable' not in b: b=b[:-3]+f'    .formSpeciesIdTable = s{c}FormSpeciesIdTable,\n    .formChangeTable = s{c}FormChangeTable,\n}},\n'; wr(F,t[:a]+b+t[e:])
        for k,d in zip(('HP','Attack','Defense','SpAttack','SpDefense','Speed'),bo): b=re.sub(rf'(\.base{k}\s*= )(\d+)',lambda q:q[1]+str(int(q[2])+d),b)
        b=b.replace(f'[SPECIES_{n}]',f'[SPECIES_{n}_MEGA]')[:-3]+'    .isMegaEvolution = TRUE,\n},\n'
        b=re.sub(r'(gMon(?:FrontPic|BackPic|Palette|ShinyPalette|Icon)_)'+c,r'\1'+M,b); b=re.sub(r'    OVERWORLD\(.*\n','',b)
        if ty: b=re.sub(r'\.types = .*?,\n',f'.types = MON_TYPES(TYPE_{ty}),\n',b)
        b=re.sub(r'\.abilities = .*?,\n',f'.abilities = {{ ABILITY_{ab}, ABILITY_NONE, ABILITY_{ab} }},\n',b); b=re.sub(r'\.iconPalIndex = \d',f'.iconPalIndex = {ics[n]}',b); b=re.sub(r'\.cryId = \w+',f'.cryId = CRY_{n}_MEGA',b)
        b=re.sub(r'\.expYield = \d+','.expYield = 300',b); b=re.sub(r'\.evolutions = .*\n','',b); b=re.sub(r'\.pokemonScale = \d+','.pokemonScale = 256',b); b=re.sub(r'\.pokemonOffset = -?\d+','.pokemonOffset = 0',b); b=re.sub(r'SHADOW\(0, \d+, \w+\)','SHADOW(0, 13, SHADOW_SIZE_L)',b)
        b=re.sub(r'\.(height|weight) = (\d+)',lambda q:f'.{q[1]} = {min(9999,int(int(q[2])*1.4))}',b); b=re.sub(r'\.description = COMPOUND_STRING\(.*?"\),',lambda q:'.description = '+g.dex(tx),b,flags=re.S); bl+=b+'\n'
        gf+=''.join(f'const {t} gMon{v}_{M}[] = INCGFX_{t.upper()}("graphics/pokemon/{n.lower()}/mega/{f}", "{e}");\n' for t,v,f,e in [('u32','FrontPic','front.png','.4bpp.smol'),('u16','Palette','normal.pal','.gbapal'),('u32','BackPic','back.png','.4bpp.smol'),('u16','ShinyPalette','shiny.pal','.gbapal'),('u8','Icon','icon.png','.4bpp.rlfast')])
        fc+=f'static const struct FormChange s{c}FormChangeTable[] =\n{{\n    {{FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM, SPECIES_{n}_MEGA, ITEM_{n}ITA}},\n    {{FORM_CHANGE_TERMINATOR}},\n}};\n\nstatic const u16 s{c}FormSpeciesIdTable[] = {{\n    SPECIES_{n},\n    SPECIES_{n}_MEGA,\n    FORM_SPECIES_END,\n}};\n\n'
    wr('src/data/graphics/pokemon_brasil7.h',gf); wr('src/data/pokemon/species_info/brasil7.h',bl); wr('src/data/pokemon/brasil_formas3.h',fc)
    def dep(f,a,b):
        t=rd(f)
        if b in t: return
        l=[x for x in t.split('\n') if a in x][-1]; wr(f,t.replace(l,l+'\n'+l.replace(a,b)))
    dep('src/data/graphics/pokemon.h','pokemon_brasil6.h','pokemon_brasil7.h'); dep('src/data/pokemon/species_info.h','species_info/brasil6.h','species_info/brasil7.h'); dep('src/pokemon.c','brasil_formas2.h','brasil_formas3.h')
    # pedras
    t=rd('include/constants/items.h')
    if 'ITEM_CARAMELORDITA' not in t: a='    ITEM_MANGUEBITITA,\n'; assert t.count(a)==1; wr('include/constants/items.h',t.replace(a,a+''.join(f'    ITEM_{n}ITA,\n' for n in N)))
    t=rd('src/data/items.h'); a=t.index('    [ITEM_BOITACHAITA] ='); mod=t[a:t.index('\n    },\n',a)+8]; I=rd('src/data/graphics/items.h'); h=rd('include/graphics.h'); base=Image.open(s.G.rstrip('/')+'/x') if 0 else Image.open(g.G+'items/icons/sceptilite.png'); bp=[list(map(int,l.split())) for l in open(g.G+'items/icon_palettes/sceptilite.pal').read().split('\n')[3:19]]
    shop='data/maps/LilycoveCity_DepartmentStore_5F/scripts.inc'; v=rd(shop)
    for n in N:
        k=n.lower()+'ita'; K=cam(k); nm,pl=N[n][3],N[n][4]
        if f'[ITEM_{n}ITA]' not in t: t=t.replace('    // fim das pedras','\n'+mod.replace('BOITACHAITA',n+'ITA').replace('Boitachaita',K).replace('Boitachitas',pl).replace('Boitachita',nm).replace('Boitacha.',nomes[n]+'.')+'    // fim das pedras')
        q=[np.array(list(map(int,l.split()))) for l in open(G+f'{n.lower()}/mega/normal.pal').read().split('\n')[4:19]]; sat=lambda c:(max(c)-min(c))*(max(c)>70); L=sorted(q,key=sat)[::-1]; A=L[0]; Bc=max(L[1:8],key=lambda c:np.linalg.norm(c/np.linalg.norm(c+1e-6)-A/np.linalg.norm(A))); pal=[]
        for z_,c in enumerate(bp):
            l=sum(c)/3/160; tint=A if z_ in(11,12,14) else Bc; pal.append([255,0,128] if z_==0 else c if max(c)-min(c)<12 else [int(min(248,x*l+20*(l>1)))//8*8 for x in tint])
        im=base.copy(); im.putpalette([x for c in pal for x in c]); im.save(g.G+f'items/icons/{k}.png',bits=4); s.jasc(g.G+f'items/icon_palettes/{k}.pal',pal)
        if f'gItemIcon_{K}[' not in I: I=I.rstrip('\n')+f'\nconst u32 gItemIcon_{K}[] = INCGFX_U32("graphics/items/icons/{k}.png", ".4bpp.smol");\nconst u16 gItemIconPalette_{K}[] = INCGFX_U16("graphics/items/icon_palettes/{k}.pal", ".gbapal");\n'
        if f'gItemIcon_{K}[' not in h: a='extern const u16 gItemIconPalette_Manguebitita[];\n'; assert a in h; h=h.replace(a,a+f'extern const u32 gItemIcon_{K}[];\nextern const u16 gItemIconPalette_{K}[];\n')
        if f'ITEM_{n}ITA' not in v: a='\t.2byte ITEM_MANGUEBITITA\n'; assert v.count(a)==1; v=v.replace(a,a+f'\t.2byte ITEM_{n}ITA\n')
    wr('src/data/items.h',t); wr('src/data/graphics/items.h',I); wr('include/graphics.h',h); wr(shop,v)
    # chefes de revanche
    p=rd('src/data/trainers.party'); IV='IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe'
    for tr,ant,lv,novo in (('WATTSON_5','Bondacu',53,'Trioeltro @ ITEM_TRIOELTROITA'),('NORMAN_5','Capivaro',58,'Caramelord @ ITEM_CARAMELORDITA'),('ROXANNE_5','Pintuvara',47,'Candangolem @ ITEM_CANDANGOLEMITA')):
        a=p.index(f'=== TRAINER_{tr} ==='); e=p.index('\n=== ',a); b=p[a:e]
        if novo in b: continue
        o=f'\n{ant}\nLevel: {lv}\n'; assert b.count(o)==1,(tr,b.count(o)); p=p[:a]+b.replace(o,f'\n{novo}\nLevel: {lv}\n')+p[e:]
    wr('src/data/trainers.party',p)
    # gritos: base grossa por cima do grito da espécie
    import gritos as gr, gritos6 as g6, wave; from gritos import mega,s as S_,norm,SR
    T=g6.novos(); B=dict(Caramelord=S_(1.,[120,190,90],'s','oa',.65,am=(13,.7),nz=.2,vol=.7),Trioeltro=S_(1.2,[55,110,55],'s','oa',.55,dr=5,am=(8,.7),vol=.8),Mulacefa=S_(1.1,1500,'n','oa',.7,am=(11,.6),vol=.8),Cucabra=S_(1.1,[140,90,120],'t','uo',.7,am=(15,.9),vol=.7),Buiuna=S_(1.3,[48,72,40],'s','ou',.5,am=(9,.7),nz=.4,vol=.8),Candangolem=S_(1.2,[65,98,65],'t','oa',.6,am=(6,.4),vol=.8))
    D='sound/direct_sound_samples/cries/'
    for k,b in B.items():
        x=norm(mega(T[k],b)); w=wave.open(g.R+D+f'br_{k.lower()}mega.wav','wb'); w.setparams((1,1,SR,0,'NONE','')); w.writeframes(np.clip(x*112+128,1,255).astype(np.uint8).tobytes()); w.close()
        t=rd('include/constants/cries.h'); E=k.upper()+'_MEGA'
        if f'CRY_{E},' in t: continue
        wr('include/constants/cries.h',t.replace('    CRY_COUNT,\n',f'    CRY_{E},\n    CRY_COUNT,\n')); t=rd('sound/cry_tables.inc')
        for m in('cry','cry_reverse'): i=[x.end() for x in re.finditer(rf'\t{m} Cry_\w+\n',t)][-1]; t=t[:i]+f'\t{m} Cry_{k}Mega\n'+t[i:]
        wr('sound/cry_tables.inc',t); wr('sound/direct_sound_data.inc',rd('sound/direct_sound_data.inc').rstrip('\n')+f'\n\n\t.align 2\nCry_{k}Mega::\n.if TESTING == FALSE\n\t.incbin "{D}br_{k.lower()}mega.bin"\n.endif\n')
    print('ok',nomes)
if __name__=='__main__': main()
