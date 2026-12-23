# confere que cada CRY_ nosso aponta para a amostra certa dentro da ROM
import re,subprocess,struct
G='/tmp/claude-0/s/032453793863/scratchpad/testrom/'
s={}
for l in subprocess.run(['arm-none-eabi-nm',G+'pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines():
    p=l.split(); 
    if len(p)==3: s[p[2]]=int(p[0],16)
r=open(G+'pokeemerald.gba','rb').read(); inv={}
for k,v in s.items():
    if k.startswith('Cry_'): inv.setdefault(v,[]).append(k)
q=subprocess.run(['arm-none-eabi-cpp','-P','-iquote',G+'include','-DMODERN=1','-DEMERALD','-'],input='#include "global.h"\n#include "constants/cries.h"',text=True,capture_output=True,cwd=G).stdout
b=[x for x in re.findall(r'enum[^{;]*\{([^}]*)\}',q) if 'CRY_NONE' in x][0]; n=re.findall(r'\bCRY_\w+',b); ok=0
for k in n[n.index('CRY_GRALHUCA_MEGA')-48:-1]:
    i=n.index(k); w=''.join(p.capitalize() for p in k[4:].split('_'))
    for tb in('gCryTable','gCryTable_Reverse'):
        a=struct.unpack_from('<I',r,s[tb]-0x8000000+(i-1)*12+4)[0]; ok+=('Cry_'+w) in inv.get(a,[]) or print(k,tb,inv.get(a)) or 0
print('gritos certos:',ok,'de',2*59)
