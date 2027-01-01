# exporta_g.py [nomes]: gente -> esqueleto simples (quadril, tronco, cabeça, pernas, braços soltos) + app/public/g/<nome>.bin/.webp + app/src/gentes.json
import sys,os,json,struct,numpy as np; from PIL import Image; from scipy.sparse import coo_matrix
S='/tmp/claude-0/s/032453793863/scratchpad/'; P=S+'tri/pes/'; sys.path.insert(0,P); from pinta import rot; from mapa import R as MAPA
OUT=S+'app3d/app/public/g/'; os.makedirs(OUT,exist_ok=True); su=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
MAO={'menino':(.32,.72,.1,.235),'menina':(.3,.72,.1,.275),'twin1':(.3,.7,.1,.3),'reporter':(.25,.6,.08,.2),'cameraman':(.45,.8,.04,.17),'vovo_m':(.35,.75,.07,.2),'vovo_f':(.2,.62,.1,.26),'irma':(.35,.72,.06,.19),'irmao':(.2,.6,.06,.28),'professora':(.48,.85,.06,.2)}   # x0 x1 y0 y1 do rosto
SAIA=set('leader_roxanne elite_four_phoebe beauty picnicker lass school_kid_f pokemon_breeder_f lady twin1 aroma_lady expert_f pike_queen_lucy salon_maiden_anabel velho_aqua_admin_f vovo_f professora leader_winona leader_tate_and_liza dome_ace_tucker champion_wallace arena_tycoon_greta cycling_triathlete_m cycling_triathlete_f'.split())
CABO=set('leader_brawly vovo_m gentleman hiker dragon_tamer bug_maniac fisherman brendan_rs pokemon_ranger_f leader_wattson'.split())
KID=set('menino menina brendan_rs bug_catcher camper collector lass leader_tate_and_liza ninja_boy picnicker school_kid_f school_kid_m tuber_f tuber_m twin1 irmao youngster battle_girl salon_maiden_anabel'.split())
AJ=json.load(open(P+'ajustes.json')) if os.path.exists(P+'ajustes.json') else {}
RO={}
def rostos():
    for l in open(P+'rostos.txt'):
        p,n,*v,h=l.split(); v=[int(z) for z in v]; f=P+f'arte/{n}_f.png'; f=f if os.path.exists(f) else P+f'arte_sobra/{n}_f.png'; W,H=Image.open(f).size; hh=int(H*.42); k=min(238/W,255/hh); x=v[0]//245*245+2; y=v[2]//275*275+14; RO.setdefault(n,[]).append(((v[0]-x)/(k*W),(v[1]-x)/(k*W),(v[2]-y)/(k*H),(v[3]-y)/(k*H)))
    for n,v in MAO.items(): RO[n]=[v]
def um(n):
    z=np.load(P+f'pronto/{n}.npz',allow_pickle=True); aj=AJ.get(n,{}); g=np.radians(aj.get('giro',0)); Rg=np.array([[np.cos(g),0,np.sin(g)],[0,1,0],[-np.sin(g),0,np.cos(g)]]); sv,sf,vm=z['sv'],z['sf'],z['vm']; nn=len(sv)
    # rosto da arte -> lugar na malha (a câmera da frente diz onde)
    Rc=rot(*z['cf']); q=sv@Rc.T; lo,hi=q[:,:2].min(0),q[:,:2].max(0); W,H=Image.open(P+f'arte/{n}_f.png').size; k=max(W,H)/(hi-lo).max(); x0=(lo[0]+hi[0])/2; y0=(lo[1]+hi[1])/2; C=[]
    for a,b,c,d in RO[n]:
        X=((a+b)/2*W-W/2)/k+x0; yt=(H/2-c*H)/k+y0; yq=(H/2-d*H)/k+y0; perto=(np.abs(q[:,0]-X)<(b-a)*W/k*.35)&(q[:,1]<yt)&(q[:,1]>yq); zf=q[perto,2].max() if perto.any() else 0; raio=(yt-yq)*.62; C.append((np.array([X,(yt+yq)/2,zf-raio*.9])@Rc, yq*1.0, raio))
    sv=sv@Rg.T; C=[(c@Rg.T,c[1]-r*.62/.62*.8 if False else None,r) for c,_,r in C]
    pe,topo=sv[:,1].min(),sv[:,1].max(); W_=[]; ossos=[]
    queixo=np.mean([c[1]-r*.8 for c,_,r in C]); alto=queixo-pe; quad=pe+alto*(.5 if n in KID else .555); cint=pe+alto*.66
    # quanto é cabeça: acima do queixo e perto do eixo dela
    cab=np.zeros(nn)
    for c,_,r in C: cab=np.maximum(cab,su((sv[:,1]-(c[1]-r*1.05))/(r*.5))*(1-su((np.hypot(sv[:,0]-c[0],sv[:,2]-c[2])/r-aj.get('raio',2.3))/.7)))
    faixa=(np.abs(sv[:,1]-quad)<alto*.05); cx=float((np.percentile(sv[faixa][:,0],12)+np.percentile(sv[faixa][:,0],88))/2); cz=float(np.median(sv[faixa][:,2])); cc=np.mean([c for c,_,_ in C],0); r=C[0][2]
    larg=np.ptp(sv[faixa][:,0]); saia=n in SAIA; amp=aj.get('amp',.3 if saia else .15 if n in CABO else 1); baixo=su((quad-sv[:,1]+alto*.02)/(alto*(.3 if saia else .1)))
    lado=su((sv[:,0]-cx)/(larg*(.9 if saia else .16))+.5)
    if not saia:   # do joelho para baixo cada altura acha o vão entre as pernas (pé não gruda no outro)
        j_=pe+(quad-pe)*.62; ys=np.linspace(pe,j_,15); mx=[]
        for i_,y_ in enumerate(ys):
            m_=np.abs(sv[:,1]-y_)<(j_-pe)*.06+(alto*.02 if i_<2 else 0); xs=np.sort(sv[m_][:,0]); a_=cx
            if len(xs)>20:
                e_,d_=xs[int(len(xs)*.1)],xs[int(len(xs)*.9)]; w_=xs[(xs>=e_)&(xs<=d_)]; g_=np.diff(w_); k_=int(g_.argmax()) if len(g_) else 0
                if len(g_) and g_[k_]>alto*.012: a_=(w_[k_]+w_[k_+1])/2
                else:
                    u_,v_=e_,d_
                    for _ in range(12): q_=np.abs(xs-u_)<np.abs(xs-v_); u_,v_=(xs[q_].mean() if q_.any() else u_),(xs[~q_].mean() if (~q_).any() else v_)
                    a_=(u_+v_)/2
            mx.append(a_)
        mx=np.array(mx); mx=np.convolve(np.r_[mx[0],mx,mx[-1]],[.25,.5,.25],'valid'); cy=np.interp(sv[:,1],ys,mx); l2=su((sv[:,0]-cy)/(larg*.07)+.5); mi_=su((j_-sv[:,1])/(alto*.08)); lado=lado*(1-mi_)+l2*mi_
    pE,pD=baixo*lado*(1-cab),baixo*(1-lado)*(1-cab); jo=pe+(quad-pe)*.5; canela=su((jo-sv[:,1])/(alto*.1)+.5)
    tr=su((sv[:,1]-cint)/(alto*.2)+.5)*(1-cab); ossos=[['quadril','quadril',-1,[cx,quad,cz]],['tronco','tronco',0,[cx,cint,cz]],['cabeca','cabeca',1,[float(cc[0]),float(cc[1]-r*1.0),float(cc[2])]]]; own=[np.zeros(nn),tr,cab]
    for s,w in ((1,pE),(-1,pD)):
        m=w>.5; jx=float(np.median(sv[m&(np.abs(sv[:,1]-jo)<alto*.06)][:,0])) if (m&(np.abs(sv[:,1]-jo)<alto*.06)).any() else cx+s*larg*.2; jz=float(np.median(sv[m&(np.abs(sv[:,1]-jo)<alto*.06)][:,2])) if (m&(np.abs(sv[:,1]-jo)<alto*.06)).any() else cz
        i=len(ossos); ossos+=[['perna%d'%s,'perna',0,[cx+s*larg*.2,quad,cz],s],['canela%d'%s,'canela',i,[jx,jo,jz],s]]; own+=[w*(1-canela),w*canela]
    # braços livres: ramos do corpo que saem acima da cintura
    for kr,(p,t) in enumerate(zip(z['ponta'],z['t'])):
        M=z['memb'][kr]; cen=sv[M].mean(0); fr=len(M)/nn; comp=z['geo'][p]-t
        if 'semramo' in aj or cen[1]<quad+alto*.08 or cab[M].mean()>.3 or fr>.16 or comp<.12*alto or abs(cen[0]-cx)<larg*.35: continue
        s=(z['geo'][M]-t)/max(comp,1e-6); w=np.zeros(nn); w[M]=su(s/.4)*(1-cab[M]); f=s<.18; c=sv[M][f].mean(0) if f.any() else sv[z['raiz'][kr]]; si=1 if cen[0]>cx else -1
        for o in range(len(own)): own[o]=own[o]*(1-w)
        ossos.append(['braco%d'%kr,'braco',1,c.tolist(),si]); own.append(w)
    CORTE=[]; tem={o[4] for o in ossos if o[1]=='braco'}; kid=n in KID; hw=alto*aj.get('ombro',.15 if kid else .125); yo=pe+alto*(.90 if kid else .92)
    for si in (1,-1):   # braço colado ao corpo: região de fora do tronco, giro contido pelo limite da malha
        if si in tem or 'semb' in aj: continue
        w=su(((sv[:,0]-cx)*si-hw)/(alto*.07)+.5)*su((yo-sv[:,1])/(alto*.14))*su((sv[:,1]-(quad-alto*.12))/(alto*.05)+.5)*su((sv[:,2]-(cz-alto*.17))/(alto*.06)+.5)*(1-cab); m=w>.6
        if m.sum()<nn*.008: continue
        if si in aj.get('solta',[]):
            ax=yo-alto*.13; baixo_=sv[:,1]<ax; duro=(w>.5)&baixo_
            if 'poli' in aj:   # contorno do braço marcado na arte
                from matplotlib.path import Path; PX=np.array([[(u*W-W/2)/k+x0,(H/2-t*H)/k+y0] for u,t in aj['poli']]); den=Path(PX).contains_points(q[:,:2],radius=0); gx,gy=np.round(q[:,0]/alto*40).astype(int),np.round(q[:,1]/alto*40).astype(int); ce={}
                for a_,b_,c_,d_ in zip(gx,gy,q[:,2],den):
                    if d_: ce[(a_,b_)]=max(ce.get((a_,b_),-9),c_)
                duro=den&baixo_&np.array([c_>ce.get((a_,b_),9)-alto*.09 for a_,b_,c_ in zip(gx,gy,q[:,2])])
            w=np.where(baixo_,duro*1.,w); CORTE.append((duro,baixo_))
        for o in range(len(own)): own[o]=own[o]*(1-w)
        ossos.append(['braco%d'%si,'braco',1,[cx+si*hw*.95,yo-alto*.04,float(np.median(sv[m][:,2]))],si]); own.append(w)
    own=np.array(own); own[0]=np.clip(1-own[1:].sum(0),0,1); own/=own.sum(0,keepdims=True)+1e-9
    A=coo_matrix((np.ones(len(sf)*6),(np.r_[sf[:,0],sf[:,1],sf[:,2],sf[:,1],sf[:,2],sf[:,0]],np.r_[sf[:,1],sf[:,2],sf[:,0],sf[:,0],sf[:,1],sf[:,2]])),(nn,nn)).tocsr(); gr=np.asarray(A.sum(1)).ravel()+1e-9
    dur=np.zeros(nn,bool); cru=own.copy()
    for du,ba in CORTE: dur|=ba&(du|(A@du.astype(float)>0))
    for _ in range(4): own=.5*own+.5*(A@own.T/gr[:,None]).T; own[:,dur]=cru[:,dur]
    vivas=np.ones(len(sf),bool)
    for du,ba in CORTE: kk=du[sf].sum(1); vivas&=~((kk>0)&(kk<3)&ba[sf].all(1))
    for ax,ay,bx,by,lg in aj.get('preso',[]):   # objeto comprido na mão (berimbau, bengala): anda junto com o tronco
        pa,pb=[np.array([(u*W-W/2)/k+x0,(H/2-t*H)/k+y0]) for u,t in((ax,ay),(bx,by))]; dd=pb-pa; tt=np.clip((q[:,:2]-pa)@dd/(dd@dd),0,1); dist=np.linalg.norm(q[:,:2]-pa-tt[:,None]*dd,axis=1); m=dist<lg*max(W,H)/k
        for i in range(20):
            mm=m&(np.round(tt*19)==i)
            if mm.any(): zz=q[:,2]; m&=~(mm&(zz<zz[mm].max()-2.6*lg*max(W,H)/k))
        own[:,m]=0; own[1,m]=1
    sys.path.insert(0,S+'tri'); from limite import limites; LM=limites(sv,sf[vivas],own,ossos)
    for o_,l_ in zip(ossos,LM):
        if o_[1]=='braco' and CORTE and o_[4] in aj.get('solta',[]): l_[:]=[1.9,1.0,.8]
    for o,l in zip(ossos,LM):
        if len(o)<5: o.append(0)
        o.append(l)
    top=np.argsort(-own,axis=0)[:4]; tw=np.take_along_axis(own,top,0); tw/=tw.sum(0,keepdims=True); wi=np.round(tw*255).astype(int); wi[0]+=255-wi.sum(0); top=np.where(wi>0,top,0)
    fc=z['f']; vy=(z['v']@Rg.T)[:,1]; wE,wD=own[3][vm]+own[4][vm],own[5][vm]+own[6][vm]; chao=(vy[fc].max(1)<pe+(topo-pe)*.03)&(np.minimum(wE,wD)[fc].max(1)>.02)&(not saia); pu=lambda k:np.median(sv[(own[k]>.5)&(sv[:,1]<pe+(topo-pe)*.05)][:,0]) if ((own[k]>.5)&(sv[:,1]<pe+(topo-pe)*.05)).any() else cx; a,b=sorted([pu(4),pu(6)]); vx=(z['v']@Rg.T)[:,0][fc]; d=(b-a)*.3; fino=(vy[fc].max(1)<pe+(topo-pe)*.012)&(vx.min(1)>a+d)&(vx.max(1)<b-d)&(not saia); pon=((wE[fc].max(1)>.75)&(wD[fc].max(1)>.75)&(vy[fc].max(1)<jo)) if not saia else chao; fc=fc[~(chao|fino|pon)]; print(n,'pontes cortadas',int(pon.sum()))
    for du,ba in CORTE: kk=du[vm][fc].sum(1); fc=fc[~((kk>0)&(kk<3)&ba[vm][fc].all(1))]
    TEX=Image.open(P+f'pronto/{n}.png').convert('RGB'); extra=[]
    if CORTE:   # tampa os dois lados do corte com a cor da borda e limpa o braço por trás
        vv=z['v']@Rg.T; f0=vm[fc]; dir_=np.vstack([f0[:,[0,1]],f0[:,[1,2]],f0[:,[2,0]]]); ori=np.vstack([fc[:,[0,1]],fc[:,[1,2]],fc[:,[2,0]]]); S_=set(map(tuple,dir_.tolist())); bo=[i for i,(a_,b_) in enumerate(dir_.tolist()) if (b_,a_) not in S_]; pr={}
        def ac(x):
            while pr.setdefault(x,x)!=x: x=pr[x]
            return x
        du=np.any([c_[0] for c_ in CORTE],0); bo=[i for i in bo if du[dir_[i][0]]==du[dir_[i][1]]]
        for i in bo: pr[ac(dir_[i][0])]=ac(dir_[i][1])
        g_={}
        for i in bo: g_.setdefault(ac(dir_[i][0]),[]).append(i)
        for L_ in g_.values():
            if len(L_)<3: continue
            ids=ori[L_]; mid=vv[ids[:,0]].mean(0); ow=int(np.argmin(np.linalg.norm(vv[ids[:,0]]-mid,axis=1))); TA=np.asarray(TEX).astype(float); uvp=np.clip((z['uv']*[TEX.size[0],TEX.size[1]]).astype(int),0,np.array(TEX.size)-1); co=TA[uvp[:,1],uvp[:,0]]; cand=np.unique(ids[:,0]); bra=du[dir_[L_[0]][0]]
            if bra: pl=np.array(aj.get('pele',[0,[190,90,40]])[1],float); es=np.full(len(ids),cand[np.argmin(np.abs(co[cand]-pl).sum(1))])
            else:
                yy=vv[:,1]; es=[]
                for a_ in ids[:,0]:
                    cima=yy[a_]>cint; m_=cand[(yy[cand]>cint)==cima]; md=np.median(co[m_],0); es.append(m_[np.argmin(np.abs(co[m_]-md).sum(1))])
            nrm=np.cross(vv[ids[:,0]]-mid,vv[ids[:,1]]-mid).sum(0); nrm=-nrm/(np.linalg.norm(nrm)+1e-9); mid=mid+nrm*alto*(.035 if bra else .0)
            extra+=[(int(a_),int(b_),mid,int(ids[ow,0]),int(e_)) for (a_,b_),e_ in zip(ids,es)]
        if 'pele' in aj:
            from PIL import ImageDraw; px=np.asarray(TEX).copy(); mk=Image.new('L',TEX.size); dr=ImageDraw.Draw(mk); WT,HT=TEX.size; du=CORTE[0][0]; yh=(H/2-aj['pele'][0]*H)/k+y0; ab=(q[:,1]<yh)&(own[len(ossos)-1]>.5)
            for t_ in z['f'][ab[vm][z['f']].all(1)]: dr.polygon([tuple(z['uv'][a_]*[WT,HT]) for a_ in t_],fill=255,outline=255)
            mk=np.asarray(mk)>0; c_=px.astype(int); bx=Image.new('L',TEX.size); dr=ImageDraw.Draw(bx); yb=(H/2-aj['pele'][2]*H)/k+y0
            for t_ in z['f'][(ab&(q[:,1]<yb))[vm][z['f']].all(1)]: dr.polygon([tuple(z['uv'][a_]*[WT,HT]) for a_ in t_],fill=255,outline=255)
            bx=np.asarray(bx)>0; ruim=(mk&(c_[...,1]>c_[...,0]*1.05)&(c_[...,1]>c_[...,2]*1.1))|(bx&(c_[...,0]<c_[...,1]*1.35)&(c_.max(-1)>25)); px[ruim]=aj['pele'][1]; TEX=Image.fromarray(px)
    esc=(aj.get('alt') or (1.0 if n in KID else 1.24))/alto; c=np.array([cx,pe,cz]); v=(z['v']@Rg.T-c)*esc; N=z['n']@Rg.T
    uvs,tp,wp=z['uv'],top.T[vm],wi.T[vm]
    if extra:
        b0=len(v); va,na,ua,ta,pa_,fa=[],[],[],[],[],[]
        for a_,b_,mid,ow,e_ in extra:
            i=b0+len(va); va+=[v[a_],v[b_],(mid-c)*esc]; nr=np.cross(v[b_]-v[a_],(mid-c)*esc-v[a_]); nr=-nr/(np.linalg.norm(nr)+1e-9); na+=[nr]*3; ua+=[uvs[e_]]*3; ta+=[tp[a_],tp[b_],tp[ow]]; pa_+=[wp[a_],wp[b_],wp[ow]]; fa.append([i+1,i,i+2])
        v=np.vstack([v,va]); N=np.vstack([N,na]); uvs=np.vstack([uvs,ua]); tp=np.vstack([tp,ta]); wp=np.vstack([wp,pa_]); fc=np.vstack([fc,fa])
    lim=np.abs(v).max(); q=np.round(v/lim*32767).astype('<i2')
    for o in ossos: o[3]=[round(float(x),4) for x in (np.array(o[3])-c)*esc]
    H=dict(e=float(lim),nv=len(v),nf=len(fc),o=ossos); h=json.dumps(H,separators=(',',':')).encode(); h+=b' '*(-len(h)%4); pad=lambda a,t:np.hstack([a,np.zeros((len(a),1))]).astype(t); uv=np.clip(np.round(uvs*(1022/1024)*65535+65535/1024),0,65535).astype('<u2')
    with open(OUT+n+'.bin','wb') as fo: fo.write(struct.pack('<I',len(h))+h+pad(q,'<i2').tobytes()+pad(np.round(N*127),'i1').tobytes()+uv.tobytes()+tp.astype('u1').tobytes()+wp.astype('u1').tobytes()+fc.astype('<u2').tobytes())
    TEX.save(OUT+n+'.webp',quality=84,method=4); print(n,'altura %.2f'%v[:,1].max(),'ossos',[(o[0],o[4],o[5]) for o in ossos[5:] if o[1]=='braco'],'queixo %.2f'%((queixo-pe)/(topo-pe)),flush=True); return dict(a=round(float(v[:,1].max()),3),q=round(float((queixo-pe)*esc),3),p=amp,s=int(saia))
if __name__=='__main__':
    rostos(); J={}; D=[x[:-4] for x in sorted(os.listdir(P+'pronto')) if x.endswith('.npz')]; F=S+'app3d/app/src/gentes.json'
    if os.path.exists(F): J=json.load(open(F)).get('m',{})
    for n in sys.argv[1:] or D: J[n]=um(n)
    json.dump(dict(m=J,g={str(k):v for k,v in MAPA.items()}),open(F,'w'),separators=(',',':'))
