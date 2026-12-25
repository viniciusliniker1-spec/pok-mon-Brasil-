"""dex_nativos.py JOGO_GBA: nomes em minúsculas, categorias e descrições em português dos 493 Pokémon originais."""
import sys,re,glob,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import textos as T
G=sys.argv[1].rstrip('/')+'/'; D=T.D; src=''.join(open(f,encoding='utf8').read() for f in sorted(glob.glob(G+'src/data/pokemon/species_info/gen_*_families.h')))
B={}; p=[(m.start(),m[1]) for m in re.finditer(r'^    \[SPECIES_(\w+)\]\s*=',src,re.M)]
for i,(a,k) in enumerate(p): B[k]=src[a:p[i+1][0] if i+1<len(p) else len(src)]
comp={k:v for k,v in re.findall(r'(\w+)\[\] = _\(([^;]*?)\);',src+open(G+'src/data/pokemon/species_info/shared_dex_text.h',encoding='utf8').read())}
def txt(x): return re.sub(r'\s+',' ',''.join(re.findall(r'"((?:[^"\\]|\\.)*)"',x)).replace('\\n',' ')).replace('…','...').replace("'",'’').strip()
AL=dict(UNOWN='UNOWN_A',DEOXYS='DEOXYS_NORMAL',BURMY='BURMY_PLANT',WORMADAM='WORMADAM_PLANT',CHERRIM='CHERRIM_OVERCAST',SHELLOS='SHELLOS_WEST',GASTRODON='GASTRODON_WEST',GIRATINA='GIRATINA_ALTERED',SHAYMIN='SHAYMIN_LAND',ARCEUS='ARCEUS_NORMAL')
ES=dict(MR_MIME='Mr. Mime',FARFETCHD='Farfetch’d',NIDORAN_F='Nidoran♀',NIDORAN_M='Nidoran♂',HO_OH='Ho-Oh',PORYGON2='Porygon2',PORYGON_Z='Porygon-Z',MIME_JR='Mime Jr.')
MAO=dict(UNOWN=('Símbolo','Tem a forma de letras antigas. Ninguém sabe o que veio primeiro: a escrita ou os Unown.'),
 CASTFORM=('Clima','Muda de forma conforme o tempo. Reage ao sol, à chuva e ao granizo, e o humor muda junto.'),
 MOTHIM=('Mariposa','Não tem ninho. Adora mel, mas não junta nada: prefere roubar o que Combee colheu.'),
 ARCEUS=('Alfa','Diz a lenda que saiu de um ovo e criou tudo o que existe, antes mesmo do universo.'),
 VULPIX=('Raposa','Controla o fogo e solta bolinhas acesas que voam feito assombração. As caudas esquentam.'),
 ZAPDOS=('Elétrico','Ave lendária que controla a eletricidade. Vive em trovoadas e fica mais forte com os raios.'))
sem=[];gr=[]; n=0
for l in open(D+'generated/species.txt').read().split():
    k=l.replace('SPECIES_',''); f=D+f'res/pokemon/{k.lower()}/data.json'
    if k=='ARCEUS': ult=True
    if k in('NONE','EGG','BAD_EGG') or not os.path.exists(f): continue
    j=json.load(open(f)); 
    b=B.get(k) or B.get(AL.get(k,''))
    if 'height_inches' not in j['pokedex_data']: continue      # os novos já vêm prontos
    e=j['pokedex_data']['en']; nm=ES.get(k,k.replace('_',' ').title()); 
    d=b and re.search(r'\.description\s*=\s*(\w+)\(?(.*?)\),?\n|\.description\s*=\s*(\w+),',b,re.S); c=b and re.search(r'\.categoryName = _\("([^"]*)"\)',b)
    de=''
    if b:
        m=re.search(r'\.description\s*=\s*COMPOUND_STRING\((.*?)"\)',b,re.S); de=txt(m[1]+'"') if m else ''
        if not de:
            m=re.search(r'\.description\s*=\s*(\w+),',b); de=txt(comp.get(m[1],'')) if m else ''
    if k in MAO: c=(0,MAO[k][0]); de=MAO[k][1]
    if not de or not c: sem.append(k); continue
    L=T.quebra(de,214)[0]
    if len(L)>3: gr.append((k,len(L)))
    novo={'name':nm,'category':'Pokémon '+c[1].replace("'",'’'),'entry_text':[x+('\n' if i<len(L)-1 else '') for i,x in enumerate(L)]}
    if T.larg(novo['category'])>120: gr.append((k,c[1]))
    e.update(novo)
    open(f,'w').write(json.dumps(j,ensure_ascii=False,indent=4)+'\n'); n+=1
print(n,'sem',sem,'grandes',gr[:20])
