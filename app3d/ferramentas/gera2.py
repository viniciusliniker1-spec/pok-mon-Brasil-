# gera2.py pasta minimo nomes... -> segunda chance para arte que o gerador devolve vazia/chata: suaviza traço, muda margem e guia; guarda em bruto2/ com a nota
import sys,os,time,types
S='/tmp/claude-0/s/032453793863/scratchpad/tri/'; q=sys.argv[1]; B=S+q+'/' if q!='.' else S; sys.path[:0]=[B,B+'hy']
M=types.ModuleType('pymeshlab'); M.MeshSet=object; sys.modules['pymeshlab']=M
import torch,numpy as np,yaml,safetensors.torch as st
from PIL import Image,ImageFilter; from scipy import ndimage as nd
from hy3dgen.shapegen.pipelines import Hunyuan3DDiTFlowMatchingPipeline as P,instantiate_from_config
torch.set_num_threads(4); D=torch.bfloat16
p=P.from_single_file(B+'m/mini/model.safetensors',B+'m/mini/config.yaml',device='cpu',dtype=D,use_safetensors=True); v=instantiate_from_config(yaml.safe_load(open(B+'m/vaet/config.yaml'))); v.load_state_dict(st.load_file(B+'m/vaet/model.safetensors'),strict=False); p.vae=v.to(D).eval(); p.vae.enable_flashvdm_decoder(mc_algo='mc')
from assa import melhor,limpa
os.makedirs(B+'bruto2',exist_ok=True)
def inteiro(v,f):   # a peça maior tem de ir do pé à cabeça
    import trimesh
    P=trimesh.Trimesh(v,f,process=False).split(only_watertight=False); m=max(P,key=lambda x:len(x.faces)); return np.ptp(m.vertices[:,1])/np.ptp(v[:,1])
def nota(v,f,im):
    V,F=limpa(v.astype(float),f); V=V-(V.min(0)+V.max(0))/2; V/=np.abs(V).max(); e=np.ptp(V,0); return float(melhor(V,im,range(-45,61,15),0 if q=='pes' else 30)[1])*(1 if e[2]>(.1 if q=='pes' else .2)*max(e[0],e[1]) else .5)
def arte(f,modo):
    a=np.asarray(f.convert('RGBA')).astype(float); al=a[...,3]>127; H=max(a.shape[:2]); c=a[...,:3]
    if 'e' in modo:   # tira o traço preto de fora
        m=nd.binary_erosion(al,iterations=max(1,int(H*.012))); m=m if m.sum()>.7*al.sum() else al
    else: m=al
    if 'm' in modo:   # apaga traços internos finos
        lum=c@[.3,.59,.11]; k=max(3,int(H*.014)|1); cl=np.stack([nd.grey_closing(c[...,i],size=(k,k)) for i in range(3)],-1); c=np.where((lum<60)[...,None],cl*.8+c*.2,c)
    if 'v' in modo:   # volume: claro em cima/meio, escuro na borda e embaixo
        d=nd.distance_transform_edt(m); d=np.clip(d/(H*.09),0,1); yy=np.linspace(1.08,.86,a.shape[0])[:,None]; c=c*((.62+.42*np.sqrt(d))*yy)[...,None]
    o=np.dstack([c.clip(0,255),m*255.]).astype('uint8'); o=Image.fromarray(o).filter(ImageFilter.GaussianBlur(H*.0025)); pad=int(H*(.18 if 'p' in modo else .02)); r=Image.new('RGBA',(o.width+2*pad,o.height+2*pad)); r.paste(o,(pad,pad)); return r
PL=[('emv',5,5.,13),('emvp',5,5.,14),('emv',8,5.,15),('mv',8,7.,5),('ev',8,3.5,6)]
mi=float(sys.argv[2])
for n in sys.argv[3:]:
    f=Image.open(B+f'arte/{n}_f.png'); A=np.asarray(f); bom=None
    if os.path.exists(B+f'bruto2/{n}_mini1.npz'): continue
    for modo,ps,g,sem in PL:
        t=time.time()
        try:
            with torch.inference_mode(): m=p(image=arte(f,modo),num_inference_steps=ps,guidance_scale=g,octree_resolution=256,num_chunks=20000,generator=torch.manual_seed(sem),enable_pbar=False,mc_algo='mc')[0]
            vv,F=m.vertices.astype('f4'),m.faces.astype('i4'); k=nota(vv,F,A)*(1 if inteiro(vv,F)>(.9 if q=='pes' else 0) else .5)
        except Exception as e: print(n,modo,repr(e)[:60],'Error',round(time.time()-t),flush=True); continue
        print(n,modo,'nota %.2f'%k,np.ptp(vv,0).round(2).tolist(),round(time.time()-t),'s',flush=True)
        if bom is None or k>bom[0]: bom=(k,vv,F); np.savez_compressed(B+f'bruto2/{n}_mini1.npz',v=vv,f=F,nota=k)
        if k>=mi: break
