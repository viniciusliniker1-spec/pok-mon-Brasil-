"""costas.py: paletas dos treinadores que têm frente nova e costas próprias (Craudin, Wally, Steven) e conferência geral de paletas."""
import os,re,sys
import numpy as np
from PIL import Image
G=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('JOGO','/home/user/pokemon-brasil')).rstrip('/')+'/'; T=G+'graphics/trainers/'
def grava(p,c): open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(x) for x in c))
def png(p): q=(Image.open(p).getpalette()+[0]*48)[:48]; return [q[i:i+3] for i in range(0,48,3)]
for n in('brendan_rs','wally'): grava(T+f'palettes/{n}.pal',png(T+f'front_pics/{n}.png'))
def troca(n,d):
    c=png(T+f'back_pics/{n}.png')
    for i,v in d.items(): c[i]=v
    grava(T+f'palettes/{n}_costas.pal',c)
troca('wally',{1:(248,184,120),2:(224,144,80),3:(184,104,48),4:(120,60,28),7:(136,80,40),8:(104,56,24),10:(72,36,12),11:(44,20,4),12:(88,48,16),5:(72,96,60),6:(48,64,44),9:(120,160,104),13:(96,132,84),14:(152,192,132)})
troca('steven',{1:(184,100,56),2:(152,76,40),3:(116,52,28),4:(72,32,16),9:(176,172,160),10:(120,118,108),11:(76,76,70)})
