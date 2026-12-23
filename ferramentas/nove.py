from cid import *
from PIL import ImageDraw
N={'VERDANTURF_TOWN':'mauville','FALLARBOR_TOWN':'fallarbor','LAVARIDGE_TOWN':'lavaridge','FORTREE_CITY':'fortree','LILYCOVE_CITY':'lilycove','MOSSDEEP_CITY':'mossdeep','SOOTOPOLIS_CITY':'sootopolis','PACIFIDLOG_TOWN':'pacifidlog','EVER_GRANDE_CITY':'ever_grande'}
for c,d in N.items():
    ts=LY['LAYOUT_'+c]['secondary_tileset']; s=Cid('LAYOUT_'+c,ts,d,[],(),())
    im=json.load(open(G+'data/maps/'+{'VERDANTURF_TOWN':'VerdanturfTown','FALLARBOR_TOWN':'FallarborTown','LAVARIDGE_TOWN':'LavaridgeTown','FORTREE_CITY':'FortreeCity','LILYCOVE_CITY':'LilycoveCity','MOSSDEEP_CITY':'MossdeepCity','SOOTOPOLIS_CITY':'SootopolisCity','PACIFIDLOG_TOWN':'PacifidlogTown','EVER_GRANDE_CITY':'EverGrandeCity'}[c]+'/map.json'))
    us=set(int(x)&1023 for x in s.orig.ravel()); so=[i for i in us if i>=512 and i not in s.fixos]
    ti=set()
    for i in s.fixos:
        if i-512<len(s.m0) and i>=512: ti|={int(v)&1023 for v in s.m0[i-512] if int(v)&1023>=512}
    print(c,'fixos',len(s.fixos),'só da cidade',len(so),'metat livres',512-len(s.fixos),'tiles livres',512-len(ti),'lens',len(s.t0),len(s.m0))
    print('   portas',[(w['x'],w['y'],w['dest_map'][4:].split('_',2)[-1]) for w in im['warp_events']])
    # paletas usadas pelos fixos x pela cidade
    f=collections.Counter(int(v)>>12 for i in s.fixos if i-512<len(s.m0) for v in s.m0[i-512] if v); q=collections.Counter(int(v)>>12 for i in so for v in s.m0[i-512] if v)
    print('   pal fixos',{k:v for k,v in sorted(f.items()) if k>5},'cidade',{k:v for k,v in sorted(q.items()) if k>5})
    i=desenha('LAYOUT_'+c,s.orig&1023).resize((s.w*32,s.h*32),0); d_=ImageDraw.Draw(i)
    for x in range(0,s.w): d_.text((x*32+2,0),str(x),fill='red'); d_.line((x*32,0,x*32,s.h*32),fill=(0,0,0) if x%5==0 else (90,140,90))
    for y in range(0,s.h): d_.text((0,y*32+2),str(y),fill='red'); d_.line((0,y*32,s.w*32,y*32),fill=(0,0,0) if y%5==0 else (90,140,90))
    i.save(f'v/m_{c}.png')
