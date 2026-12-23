# trein.py: recorta as folhas de treinadores (treino/t*.png) em retratos 64x64 de 15 cores
import sys,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
G=(sys.argv[1] if len(sys.argv)>1 else '/home/user/pokemon-brasil').rstrip('/')+'/graphics/trainers/front_pics/'
F={1:'leader_roxanne leader_brawly leader_wattson leader_flannery leader_norman',2:'leader_winona leader_tate_and_liza leader_juan wally brendan_rs',3:'elite_four_sidney elite_four_phoebe elite_four_glacia elite_four_drake champion_wallace',
4:'steven aqua_leader_archie aqua_admin_f aqua_admin_m aqua_grunt_m',5:'aqua_grunt_f magma_leader_maxie magma_admin magma_grunt_m magma_grunt_f',6:'swimmer_m swimmer_f cooltrainer_m cooltrainer_f hiker',7:'bird_keeper fisherman black_belt sailor beauty',
8:'picnicker youngster psychic_f battle_girl ruin_maniac',9:'guitarist camper psychic_m kindler swimming_triathlete_m',10:'ninja_boy lass hex_maniac bug_catcher pokemon_breeder_f',11:'bug_maniac lady gentleman swimming_triathlete_f twins',
12:'expert_m aroma_lady tuber_f pokefan_f parasol_lady',13:'tuber_m expert_f sr_and_jr pokefan_m cycling_triathlete_m',14:'young_couple collector rich_boy pokemaniac school_kid_m',15:'cycling_triathlete_f running_triathlete_f pokemon_ranger_m pokemon_ranger_f sis_and_bro',
16:'interviewer school_kid_f dragon_tamer pokemon_breeder_m running_triathlete_m',17:'old_couple salon_maiden_anabel dome_ace_tucker palace_maven_spenser arena_tycoon_greta',18:'factory_head_noland pike_queen_lucy pyramid_king_brandon professor',
19:'aqua_leader_archie aqua_admin_f aqua_admin_m aqua_grunt_m aqua_grunt_f'}
def corta(p,n):
    a=np.array(Image.open(p).convert('RGB')).astype(float); c=np.median(np.r_[a[0],a[-1]],0)
    d=np.sqrt(((a-c)**2).sum(-1)); lab,k=nd.label(d<70); e=set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])-{0}; bg=np.isin(lab,list(e))|(d<42)
    near=nd.binary_dilation(bg,iterations=2)&~bg; hue=c-c.mean(); hn=hue/np.linalg.norm(hue); ch=a-a.mean(-1,keepdims=True); t=np.clip((ch@hn)/np.linalg.norm(hue),0,.8)*near
    a=np.where(near[...,None],np.clip((a-t[...,None]*c)/(1-t[...,None]),0,255),a); bg|=near&(t>.45); m=~bg
    lab,k=nd.label(m,np.ones((3,3))); ar=nd.sum(m,lab,range(1,k+1)); m&=np.isin(lab,np.where(ar>=6)[0]+1); LC,_=nd.label(m,np.ones((3,3))); col=m.sum(0); W=len(col)
    # vãos vazios entre figuras: ficam os n-1 mais largos (mede o vão também com poucas sobras)
    z=col<=1; l2,k2=nd.label(z); g=[(s[0].stop-s[0].start,(s[0].start+s[0].stop)//2) for s in nd.find_objects(l2) if s[0].start>0 and s[0].stop<W]; cs=sorted(x for _,x in sorted(g)[-(n-1):])
    while len(cs)<n-1:      # figuras encostadas: corta o trecho mais largo na coluna mais vazia do miolo
        lim=[0]+cs+[W]; seg=[]
        for l,r in zip(lim,lim[1:]):
            x=np.where(col[l:r]>0)[0]; seg.append((x.max()-x.min(),l+x.min(),l+x.max()))
        w,l,r=max(seg); a0,a1=l+int(w*.3),l+int(w*.7); cs=sorted(cs+[a0+int(np.argmin(col[a0:a1]))])
    b=[0]+cs+[W]; o=[]
    for l,r in zip(b,b[1:]):
        q=np.zeros_like(m); q[:,l:r]=m[:,l:r]
        for j,s in enumerate(nd.find_objects(LC),1):      # pedaço que pende para a figura vizinha vai inteiro para o dono
            if s is None: continue
            pc=LC[s]==j; w0=pc.sum(); dn=pc[:,max(0,l-s[1].start):max(0,r-s[1].start)].sum()
            if 0<dn<w0 and s[1].stop-s[1].start<W/n*.9: q[s][pc]=dn>w0/2
        ys,xs=np.where(q); o.append((a,q,(ys.min(),ys.max()+1,xs.min(),xs.max()+1)))
    return o
def faz(a,m,bb,f):
    s=(slice(bb[0],bb[1]),slice(bb[2],bb[3])); M=m[s].astype('f4'); R=a[s]; h,w=M.shape; f=min(f,64/w,64/h); t=(max(1,round(w*f)),max(1,round(h*f)))
    rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(t,Image.BOX)); A=rz(M); P=np.stack([rz(R[...,q]*M) for q in range(3)],-1)/np.maximum(A,.05)[...,None]; op=A>.5
    w0=nd.gaussian_filter(op*1.,.9)[...,None]; P=np.clip(P+.85*(P-nd.gaussian_filter(P*op[...,None],(.9,.9,0))/np.maximum(w0,1e-3)),0,255)
    e=op&~nd.binary_erosion(op)&(P.mean(-1)<190); P[e]*=.5
    X=P[op]; L=X.mean(1,keepdims=True); V=np.hstack([L,(X-L)*1.6]); C=[V[V[:,0].argmin()]]
    for _ in range(14): C.append(V[np.min([((V-c)**2).sum(1) for c in C],0).argmax()])
    C=np.array(C)
    for _ in range(30): l=((V[:,None]-C[None])**2).sum(2).argmin(1); C=np.array([V[l==j].mean(0) if (l==j).any() else C[j] for j in range(15)])
    pal=np.array([[255,0,255]]+[X[l==j].mean(0) if (l==j).any() else [0,0,0] for j in range(15)]).astype(int); pal[1:]=pal[1:]//8*8
    idx=np.zeros((64,64),'u1'); z=np.zeros(op.shape,'u1'); z[op]=l+1; y=64-t[1]; x=(64-t[0])//2; idx[y:,x:x+t[0]]=z
    i=Image.fromarray(idx,'P'); i.putpalette([int(v) for v in pal.ravel()]); return i
if __name__=='__main__':
    O={}
    for k,ns in F.items():
        ns=ns.split(); fig=corta(f'{AQ}treino/t{k}.png',len(ns)); f=64/max(b[1]-b[0] for _,_,b in fig)
        for n,(a,m,b) in zip(ns,fig): O[n]=faz(a,m,b,max(f,46/(b[1]-b[0])))
    for n,i in O.items():
        if n!='professor' and os.path.exists(G+n+'.png'): i.save(G+n+'.png',bits=4)
        elif n!='professor': print('sem lugar:',n)
    O['professor'].save(AQ+'treino/professor.png',bits=4)
    cols=15; r=-(-len(O)//cols); S=Image.new('RGB',(cols*66,r*66),(168,208,152))
    for q,(n,i) in enumerate(O.items()):
        a=np.array(i); j=i.convert('RGBA'); j.putalpha(Image.fromarray(((a>0)*255).astype('u1'))); S.paste(j,(q%cols*66+1,q//cols*66+1),j)
    S.resize((S.width*2,S.height*2),0).save(AQ+'treino/folha.png'); print(len(O))
