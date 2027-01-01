# gera.py modelo res passos semente nomes... -> malhas brutas em bruto/<nome>.npz
import sys,time,os,types
S='/tmp/claude-0/s/032453793863/scratchpad/tri/'; sys.path.insert(0,S+'hy')
for m in ('pymeshlab',):
    M=types.ModuleType(m); M.MeshSet=object; sys.modules[m]=M
import torch,numpy as np,yaml,safetensors.torch as st
from PIL import Image
from hy3dgen.shapegen.pipelines import Hunyuan3DDiTFlowMatchingPipeline as P,instantiate_from_config
mod,res,pas,sem,*nomes=sys.argv[1:]; res,pas,sem=int(res),int(pas),int(sem); torch.set_num_threads(4); t0=time.time(); D=torch.bfloat16
p=P.from_single_file(S+f'm/{mod}/model.safetensors',S+f'm/{mod}/config.yaml',device='cpu',dtype=D,use_safetensors=True)
if mod=='mini':
    c=yaml.safe_load(open(S+'m/vaet/config.yaml')); v=instantiate_from_config(c); print(v.load_state_dict(st.load_file(S+'m/vaet/model.safetensors'),strict=False).missing_keys[:3]); p.vae=v.to(D).eval()
p.vae.enable_flashvdm_decoder(mc_algo='mc'); print('carregou',round(time.time()-t0,1),flush=True); os.makedirs(S+'bruto',exist_ok=True)
from assa import melhor,limpa
def nota(v,f,im):
    V,F=limpa(v.astype(float),f); V=V-(V.min(0)+V.max(0))/2; V/=np.abs(V).max(); e=np.ptp(V,0); return float(melhor(V,im,range(-45,46,15),0)[1])*(1 if e[2]>.2*max(e[0],e[1]) else .5) # chato como papel: reprova
# tenta; mede a silhueta contra a arte; ruim -> outra semente, mais passos, arte espelhada. fica a melhor
PL=[(pas,0,0),(pas,1,1),(10,2,0),(pas,3,0),(10,4,1)]
for n in nomes:
    alvo=S+f'bruto/{n}_{mod}1.npz'; bom=None
    if os.path.exists(alvo):
        if not os.environ.get('REFAZ'): continue
        d=np.load(alvo); bom=(nota(d['v'],d['f'],np.asarray(Image.open(S+f'arte/{n}_f.png'))),d['v'],d['f'])
    f=Image.open(S+f'arte/{n}_f.png'); A=np.asarray(f); novo=False; ch=0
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
        d_=np.ptp(v,0); ch=ch+(d_[2]<.2*max(d_[0],d_[1]))
        if bom is None or q>bom[0]: bom=(q,v,F); novo=True
        if ch>=2 and bom[0]<.5: break
        if bom[0]>=(.77 if ds==0 else .72): break
    if ch>=2 and bom[0]<.5: print(n,'CHATO: infla',flush=True); import subprocess; subprocess.run([sys.executable,S+'infla.py',n+':.3:.8']); continue
    if bom is None or not novo: continue
    np.savez_compressed(S+f'bruto/{n}_tmp.npz',v=bom[1],f=bom[2]); os.replace(S+f'bruto/{n}_tmp.npz',alvo)
    for x in('.npz','.png'):
        if os.path.exists(S+f'pronto/{n}'+x): os.remove(S+f'pronto/{n}'+x)
