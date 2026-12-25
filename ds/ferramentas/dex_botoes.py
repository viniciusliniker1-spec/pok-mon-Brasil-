"""Rótulos em português nos botões da Pokédex (ÁREA, SOM, PORTE, FORMAS)."""
import os
from PIL import Image
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','res/graphics/pokedex/page_buttons.png')
F=dict(A='0110 1001 1111 1001 1001',R='1110 1001 1110 1010 1001',E='111 100 110 100 111',S='0111 1000 0110 0001 1110',O='0110 1001 1001 1001 0110',M='10001 11011 10101 10001 10001',P='1110 1001 1110 1000 1000',T='111 010 010 010 010',F='111 100 110 100 100')
F['Á']=F['A']
im=Image.open(P)
for y0,t in ((128,'ÁREA'),(136,'SOM'),(144,'PORTE'),(152,'FORMAS')):
    G=[F[c].split() for c in t]; e=1; w=sum(len(g[0]) for g in G)+e*(len(G)-1); assert w<=30,(t,w)
    x=(29-w)//2 if w<28 else (32-w)//2; px=set()
    for c,g in zip(t,G):
        for j,l in enumerate(g):
            for i,b in enumerate(l):
                if b=='1': px.add((x+i,y0+2+j))
        if c=='Á': px.add((x+2,y0))
        x+=len(g[0])+e
    for y in range(y0,y0+8):
        for X in range(32):
            v=3 if (X,y) in px else 1 if any((X+a,y+b) in px for a in(-1,0,1) for b in(-1,0,1)) else 0
            im.putpixel((X,y),v)
im.save(P,bits=8)
