"""transporte.py: troca o pássaro do voo pela asa-delta e a montaria de água por uma jangada de troncos."""
import os,struct
from PIL import Image,ImageDraw
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
# asa-delta 64x32, 4 bits: 13 preto, 2 vermelho, 3 claro, 15 branco, 9 dourado, 8 cinza
im=Image.new('P',(64,32),0); d=ImageDraw.Draw(im)
esq=[((32,3),(1,19),(12,17),2),((32,3),(12,17),(22,16),15),((32,3),(22,16),(32,18),9)]
for a,b,c,cor in esq:
    d.polygon([a,b,c],fill=cor); d.polygon([(63-x,y) for x,y in(a,b,c)],fill=cor)
d.line([(31,3),(31,17)],fill=8); d.line([(32,3),(32,17)],fill=8)
for x in(31,32): d.line([(x,14),(x-9 if x==31 else x+9,27)],fill=8)
d.line([(21,27),(42,27)],fill=8); d.line([(21,28),(42,28)],fill=4)
o=im.copy()
for y in range(32):
    for x in range(64):
        if not im.getpixel((x,y)) and any(0<=x+i<64 and 0<=y+j<32 and im.getpixel((x+i,y+j)) for i,j in((1,0),(-1,0),(0,1),(0,-1))): o.putpixel((x,y),13)
t=bytearray()
for k in range(32):
    for y in range(8):
        for x in range(0,8,2):
            X,Y=k%8*8+x,k//8*8+y; t.append(o.getpixel((X,Y))|o.getpixel((X+1,Y))<<4)
p=D+'res/prebuilt/data/field_cutin.narc'; b=bytearray(open(p,'rb').read())
n=struct.unpack_from('<I',b,24)[0]; ini,_=struct.unpack_from('<2I',b,28+8*7); g=16+12+8*n
g=16+struct.unpack_from('<I',b,20)[0]; g+=struct.unpack_from('<I',b,g+4)[0]+8+ini
assert b[g:g+4]==b'RGCN'; b[g+0x30:g+0x30+1024]=t; open(p,'wb').write(b)
# jangada: troncos lado a lado com duas travessas
p=D+'res/graphics/field_effects/surf_mount.nsbmd'; b=bytearray(open(p,'rb').read()); t=struct.unpack_from('<I',b,20)[0]; x=t+0xc4
for y in range(32):
    for q in range(8):
        v=0
        for i in range(4):
            X=q*4+i; f=X%5; c=3 if f==0 else 0 if f==2 else 1 if f in(1,3) else 2
            if y in(9,10,21,22): c=2 if y%2 else 3
            v|=c<<(2*i)
        b[x+y*8+q]=v
cor=[(224,176,112),(184,128,72),(144,92,48),(88,52,28)]
struct.pack_into('<4H',b,t+0x1d4,*[(r>>3)|(g>>3)<<5|(B>>3)<<10 for r,g,B in cor]); open(p,'wb').write(b)
import sys
if len(sys.argv)>1:
    pr=o.copy(); pr.putpalette(sum(map(list,[(192,184,152),(96,112,184),(184,56,72),(216,104,120),(56,64,80),(56,96,136),(152,184,248),(88,128,224),(200,200,216),(200,152,56),(120,64,64),(216,160,120),(248,208,184),(0,0,0),(168,160,200),(232,232,248)]),[])); pr.convert('RGB').resize((512,256),0).save(sys.argv[1])
