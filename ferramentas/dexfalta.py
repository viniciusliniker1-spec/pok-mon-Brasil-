import re,glob,json,ingles,csrc
G=ingles.G; B={}
for f in sorted(glob.glob(G+'src/data/pokemon/species_info/gen_*_families.h')):
    t=open(f).read()
    for m in re.finditer(r'\[SPECIES_(\w+)\]\s*=\s*\n?\s*\{(.*?)\n    \},',t,re.S): B[m[1]]=(f,m[2])
W={m['species'][8:] for e in json.load(open(G+'src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters'] if not e['base_label'].endswith(('FireRed','LeafGreen')) for v in e.values() if isinstance(v,dict) for m in v['mons']}
W|=set('GROUDON KYOGRE RAYQUAZA REGIROCK REGICE REGISTEEL LATIAS LATIOS DEOXYS_NORMAL JIRACHI MEW HO_OH LUGIA BELDUM CASTFORM_NORMAL LILEEP ANORITH CYNDAQUIL TOTODILE CHIKORITA SUDOWOODO KECLEON VOLTORB ELECTRODE WYNAUT TOGEPI EEVEE'.split())
nm={re.sub(r'\W','',n).upper():k for k,(f,b) in B.items() for n in re.findall(r'speciesName = _\("([^"]+)',b) if '_' not in k}
for l in re.findall(r'(?m)^([A-Z][^\n:=]*?)(?: @ [^\n]*)?\nLevel:',open(G+'src/data/trainers.party').read()):
    k=re.sub(r'\W','',l.split('(')[0]).upper()
    if k in nm: W.add(nm[k])
ev={k:re.findall(r'SPECIES_(\w+)',re.search(r'\.evolutions = EVOLUTION\((.*?)\)\s*,\n',b,re.S)[1]) if '.evolutions' in b and re.search(r'\.evolutions = EVOLUTION\((.*?)\)\s*,\n',b,re.S) else [] for k,(f,b) in B.items()}
while 1:
    n=len(W)
    for k,v in ev.items():
        if k in W: W|=set(v)
        elif set(v)&W: W.add(k)
    if len(W)==n: break
W|={k for k in B if k.endswith('_MEGA') and k[:-5] in W and k[:-5] in 'SCEPTILE BLAZIKEN SWAMPERT GARDEVOIR SABLEYE MAWILE AGGRON MEDICHAM MANECTRIC SHARPEDO CAMERUPT ALTARIA BANETTE ABSOL GLALIE SALAMENCE METAGROSS GYARADOS ALAKAZAM'.split()}
vis={}
for k,(f,b) in B.items():
    if k in W:
        for m,s in csrc.achar(b): vis.setdefault(' '.join(s.replace('\\n',' ').split()),k)
if __name__=='__main__':
    print(len(W),len(vis))
    for s,k in vis.items(): print(k+'|'+s)
