# jaci.py: protagonistas no mapa, na bicicleta, na abertura e nos créditos, com camisa amarela e bermuda azul; "FIM" nos créditos
import os,re,glob,numpy as np
from PIL import Image
J=os.environ.get('JOGO','/home/user/pokemon-brasil')+'/'
PE=J+'graphics/object_events/pics/people/'; PA=J+'graphics/object_events/palettes/'; S2=J+'graphics/intro/scene_2/'
def le(f): i=Image.open(f); return np.array(i).copy(),i.getpalette()
def grava(f,a,p): n=Image.fromarray(a.astype('uint8'),'P'); n.putpalette((p+[0]*768)[:48]); n.save(f,bits=4)
def lepal(f): return [tuple(map(int,l.split())) for l in open(f).read().replace('\r','').split('\n')[3:19]]
def gpal(f,p): open(f,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in p))
def claro(c): return tuple(min(255,v+40) for v in c)
AZ,AZE=(49,123,222),(33,82,156)
def mapa():
    for w in ('brendan','may'):
        m=w=='brendan'; p=lepal(PA+w+'.pal'); q=lepal(PA+w+'_reflection.pal'); hat={9,10,11,14} if m else {10,11}
        novo={14:AZ,11:AZE} if m else {5:AZ,7:(66,41,41),8:(33,24,24)}
        feito=tuple(le(PE+w+'/walking.png')[1][3*(14 if m else 5):][:3])==AZ
        for f in [] if feito else glob.glob(PE+w+'/*.png'):
            nome=os.path.basename(f)[:-4]
            a,_=le(f)
            if m: a[a==14]=10; a[a==11]=9
            wd=16 if nome in('walking','running','decorating') else 32
            if nome!='underwater':
                for x in range(0,a.shape[1],wd):
                    s=a[:,x:x+wd]; o=s.copy()
                    top=next((r for r in range(32) if np.isin(o[r],list(hat)).sum()>=2),None)
                    if top is None: continue
                    ch=[r for r in range(top+6,min(31,top+(11 if nome=='fishing' else 13))) if (o[r]==3).sum()>=2]
                    if not ch: continue
                    ch=max(ch); base=max(r for r in range(32) if o[r].any())
                    if not m: t=s[:ch]; t[t==5]=8
                    esc={8,15} if m else {5,6,8,15}; az=14 if m else 5
                    c0,c1=(0,wd) if wd==16 else (10,22)
                    for r in range(ch+1,base-1):
                        for c in range(c0,c1):
                            if o[r,c] not in esc: continue
                            viz=[o[r-1,c],o[r+1,c],o[r,c-1] if c else 0,o[r,c+1] if c+1<wd else 0]
                            if min(viz)==0: 
                                if not m and s[r,c]==5: s[r,c]=6
                                continue
                            s[r,c]=(12 if o[r,c]!=15 or r<ch+3 else 13) if r<=ch+3 else az
            pp=p[:]; 
            for k,v in novo.items(): pp[k]=v
            grava(f,a,[v for c in pp for v in c])
        for k,v in novo.items(): p[k]=v; q[k]=claro(v)
        gpal(PA+w+'.pal',p); gpal(PA+w+'_reflection.pal',q)
def cred():
    P={5:(230,49,0),7:AZ,8:(198,123,74),9:(148,82,49),10:(41,33,33),11:(255,222,66),12:(230,164,24),13:(65,180,90),14:(24,123,65)}
    for n in ('brendan','brendan_credits','may','may_credits'):
        a,p=le(S2+n+'.png')
        if tuple(p[33:36])==P[11]: continue
        m=n[0]=='b'; o=a.copy()
        if m:
            for r in range(a.shape[0]):
                l=r%64
                for c in range(1,63):
                    v=o[r,c]
                    if l<24 and c<48 and v in(2,3,4) and l<20: a[r,c]={2:1,3:14,4:13}[v]
                    if v==1 and 22<=l<=46 and 26<=c<=46 and min(o[r-1,c],o[r+1,c],o[r,c-1],o[r,c+1])>0:
                        a[r,c]=11 if l<=32 else 7 if l<=42 else 9
        else:
            for l in range(26): a[l::64][a[l::64]==2]=10
        for k,v in P.items():
            if k==5 and not m: continue
            p[3*k:3*k+3]=v
        grava(S2+n+'.png',a,p)
    q=lepal(S2+'player.pal')
    for k,v in P.items():
        if k!=5: q[k]=v
    gpal(S2+'player.pal',q)
def fim():
    f=J+'src/credits.c'; t=open(f).read()
    if 'LetterMap_F[' in t: return
    ini=t.index('static const u8 sTheEnd_LetterMap_T[]'); end=t.index('#include "data/credits.h"')
    def L(n,s): return 'static const u8 sTheEnd_LetterMap_%s[] =\n{\n%s};\n\n'%(n,''.join('    '+l+',\n' for l in s))
    t=t[:ini]+L('F',['1, 0, 0','1, 0xFF, 0xFF','1, 2, 2','1, 0xFF, 0xFF','1, 0xFF, 0xFF'])+L('I',['0xFF, 1, 0xFF']*5)+L('M1',['1, 3, 0x43','1, 4, 0x44','1, 5, 0x45','1, 0xFF, 0xFF','1, 0xFF, 0xFF'])+L('M2',['0x43, 1, 0xFF','0x44, 1, 0xFF','0x45, 1, 0xFF','0xFF, 1, 0xFF','0xFF, 1, 0xFF'])+t[end:]
    a=t.index('    DrawLetterMapTiles(sTheEnd_LetterMap_T'); b=t.index('}',a)
    t=t[:a]+''.join('    DrawLetterMapTiles(sTheEnd_LetterMap_%s, %d, 7, offset, palette);\n'%x for x in(('F',10),('I',13),('M1',17),('M2',19)))+t[b:]
    open(f,'w').write(t)
if __name__=='__main__': mapa(); cred(); fim()
