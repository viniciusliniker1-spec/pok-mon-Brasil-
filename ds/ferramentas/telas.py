# telas.py: personagens brasileiros nas telas fixas (abertura do professor, cartão do treinador, mapa, créditos)
import os,sys,colorsys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nitro import *
from scipy import ndimage as nd
import personagens as pe
R=pe.R; C=R+'res/graphics/trainer_case/'
def cx(z,W,H,base=True):          # recorta e centraliza num quadro W x H
    ys,xs=np.where(z); q=z[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=q.shape; o=np.zeros((H,W),'u1'); y=H-h if base else 0; o[y:y+h,(W-w)//2:(W-w)//2+w]=q; return o
def figura(n,alt,cols=15):
    a,m=pe.fig(n); P,O=pe.reduz(a,m,alt/m.shape[0]); return pe.cores(P,O,cols)
def em_tiles(z): h,w=z.shape; return z.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8)
def abertura():
    p=R+'res/prebuilt/demo/intro/intro.narc'; N=Narc(p)
    def poe(i,z): N[i]=poe_tiles(N[i],em_tiles(z))
    def cor(i,pal): N[i]=poe_paleta(N[i],1,pal)
    for q,ip,n,alt in ((9,13,'menino',104),(14,18,'menina',108)):
        z,pal=figura(n,alt,13); f=cx(z,64,112); b=paleta(N[ip])[14:16]; cor(ip,list(pal)+list(b))
        for k in range(4):         # corridinha: sobe, desce e troca de lado
            g=f[:,::-1] if k>1 else f; o=np.zeros((128,64),'u1'); y=(8,14)[k&1]; t=np.zeros_like(g)
            for l in range(112): d=round((1 if k<2 else -1)*(2-4*l/111)); t[l]=np.roll(g[l],d)
            o[y:y+112]=t; poe(q+k,o)
        o=np.zeros((128,64),'u1'); o[8:120]=f; m=o>0; s=np.where(m,15,0).astype('u1'); s[m&~nd.binary_erosion(m)]=14; poe(42 if q==9 else 46,s)
    for i,ip,n,alt in ((19,20,'professor',122),(21,22,'brendan_rs',108)):
        z,pal=figura(n,alt); cor(ip,pal); poe(i,cx(z,64,128))
    N.salva()
def le_pal(f): L=open(C+f,newline='').read().split('\r\n'); return L
def grava_pal(p,troca):
    L=open(p,newline='').read(); nl='\r\n' if '\r\n' in L else '\n'; L=L.split(nl)
    for i,c in troca.items(): L[3+i]='%d %d %d'%tuple(c)
    open(p,'w',newline='').write(nl.join(L))
def png(p,a,pal=None,bits=8):
    i=Image.fromarray(a.astype('u1'),'P'); i.putpalette(pal if pal is not None else Image.open(p).getpalette()); i.save(p,bits=bits)
def de_tiles(T,w): n=len(T); return T.reshape(n//w,w,8,8).swapaxes(1,2).reshape(-1,w*8)
def cartao():
    T=[np.zeros((8,8),'u1')]; mps=[]; cor={}
    for n,ini in (('menino',65),('menina',81)):
        z,pal=figura(n,72); z=cx(z,40,72); z[z>0]+=ini-1; mp=np.zeros((32,32),'<u2')
        for k,t in enumerate(em_tiles(z)):
            if t.any(): mp[6+k//5,22+k%5]=len(T); T.append(t)
        mps.append(mp); cor.update({ini+j:c for j,c in enumerate(pal)})
    assert len(T)<=96,len(T); T=de_tiles(np.array(T+[T[0]]*(96-len(T))),32)
    grava_pal(C+'trainer_card_normal.pal',cor)
    for f in ('player_tiles','player_dp_tiles'):
        q=Image.open(C+f+'.png').getpalette(); q=q+[0]*(768-len(q))
        for i,c in cor.items(): q[i*3:i*3+3]=[int(v) for v in c]
        png(C+f+'.png',T,q)
    for s,mp in (('lucas',0),('dawn',1),('lucas_dp',0),('dawn_dp',1)):
        b=open(C+s+'.NSCR','rb').read(); d=mps[mp].tobytes(); open(C+s+'.NSCR','wb').write(b[:0x24]+d+b[0x24+len(d):])
    for f,c in {'ace_trainer_f':'ace_trainer_female','ace_trainer_m':'ace_trainer_male','psychic_m':'psychic_male','school_kid_m':'school_kid_male'}.items(): aparencia(f,c)
    for f in 'battle_girl beauty black_belt bug_catcher cowgirl idol lady lass rich_boy roughneck ruin_maniac socialite'.split(): aparencia(f,f)
def aparencia(f,c):
    P,O=pe.monta(pe.T[c],W=80,H=80); z,pal=pe.cores(P,O); a=np.zeros((88,80),'u1'); a[:80]=np.where(z>0,z+64,0); q=Image.open(C+f+'.png').getpalette(); v=np.array(Image.open(C+f+'.png')); b=np.where(v.any(1))[0].max()+1; d=max(0,b-80)
    if d: a=np.roll(a,d,0)
    a=a[:v.shape[0]]; q=q+[0]*(768-len(q)); q[65*3:80*3]=[int(x) for x in pal.ravel()]; png(C+f+'.png',a,q)
L_={'L':'##....|##....|##....|##....|##....|##....|##....|##....|#####.','Í':'###|...|##.|##.|##.|##.|##.|##.|##.|##.|##.','I':'##.|##.|##.|##.|##.|##.|##.|##.|##.','D':'#####.|##..##|##..##|##..##|##..##|##..##|##..##|##..##|#####.','E':'#####|##...|##...|##...|#####|##...|##...|##...|#####',
'R':'#####.|##..##|##..##|##..##|#####.|##..##|##..##|##..##|##..##','S':'.####|##...|##...|##...|.###.|...##|...##|...##|####.','N':'##...##|###..##|###..##|####.##|##.####|##.####|##..###|##..###|##...##','G':'.####.|##..##|##..##|##....|##.###|##..##|##..##|##..##|.####.',
'A':'.####.|##..##|##..##|##..##|######|##..##|##..##|##..##|##..##','T':'######|..##..|..##..|..##..|..##..|..##..|..##..|..##..|..##..','O':'.####.|##..##|##..##|##..##|##..##|##..##|##..##|##..##|.####.'}
def escrita(s,y,x0,x1,H,W):       # máscara do título, centrado entre x0 e x1
    gs=[[[c=='#' for c in l] for l in L_[c].split('|')] for c in s]; esp=1; w=sum(len(g[0])+esp for g in gs)-esp; x=x0+(x1-x0-w)//2; m=np.zeros((H,W),bool); assert w<=x1-x0,(s,w)
    for g in gs:
        g=np.array(g); h=g.shape[0]; m[y+9-h:y+9,x:x+g.shape[1]]|=g; x+=g.shape[1]+esp
    return m
def titulo(nscr,folha,s,caixa,cheio,sombra=None,limpa=None):
    b=open(C+nscr+'.NSCR','rb').read(); m=(np.frombuffer(b[0x24:],'u1') if len(b)==1060 else np.frombuffer(b[0x24:],'<u2')).astype(int).reshape(-1,32)
    p=C+folha+'.png'; a=np.array(Image.open(p)); bits=open(p,'rb').read(25)[24]; w8=a.shape[1]//8; T=em_tiles(a).copy(); z=desenha(T,m); y,x0,x1=caixa; reg=np.zeros(z.shape,bool); reg[y-3:y+11,x0:x1]=1
    tx=reg&np.isin(z,limpa); ix=nd.distance_transform_edt(tx,return_distances=False,return_indices=True); z=z[tuple(ix)]; t=escrita(s,y,x0+1,x1-1,*z.shape)
    if sombra is not None: q=np.roll(np.roll(t,1,0),1,1)|np.roll(t,1,0)|np.roll(t,1,1); z[q]=sombra
    z[t]=cheio
    for ty in range((y-3)//8,(y+10)//8+1):
        for tx_ in range(x0//8,(x1-1)//8+1):
            k=m[ty,tx_]; novo=z[ty*8:ty*8+8,tx_*8:tx_*8+8]
            if k>>10: assert not t[ty*8:ty*8+8,tx_*8:tx_*8+8].any(); continue
            if (T[k]!=novo).any(): assert (m==k).sum()==1,(nscr,k); T[k]=novo
    png(p,de_tiles(T,w8),bits=bits)
FUNDO=[(228,196,150),(150,214,160),(250,222,170),(140,184,230),(220,190,240),(206,200,190),(214,236,246),(248,232,150)]
def tampa():
    p=C+'badge_case_lid_tiles.png'; i=Image.open(p); a=np.array(i); q=i.getpalette(); q+= [0]*(768-len(q)); mold=a[88:128,80:120]; fora=(mold==3)&~nd.binary_erosion(np.ones((40,40)),iterations=6)
    L,_=nd.label(mold==3); fora=np.isin(L,list(set(L[[0,0,-1,-1],[0,-1,0,-1]])-{0}))
    for k,c in enumerate(('leader_roark','leader_gardenia','leader_maylene','leader_wake','leader_fantina','leader_byron','leader_candice','leader_volkner')):
        A,M=pe.fig(pe.T[c]); x,y0_=pe.ROSTO.get(c) or (int(np.median(np.where(M[4:16])[1])),0); A,M=A[y0_:],M[y0_:]; w=13; am=np.zeros((60,A.shape[1]+60,3)); mm=np.zeros((60,A.shape[1]+60),'f4'); h=min(50,A.shape[0]); am[4:4+h,30:30+A.shape[1]]=A[:h]; mm[4:4+h,30:30+A.shape[1]]=M[:h]
        s=(slice(2,28),slice(30+x-w,30+x+w)); P,O=pe.reduz(am[s],mm[s],40/26,.8); z,pal=pe.cores(P,O,13); b=16+k*15; o=np.where(z>0,z+b,b).astype('u1'); borda=~fora&(nd.binary_dilation(fora)|~nd.binary_erosion(np.ones((40,40),bool))); o[borda]=b+14; o[fora]=3
        y0,x0=8+k//3*40,k%3*40; a[y0:y0+40,x0:x0+40]=o; q[b*3:(b+15)*3]=[*FUNDO[k]]+[int(v) for v in pal.ravel()]+[int(v*.55) for v in FUNDO[k]]
    png(p,a,q)
BT={'S':'..######..|.########.|###....###|##......##|###.......|.#######..|..#######.|.......###|##......##|.########.|..######..','I':'|'.join(['##']*11),'M':'##........##|###......###|####....####|#####..#####|##.######.##|##..####..##|##...##...##|##........##|##........##|##........##|##........##',
'N':'##....##|###...##|###...##|####..##|##.##.##|##.##.##|##..####|##..####|##...###|##...###|##....##','Ã':'..##..##|##..##..|........|..####..|.######.|##....##|##....##|########|########|##....##|##....##','O':'..####..|.######.|###..###|##....##|##....##|##....##|##....##|##....##|###..###|.######.|..####..'}
def botoes():          # SIM e NÃO de toque
    p=R+'res/graphics/yes_no_touch_menu/yes_no_button_tiles.png'; a=np.array(Image.open(p)); q=Image.open(p).getpalette()
    def poe(x0,x1,y0,y1,txt,esp,ini):
        r=a[y0:y1,x0:x1]; c=1 if (r==1).sum()>(r==2).sum() else 2; f=r==c; l=np.where(f.sum(1)>=4)[0]; y=l.min(); assert l.max()-y==10,(x0,l); r[f]=np.bincount(r.ravel()).argmax(); x=ini
        for ch in txt:
            g=np.array([[k=='#' for k in t] for t in BT[ch].split('|')]); r[y:y+11,x:x+g.shape[1]][g]=c; x+=g.shape[1]+esp
    for k in range(4): poe(8+40*k+8,48+40*k,6,28,'SIM',3,1)
    for x in (168,200):
        for y,h in ((0,16),(16,32)): poe(x,x+32,y,h,'NÃO',2,2)
    png(p,a,q,4)
def mapa_icone():
    g=R+'res/graphics/town_map/'; pel={10:(82,49,33),11:(156,98,57),12:(205,148,98)}
    grava_pal(g+'player_male.pal',{2:(33,115,57),3:(82,180,90),1:(230,180,49),7:(255,222,90),**pel}); grava_pal(g+'cursor_player_female.pal',{4:(41,33,33),5:(74,57,49),2:(82,180,90),**pel})
    G=pe.GBA
    for d,f in (('brendan','lucas'),('may','dawn')):
        fr,pal=pe.folha(d+'/walking'); p=R+f'res/graphics/underground_map_transition/{f}.png'; Z=np.zeros((288,32),'u1')
        for k,o in enumerate((0,1,2,5,6,3,4,7,8)): Z[k*32:k*32+32]=pe.quadro(fr[o],27+32-max(np.where(x.any(1))[0].max()+1 for x in fr[:3]))
        pe.grava(p,Z,pal)
def creditos():
    g=R+'res/graphics/end_credits/'
    for f in ('lucas_bike','lucas_bike_eye_tiles','dawn_bike_tiles','dawn_bike_eye_tiles'):
        p=g+f+'.png'; i=Image.open(p); bits=open(p,'rb').read(25)[24]; q=i.getpalette(); a=np.array(i)
        for k in range(1,len(q)//3):
            r,G_,b=q[k*3:k*3+3]; h,s,v=colorsys.rgb_to_hsv(r/255,G_/255,b/255)
            if h>.93 or h<.02: 
                if s>.4: h,s=.38,s*.9                    # boné e capacete verdes
            elif .02<=h<=.11 and s>.12: h,s,v=.07,min(1,s*1.25+.22),v*.8     # pele
            elif .55<=h<=.68 and s>.35 and k!=0: h,s,v=.13,min(1,s*1.1),min(1,v*1.2) if v>.45 else v       # camisa amarela
            q[k*3:k*3+3]=[int(x*255)//8*8 for x in colorsys.hsv_to_rgb(h,s,v)]
        png(p,a,q,bits)
if __name__=='__main__':
    import subprocess      # parte sempre das telas originais, para poder rodar de novo
    subprocess.run('git checkout fe02bc64 -- res/graphics/trainer_case res/graphics/end_credits res/graphics/underground_map_transition res/graphics/yes_no_touch_menu res/graphics/town_map/player_male.pal res/graphics/town_map/cursor_player_female.pal res/prebuilt/demo/intro/intro.narc && git reset -q',shell=True,cwd=R,check=True)
    abertura(); cartao(); tampa()
    titulo('trainer_card_front','trainer_card_tiles','TREINADOR',(17,29,120),47,44,[44,46,47,45,43])
    titulo('badge_case_lid','badge_case_lid_tiles','LÍDERES',(12,24,90),4,None,[4,5])
    titulo('badge_case','badge_case_tiles','INSÍGNIAS',(22,32,114),4,None,[4,5])
    mapa_icone()
    creditos(); botoes()
