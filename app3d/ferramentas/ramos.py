import numpy as np,sys; from assa import *; import assa
for n in sys.argv[1:]:
    z=np.load(f'pronto/{n}.npz',allow_pickle=True); v,f=z['sv'],z['sf']; k,l=connected_components(coo_matrix((np.ones(len(f)*3),(np.r_[f[:,0],f[:,1],f[:,2]],np.r_[f[:,1],f[:,2],f[:,0]])),(len(v),)*2),False); print(n,'pedacos',k,np.sort(np.bincount(l))[::-1][:8],'caixa',v.min(0).round(2),v.max(0).round(2))
    for lim in(.17,.1,.07):
        import inspect; s=inspect.getsource(assa.extrem).replace('.17',str(lim)); exec(s,globals()); d,R=extrem(v,f,np.linalg.norm(np.ptp(v,axis=0))); print(lim,[(v[p].round(2).tolist(),len(M)) for p,r,M,t in R])
