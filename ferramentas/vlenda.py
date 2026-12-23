# desenha recortes dos mapas com os lugares da lendas.py
import json,glob
from mapa import *
from PIL import ImageDraw
G='/home/user/pokemon-brasil/'; W=Image.new('RGB',(1500,1300)); x=y=hh=0
for m in 'OldaleTown Route102 PetalburgCity Route101 FallarborTown Route113 Route114 VerdanturfTown Route117 FortreeCity Route120 LilycoveCity SlateportCity'.split():
    J=json.load(open(G+f'data/maps/{m}/map.json')); i=desenha(J['layout']).convert('RGB'); D=ImageDraw.Draw(i); q=[o for o in J['object_events'] if 'BR_Lenda' in o['script']]
    for o in J['object_events']: D.rectangle([o['x']*16,o['y']*16,o['x']*16+15,o['y']*16+15],outline=(255,0,0) if o in q else (0,0,255),width=3)
    a,b=min(o['x'] for o in q),min(o['y'] for o in q); c,e=max(o['x'] for o in q),max(o['y'] for o in q); bx=(max(0,(a-6)*16),max(0,(b-6)*16),min(i.width,(c+8)*16),min(i.height,(e+7)*16)); k=i.crop(bx)
    if x+k.width>1500: x=0; y+=hh+4; hh=0
    W.paste(k,(x,y)); x+=k.width+4; hh=max(hh,k.height)
W.crop((0,0,1500,min(1300,y+hh))).save('v/lp.png')
