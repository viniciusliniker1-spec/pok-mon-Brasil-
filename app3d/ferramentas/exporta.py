# exporta.py nome... : classifica ramos, cria ossos e pesos, grava app/public/m/<id>.bin + .webp ; ajustes em ajustes.json
import json,sys,os,struct,numpy as np; from PIL import Image
from scipy.sparse import coo_matrix
S='/tmp/claude-0/s/032453793863/scratchpad/'; ID={n:i for i,n in json.load(open(S+'app3d/t/especies.json'))}; MED=json.load(open(S+'tri/medidas.json')); AJ=json.load(open(S+'tri/ajustes.json')) if os.path.exists(S+'tri/ajustes.json') else {}
OUT=S+'app3d/app/public/m/'; os.makedirs(OUT,exist_ok=True)
def suave(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def giro(nome,z,aj): a=float(z['cf'][0]); return aj['giro'] if 'giro' in aj else 38-a if a<-4 else 0   # quem nasceu virado olha para a frente
def um(nome):
    z=np.load(S+f'tri/pronto/{nome}.npz',allow_pickle=True); i=ID[nome]; aj=AJ.get(nome,{}); m=MED[str(i)]; sv,sf,vm=z['sv'],z['sf'],z['vm']; n=len(sv)
    g=np.radians(giro(nome,z,aj)); R=np.array([[np.cos(g),0,np.sin(g)],[0,1,0],[-np.sin(g),0,np.cos(g)]]); sv=sv@R.T; lo,hi=sv.min(0),sv.max(0); T=hi-lo
    ossos=[['corpo','corpo',-1,[0,float(lo[1]+T[1]*.42),0],0,0]]; W=[np.ones(n)]; geo=z['geo']; L=[]
    for k,(p,t) in enumerate(zip(z['ponta'],z['t'])):
        M=z['memb'][k]; P=(sv[p]-lo)/T; C=sv[M].mean(0); frac=len(M)/n; x=(sv[p][0]-(lo[0]+hi[0])/2)/T[0]*2; zz=P[2]*2-1; y=P[1]; ymin=(sv[M][:,1].min()-lo[1])/T[1]
        tp=aj.get('ramos',{}).get(str(k))
        if tp is None: tp='pe' if ymin<.07 and y<.25 and frac<.3 else 'cabeca' if (y>.6 and zz>-.1 and abs(x)<.75 and frac>.09) else 'rabo' if zz<-.45 and abs(x)<.6 else 'mao' if abs(x)>.35 and y<.62 else 'asa' if abs(x)>.6 and frac>.06 else 'solto' if frac<.2 else 'nada'
        L.append((k,tp,round(float(x),2),round(float(y),2),round(float(zz),2),round(frac,2)))
        if tp=='nada' : continue
        s=(geo[M]-t)/max(geo[p]-t,1e-6); comp=geo[p]-t; J=[0,.5] if comp<.5 else [0,.38,.68]
        if tp=='solto': J=[0]
        pai=0
        for q,j in enumerate(J):
            f=(s>=j)&(s<j+.14); c=sv[M][f].mean(0) if f.any() else sv[z['raiz'][k]]; w=np.zeros(n); w[M]=suave((s-j)/(.34 if q==0 else .3)); ossos.append([tp+str(k)+'_'+str(q),tp,pai,c.tolist(),round(float(x),2),round(float(zz),2)]); W.append(w); pai=len(ossos)-1
    # cabeça marcada à mão: [y do pescoço 0..1, z 0..1, largura da transição, inclinação em graus]
    if 'cabeca' in aj:
        y0,z0,la,inc=aj['cabeca']; a=np.radians(inc); d=(sv[:,1]-(lo[1]+y0*T[1]))*np.cos(a)+(sv[:,2]-(lo[2]+z0*T[2]))*np.sin(a); w=suave(d/(la*T.max())+.5)
        for u in W[1:]: w=w*(1-u*.999)
        f=np.abs(d)<.08*T.max(); ossos.append(['cabeca_m','cabeca',0,[float((lo[0]+hi[0])/2),float(lo[1]+y0*T[1]),float(lo[2]+z0*T[2])],0,1]); W.append(w)
    # pesos hierárquicos: o filho tira do pai
    W=np.array(W); own=W.copy()
    for a in range(1,len(ossos)):
        for b in range(1,len(ossos)):
            if ossos[b][2]==a: own[a]=own[a]-np.minimum(own[a],W[b])
    own[0]=np.clip(1-own[1:].sum(0),0,1); own/=own.sum(0,keepdims=True)+1e-9
    A=coo_matrix((np.ones(len(sf)*6),(np.r_[sf[:,0],sf[:,1],sf[:,2],sf[:,1],sf[:,2],sf[:,0]],np.r_[sf[:,1],sf[:,2],sf[:,0],sf[:,0],sf[:,1],sf[:,2]])),(n,n)).tocsr(); gr=np.asarray(A.sum(1)).ravel()+1e-9
    for _ in range(6): own=.5*own+.5*(A@own.T/gr[:,None]).T
    if len(own)<4: own=np.vstack([own,np.zeros((4-len(own),n))])
    fc=z['f']
    if 'pas' in z:   # pás: peça rígida que roda no eixo
        hub=[float(x) for x in z['cubo']@R.T]; pa=z['pas']; own=np.vstack([own[:len(ossos)],np.zeros(n)]); own[:,pa]=0; own[-1,pa]=1; own[-1,~pa]=0; ossos.append(['helice','helice',0,hub,0,1])
        if len(own)<4: own=np.vstack([own,np.zeros((4-len(own),n))])
    from limite import limites
    for o,l in zip(ossos,limites(sv,sf,own,ossos)): o.append([min(x,9 if o[1]=='helice' else aj.get('lim',.13 if 'onda' in aj else 9)) for x in l])
    top=np.argsort(-own,axis=0)[:4]; tw=np.take_along_axis(own,top,0); tw/=tw.sum(0,keepdims=True); wi=np.round(tw*255).astype(int); wi[0]+=255-wi.sum(0); top=np.where(wi>0,top,0)
    # escala: mesma presença que a criatura tinha na cena
    dia=np.linalg.norm([m['lx'],m['y1']-m['y0'],m['lz']]); esc=dia/np.linalg.norm(T)*aj.get('tam',1); esc=np.clip(esc,.0,2.9/T[1]); y0=max(0,m['y0'])*(aj.get('voa',1)); v=(z['v']@R.T); c=np.array([(lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2]); pz=np.median(sv[:,2]); c[2]=pz
    v=(v-c)*esc+[0,y0,0]; nn=z['n']@R.T; lim=np.abs(v).max(); q=np.round(v/lim*32767).astype('<i2')
    for o in ossos: o[3]=[round(float(x),4) for x in (np.array(o[3])-c)*esc+[0,y0,0]]; o[3]=o[3]
    nv,nf=len(v),len(fc); H=dict(e=float(lim),nv=nv,nf=nf,o=ossos); h=json.dumps(H,separators=(',',':')).encode(); h+=b' '*(-len(h)%4)
    pad=lambda a,t:np.hstack([a,np.zeros((len(a),1))]).astype(t); uv=np.clip(np.round(z['uv']*(1022/1024)*65535+65535/1024),0,65535).astype('<u2')
    with open(OUT+f'{i}.bin','wb') as fo: fo.write(struct.pack('<I',len(h))+h+pad(q,'<i2').tobytes()+pad(np.round(nn*127),'i1').tobytes()+uv.tobytes()+top.T[vm].astype('u1').tobytes()+wi.T[vm].astype('u1').tobytes()+fc.astype('<u2').tobytes())
    Image.open(S+f'tri/pronto/{nome}.png').save(OUT+f'{i}.webp',quality=86,method=4)
    print(nome,i,'%.2f'%min(z['iou']),L,flush=True); return i,dict(**({'w':aj['onda']} if 'onda' in aj else {}),n=nome,a=round(float(v[:,1].max()),3),b=[round(float(x),3) for x in [*v.min(0),*v.max(0)]])
if __name__=='__main__':
    F=S+'app3d/app/src/modelos.json'; J=json.load(open(F)) if os.path.exists(F) else {}
    for n in sys.argv[1:] or [x[:-4] for x in sorted(os.listdir(S+'tri/pronto')) if x.endswith('.npz')]:
        i,r=um(n); J[str(i)]=r
    json.dump(J,open(F,'w'),separators=(',',':'))
