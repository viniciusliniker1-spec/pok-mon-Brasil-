import sys
from concurrent.futures import ThreadPoolExecutor as X
from cen import roda,folha
exec(open('golpes.py').read().split('\nPRE=')[0].split("import re,sys,glob\n")[1].split("rd=lambda")[0].replace("R=(","_=(")) if 0 else None
src=open('golpes.py').read(); src=src[src.index('def st('):src.index('\nPRE=')]; exec(src)
sp='CARAMELIM CARAMELORD GATONET BOLETREVAS ORELHUDO FUSCARAVELHO MANDACABRA CALANGACO SANFOLAGARTA FORROBLETA FOGUEIRIM PIPACEROL PIRARUBI VITOREGIA GUARANOLHO TACACAO MARAJOAR BUIUNA QUEROQUENTE CUCABRA VINHEDOR MULACEFA CORPISSECO CAIPORCO MATINTUBA UIRAPURO FREVOLIM GUARACOL JACILUNA TUPANA CANDANGOLEM PEQUIZOURO SUCURIACO CARRANCUDO TRIOELTRO CORDELIRIO POROROCACO'.split()
mv={s:m[0] for m in M for s in m[13]}
t=lambda k,g:[f'{k}:5',f'0:{g}']
def luta(i): roda('N'+sp[i],['0:700']+t(1,500)+['shot:0']+t(1,60)+['shot:1']+t(1,110)+['shot:2']+['0:90','shot:3'],mode=1,party=['SPECIES_'+sp[i]],enemy='SPECIES_'+sp[(i+1)%37],moves=['MOVE_BR_'+mv[sp[i]]],lvl=40,elvl=40)
def evo(a,b): roda('E'+a,['0:900']+['shot:0','0:600','shot:1'],mode=3,party=['SPECIES_'+a],enemy='SPECIES_'+b,lvl=30)
if __name__=='__main__':
    with X(4) as e: list(e.map(luta,range(37))); list(e.map(lambda q:evo(*q),[('CARAMELIM','CARAMELORD'),('SANFOLAGARTA','FORROBLETA')]))
    folha('t36a',[f'N{s}_{i}' for s in sp[:19] for i in(0,1,2)],cols=9); folha('t36b',[f'N{s}_{i}' for s in sp[19:] for i in(0,1,2)]+['ECARAMELIM_1','ESANFOLAGARTA_1'],cols=9)
