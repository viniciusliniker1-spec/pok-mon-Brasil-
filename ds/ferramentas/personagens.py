# personagens.py JOGO_GBA: elenco brasileiro no DS (retratos de batalha, costas, rosto do VS e bonecos do mapa)
import sys,os,colorsys,json,numpy as np
from PIL import Image
from scipy import ndimage as nd
AQ=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,AQ)
from recorte import corta,F
R=AQ+'../'; CL=R+'res/trainers/classes/'; GBA=(sys.argv[1] if len(sys.argv)>1 else '/home/user/pokemon-brasil').rstrip('/')+'/graphics/object_events/pics/people/'
FS=R+'res/graphics/field_sprites/'
# ---------- retratos: classe -> figura (folha.posição) e, se preciso, giro de cor (matiz de..até -> nova matiz) ----------
N={}
for k,ns in F.items():
    for j,n in enumerate(ns.split()):
        if k==4 and n!='steven': n='velho_'+n
        if k==5 and j==0: n='megafone'
        N[n]=(k,j)
for j,n in enumerate(('menino','menino_costas','menina','menina_costas')): N[n]=('jog',j)
AZ,VD,RX,RS,VM,AM,LJ=.6,.36,.78,.92,.0,.14,.07
T={ # classe: figura | figura+figura | (figura, [(h0,h1,nova)], …)
'ace_trainer_female':'cooltrainer_f','ace_trainer_male':'cooltrainer_m','ace_trainer_snow_female':('cooltrainer_f',[(.9,1.05,AZ)]),'ace_trainer_snow_male':'magma_leader_maxie',
'arcade_star':'arena_tycoon_greta','aroma_lady':'aroma_lady','artist':'palace_maven_spenser','battle_girl':'battle_girl','beauty':'beauty','belle_and_pa':'pokemon_breeder_m+magma_grunt_f',
'bird_keeper':'bird_keeper','black_belt':'black_belt','breeder_female':'pokemon_breeder_f','breeder_male':('pokemon_breeder_m',[(.5,.7,VD)]),'bug_catcher':'bug_catcher','cameraman':'interviewer/d','camper':'camper',
'castle_valet':'velho_aqua_leader_archie+salon_maiden_anabel','champion_cynthia':'champion_wallace','clown':'kindler','collector':'collector','commander_jupiter':('pike_queen_lucy',[(.2,.55,.98,1.9)]),'commander_mars':'aqua_admin_f','commander_saturn':'aqua_admin_m',
'cowgirl':'magma_grunt_f','cyclist_female':'cycling_triathlete_f','cyclist_male':'cycling_triathlete_m','double_team':'cooltrainer_m+cooltrainer_f','dp_player_female':'menina','dp_player_female_2':'menina','dp_player_male':'menino','dp_player_male_2':'menino','dp_rival':'brendan_rs',
'dragon_tamer':'dragon_tamer','elite_four_aaron':'elite_four_sidney','elite_four_bertha':'elite_four_glacia','elite_four_flint':'elite_four_drake','elite_four_lucian':'elite_four_phoebe','factory_head':'factory_head_noland','fisherman':'fisherman',
'galactic_boss':'aqua_leader_archie','galactic_grunt_female':'aqua_grunt_f','galactic_grunt_male':'aqua_grunt_m','gentleman':'gentleman','guitarist':'guitarist','hall_matron':'pike_queen_lucy','hiker':'hiker','idol':'salon_maiden_anabel','interviewers':'interviewer',
'jogger':'running_triathlete_m','lady':'lady','lass':'lass','leader_byron':'leader_norman','leader_candice':'leader_flannery','leader_fantina':'leader_tate_and_liza','leader_gardenia':'leader_winona','leader_maylene':'leader_brawly','leader_roark':'leader_roxanne','leader_volkner':'leader_wattson','leader_wake':'leader_juan',
'maid':('pokefan_f',[(.5,.7,RS)]),'ninja_boy':'ninja_boy','parasol_lady':'parasol_lady','pi':'pokemaniac','picnicker':'picnicker','player_female':'menina','player_male':'menino','poke_kid':'twins/e','pokefan_female':'pokefan_f','pokefan_male':'pokefan_m','policeman':('pokemon_ranger_m',[(.05,.2,AZ,1)]),
'psychic_female':'psychic_f','psychic_male':'psychic_m','rancher':'expert_m','ranger_female':'pokemon_ranger_f','ranger_male':'pokemon_ranger_m','reporter':'interviewer/e','rich_boy':'rich_boy','rival':'brendan_rs','roughneck':'magma_grunt_m','ruin_maniac':'ruin_maniac','sailor':'sailor',
'school_kid_female':'school_kid_f','school_kid_male':'school_kid_m','scientist':'professor','sis_and_bro':'sis_and_bro','skier_female':('running_triathlete_f',[(.3,.5,AZ)]),'skier_male':('cooltrainer_m',[(.9,1.05,AZ)]),'socialite':'expert_f','swimmer_female':'swimmer_f','swimmer_male':'swimmer_m',
'tower_tycoon':'dome_ace_tucker','trainer_buck':'magma_admin','trainer_cheryl':('pokefan_f',[(.5,.7,VD)]),'trainer_marley':'velho_aqua_admin_f','trainer_mira':'megafone','trainer_riley':'pyramid_king_brandon','tuber_female':('tuber_f',[(.45,.6,RS)]),'tuber_male':'tuber_m','twins':'twins',
'veteran':'bug_maniac','waiter':'steven','waitress':('aroma_lady',[(.25,.45,VM)]),'worker':'velho_aqua_admin_m','young_couple':'young_couple','youngster':'youngster'}
_c={}
def fig(n):
    n,_,lado=n.partition('/'); k,j=N[n]
    if k not in _c: _c[k]=corta(f'{AQ}arte_personagens/{"t%d"%k if k!="jog" else k}.png',len(F[k].split()) if k!='jog' else 4)
    a,m,b=_c[k][j]; m=m.copy()
    if lado:
        x=(b[2]+b[3])//2
        if lado=='e': m[:,x:]=0
        else: m[:,:x]=0
        L,q=nd.label(m,np.ones((3,3))); ar=nd.sum(m,L,range(1,q+1)); m=L==1+int(np.argmax(ar))
        ys,xs=np.where(m); b=(ys.min(),ys.max()+1,xs.min(),xs.max()+1)
    s=(slice(b[0],b[1]),slice(b[2],b[3])); return a[s],m[s].astype('f4')
def gira(P,op,tr):
    Q=P.copy(); topo=np.where(op.any(1))[0].min()+len(np.where(op.any(1))[0])*.17
    for y,x in zip(*np.where(op)):
        h,s,v=colorsys.rgb_to_hsv(*np.clip(P[y,x],0,255)/255)
        for h0,h1,nh,*kv in tr:
            if kv and y<topo and h0<.1: continue      # cabeça fica como está
            if kv: v=min(1,v*kv[0])
            if s>.18 and (h0<=h<=h1 or h0<=h+1<=h1): Q[y,x]=np.array(colorsys.hsv_to_rgb(nh%1,s,v))*255; break
    return Q
def reduz(a,m,f,nit=.6):
    h,w=m.shape; t=(max(1,round(w*f)),max(1,round(h*f))); q=Image.BOX if f<=1 else Image.BICUBIC
    rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(t,q)); A=rz(m); P=np.stack([rz(a[...,c]*m) for c in range(3)],-1)/np.maximum(A,.05)[...,None]; op=A>.5
    w0=nd.gaussian_filter(op*1.,.9)[...,None]; P=np.clip(P+nit*(P-nd.gaussian_filter(P*op[...,None],(.9,.9,0))/np.maximum(w0,1e-3)),0,255)
    L,q=nd.label(op,np.ones((3,3)))
    if q>1: ar=nd.sum(op,L,range(1,q+1)); op=np.isin(L,1+np.where(ar>=9)[0])
    e=op&~nd.binary_erosion(op)&(P.mean(-1)<190); P[e]*=.5; return P,op
def cores(P,op,n=15):
    X=P[op]; L=X.mean(1,keepdims=True); V=np.hstack([L,(X-L)*1.6]); C=[V[V[:,0].argmin()]]
    for _ in range(n-1): C.append(V[np.min([((V-c)**2).sum(1) for c in C],0).argmax()])
    C=np.array(C)
    for _ in range(25): l=((V[:,None]-C[None])**2).sum(2).argmin(1); C=np.array([V[l==j].mean(0) if (l==j).any() else C[j] for j in range(n)])
    pal=np.array([X[l==j].mean(0) if (l==j).any() else [0,0,0] for j in range(n)]).astype(int)//8*8; z=np.zeros(op.shape,'u1'); z[op]=l+1; return z,pal
def monta(d,W=80,H=80,mx=80):
    tr=None
    if isinstance(d,tuple): d,tr=d
    fs=[fig(n) for n in d.split('+')]; tot=sum(m.shape[1] for _,m in fs)-(6 if len(fs)>1 else 0)
    f=min(mx/max(m.shape[0] for _,m in fs),W/tot,1.0); P=np.zeros((H,W,3)); O=np.zeros((H,W),bool); x=(W-round(tot*f))//2
    for a,m in fs:
        p,op=reduz(a,m,f); h,w=op.shape; h=min(h,H); w=min(w,W-x); q=op[:h,:w]; P[H-h:,x:x+w][q]=p[:h,:w][q]; O[H-h:,x:x+w]|=q; x+=w-(6 if len(fs)>1 else 0)
    if tr: P=gira(P,O,tr)
    return P,O
def salva(p,z,pal,bits,fundo=(144,192,160),total=None):
    i=Image.fromarray(z,'P'); q=[*fundo]+[int(v) for v in pal.ravel()]; v=Image.open(p) if os.path.exists(p) else None
    old=v.getpalette() if v else []; q=q+old[len(q):(48 if bits==4 else 768)]; i.putpalette(q); i.save(p,bits=bits)
def quadros(p,z,pal,mov):      # repete a figura em todos os quadros da animação, com o balanço de cada um
    b=Image.open(p); bits=4 if b.info.get('bits')==4 or open(p,'rb').read(25)[24]==4 else 8; a=np.array(b); n=(a.shape[0]+1)//81
    for k in range(n): a[k*81:k*81+80]=mov(z,k,n)
    salva(p,a,pal,bits)
def balanca(z,k,n):
    if k==0 or n==1: return z
    y=np.zeros_like(z); s=[0,1,2,1][k%4]        # o corpo acompanha: tronco inclina até 2 px, pés firmes
    for l in range(80): d=round(s*(79-l)/79); y[l]=np.roll(z[l],-d) if d else z[l]; 
    for l in range(80):
        d=round(s*(79-l)/79)
        if d: y[l,-d:]=0
    return y
def retrato(c,d):
    if not os.path.exists(CL+c+'/front.png'): return
    P,O=monta(d); z,pal=cores(P,O); quadros(CL+c+'/front.png',z,pal,balanca)
    s=np.zeros((80,160),'u1'); s[:,:80]=z; s[:,80:]=balanca(z,1,2); salva(CL+c+'/front_scan.png',s,pal,4)
    if os.path.exists(CL+c+'/mugshot.png'): rosto(c,d,pal)
    return z,pal
def rosto(c,d,pal):             # VS: cabeça e ombros da arte grande, no dobro do tamanho
    tr=None
    if isinstance(d,tuple): d,tr=d
    a,m=fig(d.split('+')[0]); h,w=m.shape; cols=np.where(m[:16].any(0))[0]; cab=ROSTO.get(c); x=cab[0] if cab else int(np.median(np.where(m[4:16])[1])); y0=cab[1] if cab else 0
    A=np.zeros((h+40,w+80,3)); M=np.zeros((h+40,w+80),'f4'); A[:h,40:40+w]=a; M[:h,40:40+w]=m; s=(slice(y0,y0+31),slice(40+x-24,40+x+24))
    P,O=reduz(A[s],M[s],2.0,.9); PP=np.zeros((64,96,3)); OO=np.zeros((64,96),bool); PP[2:]=P[:62]; OO[2:]=O[:62]
    if tr: PP=gira(PP,OO,tr)
    z=np.zeros(OO.shape,'u1'); X=PP[OO]; z[OO]=1+((X[:,None]-pal[None])**2@np.array([.3,.5,.2])).argmin(1)      # o jogo pinta o rosto com as cores do corpo
    salva(CL+c+'/mugshot.png',z,pal,8)
ROSTO={'leader_maylene':(18,7)}
def pele(P): 
    r,g,b=P[...,0],P[...,1],P[...,2]; return (r>g*1.12)&(g>b*1.05)&(r>85)&(r-b>30)&(r<250)
NUCA={'brendan_rs':(206,172,112),'magma_admin':(70,42,30),'pokefan_f':(84,54,40),'velho_aqua_admin_f':(44,40,56),'megafone':(54,50,72),'pyramid_king_brandon':(104,68,44)}
def costas(d,p,mov=None,pronta=False,fundo=(144,192,160)):
    if isinstance(d,tuple): dn,tr=d
    else: dn,tr=d,None
    a,m=fig(dn); P,O=reduz(a,m,1.28); P,O=P[:60],O[:60]
    if tr: P=gira(P,O,tr)
    if not pronta:        # de costas: espelha e cobre o rosto com a cor do cabelo/chapéu
        P,O=P[:,::-1].copy(),O[:,::-1].copy(); q=int(19*1.28); zc=np.zeros_like(O); zc[:q]=O[:q]; sk=zc&pele(P); cab=zc&~sk&(P.mean(-1)>24)
        ys,xs=np.where(sk)
        if len(ys):
            y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); cx,cy=(x0+x1)/2,(y0+y1)/2; yy,xx=np.mgrid[:O.shape[0],:O.shape[1]]
            miolo=zc&(((xx-cx)/((x1-x0)/2+1.5))**2+((yy-cy)/((y1-y0)/2+1.5))**2<=1); base=np.array(NUCA[dn],float)
            tom=1.15-.35*((yy-y0)/max(1,y1-y0))-.12*np.abs(xx-cx)/max(1,(x1-x0)/2); P[miolo]=np.clip(base[None]*tom[miolo][:,None],0,255); e=O&~nd.binary_erosion(O); P[e]*=.8
    z,pal=cores(P,O); h,w=z.shape; Z=np.zeros((80,80),'u1'); w=min(w,80); Z[80-h:,(80-w)//2:(80-w)//2+w]=z[:,:w]
    quadros(p,Z,pal,mov or arremessa); return Z,pal
def arremessa(z,k,n):       # gesto de jogar a bola: recua, avança e volta
    d=[0,2,4,2,-3,-5,-3,-1][min(7,round(k*7/max(1,n-1)))]; y=np.zeros_like(z)
    for l in range(80):
        s=round(d*(1-(l-14)/90)); q=np.roll(z[l],s)
        if s>0: q[:s]=0
        elif s<0: q[s:]=0
        y[l]=q
    return y
# ---------- bonecos do mapa ----------
gl='gym_leaders/';e4='elite_four/';fb='frontier_brains/';ta='team_aqua/';tm='team_magma/'
B={'aaron':e4+'sidney','ace_trainer_f':'woman_1','ace_trainer_m':'man_3','ace_trainer_snow_f':('woman_4',[(.85,1.05,AZ)]),'ace_trainer_snow_m':tm+'maxie','argenta':fb+'lucy','artist':fb+'spenser','barry':'craudin','battle_girl':('lass',[(.85,1.08,AZ)]),'beauty':'beauty','bertha':e4+'glacia','black_belt':'black_belt','buck':'ticao','bug_catcher':'bug_catcher','byron':gl+'norman','caitlin':fb+'anabel','cameraman':'cameraman','camper':'camper','candice':gl+'flannery','cashier_f':'union_room_attendant','cashier_m':'mart_employee','charon':'scientist_2','cheryl':'girl_3','clown':'running_triathlete_f','collector':'maniac','cowgirl':tm+'magma_member_f','crasher_wake':gl+'juan','cyclist_f':'cycling_triathlete_f','cyclist_m':'cycling_triathlete_m','cynthia':'wallace','cyrus':ta+'archie','dahlia':fb+'greta','darach':'steven','expert_f':'expert_f','expert_m':'expert_m','fantina':gl+'tate+'+gl+'liza','fisherman':'fisherman','flint':e4+'drake','frontier_booth_attendant':'contest_judge','frontier_multi_attendant':'link_receptionist','frontier_single_attendant':'union_room_attendant','game_director':'scott','gardenia':gl+'winona','gentleman':'gentleman','grunt_f':ta+'aqua_member_f','grunt_m':ta+'aqua_member_m','guitarist':'man_2','gym_guide':'gym_guy','hiker':'hiker','idol':'girl_2','jasmine':'woman_4','jogger':'running_triathlete_m','jupiter':(fb+'lucy',[(0,1,.97)],.55),'kid_with_nds':'boy_1','lady':('picnicker',[(0,.1,.13)]),'lass':'lass','looker':e4+'sidney','lucian':e4+'phoebe','maid':'mom','marley':'reporter_f','mars':'lucrecia','maylene':gl+'brawly','middle_aged_man':'man_1','middle_aged_woman':'woman_3','mira':'twin','mom':'mom','mystery_gift_deliveryman':'mart_employee','ninja_boy':'ninja_boy','old_man':'old_man_2','old_woman':'old_woman','palmer':fb+'tucker','parasol_lady':('girl_1',[(0,.1,VD)]),'picnicker':'picnicker','pokefan_f':'pokefan_f','pokefan_m':'pokefan_m','pokemon_breeder_f':'woman_2','pokemon_breeder_m':'fat_man','policeman':'policeman','prof_oak':'mauville_old_man_1','prof_rowan':'prof_birch','psychic':'psychic_m','rancher':'man_2','receptionist':'link_receptionist','reporter':'reporter_f','rich_boy':'rich_boy','riley':fb+'brandon','roark':gl+'roxanne','roughneck':tm+'magma_member_m','ruin_maniac':gl+'roxanne','sailor':'sailor','saturn':'el_tanque','school_kid_f':'girl_1','school_kid_m':'school_kid_m','scientist_f':'woman_5','scientist_m':'scientist_1','skier_f':('running_triathlete_f',[(.0,.2,AZ)]),'skier_m':'boy_3','snowpoint_npc_f':'woman_5','snowpoint_npc_m':tm+'maxie','socialite':'mauville_old_man_2','swimmer_f':'swimmer_f','swimmer_m':'swimmer_m','teala':'teala','thorton':fb+'noland','tuber_f':'tuber_f','tuber_m':'tuber_m','twin':'twin','volkner':gl+'wattson','waiter':'man_4','waitress':'woman_2','wifi_plaza_attentant_f':'link_receptionist','wifi_plaza_attentant_m':'reporter_m','worker':'devon_employee','youngster':'youngster'}
OM=[1,5,1,6,0,3,0,4,2,7,2,8,'2','7','2','8']      # norte, sul, oeste, leste (espelhado)
def folha(n,larg=None):
    q=[]; pals=None
    i=Image.open(GBA+n+'.png'); a=np.array(i); pal=np.array(i.getpalette()[:48]+[0]*48)[:48].reshape(16,3); w=larg or (32 if a.shape[1]>=288 else 16)
    return [a[:,x:x+w] for x in range(0,a.shape[1],w)],pal
def quadro(fr,base):         # encaixa no 32x32 do DS, com os pés na mesma linha do original
    z=np.zeros((32,32),'u1'); h,w=fr.shape; hh=min(h,32); f=fr[h-hh:]; vaz=0; y=min(32,base)-hh; x=(32-w)//2
    if y<0: f=f[-y:]; y=0
    z[y:y+f.shape[0],x:x+w]=f; return z
def tinta(pal,tr,forca=None):
    P=pal.astype(float).copy()
    for j in range(1,16):
        h,s,v=colorsys.rgb_to_hsv(*P[j]/255)
        for h0,h1,nh in tr:
            if forca:
                if .06<=v<=.6 and s<.5: P[j]=np.array(colorsys.hsv_to_rgb(nh,.8,min(1,v*1.25)))*255; break
            elif s>.45 and (h0<=h<=h1 or h0<=h+1<=h1) and not (.03<=h<=.1 and s<.62): P[j]=np.array(colorsys.hsv_to_rgb(nh%1,s,v))*255; break
    return P.astype(int)
def pes(p):
    a=np.array(Image.open(p)); return lambda k:(np.where(a[k*32:k*32+32].any(1))[0].max()+1 if a[k*32:k*32+32].any() else 32)
def grava(p,Z,pal): i=Image.fromarray(Z.astype('u1'),'P'); pal=pal.copy(); pal[0]=(120,184,152); i.putpalette([int(v) for v in pal.ravel()]); i.save(p,bits=4)
def une(ns):
    A,pa=folha(ns[0]); B2,pb=folha(ns[1]); cores_=[tuple(c) for c in pa[1:]]; mapa={0:0}
    usados=sorted({int(v) for f in A for v in np.unique(f)}-{0}); pal=[(0,0,0)]+[tuple(pa[j]) for j in usados]; ma={0:0,**{j:k+1 for k,j in enumerate(usados)}}
    for j in sorted({int(v) for f in B2 for v in np.unique(f)}-{0}):
        c=np.array(pb[j]); d=[abs(c-np.array(q)).sum() for q in pal[1:]]; k=int(np.argmin(d))
        if d[k]>24 and len(pal)<16: pal.append(tuple(pb[j])); k=len(pal)-2
        mapa[j]=k+1
    r=[np.concatenate([np.vectorize(ma.get)(a),np.vectorize(mapa.get)(b)],1) for a,b in zip(A,B2)]; pal+= [(0,0,0)]*(16-len(pal)); return r,np.array(pal)
def boneco(p,d,om=OM):
    tr=fo=None
    if isinstance(d,tuple): d,tr,*fo=d
    fr,pal=une(d.split('+')) if '+' in d else folha(d)
    if tr: pal=tinta(pal,tr,fo)
    b=pes(p); vz=32 if fr[0].shape[0]>=32 else 16; base=min(32,b(4)+ (0)); fim=max(np.where(f.any(1))[0].max()+1 for f in fr[:3]); Z=np.zeros((32*len(om),32),'u1')
    for k,o in enumerate(om):
        f=fr[int(o)%len(fr)]; f=f[:,::-1] if isinstance(o,str) else f; Z[k*32:k*32+32]=quadro(f,base+vz-fim)
    grava(p,Z,pal)
J={'player_m':('brendan',0),'player_f':('may',0)}
def jogador(pre,pasta):
    P=lambda s:FS+'player/'+pre+s+'.png'; w,pw=folha(pasta+'/walking'); r,pr=folha(pasta+'/running')
    def poe(p,it):          # it: lista de (quadros, índice)
        fim=max(np.where(f.any(1))[0].max()+1 for f in it[0][0][:3]); Z=np.zeros((32*len(it),32),'u1')
        for k,(fr,o) in enumerate(it): f=fr[int(o)]; f=f[:,::-1] if isinstance(o,str) else f; Z[k*32:k*32+32]=quadro(f,27+32-fim)
        grava(p,Z,pw)
    poe(P(''),[(w,o) for o in OM]+[(r,o) for o in OM])
    ab,_=folha(pasta+'/acro_bike'); mb,_=folha(pasta+'/mach_bike'); poe(P('_bike'),[(mb,o) for o in OM]+[(mb,2),(ab,17),(mb,'2'),(ab,'17'),(mb,1),(mb,0),(mb,2),(mb,'2')])
    fm,_=folha(pasta+'/field_move',32); wt,_=folha(pasta+'/watering',32); sf,_=folha(pasta+'/surfing',32); fi,_=folha(pasta+'/fishing',32)
    N1,S1,O1=(w,1),(w,0),(w,2); poe(P('_pokecenter_heal'),[O1,(w,7)]+[N1]*7+[O1,(w,7),N1]); poe(P('_poketch'),[N1]*3+[S1,(fm,1),(fm,2)]+[O1]*3+[(w,'2')]*3); poe(P('_save'),[S1,(fm,1)])
    poe(P('_sprayduck'),[(wt,4),(wt,5)]*3+[(wt,4)]); poe(P('_surf'),[(sf,2),(sf,0),(sf,4),(sf,'4')]); poe(P('_vs_seeker'),[S1,(fm,1),(fm,2)]+[(fm,3),(fm,4)]*5); poe(P('_holding_pokeball'),[S1,(fm,2),(fm,3),(fm,4)])
    poe(P('_fishing'),[(fi,o) for o in (4,5,6,7,8,9,10,11,0,1,2,3,'0','1','2','3')])
def main():
    for c,d in T.items(): retrato(c,d)
    for c,d in (('rival','brendan_rs'),('dp_rival','brendan_rs'),('trainer_buck',T['trainer_buck']),('trainer_cheryl',T['trainer_cheryl']),('trainer_marley',T['trainer_marley']),('trainer_mira',T['trainer_mira']),('trainer_riley',T['trainer_riley'])): costas(d,CL+c+'/back.png'); escaneia(c)
    for c,n in (('player_male','menino_costas'),('player_female','menina_costas'),('dp_player_male','menino_costas'),('dp_player_female','menina_costas')): costas(n,CL+c+'/back.png',pronta=True); escaneia(c)
    q=R+'res/graphics/battle/trainer_backs/'
    for a,n in (('barry_dp','brendan_rs'),('buck',T['trainer_buck']),('cheryl',T['trainer_cheryl']),('marley',T['trainer_marley']),('mira',T['trainer_mira']),('riley',T['trainer_riley'])): costas(n,q+a+'.png')
    costas('menino_costas',q+'lucas_dp.png',pronta=True); costas('menina_costas',q+'dawn_dp.png',pronta=True)
    for n,d in B.items(): boneco(FS+'npc/'+n+'.png',d)
    nu,pn=folha('nurse'); boneco(FS+'npc/pokecenter_nurse.png','nurse',[1,1,1,1,0,0,0,0,2,2,2,2,'2','2','2','2',3])
    for k in (3,4):          # tropa parada, de costas
        f,p=folha(ta+'aqua_member_m'); g,_=folha(ta+'aqua_member_f'); q=FS+f'npc/grunts_group_of_{k}.png'; Z=np.zeros(np.array(Image.open(q)).shape,'u1')
        for x in ((0,16,46) if k==3 else (0,16,46,62)): Z[-1-27:-1,x:x+16]=f[1][-27:]
        grava(q,Z,p)
    jogador('player_m','brendan'); jogador('player_f','may')
def escaneia(c):
    b=Image.open(CL+c+'/back.png'); a=np.array(b); n=(a.shape[0]+1)//81; s=np.zeros((80,160),'u1'); s[:,:80]=a[:80]; k=min(n-1,1); s[:,80:]=a[k*81:k*81+80]; salva(CL+c+'/back_scan.png',s,np.array(b.getpalette()[3:48]).reshape(15,3),4)
if __name__=='__main__': main()
