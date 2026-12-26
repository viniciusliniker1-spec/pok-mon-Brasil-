"""estados.py: PAR CON SON ENV QUE DES nos selos de estado (resumo, equipe e barra de vida)"""
import os,numpy as np; from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
L={'A':'.11. 1..1 1..1 1111 1..1 1..1','C':'.111 1... 1... 1... 1... .111','D':'111. 1..1 1..1 1..1 1..1 111.','E':'1111 1... 111. 1... 1... 1111','N':'1..1 11.1 11.1 1.11 1.11 1..1','O':'.11. 1..1 1..1 1..1 1..1 .11.','Q':'.11. 1..1 1..1 1..1 1.11 .111','S':'.111 1... .11. ...1 ...1 111.','U':'1..1 1..1 1..1 1..1 1..1 .11.','V':'1..1 1..1 1..1 1..1 .11. .11.'}
def letra(c,h): r=L[c].split(); return r if h==6 else r[:3]+r[4:]
def salva(p,a,i,b): o=Image.fromarray(a); o.putpalette(i.getpalette()); o.save(p,bits=b)
p=D+'res/graphics/pokemon_summary_screen/status_icons.png'; i=Image.open(p); a=np.array(i)
for k,t in((2,'CON'),(3,'SON'),(4,'ENV'),(5,'QUE'),(6,'DES')):
    q=a[k*8+1:k*8+7,:20]; b=int(np.bincount(q[1:5,1:19][q[1:5,1:19]!=15]).argmax()); q[:,2:18][q[:,2:18]==15]=b
    for j,c in enumerate(t):
        for y,r in enumerate(letra(c,6)):
            for x,v in enumerate(r):
                if v=='1': q[y,3+j*5+x]=15
salva(p,a,i,4)
p=D+'res/graphics/battle/healthbox/healthbox_parts.png'; i=Image.open(p); a=np.array(i)
for x0,b,t in((352,12,'CON'),(376,1,'SON'),(400,13,'ENV'),(424,10,'QUE')):
    q=a[1:6,x0:x0+24]; q[:,2:22]=b
    for j,c in enumerate(t):
        for y,r in enumerate(letra(c,5)):
            for x,v in enumerate(r):
                if v=='1': q[y,5+j*5+x]=14
salva(p,a,i,4)
