# teclado.py: botões da tela de nome em português (abc, ABC, outros, VOLTA)
import os,numpy as np
from PIL import Image
D=os.environ.get('JOGO','/home/user/pokemon-brasil')+'/graphics/naming_screen/'
L={'a':'... ... ##. ..# ### #.# ###','b':'#.. #.. ##. #.# #.# #.# ##.','c':'... ... .## #.. #.. #.. .##','A':'.##. #..# #..# #### #..# #..# #..#','B':'###. #..# #..# ###. #..# #..# ###.','C':'.### #... #... #... #... #... .###',
'o':'... ... .#. #.# #.# #.# .#.','u':'... ... #.# #.# #.# #.# .##','t':'.#. .#. ### .#. .#. .#. .##','r':'... ... #.# ##. #.. #.. #..','s':'... ... .## #.. .#. ..# ##.','V':'#..# #..# #..# #..# #..# .##. .##.','O':'.##. #..# #..# #..# #..# #..# .##.','L':'#.. #.. #.. #.. #.. #.. ###','T':'### .#. .#. .#. .#. .#. .#.'}
def esc(a,t,x,y,cor,som=None):
    for c in t:
        g=L[c].split()
        for j,l in enumerate(g):
            for i,p in enumerate(l):
                if p=='#':
                    if som is not None:
                        for dx,dy in((1,0),(0,1),(1,1)):
                            if y+j+dy<a.shape[0] and a[y+j+dy,x+i+dx]!=cor: a[y+j+dy,x+i+dx]=som
        x+=len(g[0])+1
    x-=sum(len(L[c].split()[0])+1 for c in t)
    for c in t:
        g=L[c].split()
        for j,l in enumerate(g):
            for i,p in enumerate(l):
                if p=='#': a[y+j,x+i]=cor
        x+=len(g[0])+1
def grava(f,a,i): n=Image.fromarray(a,'P'); n.putpalette(i.getpalette()); n.save(D+f,bits=4)
for f,t,bg,som,x in(('page_swap_lower.png','abc',9,8,6),('page_swap_others.png','outros',11,10,0),('page_swap_upper.png','ABC',7,6,5)):
    i=Image.open(D+f); a=np.array(i); a[:8,:24]=bg; esc(a,t,x,0,1,som); grava(f,a,i)
i=Image.open(D+'back_button.png'); a=np.array(i); a[5:12,8:31]=12; esc(a,'VOLTA',8,5,1); grava('back_button.png',a,i)
