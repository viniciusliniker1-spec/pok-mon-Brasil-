import re,glob
G='/home/user/pokemon-brasil/'
src=open(G+'src/fonts.c').read(); m=re.search(r'gFontNormalLatinGlyphWidths\[\] = \{(.*?)\};',src,re.S); W=[int(x) for x in re.findall(r'\d+',m[1])]
cm={}
for l in open(G+'charmap.txt',encoding='utf8'):
    q=re.match(r"'(\\?.)'\s*=\s*([0-9A-F]{2})\s*(@.*)?$",l)
    if q: cm[q[1][-1]]=int(q[2],16)
def w(s):
    s=s.replace('{RIVAL}','Craudin').replace('{PLAYER}','Wwwwwww'); s=re.sub(r'\{[A-Z_0-9 ]+\}','WWWWW',s)
    return sum(W[cm.get(c,0xd5)] for c in s)
import subprocess
fs=[f for f in glob.glob(G+'data/**/*.inc',recursive=True) if 'Frlg' not in f]
n=0
for f in fs:
    for i,l in enumerate(open(f,encoding='utf8'),1):
        if 'Craudin' in l or '{RIVAL}' in l:
            q=re.search(r'\.string "(.*?)"',l)
            if not q: continue
            for p in re.split(r'\\[nlp]|\$',q[1]):
                if ('Craudin' in p or '{RIVAL}' in p) and w(p)>206: n+=1; print(f[len(G):],i,w(p),p)
print(n)
