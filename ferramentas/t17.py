# música: qual faixa toca em cada mapa, e se continua ao surfar e ao trocar de mapa
import re,struct,subprocess,types
import robo
from robo import *
from t2 import P
robo_src=open(robo.__file__).read().replace("S+'h2'","S+'h2x'").replace("ns=dict(roda","ns=dict(cen.roda")
N={}; exec(compile(robo_src,'robo2','exec'),N); joga=N['joga']
sy={}
for l in subprocess.run(['arm-none-eabi-nm',G+'pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines():
    p=l.split(); 
    if len(p)==3: sy[p[2]]=int(p[0],16)
r=open(G+'pokeemerald.gba','rb').read(); so={}
for k,v in sy.items():
    if k.startswith(('mus_','se_')): so.setdefault(v,k)
M=f"le:{sy['gMPlayInfo_BGM']:x}"
def nome(x):
    v=[int(l[2:-1],16) for l in x.split('\n') if l.startswith('[V')]; return [so.get(i,hex(i)) for i in v]
def f(q):
    n,m,x,y,p=q; return n,nome(joga('mu'+n,['0:330',M]+p,mapa=m,x=x,y=y,party=['SPECIES_BOTOLABIA'],moves=['MOVE_SURF'],flags=['FLAG_BADGE05_GET','FLAG_BADGE08_GET','FLAG_BADGE06_GET','FLAG_BADGE07_GET'],items=['ITEM_MACH_BIKE']))
w=lambda k,n:[f'{k}:{n}','0:200',M]
Q=[('cafundo','MAP_LITTLEROOT_TOWN',10,10,w(0,2400)),('pedra','MAP_RUSTBORO_CITY',16,40,[]),('faisca','MAP_MAUVILLE_CITY',12,7,[]),('aguas','MAP_LAVARIDGE_TOWN',9,11,[]),('baia','MAP_LILYCOVE_CITY',30,18,[]),('palafita','MAP_PACIFIDLOG_TOWN',9,14,[]),('lagoa','MAP_SOOTOPOLIS_CITY',43,32,[]),('r101','MAP_ROUTE101',10,3,w(64,120)),
('casa','MAP_LITTLEROOT_TOWN',14,9,w(64,60)),('centro','MAP_MAUVILLE_CITY',22,6,w(64,60)+w(128,150)),
('surfe','MAP_PACIFIDLOG_TOWN',9,17,['128:16','0:20','1:4','0:120','1:4','0:100','1:4','0:300',M]+w(128,40)),('surfe2','MAP_DEWFORD_TOWN',10,3,['16:16','0:20','1:4','0:120','1:4','0:100','1:4','0:300',M])]
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor as X
    with X(4) as e:
        for a in e.map(f,Q): print(*a)
