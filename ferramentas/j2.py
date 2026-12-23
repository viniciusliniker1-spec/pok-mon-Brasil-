from bot import *
import sys
b=Bot(); n=0
def sh(t=''):
    global n; b.shot(f'j2_{n}'); print(n,t,b.info(),flush=True); n+=1
def mash(m,k=A,w=40):
    for i in range(m): b.tap(k,w)
def usa(x,y,d,t='',cheg=None):
    "vai até o tile e empurra na direção (porta/escada)"
    m=b.mapa(); b.ate(x,y)
    for i in range(30):
        if b.mapa()!=m: break
        b.k(d,20); b.k(0,4)
        if b.pos()[:2]!=(x,y): b.tap(B,20); b.mapa()==m and b.ate(x,y)
    b.k(0,120); sh(t)
b.k(0,10); b.c(f'L {S}lab.st'); b.k(0,5); print(b.info())
mash(10,B); usa(6,12,D,'sai lab')
b.ate(14,16); sh('praca'); b.vira(U); b.tap(A,150); sh('vo'); mash(14,B); b.ate(17,18); b.vira(U); b.tap(A,150); sh('igreja'); mash(5,B)
b.ate(11,1)
for i in range(4): b.passo(U)
sh('r101'); print(b.ate(11,1,120)); 
for i in range(4): b.passo(U)
sh('arraial'); b.ate(11,13); b.vira(R_); b.tap(A,150); sh('sanfona'); mash(6,B)
