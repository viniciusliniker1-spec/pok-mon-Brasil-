from bot import *
import sys
b=Bot(); n=0
def sh(t=''):
    global n; b.shot(f'j1_{n}'); print(n,t,b.info(),flush=True); n+=1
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
b.k(0,900); b.tap(ST,200); b.tap(A,120)
for i in range(260):
    if b.campo(): break
    b.tap(A,40)
b.k(0,900); sh('caminhão')
b.ate(4,2); b.passo(R_); b.k(0,300); sh('vila')
for i in range(80):
    if b.mapa()=='LittlerootTown_BrendansHouse_1F': break
    b.tap(A,40)
mash(25,B); sh('casa')
usa(8,3,U,'quarto'); mash(4,B)
b.ate(5,2); b.vira(U); b.tap(A,60); sh('relogio')
mash(10); sh('relogio2'); b.tap(U,60); mash(12); mash(8,B); sh('hora')
b.k(0,300);usa(7,2,U,'sala'); mash(40,B); sh('tv')
usa(8,8,D,'fora')
usa(14,9,U,'vizinha'); mash(20,B); sh('mae do Craudin')
usa(2,3,U,'quarto caju'); 
b.ate(4,4); b.vira(R_); mash(14,A); sh('caju fala'); mash(20,B); b.k(0,200)
usa(1,2,U,'desce'); usa(2,8,D,'rua')
b.ate(11,1)
mash(20,B); sh('norte')
b.k(0,60); b.ate(11,1)
for i in range(3): b.passo(U)
b.k(0,120); sh('rota 1'); b.ate(10,16); mash(12,B); sh('prof em apuros')
b.ate(7,15); b.vira(U); b.tap(A,150); sh('bolsa')
b.tap(R_,40); sh('inicial'); b.tap(A,90); sh('confirma'); b.tap(A,300); sh('luta')
for i in range(140):
    if b.campo(): break
    b.tap(A,40)
    if i==12: sh('luta2')
b.k(0,300); sh('pos luta'); mash(30,B); sh('lab')
mash(40,B); sh('lab2'); print(b.objs())
mash(60,A); mash(6,B); sh('fim lab'); b.c(f's {S}x.ppm'); b.c(f'S {S}lab.st')
