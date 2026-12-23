# kit.py: peças de construção das nove últimas cidades. Índices de cor fixos; cada cidade troca só a paleta.
# 1 branco 2 parede 3 parede sombra 4 contorno 5/6/7 telhado claro/médio/escuro 8/9 cor A 10/11 cor B 12/13 vidro 14/15 madeira
from cid import *
def P(s): return ['182952']+s.split()
def elip(a,cx,cy,rx,ry,c,f=lambda x,y:True):
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1 and f(x,y): a[y,x]=c
def linha(a,x0,y0,x1,y1,c,e=1):
    n=int(max(abs(x1-x0),abs(y1-y0)))+1
    for k in range(n+1): x=round(x0+(x1-x0)*k/n); y=round(y0+(y1-y0)*k/n); ret(a,x,y,x+e-1,y+e-1,c)
def contorna(a,c=4):
    """contorno escuro de 1 px em volta do desenho"""
    m=a>0; v=np.zeros_like(m); v[1:]|=m[:-1]; v[:-1]|=m[1:]; v[:,1:]|=m[:,:-1]; v[:,:-1]|=m[:,1:]; a[v&~m]=c; return a
def cobre(a,x0,y0,x1,y1,tipo,ins=6):
    """telhado"""
    R=np.random.RandomState(x1*7+y1)
    for y in range(y0,y1+1):
        k=int(ins*(1-(y-y0)/max(1,y1-y0))); 
        for x in range(x0+k,x1-k+1):
            if tipo=='colonial': c=(5,6,6,7)[x%4]; c=7 if (y-y0)%5==4 else c
            elif tipo=='zinco': c=(5,6,6,7,6,6)[x%6]; c=7 if (y-y0)%12==11 else c
            elif tipo=='palha':
                f=(y-y0)%8; c=6; c=5 if (x*7+(y//8)*5)%5==0 else c; c=7 if (x*5+(y-y0)//8*3)%7==0 else c; c=7 if f==7 and (x+y)%3 else c; c=5 if f==0 and x%3 else c
            elif tipo=='escama': f=(y-y0)%6; u=(x+(4 if (y-y0)//6%2 else 0))%8; c=7 if f==5 or(f==4 and u in(0,7)) or (f<3 and u==0) else 5 if f==0 else 6
            else: c=6
            a[y,x]=c
        a[y,x0+k]=a[y,x1-k]=4
    ret(a,x0+ins,y0,x1-ins,y0,4); ret(a,x0+ins+1,y0+1,x1-ins-1,y0+2,5)
    if tipo=='palha':
        for x in range(x0,x1+1): h=R.randint(0,4); ret(a,x,y1,x,y1+h,7 if x%3==0 else 6); a[min(a.shape[0]-1,y1+h+1),x]=4
    else: ret(a,x0,y1-1,x1,y1-1,7); ret(a,x0,y1,x1,y1,4)
def parede(a,x0,y0,x1,y1,tipo):
    ret(a,x0,y0,x1,y1,2); R=np.random.RandomState(3)
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            j,i=y-y0,x-x0; c=2
            if tipo=='tabua': c=3 if j%5==4 else 1 if j%5==0 else 2; c=3 if j%5<4 and (i+j//5*11)%23==0 else c
            elif tipo=='tabuav': c=3 if i%6==5 else 1 if i%6==0 else 2
            elif tipo=='azulejo': u,v=i%8,j%8; d=abs(u-3.5)+abs(v-3.5); c=8 if d<1.6 else 9 if d>5.5 else 1 if d<3 else 2; c=3 if u==7 or v==7 else c
            elif tipo=='taipa': c=3 if (i*13+j*7)%29==0 or (i*5+j*11)%37==0 else 2
            elif tipo=='pedra': c=3 if (j%6==5 or (i+(5 if j//6%2 else 0))%10==9) else 1 if j%6==0 else 2
            a[y,x]=c
    if tipo not in('azulejo',): ret(a,x1-3,y0,x1,y1,3)
    ret(a,x0,y0,x1,y0+2,3)
    if tipo=='enxaimel':
        for x in(x0+1,x1-2): ret(a,x,y0,x+1,y1,15)
        ret(a,x0,(y0+y1)//2,x1,(y0+y1)//2+1,15); ret(a,x0,y0,x1,y0+1,15); ret(a,x0,y1-1,x1,y1,15)
    borda(a,x0-1,y0-1,x1+1,y1+1 if y1+1<a.shape[0] else y1,4)
def jan(a,x,y,w=13,h=13,A=8,B=9,flor=False,arco=False):
    ret(a,x,y,x+w-1,y+h-1,4); ret(a,x+1,y+1,x+w-2,y+h-2,12); ret(a,x+3,y+h//2,x+w-4,y+h-2,13); m=x+w//2; ret(a,m,y+1,m,y+h-2,1); ret(a,x+1,y+h//2,x+w-2,y+h//2,1)
    for q in(x+1,x+w-3): ret(a,q,y+1,q+1,y+h-2,A); a[y+2:y+h-2:3,q:q+2]=B
    ret(a,x-1,y+h,x+w,y+h,1); ret(a,x-1,y+h+1,x+w,y+h+1,4)
    if arco: ret(a,x+1,y-1,x+w-2,y-1,1); ret(a,x+2,y-2,x+w-3,y-2,4)
    if flor:
        for q in range(x-1,x+w+1): a[y+h,q]=(10,8,10,1)[q%4]; a[y+h+1,q]=11 if q%2 else 10
def por(a,pc,y1,h=22,A=8,B=9,vidro=False):
    x=pc*16+2; y0=y1-h+1; ret(a,x-1,y0-1,x+12,y1,1); borda(a,x-2,y0-2,x+13,y1,4); ret(a,x,y0,x+11,y1,A); ret(a,x,y0,x+11,y0,4)
    if vidro: ret(a,x+2,y0+3,x+9,y0+10,12); borda(a,x+1,y0+2,x+10,y0+11,B); a[y0+4:y0+7,x+3]=1
    else: borda(a,x+2,y0+3,x+9,y0+9,B)
    borda(a,x+2,y0+12,x+9,y1-2,B); ret(a,x+9,y0+13,x+10,y0+14,14)
def casa(w,h,pc,te,telha,par,ins=6,A=8,B=9,flor=False,arco=False,base=None,beiral=1,jw=13,vidro=False,topo=4):
    """te: altura em px onde o telhado termina"""
    W,H=w*16,h*16; a=nova(W,H); parede(a,4,te,W-5,H-2,par)
    if base: ret(a,4,H-7,W-5,H-2,base); ret(a,4,H-8,W-5,H-8,4)
    cobre(a,0,topo,W-1,te-1,telha,ins); ret(a,4,te,W-5,te+1,3); por(a,pc,H-2,min(23,H-te-4),A,B,vidro)
    jy=te+6; dx=pc*16+8
    for lo,hi in((8,dx-11),(dx+11,W-9)):
        n=(hi-lo+4)//(jw+4)
        for k in range(n): c=lo+(hi-lo)*(2*k+1)//(2*n); jan(a,c-jw//2,jy,jw,12,A,B,flor,arco)
    ret(a,3,H-1,W-4,H-1,4); return a
def placa(a,x,y,w,t=None,c=14):
    ret(a,x,y,x+w-1,y+8,c); borda(a,x-1,y-1,x+w,y+9,4)
    if t: texto(a,x+2,y+1,t,4)
from faisca import texto
def folhas(a,cx,cy,dirs,L,cs=(10,11),q=.05):
    for k,ang in enumerate(dirs):
        t=math.radians(ang)
        for s in range(L*4):
            u=s/4; x=cx+u*math.cos(t); y=cy+u*math.sin(t)+u*u*q; e=max(1,2.4-abs(u-L*.4)*.3)
            for d in range(int(e)+1):
                X,Y=int(x),int(y+d)
                if 0<=Y<a.shape[0] and 0<=X<a.shape[1]: a[Y,X]=cs[0] if d==0 else cs[1]
def palmeira(tronco=(14,15),L=13,dirs=(200,235,270,305,340,170,10,140,40)):
    a=nova(32,48); ret(a,15,16,17,46,tronco[0]); ret(a,17,16,17,46,tronco[1])
    for y in range(18,46,4): ret(a,15,y,17,y,tronco[1])
    ret(a,13,46,19,46,tronco[1]); folhas(a,16,14,dirs,L); return contorna(a)
def acaizeiro():
    a=nova(32,48)
    for x,y0,d in((9,20,-1),(16,11,0),(22,17,1)):
        linha(a,16+d*3,46,x,y0,14,2); linha(a,17+d*3,46,x+1,y0,15); folhas(a,x,y0-2,(200,240,300,340,170,10),9,q=.07); ret(a,x-1,y0+3,x+2,y0+6,9)
    return contorna(a)
def araucaria():
    """pinheiro-do-paraná: tronco reto e copa em taça"""
    a=nova(32,48); ret(a,14,16,17,45,14); ret(a,17,16,17,45,15); ret(a,12,45,19,45,15)
    for y in range(20,44,5): ret(a,14,y,16,y,15)
    for y,r in((23,7),(17,11),(10,13)):
        for x in range(-r,r+1):
            yy=y-int((abs(x)/r)**2*5); ret(a,16+x,yy,16+x,yy+2,11); a[yy,16+x]=10
        for x in(-r,-r//2,r//2,r): yy=y-int((abs(x)/r)**2*5)-2; elip(a,16+x*.95,yy,2.6,2.2,10); a[yy+2,int(16+x*.95)]=11
    elip(a,16,6,6,3,10); elip(a,16,8,6,1.6,11); elip(a,16,5,3,1.2,8); return contorna(a)
def tuiuiu():
    """tuiuiú, a ave-símbolo do Pantanal: corpo branco, pescoço preto e papo vermelho"""
    a=nova(32,32); elip(a,13,17,8,5,1); elip(a,8,19,5,3,3); linha(a,17,16,20,9,1,3); ret(a,19,9,22,11,6); ret(a,19,4,22,8,4); a[5,21]=1; linha(a,22,6,27,11,4,2)
    ret(a,11,22,11,30,4); ret(a,16,22,16,30,4); ret(a,10,30,13,30,4); ret(a,15,30,18,30,4); ret(a,8,14,15,14,1); return contorna(a)
def cupim():
    a=nova(16,32)
    for y in range(5,31): r=2+(y-5)*.2+math.sin(y*.9)*.7; ret(a,int(8-r),y,int(8+r),y,2); a[y,int(8+r)-1]=3; a[y,int(8+r)]=3; a[y,int(8-r)]=1
    for x,y in((6,12),(9,18),(6,24),(11,27)): ret(a,x,y,x+1,y+1,3)
    return contorna(a)
def disco():
    """disco voador para o telhado da casa do astrônomo"""
    a=nova(48,20); elip(a,24,9,10,8,12,lambda x,y:y<11); ret(a,18,5,20,7,1); elip(a,24,12,22,5,3); elip(a,24,11,22,3.6,2); ret(a,10,10,38,10,1)
    for k,x in enumerate(range(7,43,6)): ret(a,x,12,x+1,13,(8,10,14)[k%3])
    return contorna(a)
def guardasol(A=8,B=1):
    a=nova(32,32); ret(a,15,12,16,30,14)
    for y in range(3,14):
        r=int(14*math.sqrt(1-((14-y)/12)**2)) if y>2 else 0
        for x in range(-r,r+1): a[y,16+x]=(A,B)[int((x+16)//5)%2]
    ret(a,20,24,30,26,10); ret(a,20,27,21,30,15); ret(a,29,27,30,30,15); linha(a,22,23,19,17,10,2); return contorna(a)
def cristo():
    a=nova(64,80); ret(a,20,64,43,78,3); ret(a,22,58,41,64,2); ret(a,20,64,43,65,1); ret(a,38,58,43,78,3)
    for y in range(20,59): r=6+(y-20)//14; ret(a,32-r,y,31+r,y,2); ret(a,29+r,y,31+r,y,3); a[y,32-r]=1
    ret(a,3,20,60,25,2); ret(a,3,20,60,20,1); ret(a,6,26,57,28,3); ret(a,12,28,52,31,3); ret(a,1,20,4,24,1); ret(a,59,20,62,24,1)
    for x in(28,31,34): linha(a,x,32,x-1+(x-31)//3,57,3)
    elip(a,31.5,13,5,6,2); ret(a,34,9,36,17,3); ret(a,29,12,30,12,4); ret(a,33,12,34,12,4); ret(a,30,17,33,19,3); ret(a,27,8,36,9,3); return contorna(a)
def folhao(ps,arq,cols=5,z=3):
    h=max(a.shape[0] for a,_ in ps); w=max(a.shape[1] for a,_ in ps); r=-(-len(ps)//cols); W=Image.new('RGB',(cols*(w+6)*z,r*(h+6)*z),(120,180,96))
    for k,(a,p) in enumerate(ps):
        q=np.array([hx(c) for c in p],np.uint8)[a]; q[a==0]=(148,206,106); W.paste(Image.fromarray(q).resize((a.shape[1]*z,a.shape[0]*z),0),(k%cols*(w+6)*z,k//cols*(h+6)*z))
    W.save(arq)
PAL={
 'brejo':P('ffffff eeb48b c57b52 292031 e68b62 c55a39 83312 5ab4cd 296a83 73bd4a 296a31 bde6f6 6aa4cd d5ac73 7b5231'.replace('83312 ','833129 ')),
 'cinzal':P('ffffff e6b48b b47b5a 292031 d59462 a4623a 6a3929 5a94c5 294a83 ffd55a 4a8b41 bdeeff 73b4d5 c59462 734a31'),
 'quentes':P('ffffff f6e6c5 cdac83 292031 ee9c62 cd6a39 943929 4a9c94 21625a ff8ba4 bd3952 bde6f6 6aa4cd d5a462 7b4a29'),
 'seringal':P('ffffff cd8b52 945a31 292029 dec57b b4934a 73562 d54a31 8b2929 7bc54a 296a31 5a4a6a 312941 e6c58b 6a4229'.replace('73562 ','735a29 ')),
 'baia':P('ffffff f6ee9c d5b45a 292031 ee8b5a cd523a 8b3131 5ab4e6 2962a4 ff94ac c5416a c5eeff 7bb4de e6b473 7b4a31'),
 'baia2':P('ffffff dee6e6 a4b4bd 292031 f68b52 d5523a 943131 ffd54a cd8b20 6abd5a 297339 bde6ff 6a9cd5 cd9c6a 6a4a39'),
 'lanca':P('ffffff e6eef6 9cacc5 292031 e68b62 c55a39 8b3929 4a8bd5 204a9c ffd55a d58b20 bde6ff 73a4d5 d5a46a 734a31'),
 'gaucha':P('ffffff fff6de d5c59c 292031 d5735a a44a41 6a2939 4aa45a 20623a 62ac52 205a39 bde6f6 6a9ccd b47b52 5a3129'),
 'palafita':P('ffffff 73cdbd 398b8b 292031 bdc5cd 8b9ca4 526273 ffb452 cd6a29 7bcd52 297339 bde6f6 6a9ccd d5a46a 7b5231'),
 'planalto':P('ffffff e6eef6 a4b4cd 292041 c5d5e6 8ba4c5 526a94 ffd54a d58b20 7bc552 297341 a4def6 4a8bc5 d5bd94 8b7352'),
}
if __name__=='__main__':
    q=PAL; ps=[(casa(4,4,1,36,'colonial','tabua'),q['brejo']),(casa(5,4,2,36,'colonial','tabua',flor=True),q['brejo']),(tuiuiu(),q['brejo']),(casa(4,4,1,35,'colonial','taipa',base=8),q['cinzal']),(cupim(),q['cinzal']),(disco(),q['cinzal']),
     (casa(4,4,1,34,'colonial','lisa',base=8,arco=True),q['quentes']),(guardasol(),q['quentes']),(casa(4,4,1,34,'colonial','lisa',base=8,arco=True,flor=True),q['baia']),(cristo(),q['baia2']),(casa(4,4,1,34,'colonial','azulejo',arco=True),q['lanca']),(araucaria(),q['gaucha']),(casa(3,4,1,34,'escama','enxaimel',ins=14,flor=True,jw=11),q['gaucha']),(casa(3,4,1,34,'zinco','tabuav',ins=3,jw=11),q['palafita']),(acaizeiro(),q['palafita']),(palmeira(),q['baia2'])]
    folhao(ps,'v/kit.png')
