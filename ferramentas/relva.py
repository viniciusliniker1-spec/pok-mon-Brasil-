# relva.py: troca o verde-azulado de Hoenn por relva e mata tropicais em todos os cenários externos
import glob,subprocess
import os; G=os.environ.get('JOGO','/home/user/pokemon-brasil').rstrip('/')+'/'
h=lambda s:' '.join(str(int(s[i:i+2],16)) for i in(0,2,4))
C={h(a):h(b) for a,b in {'73c5a4':'94ce6a','41b483':'5aac4a','18a46a':'398b41','a4d5c5':'c5de94','b4ff83':'acdf5a','83c562':'62ac41','398b31':'297331','395200':'204a18'}.items()}
FE=[G+f'graphics/field_effects/palettes/{x}.pal' for x in('general_0','general_1')]
n=0
for f in glob.glob(G+'data/tilesets/*/*/palettes/*.pal')+FE:
    if '_frlg' in f: continue
    r=f[len(G):]; s=subprocess.run(['git','-C',G,'show','09791b20:'+r],capture_output=True).stdout.decode()
    nl='\r\n' if '\r\n' in s else '\n'; L=s.split(nl)
    o=nl.join(C.get(x.strip(),x) for x in L)
    if o!=s: open(f,'w',newline='').write(o); n+=1
print(n)
