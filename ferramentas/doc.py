import re,glob,sys
G=sys.argv[1]; s=''.join(open(f).read() for f in sorted(glob.glob(G+'/src/data/pokemon/species_info/brasil*'))) or ''
import subprocess
if not s:
    s=open(subprocess.check_output(['git','-C',G,'diff','--name-only','--diff-filter=A','09791b20','HEAD','--','src/data/pokemon/species_info'],text=True).split()[0].join([G+'/',''])).read()
TY=dict(re.findall(r'\[TYPE_(\w+)\]\s*=\s*\{\s*\.name = _\("(.*?)"\)',open(G+'/src/data/types_info.h').read()))
UF=dict(x.split('=') for x in '''Caramelim=BR;Caramelord=BR;Gatonet=RJ;Boletrevas=BR;Orelhudo=SP;Fuscaravelho=SP;Mandacabra=PB;Calangaço=PE;Sanfolagarta=PE;Forrobleta=PE;Fogueirim=PB;Pipacerol=RJ;Pirarubi=AM;Vitorégia=AM;Guaranolho=AM;Tacacão=PA;Marajoar=PA;Buiúna=lenda;Queroquente=RS;Cucabra=lenda;Vinhedor=RS;Mulacefa=lenda;Corpisseco=MG;Caiporco=lenda;Matintuba=PA;Uirapuro=AM;Frevolim=PE;Guaraçol=ancestral;Jaciluna=ancestral;Tupanã=ancestral;Candangolem=DF;Pequizouro=GO;Sucuriaço=MT;Carrancudo=BA;Trioeltro=BA;Cordelírio=PE;Pororocaço=AP;Coxinhoto=SP;Coxinhão=SP;Pastelvento=SP;Queijim=MG;Queijorro=MG;Coadorzão=MG;Francaleia=SC;Folhapo=AC;Kambolha=AC;Berimico=BA;Galocampo=AL;Camarsal=RN;Guaiazul=SE;Tuiuvento=MS;Lobisério=lenda;Pinhapio=PR;Gralpinha=PR;Gralhuca=PR;Filhonça=MT;Brasonça=MT;Onçalor=MT;Mangueco=PE;Parabolejo=PE;Manguebit=PE;Bondim=RJ;Bondaçu=RJ;Equadim=AP;Latexim=AC;Seringor=AC;Guampare=MS;Açaíto=PA;Tucaçaí=PA;Mandalouro=TO;Gingabau=BA;Assaltomon=RJ;Nóion=RJ;Redengo=BA;Jangadim=CE;Catassal=RN;Bilrenda=SC;Guerrespelho=AL;Estanchama=SE;Pombicho=SP;Pichombo=SP;Botinho=AM;Botolábia=AM;Mapingor=RO;Boitacha=RS;Bumbrasa=MA;Roraipo=RR;Cupiluz=GO;Sousinho=PB;Sousauro=PB;Pintuvara=PI;Panelaro=ES;Guarazinho=DF;Guaraplano=DF;Varginix=MG;Capivaro=BR;Iarapema=lenda;Curupyro=lenda;Sacirol=lenda;Aeroará=lendário'''.split(';'))
print('| UF | Pokémon | Tipo | Categoria | Pokédex |\n|---|---|---|---|---|'); v=set()
for b in re.split(r'\n\s*\[SPECIES_',s)[1:]:
    n=re.search(r'speciesName = _\("(.*?)"',b); t=re.search(r'\.types = MON_TYPES\((.*?)\)',b); c=re.search(r'categoryName = _\("(.*?)"',b); d=re.search(r'\.description = COMPOUND_STRING\((.*?)\)',b,re.S)
    if not(n and t) or 'isMegaEvolution' in b: continue
    if n[1] in v: continue
    v.add(n[1]); ty='/'.join(TY[x.strip()[5:]] for x in t[1].split(',')); dd=''.join(re.findall(r'"(.*?)"',d[1])).replace('\\n',' ') if d else ''
    print(f'| {UF.get(n[1],"?")} | {n[1]} | {ty} | {c[1] if c else ""} | {dd} |')
