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
    if st=='D': out[f]=None; continue
    d=open(p,'rb').read(); binf=b'\0' in d[:8000] or f.endswith(('.png','.bin','.pal'))
    if st=='A' or (f.startswith(('graphics/pokemon/','data/layouts/','data/tilesets/')) or any(x in f for x in ('brendan','may.p','groudon','kyogre','rayquaza'))):
        os.makedirs(os.path.dirname(f'{R}/jogo/arquivos/{f}'),exist_ok=True); shutil.copy(p,f'{R}/jogo/arquivos/{f}'); novos.append(f)
    elif binf: ui.append(f)
    else:
        a=g('show',f'{BASE}:{f}').stdout; open('/tmp/_a','wb').write(a)
        out[f]=subprocess.run(['diff','-n','--text','/tmp/_a',p],capture_output=True).stdout.decode('utf-8','surrogateescape')
json.dump({'texto':out,'arte_redesenhada_por_script':ui,'cenario_gerado_por_script':ger},open(f'{R}/jogo/mudancas.json','w',errors='surrogateescape'),ensure_ascii=False,indent=0)
print(len(out),'arquivos de texto,',len(novos),'arquivos nossos,',len(ui),'imagens da base alteradas por script,',len(ger),'cenários gerados')
