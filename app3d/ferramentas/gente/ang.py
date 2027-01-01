import sys; from assa import *; import pinta
for n in sys.argv[1:]:
    d=np.load(S+f'bruto/{n}_mini1.npz'); V,F=limpa(d['v'].astype(float),d['f']); c=(V.min(0)+V.max(0))/2; V=V-c; V/=np.abs(V).max(); sub=V[::max(1,len(V)//20000)]; im=np.asarray(Image.open(S+f'arte/{n}_f.png')); A=pinta.alvo(im,96); print(n,[(a,max(round(float(pinta.iou(pinta.masc(sub@rot(a,e,0).T,96),A)),2) for e in(0,8))) for a in range(-60,61,12)])
    N=normais(V,F); W=[]
    for a in(-45,-15,0,15,45):
        p=V@rot(a,3,0).T; o=np.argsort(p[:,2]); I=np.zeros((260,200),'u1')+90; nz=(N@rot(a,3,0).T); I[np.clip(125-p[o,1]*120,0,259).astype(int),np.clip(100+p[o,0]*120,0,199).astype(int)]=(nz[o]@[.4,.4,.82]).clip(0,1)*200+50; W.append(I)
    Image.fromarray(np.hstack(W)).save(S+f'../ang_{n}.png')
