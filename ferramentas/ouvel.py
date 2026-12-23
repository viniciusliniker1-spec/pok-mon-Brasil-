# ouve.py [ids]: toca cada música na ROM de teste, grava wav e mede
import struct,subprocess,sys,os,json,re,numpy as np
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/032453793863/scratchpad/'; import lutas; R=[(i,'L',0,0,0,60) for i in lutas.L]; os.makedirs(S+'tri/wav',exist_ok=True)
C=dict((a.lower(),int(b)) for a,b in re.findall(r'#define MUS_LUTA_(\w+)\s+(\d+)',open('/home/user/pokemon-brasil/include/constants/songs.h').read()))
rom=open(S+'testrom/pokeemerald.gba','rb').read(); o=rom.index(b'BRCFG01\0')
def um(r):
    id=r[0]; x=bytearray(rom); b=struct.pack('<8sBBbbbbBB6H',b'BRCFG01\0',5,0,0,0,0,0,5,5,C[id],0,0,0,0,0); x[o:o+len(b)]=b; g=f'{S}tri/{id}.gba'; open(g,'wb').write(x)
    n=int(min(r[5],float(sys.argv[1]) if len(sys.argv)>1 else 999)*60); subprocess.run([S+'ha',g,f'{S}tri/wav/luta_{id}.raw','60',str(n)],check=True); os.remove(g)
    a=np.fromfile(f'{S}tri/wav/luta_{id}.raw','<i2').reshape(-1,2).astype(float); k=len(a)//32768; e=[a[i*32768:(i+1)*32768].std() for i in range(k)]
    return id,r[1],round(a.std()),round(min(e)),round(max(e)),int(np.abs(a).max()),round((np.abs(a)>32000).mean()*100,2)
with ThreadPoolExecutor(4) as p:
    for z in p.map(um,R): print(*z)
