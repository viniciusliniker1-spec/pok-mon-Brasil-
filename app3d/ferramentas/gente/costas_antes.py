# costas.py [nomes]: arte de costas a partir da frente (espelha, cobre o rosto com cabelo/chapéu, limpa botões e objetos)
import os,sys,glob,numpy as np; from PIL import Image,ImageDraw; from scipy import ndimage as nd
A='/tmp/claude-0/s/032453793863/scratchpad/tri/pes/arte/'
def pele(c): r,g,b=c[...,0],c[...,1],c[...,2]; return (r>g*1.13)&(g>b*1.05)&(r>70)&(r-b>28)&((r-b)/(r+1)>.22)&((r-b)/(r+1)<.78)
LIS='brendan_rs aqua_grunt_m aqua_admin_m kindler irmao'.split(); SAI='beauty elite_four_phoebe lady twin1 pokemon_breeder_f salon_maiden_anabel pike_queen_lucy picnicker leader_roxanne lass dome_ace_tucker aroma_lady vovo_f'.split()
def ond(n):
    f=A+n+'_f.png'; return f if os.path.exists(f) else A[:-1]+'_sobra/'+n+'_f.png'
LONGO='aqua_admin_f beauty elite_four_phoebe elite_four_glacia hex_maniac interviewer leader_winona pike_queen_lucy sis_and_bro velho_aqua_admin_f champion_wallace psychic_m aroma_lady pokefan_f salon_maiden_anabel aqua_leader_archie lady magma_grunt_f picnicker parasol_lady leader_roxanne'.split()
RO={}
for l in open('/tmp/claude-0/s/032453793863/scratchpad/tri/pes/rostos.txt'):
    p,n,*v,h=l.split(); v=[int(z) for z in v]; q=Image.open(ond(n)); W,H=q.size; hh=int(H*.42); k=min(238/W,255/hh); x=v[0]//245*245+2; y=v[2]//275*275+14; RO.setdefault(n,[]).append(((v[0]-x)/(k*W),(v[1]-x)/(k*W),(v[2]-y)/(k*H),(v[3]-y)/(k*H),np.array([int(h[i:i+2],16) for i in(0,2,4)],float)))
def faz(n):
    im=np.asarray(Image.open(ond(n))).astype(float); c=im[...,:3]; a=im[...,3]>150; H,W=a.shape; yy,xx=np.mgrid[:H,:W]
    lum=c@[.3,.59,.11]; cont=a&(lum<38)
    # roupa: mediana larga (some botão, estampa pequena, mão na frente), respeitando a faixa de altura
    o=c.copy(); d=nd.distance_transform_edt(np.pad(a,1))[1:-1,1:-1]; ok=a&(d>3)
    L_,I=nd.distance_transform_edt(~(ok&~cont),return_indices=True); base=c[I[0],I[1]]; q=max(1,H//220); s=base[::q,::q]
    md=np.stack([nd.median_filter(s[...,k],size=(max(5,int(H*.14/q)),3) if n in LIS else (max(3,int(H*.03/q)),max(5,int(W*.28/q)))) for k in range(3)],-1); md=np.stack([np.asarray(Image.fromarray(md[...,k].astype('f4')).resize((W,H),Image.BICUBIC)) for k in range(3)],-1)
    meio=np.zeros((H,W)); 
    for y in range(H):
        x=np.where(a[y])[0]
        if len(x): meio[y]=np.clip(1-np.abs(np.arange(W)-np.median(x))/(W*.3),0,1)
    fim=.42 if 'cycling' in n else .7; k=(np.clip(meio*2.2,0,1)*np.clip((yy/H-.2)/.05,0,1)*(1 if n in SAI else np.clip((fim-yy/H)/.06,0,1)))[...,None]; som=(lum/np.maximum(nd.gaussian_filter(lum,H*.02),8)).clip(.9,1.08)[...,None]; o=c*(1-k)+md*som*k
    for x0,x1,y0,y1,cor in RO.get(n,[]):
        x0,x1=x0*W,x1*W; y0,y1=y0*H,y1*H; alt=y1-y0; cxr,cyr=(x0+x1)/2,(y0+y1)/2; rx,ry=(x1-x0)/2+W*.015,alt/2+H*.008; el=((xx-cxr)/rx)**2+((yy-cyr)/ry)**2; sk=pele(c)&(el<2.6)&(yy<y1+H*.004)&(yy>y0-alt*.1); rosto=a&((el<=1.12)|nd.binary_dilation(sk,iterations=max(1,H//250)))
        r=np.random.default_rng(1); fio=nd.gaussian_filter(r.normal(size=(H,W)),(H*.02,1.1)); fio=fio/fio.std(); tom=(1.12-.25*np.clip((yy-y0)/max(1,alt),0,1)+.07*fio)[...,None]; cab=np.clip(np.maximum(cor,26)*tom,0,255); 
        if n not in LONGO:   # nuca: pele abaixo do cabelo
            mm=sk&(el<.7); pl=np.median(c[mm],0) if mm.sum()>20 else np.array([170,110,75.]); nu=np.clip((yy-y0-alt*(.6+.05*np.cos((xx-cxr)/max(rx,1)*3)))/(alt*.07),0,1)[...,None]; so2=(1.02-.28*np.clip((yy-y0-alt*.6)/(alt*.25),0,1)*0-.22*np.clip(1-(yy-y0-alt*.62)/(alt*.2),0,1))[...,None]; cab=cab*(1-nu)+np.clip(pl*.9*so2,0,255)*nu
        so=np.clip(nd.gaussian_filter(rosto*1.,1.3)*1.3,0,1)[...,None]; o=o*(1-so)+cab*so
    o=np.dstack([o.clip(0,255),im[...,3]])[:,::-1].astype('uint8'); Image.fromarray(o).save(ond(n).replace('_f.png','_c.png'))
if __name__=='__main__':
    N=sys.argv[1:] or sorted(RO)+['pokemaniac'][:0]; N=[n for n in N if n not in('menino','menina')]
    from multiprocessing import Pool
    with Pool(2) as P: P.map(faz,N)
    k=16; Z=Image.new('RGB',(k*118,-(-len(N)//k)*190),(140,165,150)); D=ImageDraw.Draw(Z)
    for j,n in enumerate(N): q=Image.open(ond(n).replace('_f.png','_c.png')); q.thumbnail((114,176)); Z.paste(q,(j%k*118+2,j//k*190+12),q); D.text((j%k*118+2,j//k*190),n[:18],fill='black')
    Z.save('/tmp/claude-0/s/032453793863/scratchpad/tri/gentec.png')
