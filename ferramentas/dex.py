import re,json,glob,subprocess
p='include/constants/pokedex.h'; s=open(p).read()
a=s.index('#define FOREACH_SPECIES_IN_HOENN_DEX_ORDER(F)'); b=s.index('// Hoenn Pokédex order'); blk=s[a:b]
if 'PINHAPIO' in blk: raise SystemExit('já feito')
velhos=re.findall(r'^\s+F\((\w+)\)',blk,re.M)
nat=re.search(r'// Brasil\n(.*?)\n\};',s,re.S)[1]; nossos=re.findall(r'NATIONAL_DEX_(\w+)',nat)
leg=['CURUPIRO','IARAPEMA','SACIROL','AEROARA']; assert all(x in nossos for x in leg)
d=json.load(open('src/data/wild_encounters.json')); ob=set()
for g in d['wild_encounter_groups']:
    if g['label']!='gWildMonHeaders': continue
    for e in g['encounters']:
        if 'FireRed' in e['base_label'] or 'LeafGreen' in e['base_label']: continue
        for v in e.values():
            if isinstance(v,dict): ob|={x['species'][8:] for x in v['mons']}
ob|=set('REGIROCK REGICE REGISTEEL ELECTRODE CASTFORM BELDUM LILEEP ANORITH WYNAUT JIRACHI DEOXYS'.split())
ev={}
for f in glob.glob('src/data/pokemon/species_info/*.h'):
    t=open(f).read()
    for m in re.finditer(r'\[SPECIES_(\w+)\]\s*=\s*\{(.*?)\n    \}',t,re.S):
        i=m[2].find('.evolutions')
        if i>=0: ev[m[1]]=re.findall(r'SPECIES_(\w+)',m[2][i:m[2].index('\n',i)+400 if '\n' in m[2][i:] else None].split('),')[0]) if 0 else re.findall(r'\bSPECIES_(\w+)',re.split(r'\n\s+\.',m[2][i+1:])[0])
mud=True
while mud:
    mud=False
    for k,l in ev.items():
        fam={k,*l}&set(velhos+nossos)
        if fam&ob and not fam<=ob: ob|=fam; mud=True
fica=[x for x in velhos if x in ob]
print('fora:',[x for x in velhos if x not in ob]); 
lista=[x for x in nossos if x not in leg]+[x for x in fica if x not in('JIRACHI','DEOXYS')]+leg+['JIRACHI','DEOXYS']
print(len(lista))
s=s[:a]+'#define FOREACH_SPECIES_IN_HOENN_DEX_ORDER(F) \\\n'+' \\\n'.join(f'    F({x})' for x in lista)+'\n\n'+s[b:]
open(p,'w').write(s)
p='src/pokedex.c'; s=open(p).read(); i=s.index('bool16 HasAllHoennMons'); j=s.index('bool16 HasAllKantoMons')
s=s[:i]+s[i:j].replace('gSpeciesInfo[j]','gSpeciesInfo[NationalPokedexNumToSpecies(j)]')+s[j:]; open(p,'w').write(s)
