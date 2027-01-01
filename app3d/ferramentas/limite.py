# limite.py: quanto cada osso pode girar (x,y,z) antes de a malha esticar ou amassar de modo visível
import numpy as np
TE=[.06,.1,.15,.2,.27,.35,.45,.56,.7,.85,1.05,1.3]
def limites(sv,sf,own,ossos):
    E=np.unique(np.sort(np.vstack([sf[:,[0,1]],sf[:,[1,2]],sf[:,[2,0]]]),1),axis=0); T=np.ptp(sv,axis=0).max(); L0=np.maximum(np.linalg.norm(sv[E[:,0]]-sv[E[:,1]],axis=1),.012*T); R=[[0,0,0]]
    for j in range(1,len(ossos)):
        if ossos[j][1]=='helice': R.append([9,9,9]); continue
        d={j}
        for k in range(j+1,len(ossos)):
            if ossos[k][2] in d: d.add(k)
        w=own[sorted(d)].sum(0); p=np.array(ossos[j][3]); mv=(w[E].max(1)>.02)&(w[E].min(1)<.98); e=E[mv]; l0=L0[mv]; r=[]
        for ax in range(3):
            m=.05
            for t in TE:
                ok=1
                for s in(t,-t):
                    c,q=np.cos(s),np.sin(s); M=np.eye(3); a,b=[(1,2),(2,0),(0,1)][ax]; M[a,a]=c; M[a,b]=-q; M[b,a]=q; M[b,b]=c; x=sv+w[:,None]*((sv-p)@M.T-(sv-p)); k=np.linalg.norm(x[e[:,0]]-x[e[:,1]],axis=1)/l0
                    if len(k) and ((k>1.75).sum()>.0012*len(E)+2 or (k>3).any()): ok=0
                if not ok: break
                m=t
            r.append(round(m,2))
        R.append(r)
    return R
