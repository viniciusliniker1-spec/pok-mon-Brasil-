import re,glob,textwrap
G='/home/user/pokemon-brasil/'
D={}
for l in open('trp/dex.txt'):
    a,b,c=l.rstrip('\n').split(':',2); D[a]=(b,c)
for a,(b,c) in D.items():
    if len(b)>12: print('cat',a,b)
    if len(textwrap.wrap(c,36))>4: print('dex',a)
n=0
for f in sorted(glob.glob(G+'src/data/pokemon/species_info/gen_*.h')):
    t=open(f).read()
    def r(m):
        global n
        k=m[1][8:]; b=m[2]; base=re.sub(r'_(MEGA|PRIMAL|GMAX|ALOLA|GALAR|HISUI|PALDEA|BLOODMOON)\w*$','',k)
        d=D.get(base)
        if not d: return m[0]
        b=re.sub(r'categoryName = _\("[^"]*"\)',f'categoryName = _("{d[0]}")',b)
        if base==k or 'MEGA' in k:
            ls=textwrap.wrap(d[1],36); s='\n'.join('            "'+x+('\\n"' if i<len(ls)-1 else '"') for i,x in enumerate(ls))
            b=re.sub(r'\.description = COMPOUND_STRING\((?:\s*"[^"]*"\s*)+\)',lambda _:'.description = COMPOUND_STRING(\n'+s+')',b,1)
        n+=1; return '    ['+m[1]+'] =\n    {'+b+'    },'
    t2=re.sub(r'^    \[(SPECIES_\w+)\] =\s*\{(.*?)^    \},',r,t,flags=re.M|re.S)
    if t2!=t: open(f,'w').write(t2)
print(n)
