for p in ('','pes/'):
    s=open(p+'gera.py').read(); i=s.index("for n in nomes:")
    s=s[:i]+'''from assa import melhor,limpa
def nota(v,f,im):
    V,F=limpa(v.astype(float),f); V=V-(V.min(0)+V.max(0))/2; V/=np.abs(V).max(); return float(melhor(V,im,range(-45,46,15),0)[1])
# tenta; mede a silhueta contra a arte; ruim -> outra semente, mais passos, arte espelhada. fica a melhor
PL=[(pas,0,0),(pas,1,1),(10,2,0),(pas,3,0),(10,4,1)]
for n in nomes:
    alvo=S+f'bruto/{n}_{mod}1.npz'; bom=None
    if os.path.exists(alvo):
        if not os.environ.get('REFAZ'): continue
        d=np.load(alvo); bom=(nota(d['v'],d['f'],np.asarray(Image.open(S+f'arte/{n}_f.png'))),d['v'],d['f'])
    f=Image.open(S+f'arte/{n}_f.png'); A=np.asarray(f); novo=False
    for ps,ds,esp in PL:
        t=time.time()
        try:
            with torch.inference_mode(): m=p(image=f.transpose(0) if esp else f,num_inference_steps=ps,guidance_scale=5.0,octree_resolution=res,num_chunks=20000,generator=torch.manual_seed(sem+ds),enable_pbar=False,mc_algo='mc')[0]
            if m is None: raise ValueError('vazio')
            v,F=m.vertices.astype('f4'),m.faces.astype('i4')
            if esp: v=v*np.array([-1,1,1],'f4'); F=F[:,::-1].copy()
            q=nota(v,F,A)
        except Exception as e: print(n,'tentativa',ps,ds,esp,repr(e)[:70],'Error',flush=True); continue
        print(n,mod,len(v),'nota %.2f'%q,(ps,ds,esp),round(time.time()-t,1),'s',flush=True)
        if bom is None or q>bom[0]: bom=(q,v,F); novo=True
        if bom[0]>=.8: break
    if bom is None or not novo: continue
    np.savez_compressed(S+f'bruto/{n}_tmp.npz',v=bom[1],f=bom[2]); os.replace(S+f'bruto/{n}_tmp.npz',alvo)
    for x in('.npz','.png'):
        if os.path.exists(S+f'pronto/{n}'+x): os.remove(S+f'pronto/{n}'+x)
'''
    open(p+'gera.py','w').write(s)
