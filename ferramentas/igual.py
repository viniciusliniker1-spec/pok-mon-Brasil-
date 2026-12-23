# textos que ficaram idênticos ao jogo base (inglês que o detector não vê, como palavras soltas)
import re,subprocess,glob,sys
B='09791b20'; pat=re.compile(r'(?:COMPOUND_STRING(?:_SIZE_LIMIT)?|\b_)\(\s*((?:"[^"\n]*"\s*)+)')
R='/home/user/pokemon-brasil/'
PULA=re.compile(r'debug|test|frlg|_kanto|credits|species_info|trainers|battle_partners|/moves_info|items\.h|abilities\.h|easy_chat/|teachable|decoration|pokedex_text|mystery_event|librfu|agbcc|berry_fix|oak_old_man|expansion_intro|battle_frontier/')
for p in sorted(glob.glob(R+'src/**/*.[ch]',recursive=True)):
    q=p[len(R):]
    if PULA.search(q): continue
    r=subprocess.run(['git','show',f'{B}:{q}'],cwd=R,capture_output=True)
    if r.returncode: continue
    f=lambda t:[''.join(re.findall(r'"([^"]*)"',m[1])) for m in pat.finditer(t)]
    old=set(f(r.stdout.decode())); v=[]
    for s in f(open(p).read()):
        c=re.sub(r'\{[^}]*\}|\\.',' ',s)
        if s in old and re.search('[A-Za-z]{3}',c) and s not in v: v.append(s)
    if v: print('##',q,len(v)); print(' ¦ '.join(v))
