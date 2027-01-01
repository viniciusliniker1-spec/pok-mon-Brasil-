import sys,json,numpy as np; exec(open('corta_g.py').read().split("v=lambda")[0])
par=json.load(open('par_g.json')); out=[]
for k,i in par.items():
    k=int(k); ns=rg.F[k].split(); ns=[('velho_'+n if k==4 and n!='steven' else 'megafone' if k==5 and j==0 else n) for j,n in enumerate(ns)]
    im=Image.open(S+f'hi/t/{i}.png').convert('RGB'); im.save('/tmp/claude-0/s/032453793863/scratchpad/tri/_f.png')
    R=rg.corta('/tmp/claude-0/s/032453793863/scratchpad/tri/_f.png',len(ns))
    for n,(a,m,b) in zip(ns,R):
        s=(slice(b[0],b[1]),slice(b[2],b[3])); q=Image.fromarray(np.dstack([a[s],m[s]*255.]).astype('uint8')); q.save(S+f'tri/gente/{n}_f.png'); out.append((n,q))
W=Image.new('RGB',(16*118,6*195),(140,165,150)); from PIL import ImageDraw; d=ImageDraw.Draw(W)
for j,(n,q) in enumerate(out): x,y=j%16*118,j//16*195; q=q.copy(); q.thumbnail((114,178)); W.paste(q,(x+2,y+14),q); d.text((x+2,y),n[:19],fill='black')
W.save('gente.png'); print(len(out),[q.size for _,q in out[:6]])
