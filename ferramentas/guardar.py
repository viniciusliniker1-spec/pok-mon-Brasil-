"""guardar.py JOGO REPO: grava em REPO/jogo só as linhas novas do nosso jogo (formato `diff -n`), sem o texto da base,
e copia para REPO/jogo/arquivos os arquivos novos e as imagens que nós fizemos."""
import subprocess,sys,os,shutil,json
J,R=sys.argv[1:3]; BASE='09791b20'
g=lambda *a,**k:subprocess.run(['git','-C',J,*a],capture_output=True,**k)
out={}; novos=[]; ui=[]; ger=[]
if os.path.isdir(f'{R}/jogo/arquivos'): shutil.rmtree(f'{R}/jogo/arquivos')
for l in g('diff','--name-status','--no-renames',BASE,'HEAD',text=True).stdout.splitlines():
    st,f=l.split('\t'); p=f'{J}/{f}'
    if f=='BRASIL.md': continue
    if st=='M' and (f.startswith(('data/tilesets/','data/layouts/')) and f.endswith(('.pal','.png','.bin')) or f.startswith('graphics/field_effects/palettes/')): ger.append(f); continue  # refeitos por relva.py, mapas_br.py, pedra.py, porto.py, ilha.py e faisca.py
    if f.startswith(tuple(f'data/tilesets/secondary/{d}/' for d in('nova_faisca','faisca_rotas','faisca_sul'))): ger.append(f); continue  # criados por faisca.py
    if f.startswith(('data/tilesets/secondary/casa_','data/layouts/Casas/')): ger.append(f); continue  # criados por casas.py
    if st=='D': out[f]=None; continue
    d=open(p,'rb').read(); binf=b'\0' in d[:8000] or f.endswith(('.png','.bin','.pal'))
    if st=='A' or (f.startswith(('graphics/pokemon/','data/layouts/','data/tilesets/','graphics/trainers/','graphics/object_events/pics/dolls/','graphics/birch_speech/birch')) or any(x in f for x in ('brendan','may.p','groudon','kyogre','rayquaza'))):
        os.makedirs(os.path.dirname(f'{R}/jogo/arquivos/{f}'),exist_ok=True); shutil.copy(p,f'{R}/jogo/arquivos/{f}'); novos.append(f)
    elif binf: ui.append(f)
    else:
        a=g('show',f'{BASE}:{f}').stdout; open('/tmp/_a','wb').write(a)
        out[f]=subprocess.run(['diff','-n','--text','/tmp/_a',p],capture_output=True).stdout.decode('utf-8','surrogateescape')
json.dump({'texto':out,'arte_redesenhada_por_script':ui,'cenario_gerado_por_script':ger},open(f'{R}/jogo/mudancas.json','w',errors='surrogateescape'),ensure_ascii=False,indent=0)
print(len(out),'arquivos de texto,',len(novos),'arquivos nossos,',len(ui),'imagens da base alteradas por script,',len(ger),'cenários gerados')
# menus, fontes e título: guarda só os pixels que mudaram em relação à base
import numpy as np,io
from PIL import Image
px={}
for f in ui:
    if not f.endswith('.png') or not f.startswith(('graphics/fonts','graphics/party_menu','graphics/pokedex','graphics/pokenav','graphics/summary','graphics/title','graphics/trainer_card','graphics/naming_screen','graphics/shop')): continue
    a=Image.open(io.BytesIO(g('show',f'{BASE}:{f}').stdout)); b=Image.open(f'{J}/{f}'); A,B_=np.array(a),np.array(b)
    if a.mode!=b.mode or a.getpalette()!=b.getpalette(): print('paleta/modo diferente',f,a.mode,b.mode,a.size,b.size)
    if A.shape!=B_.shape: print('tamanho diferente',f,A.shape,B_.shape); h=np.zeros_like(B_); m=tuple(slice(0,min(p,q)) for p,q in zip(A.shape,B_.shape)); h[m]=A[m]; A=h
    i=np.flatnonzero(A!=B_); px[f+'|i']=i.astype(np.uint32); px[f+'|v']=B_.ravel()[i]; px[f+'|s']=np.array(B_.shape); px[f+'|p']=np.array(b.getpalette() or [],np.uint8)
np.savez_compressed(f'{R}/jogo/pixels.npz',**px); print(len(px)//4,'imagens de menu guardadas como pixels')
