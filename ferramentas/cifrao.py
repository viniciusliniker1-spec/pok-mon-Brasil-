# cifrao.py: troca o símbolo ¥ das nove fontes do jogo por um cifrão ($) desenhado por nós
import os,numpy as np
from PIL import Image
G=os.environ.get('JOGO','/home/user/pokemon-brasil')+'/'
S=["  #o  "," ####o","#o#ooo","#o#o  "," ###o "," o#o#o","  #o#o","####oo"," o#oo ","  oo  "]
for f,x0,y0 in(('normal',0,2),('narrow',0,2),('narrower',0,2),('short',1,2),('short_narrow',1,2),('short_narrower',1,2),('small',0,3),('small_narrow',0,3),('small_narrower',0,3)):
    p=G+f'graphics/fonts/latin_{f}.png'; i=Image.open(p); a=np.array(i); x,y=(0xB7%16)*16,(0xB7//16)*16
    c=a[y:y+16,x:x+8]; bg=c[2,0]; c[(c==1)|(c==2)]=bg
    for r,l in enumerate(S[:9] if f.startswith('small') else S):
        for k,ch in enumerate(l):
            if ch!=' ': c[y0+r,x0+k]=1 if ch=='#' else 2
    n=Image.fromarray(a,'P'); n.putpalette(i.getpalette()); n.save(p,bits=2)
