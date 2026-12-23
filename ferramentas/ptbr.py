import re,glob,os
from PIL import Image
R='/home/user/pokemon-brasil/'; os.chdir(R)
use=[f for d in('src','data','include') for e in('h','c','inc','party','pory') for f in glob.glob(f'{d}/**/*.{e}',recursive=True) if re.search('[îïÎÏ]',open(f,encoding='utf8',errors='ignore').read())]
print('usos de î/ï:',use)

s=open('charmap.txt',encoding='utf8').read()
if "'ã'" not in s:
    for a,b in(('î','ã'),('ï','õ'),('Î','Ã'),('Ï','Õ')):
        assert f"'{a}' " in s; s=s.replace(f"'{a}' ",f"'{b}' ",1)
    open('charmap.txt','w',encoding='utf8').write(s)
    for f in sorted(glob.glob('graphics/fonts/latin*.png')):
        im=Image.open(f); px=im.load()
        g=lambda c:[[px[(c%16)*16+i,(c//16)*16+j] for i in range(16)] for j in range(16)]
        ink=lambda r:any(v in(1,2) for v in r); top=lambda G:next(j for j in range(16) if ink(G[j]))
        out={}
        for dst,b,ref,refp in((0x20,0xD5,0x29,0xE2),(0x21,0xE3,0x29,0xE2),(0x0B,0xBB,0x14,0xC8),(0x0C,0xC9,0x14,0xC8)):
            B=g(b); Rf=g(ref); t0=top(Rf); rows=[]
            for j in range(t0,16):
                if not ink(Rf[j]): break
                rows.append(j)
            if len(rows)>3: rows=rows[:2]
            for j in rows:
                if j<top(g(b)): B[j]=Rf[j][:]
            out[dst]=B
        for c,B in out.items():
            for j in range(16):
                for i in range(16): px[(c%16)*16+i,(c//16)*16+j]=B[j][i]
        im.save(f)
    s=open('src/fonts.c',encoding='utf8').read()
    def fix(m):
        v=re.findall(r'\d+',m[2])
        for d,b in((0x20,0xD5),(0x21,0xE3),(0x0B,0xBB),(0x0C,0xC9)): v[d]=v[b]
        return m[1]+'\n'+''.join('    '+', '.join(f'{x:>2}' for x in v[k:k+16])+',\n' for k in range(0,len(v),16))+'}'
    s=re.sub(r'(const u8 gFont\w*LatinGlyphWidths\[\] = \{)([^}]*)\}',fix,s); open('src/fonts.c','w',encoding='utf8').write(s)
