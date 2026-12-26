"""teclado.py: botões do teclado de nomes (ABC, abc, Mais, VOLTA), escritos com a própria fonte do jogo; e 'Nv' / 'PS' da fonte especial"""
import os,sys,io,json,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image; import textos as T
D=T.D
def orig(p): i=Image.open(io.BytesIO(subprocess.check_output(['git','-C',D,'show','fe02bc64:'+p]))); return i,np.array(i)
F=np.array(Image.open(D+'res/fonts/font_message.png'))
def pinta(t):
    """0 fundo, 1 letra, 2 sombra"""
    c=[]
    for x in t:
        k=T.M[x]-1; g=F[k//(F.shape[1]//16)*16:,k%(F.shape[1]//16)*16:][:16,:T.W[k]]; c.append(g)
    return np.concatenate(c,1)
def main():
    p='res/graphics/naming_screen/naming_screen_sprites'; i,a=orig(p+'.png'); t=a.reshape(-1,8,8).copy(); J=json.load(open(D+p+'_cell.json'))['cells']
    S={(0,1):(16,16),(0,2):(32,32),(2,0):(8,16),(2,1):(8,32),(2,2):(16,32),(1,2):(32,16),(0,0):(8,8)}
    def troca(cel,palavra,x0,larg,cor):
        pos={}; C=np.zeros((32,120),'u1')
        for o in J[cel]['OAM']:
            w,h=S[o['Attr0']['Shape'],o['Attr1']['Size']]; k=o['Attr2']['CharName']; X=(o['Attr1']['XCoordinate']+256)%512-256+40; Y=(o['Attr0']['YCoordinate']+128)%256-128+16
            for q in range(w*h//64): y,x=Y+q//(w//8)*8,X+q%(w//8)*8; C[y:y+8,x:x+8]=t[k+q]; pos[k+q]=(y,x)
        x0+=40; lim=max(x for _,x in pos.values())+8; ini=min(x for _,x in pos.values()) ; r=C[12:26,max(ini,x0+2+(larg>30)):min(x0+larg-2-(larg>30),lim)]; 
        letra,somb,f=cor
        g=pinta(palavra); g[g==3]=0; ys=np.where((g>0).any(1))[0]; g=g[ys.min():ys.max()+1]; g=g[:,(g>0).any(0).argmax():]
        r[:]=f; X=x0+(larg-g.shape[1]+1)//2; Y=14
        for y in range(g.shape[0]):
            for x in range(g.shape[1]):
                if g[y,x] and ini<=X+x<lim: C[Y+y,X+x]=letra if g[y,x]==1 else somb
        for k,(y,x) in pos.items(): t[k]=C[y:y+8,x:x+8]
    A,E,V,W=(7,11,6),(4,5,3),(7,12,9),(10,5,2)     # aceso, apagado, VOLTA, VOLTA apertado: letra, sombra, fundo
    for cel,w,x0,l,c in((0,'ABC',0,30,A),(2,'ABC',0,30,E),(4,'abc',0,30,A),(6,'abc',0,30,E),(8,'Mais',0,30,A),(10,'Mais',0,30,E),(19,'VOLTA',0,37,V),(20,'VOLTA',1,37,W),
                        (23,'ABC',0,30,A),(23,'ABC',32,30,E),(25,'ABC',-16,30,E),(25,'abc',16,30,A),(27,'abc',0,30,E),(27,'Mais',32,30,A),(29,'Mais',-16,30,A),(29,'Mais',16,30,E)): troca(cel,w,x0,l,c)
    o=Image.fromarray(t.reshape(a.shape)); o.putpalette(i.getpalette()); o.save(D+p+'.png')
    # Lv -> Nv
    p='res/fonts/font_special_chars.png'; i,a=orig(p)
    N=['11.112','111112','111112','112112','112112','112112','222222']
    for y,l in enumerate(N,1):
        for x,c in enumerate(l): a[y,92+x]=0 if c=='.' else int(c)
    o=Image.fromarray(a); o.putpalette(i.getpalette()); o.save(D+p,bits=4 if a.max()<16 else 8)
    # HP da equipe
    p='res/graphics/party_menu/menu_tiles.png'; i,a=orig(p); a=15-a//17
    for y,(P,s,l,f) in enumerate((('1111','1111',15,13),('1101','1110',14,12),('1111','0111',14,12),('1100','1111',15,13)),10):
        for x in range(4): a[y,4+x]=l if P[x]=='1' else f; a[y,9+x]=l if s[x]=='1' else f
        a[y,8]=f
    o=Image.fromarray(a.astype('u1')); o.putpalette([v for k in range(16) for v in [255-17*k]*3]); o.save(D+p,bits=4)
main()
def bonecos():
    """herói, heroína e Craudin que andam na tela de escolher nome"""
    import glob
    p='res/graphics/naming_screen/naming_screen_sprites'; i=Image.open(D+p+'.png'); a=np.array(i); t=a.reshape(-1,8,8).copy(); C=D+'res/graphics/field_sprites/'
    raw=open(D+p+'.pal',newline='').read(); nl='\r\n' if '\r\n' in raw else '\n'; L=raw.split(nl)
    riv=[x for x in glob.glob(C+'**/*.png',recursive=True) if os.path.basename(x) in('barry.png','rival.png')][0]
    for arq,ks,ps in((C+'player/player_m.png',(606,622,638),(4,)),(C+'player/player_f.png',(654,670,686),(5,)),(riv,(719,735,751),(7,))):
        b=Image.open(arq); f=np.array(b).reshape(-1,32,32); P=np.array(b.convert('RGB')).reshape(-1,3); cor={int(v):P[k] for v,k in zip(*np.unique(np.array(b),return_index=True))}
        assert max(cor)<16,(arq,max(cor))
        for k,q in zip(ks,(5,4,7)): t[k:k+16]=f[q].reshape(4,8,4,8).swapaxes(1,2).reshape(16,8,8)
        if ks[0]==654: t[703:719]=t[686:702]; ps=(5,6)
        for pl in ps:
            for v,c in cor.items(): L[3+pl*16+v]=' '.join(map(str,c))
    o=Image.fromarray(t.reshape(a.shape)); o.putpalette(i.getpalette()); o.save(D+p+'.png'); open(D+p+'.pal','w',newline='').write(nl.join(L))
bonecos()
