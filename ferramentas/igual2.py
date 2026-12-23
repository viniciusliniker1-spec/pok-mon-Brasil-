import re,subprocess,glob
R='/home/user/pokemon-brasil/'
bad=re.compile('Frlg|frlg|FRLG|debug|test|aide|route23|silphco|pokedex_rating|config.inc|seagallop|trainers_frlg|credits|PyramidFloor|blend_master')
pat=re.compile(r'^(\w+)::?[^\n]*\n((?:[ \t]*(?:\.string[^\n]*|@[^\n]*)?\n)+)',re.M)
f=lambda t:{m[1]:''.join(re.findall(r'"([^"]*)"',m[2])) for m in pat.finditer(t) if '.string' in m[2]}
S=re.compile(r'\b(?:Ha|Hehe|Graa|Glub|Hoho|Clang|Boo|Splash|Bzz|Hmm|Kaa|Aah|Baaa)',re.I)
for p in sorted(glob.glob(R+'data/**/*.inc',recursive=True)):
    q=p[len(R):]
    if bad.search(q): continue
    b=subprocess.run(['git','show','09791b20:'+q],cwd=R,capture_output=True)
    if b.returncode: continue
    o=f(b.stdout.decode())
    for k,v in f(open(p).read()).items():
        if 'Frlg' in k: continue
        if k in o and o[k]==v and re.search('[a-zA-Z]{3}',re.sub(r'\{[^}]*\}|\\.',' ',v)): print('@'+k+' '+v.replace('\\n',' ').replace('\\l',' ').replace('\\p',' / '))
