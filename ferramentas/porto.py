# porto.py: Porto Maré, porto de sobrados coloridos, mercado de ferro, forte, farol listrado, jangadas e calçadão de ondas
from cid import *
P12=['182952','fffff6','e6dec5','b4a48b','312931','ee8b5a','bd5a39','7bc5f6','3f7bc5','ffd55a','d59c31','ff9cac','cd5a7b','73d5a4','2f8b6a','4a6a8b']
P9 =['182952','ffffff','d5deee','94a4bd','293141','5a8bbd','2f5283','e6524a','a4314a','3fa45a','256a41','ffd24a','b47339','7b4a29','efb473','9cde6a']
AZ,AM,RS,VD=(7,8),(9,10),(11,12),(13,14)
def sobrado(a,x0,w,cor,pc=None,alto=0,arco=True,telh=16,sac=(0,)):
    """sobrado de 2 andares, w em px (múltiplo de 16), porta na coluna pc; desenha em a a partir de x0"""
    A,B=cor; H=a.shape[0]; x1=x0+w-1; ty=alto; fy=ty+telh
    for y in range(ty,fy):                                                  # telha colonial
        for x in range(x0,x1+1): a[y,x]=(5,5,6,6)[x%4] if (y-ty)%4!=3 else 6
        if (y-ty)%4==0: a[y,x0:x1+1]=np.where(a[y,x0:x1+1]==6,5,a[y,x0:x1+1])
    ret(a,x0,ty,x1,ty,4); ret(a,x0,ty+1,x1,ty+1,5); ret(a,x0,fy,x1,fy+1,1); ret(a,x0,fy+2,x1,fy+2,4)
    ret(a,x0,fy+3,x1,H-1,A); ret(a,x1-3,fy+3,x1-1,H-1,B); ret(a,x0+1,fy+3,x0+2,H-1,1)
    ret(a,x0,H-5,x1,H-2,3); ret(a,x0,H-1,x1,H-1,4)
    m=H-28 if H-fy>44 else None
    n=w//16
    def jan(cx,y,alt=14,bal=False):
        ret(a,cx-5,y,cx+4,y+alt,1); ret(a,cx-3,y-1,cx+2,y-1,1); ret(a,cx-4,y+1,cx+3,y+alt,15); ret(a,cx-1,y+1,cx,y+alt,1); ret(a,cx-4,y+alt//2,cx+3,y+alt//2,1); a[y+2,cx-3]=7; a[y+2,cx+2]=7
        if bal: ret(a,cx-7,y+alt-4,cx+6,y+alt-4,4); [ret(a,x,y+alt-3,x,y+alt,4) for x in range(cx-7,cx+7,2)]; ret(a,cx-7,y+alt+1,cx+6,y+alt+1,4)
    if m:
        ret(a,x0,m,x1,m,1); ret(a,x0,m+1,x1,m+1,B)
        for k in range(n): jan(x0+16*k+8,fy+5 if m-fy>22 else fy+4,m-fy-6 if m-fy<=22 else 15,True)
    for k in range(n):
        cx=x0+16*k+8
        if pc==k:
            y=H-22; ret(a,cx-7,y-1,cx+6,H-1,1); ret(a,cx-5,y-3,cx+4,y-2,1); ret(a,cx-5,y,cx+4,H-1,B); ret(a,cx-4,y-1,cx+3,y,B); ret(a,cx-1,y,cx,H-1,4); 
            for u in(cx-4,cx+1): borda(a,u,y+3,u+2,y+9,A); borda(a,u,y+12,u+2,H-4,A)
            a[y+11,cx-2]=9; a[y+11,cx+1]=9; ret(a,cx-7,H-1,cx+6,H-1,4)
        else: jan(cx,H-22,13)
    ret(a,x0,ty,x0,H-1,4); ret(a,x1,ty,x1,H-1,4)
    return a
def fileira(w,h,lst):
    a=nova(w*16,h*16); x=0
    for wd,cor,pc,alto in lst: sobrado(a,x,wd*16,cor,pc,alto,telh=16 if h<=4 else 24); x+=wd*16
    return a
def torre(a,cx,y0):
    """torrinha de ferro com agulha"""
    ret(a,cx-1,y0,cx,y0+4,4); 
    for k in range(18):
        r=min(7,1+int(k*.42)); ret(a,cx-r-1,y0+4+k,cx+r,y0+4+k,5 if k%4<3 else 6); a[y0+4+k,cx-r-1]=a[y0+4+k,cx+r]=4; a[y0+4+k,cx-1]=3
    ret(a,cx-8,y0+22,cx+7,y0+23,1); ret(a,cx-8,y0+24,cx+7,y0+24,4)
def mercado():
    """mercado de ferro azul, à moda do Ver-o-Peso"""
    W,H=112,96; a=nova(W,H)
    for y in range(18,48):
        for x in range(8,104): a[y,x]=5 if (x%8)<5 else 6
        if y%8==2: ret(a,8,y,103,y,3)
    ret(a,8,17,103,17,4); ret(a,8,18,103,19,3)
    ret(a,0,48,111,50,1); ret(a,0,51,111,51,4); ret(a,0,52,111,95,3); 
    for x in range(0,112,8): ret(a,x,52,x+1,87,2); 
    for x in range(8,104,16):                                               # arcos de ferro e vidro
        ret(a,x+1,58,x+14,82,6); ret(a,x+3,56,x+12,57,6); ret(a,x+2,60,x+13,80,5); 
        for y in(66,73): ret(a,x+1,y,x+14,y,1)
        for z in(x+5,x+10): ret(a,z,57,z,82,1)
        borda(a,x+1,58,x+14,82,1); ret(a,x+3,55,x+12,56,1)
    ret(a,0,86,111,88,5); ret(a,0,89,111,94,6); ret(a,0,95,111,95,4)
    for cx in(8,104):                                                       # torres dos cantos
        ret(a,cx-8,40,cx+7,95,5); ret(a,cx-8,40,cx-8,95,4); ret(a,cx+7,40,cx+7,95,4); ret(a,cx-5,46,cx+4,60,2); ret(a,cx-4,47,cx+3,59,6); ret(a,cx-1,47,cx,59,2); ret(a,cx-5,68,cx+4,82,2); ret(a,cx-4,69,cx+3,81,6); ret(a,cx-1,69,cx,81,2)
        ret(a,cx-7,63,cx+6,64,1); ret(a,cx-7,86,cx+6,94,6); ret(a,cx-8,95,cx+7,95,4)
        torre(a,cx,16)
    ret(a,40,30,71,95,5); ret(a,40,30,40,95,4); ret(a,71,30,71,95,4)        # portal central
    for k in range(17): ret(a,55-k,14+k,56+k,14+k,5 if k%4<3 else 6); a[14+k,55-k]=a[14+k,56+k]=4
    ret(a,39,31,72,33,1); ret(a,39,34,72,34,4); 
    ret(a,44,38,67,48,11); borda(a,44,38,67,48,4); ret(a,47,41,64,42,7); ret(a,49,44,62,45,7)
    ret(a,46,60,65,95,1); ret(a,48,57,63,59,1); ret(a,48,62,63,95,4); ret(a,49,63,62,94,6); ret(a,50,65,61,94,4)
    return a
def forte():
    """forte branco com guaritas; duas entradas no meio"""
    W,H=96,80; a=nova(W,H)
    ret(a,4,22,91,79,1); ret(a,80,22,91,79,2); ret(a,4,22,4,79,4); ret(a,91,22,91,79,4)
    for x in range(4,92,8): ret(a,x,16,x+4,22,1); borda(a,x,15,x+4,22,4); ret(a,x+1,16,x+3,22,1)
    ret(a,5,22,90,22,1); ret(a,4,34,91,35,3); ret(a,4,36,91,36,4)
    ret(a,20,4,75,26,1); borda(a,20,3,75,27,4)
    for y in range(4,14):
        for x in range(21,75): a[y,x]=(5,5,6,6)[x%4] if y%4!=3 else 6
    ret(a,20,14,75,14,4)
    for x in range(28,72,16): ret(a,x-3,17,x+4,24,8); borda(a,x-4,16,x+5,25,3)
    for cx in(8,88):                                                        # guaritas
        for k in range(8): r=int(math.sqrt(max(0,49-(7-k)**2))); ret(a,cx-r-1,6+k,cx+r,6+k,2 if k<3 else 1); a[6+k,cx-r-1]=a[6+k,cx+r]=4
        ret(a,cx-1,2,cx,6,4); ret(a,cx-8,14,cx+7,40,1); ret(a,cx+4,14,cx+7,40,2); borda(a,cx-8,14,cx+7,40,4); ret(a,cx-2,20,cx+1,30,4); ret(a,cx-8,34,cx+7,35,3)
        for k in range(6): ret(a,cx-7+k,41+k,cx+6-k,41+k,3); a[41+k,cx-7+k]=a[41+k,cx+6-k]=4
    for x in(20,76): ret(a,x-4,48,x+3,56,4); ret(a,x-3,49,x+2,52,15); ret(a,x-2,60,x+1,63,4)   # canhoneiras
    ret(a,32,38,63,79,2); borda(a,32,38,63,79,4); ret(a,33,39,62,42,9); ret(a,33,43,62,43,10)
    for x0 in(33,48): ret(a,x0+1,52,x0+13,79,8); ret(a,x0+3,50,x0+11,51,8); ret(a,x0+3,54,x0+11,79,4); ret(a,x0+4,56,x0+10,79,15)
    ret(a,4,79,91,79,4)
    return a
def estaleiro():
    """galpão de saveiros: telhado de zinco e um casco colorido na frente"""
    W,H=128,112; a=nova(W,H)
    for y in range(4,58):
        for x in range(0,128): a[y,x]=3 if x%8<5 else 2 if x%8==5 else 6
        if y%16==8: ret(a,0,y,127,y,6)
    ret(a,0,3,127,3,4); ret(a,0,4,127,5,2); ret(a,0,58,127,60,1); ret(a,0,61,127,61,4)
    for x in(24,88): ret(a,x,12,x+15,27,4); ret(a,x+1,13,x+14,26,5); ret(a,x+1,19,x+14,19,1); ret(a,x+7,13,x+8,26,1)
    for y in range(62,111): ret(a,0,y,127,y,12 if y%8<6 else 13 if y%8==7 else 14)
    for x in range(0,128,32): ret(a,x,62,x+3,110,13); ret(a,x+1,62,x+1,110,14)
    ret(a,124,62,127,110,13)
    ret(a,32,82,47,111,13); ret(a,34,84,45,111,4); ret(a,33,83,46,83,14)                       # porta (coluna 2)
    ret(a,58,70,121,110,4)
    for k in range(22):                                                     # casco do saveiro
        y=84+k; r=int(30-max(0,k-6)*1.05); x0,x1=90-r,89+r; c=1 if k<3 else 7 if k<9 else 11 if k<11 else 5 if k<18 else 6
        ret(a,x0,y,x1,y,c); a[y,x0]=a[y,x1]=1
    ret(a,89,66,90,84,14); ret(a,72,106,75,110,12); ret(a,104,106,107,110,12); 
    for k in range(9): ret(a,91,68+k,92+k*2,68+k,1 if k<8 else 2)
    ret(a,0,0+3,0,111,4); ret(a,127,3,127,111,4); ret(a,0,111,127,111,4)
    return a
def farol():
    a=nova(32,64)
    ret(a,15,0,16,3,4)
    for k in range(5): ret(a,14-k,3+k,17+k,3+k,7); a[3+k,14-k]=a[3+k,17+k]=4
    ret(a,10,8,21,15,11); ret(a,12,9,14,14,1); borda(a,9,8,22,16,4); ret(a,15,8,16,15,4); ret(a,7,17,24,19,1); borda(a,7,17,24,20,4)
    for y in range(21,56):
        r=6+(y-21)*.11; x0,x1=int(15.5-r),int(16.5+r); c=1 if (y-21)//7%2==0 else 6; ret(a,x0,y,x1,y,c); ret(a,x1-2,y,x1-1,y,3 if c==1 else 4); a[y,x0]=a[y,x1]=4
    ret(a,4,56,27,62,1); ret(a,22,56,27,62,2); borda(a,4,55,27,63,4); ret(a,13,49,18,62,13); borda(a,13,49,18,63,4)
    return a
def jangada(c1=7,c2=11,g=False):
    """jangada de vela branca com listra"""
    a=nova(48,48)
    ret(a,20,2,21,38,13)
    for k in range(32):
        w=int(23*math.sin((k+2)/34*math.pi*.62)); y=4+k; ret(a,22,y,22+w,y,1); a[y,22+w]=4
        if 17<=k<22: ret(a,22,y,21+w,y,c1)
        if 23<=k<25: ret(a,22,y,21+w,y,c2)
        if k%8==7 and not 17<=k<25: ret(a,22,y,21+w,y,2)
    ret(a,22,36,45,36,4)
    for k in range(6): ret(a,3+k,38+k,45-k,38+k,12 if k in(1,3) else 14 if k<4 else 13)
    ret(a,3,37,45,37,4); ret(a,9,44,39,44,4); ret(a,8,32,11,37,14); ret(a,8,31,11,31,4); ret(a,13,34,17,37,9); borda(a,13,33,17,37,4)
    for x in range(2,46,6): ret(a,x,45,x+3,45,1)
    return a
def toldo(wpx,cores,off,cw):
    """barraca de feira: lona listrada de wpx por 32 e postes; off = deslocamento dentro de cw células"""
    a=nova(cw*16,48); x0,x1=off,off+wpx-1; c1,c2=cores
    for y in range(2,30):
        k=max(0,6-(y-2)); 
        for x in range(x0+k//2,x1-k//2+1):
            c=c1 if (x-x0)//8%2 else 1
            if y>20 and c==1: c=2
            if y>20 and c==c1: c=c2
            a[y,x]=c
    ret(a,x0+3,2,x1-3,2,4); ret(a,x0,8,x0,29,4); ret(a,x1,8,x1,29,4); ret(a,x0,21,x1,21,4)
    for x in range(x0,x1,8): a[30,x+1:x+7]=a[29,x+1:x+7]; a[31,x+2:x+6]=a[29,x+3]; a[29,x]=a[29,x+7]=4; a[32,x+2:x+6]=4; a[30:32,x]=0
    for x in(x0+1,x1-3): ret(a,x,30,x+2,44,12); ret(a,x,30,x,44,13); ret(a,x+2,30,x+2,44,14); ret(a,x-1,45,x+3,45,4)
    return a
def onda(px,py):
    """calçadão de ondas 32x32 (branco e cinza-lilás claros)"""
    a=np.zeros((32,32),np.uint8)
    for y in range(32):
        for x in range(32): a[y,x]=1 if (y+3.4*math.sin(2*math.pi*x/32))%16<8 else 3
    return a[py*16:py*16+16,px*16:px*16+16]
CASAS=[(4,16,4,4,[(4,AM,1,0)]),(2,22,5,5,[(5,VD,2,0)]),(20,41,10,4,[(3,RS,1,0),(2,AZ,None,8),(3,AM,None,0),(2,VD,None,8)])]
if __name__=='__main__':
    s=Cid('LAYOUT_SLATEPORT_CITY','gTileset_Slateport','slateport',list(range(224,228)),(0x2dc,0x393),(9,12)); s.pals={9:P9,12:P12}
    HEX={v&1023 for i in(529,562,563,570,571,631,526) for v in s.ent(i)[:4] if v>>12==6}
    O={(i,j):s.fatia(onda(i,j),6) for i in(0,1) for j in(0,1)}
    Rl=s.ent(1)[:4]
    def limpa(x0,y0,x1,y1,f):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): s.v[y][x]=(list(f(x,y))+[0]*4,0)
    pier=s.ent(514)[:4]; hx_=s.ent(529)[:4]
    limpa(25,7,31,12,lambda x,y:Rl); limpa(4,16,7,19,lambda x,y:Rl); limpa(2,22,6,26,lambda x,y:Rl); limpa(28,22,33,26,lambda x,y:Rl if 24<=y else pier); limpa(28,27,33,27,lambda x,y:Rl)
    limpa(24,32,31,38,lambda x,y:pier); limpa(20,41,29,44,lambda x,y:pier); limpa(32,51,33,54,lambda x,y:Rl if y>51 else pier)
    for x in range(2,7): e,at=s.cel(x,27); s.v[27][x]=(e[:4]+[0]*4,0)
    # barcos antigos: volta a ser só mar
    for x0,y0,x1,y1 in((33,35,38,38),(34,43,37,46),(35,47,38,49),(21,34,23,36)):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                e,at=s.cel(x,y)
                if any(isinstance(v,int) and v>>12==8 and v&1023>=512 for v in e): s.v[y][x]=([0 if v>>12==8 and k>3 else (v if v>>12!=8 else 0) for k,v in enumerate(e)],at)
    # ondas nas ruas (a feira fica com o piso antigo)
    s.troca_chao(lambda x,y,k,v: O[(x&1,y&1)][k] if isinstance(v,int) and v>>12==6 and (v&1023) in HEX and not(x<=15 and y>=30) and not(x>=22 and y>=20) else None)
    at0=lambda x,y:int(s.atr(int(s.orig[y,x])&1023))
    s.poe(mercado(),9,25,7)
    for x,y,w,h,l in CASAS: s.poe(fileira(w,h,l),12,x,y)
    s.poe(forte(),12,28,22); s.poe(estaleiro(),9,24,32); s.poe(farol(),9,32,51)
    for x,y in((28,12),(5,19),(4,26),(30,26),(31,26),(26,38),(21,44)): e,_=s.v[y][x]; s.v[y][x]=(e,at0(x,y))
    s.poe(jangada(7,11),9,33,35); s.poe(jangada(9,11),9,34,44); s.poe(jangada(7,11),9,35,47)
    # barracas: troca só as peças de lona e postes (paleta 9)
    def barraca(a,X,Y):
        for j in range(3):
            for i in range(a.shape[1]//16):
                x,y=X+i,Y+j; e,at=s.cel(x,y); n=s.fatia(a[j*16:j*16+16,i*16:i*16+16],9); r=[]
                for k in range(4):
                    v=e[4+k]; velho=isinstance(v,int) and v>>12==9; r.append(n[k] if n[k]!=0 and (velho or v==0) else 0 if velho else v)
                s.v[y][x]=(e[:4]+r,at)
    VM,VDe,AZu,AMa=(7,8),(9,10),(5,6),(11,12)
    for k,(y,c1,c2) in enumerate(((41,VM,VDe),(45,AMa,VM),(49,VDe,AMa))): barraca(toldo(64,c1,8,5),2,y); barraca(toldo(48,c2,8,4),10,y)
    barraca(toldo(64,VDe,8,5),16,7); barraca(toldo(64,AMa,8,5),8,30)
    s.grava()
