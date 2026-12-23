from concurrent.futures import ThreadPoolExecutor as X
from cen import roda,folha
sp='COXINHOTO COXINHAO PASTELVENTO QUEIJIM QUEIJORRO COADORZAO FRANCALEIA FOLHAPO KAMBOLHA BERIMICO GALOCAMPO CAMARSAL GUAIAZUL TUIUVENTO LOBISERIO'.split()
mv=dict(zip(sp,'OLEO_QUENTE OLEO_QUENTE PASTEL_DE_VENTO CURA_MINEIRA CURA_MINEIRA CAFE_DAS_TRES CANTO_DA_BALEIA VACINA_DO_SAPO VACINA_DO_SAPO RABO_DE_ARRAIA CANTO_DE_CHUVA SAL_GROSSO BATUQUE_DE_PINCA VAZANTE SETIMO_FILHO'.split()))
t=lambda k,g:[f'{k}:5',f'0:{g}']
def luta(i): roda('N'+sp[i],['0:700']+t(1,500)+['shot:0']+t(1,60)+['shot:1']+t(1,110)+['shot:2']+['0:90','shot:3'],mode=1,party=[sp[i]and 'SPECIES_'+sp[i]],enemy='SPECIES_'+sp[(i+1)%15],moves=['MOVE_BR_'+mv[sp[i]]],lvl=40,elvl=40)
def evo(a,b): roda('E'+a,['0:900']+['shot:0','0:600','shot:1'],mode=3,party=['SPECIES_'+a],enemy='SPECIES_'+b,lvl=30)
with X(4) as e: list(e.map(luta,range(15))); list(e.map(lambda q:evo(*q),[('COXINHOTO','COXINHAO'),('QUEIJIM','QUEIJORRO'),('FOLHAPO','KAMBOLHA')]))
folha('t34',[f'N{s}_{i}' for s in sp for i in(0,1,2,3)]+[f'E{a}_1' for a in('COXINHOTO','QUEIJIM','FOLHAPO')],cols=8)
