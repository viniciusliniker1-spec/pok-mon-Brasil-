# confere portas (comportamento e colisão), colisões mudadas e atributos das nove cidades contra o original
from nove2 import *
import json
JS={x:json.load(open(G+f'data/maps/{x}/map.json')) for x in os.listdir(G+'data/maps') if os.path.exists(G+f'data/maps/{x}/map.json')}
for k,(c,d) in NOME.items():
    l=LY['LAYOUT_'+c]; o=np.frombuffer(g0(l['blockdata_filepath']),'<u2').reshape(l['height'],l['width']); n=np.fromfile(G+l['blockdata_filepath'],'<u2').reshape(o.shape)
    P=['data/tilesets/primary/general/metatile_attributes.bin',f'data/tilesets/secondary/{d}/metatile_attributes.bin']; AT=[[np.frombuffer(g0(p),'<u2') for p in P],[np.fromfile(G+p,'<u2') for p in P]]
    def at(v,novo): i=int(v)&1023; return int(AT[novo][i>>9][i&511])
    J=next(v for v in JS.values() if v.get('layout')=='LAYOUT_'+c)
    ruim=[(w['x'],w['y'],hex(at(o[w['y'],w['x']],0)),hex(at(n[w['y'],w['x']],1)),int(o[w['y'],w['x']])>>10,int(n[w['y'],w['x']])>>10) for w in J['warp_events'] if at(o[w['y'],w['x']],0)&255!=at(n[w['y'],w['x']],1)&255 or (o[w['y'],w['x']]^n[w['y'],w['x']])>>10]
    col=[(x,y,int(o[y,x])>>10&3,int(n[y,x])>>10&3) for y in range(o.shape[0]) for x in range(o.shape[1]) if (o[y,x]^n[y,x])>>10]
    ev=[(e['x'],e['y']) for e in J['object_events']]; pres=[q for q in col if q[:2] in ev]
    beh=[(x,y,hex(at(o[y,x],0)&255),hex(at(n[y,x],1)&255)) for y in range(o.shape[0]) for x in range(o.shape[1]) if not n[y,x]>>10&3 and at(o[y,x],0)&255!=at(n[y,x],1)&255]
    print(c,'portas ruins',ruim,'colisão',col,'NPC preso',pres,'comport.',beh)
