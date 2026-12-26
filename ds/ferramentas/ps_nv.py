"""ps_nv.py: troca 'HP' por 'PS' nas barras de vida (desenho de 11x4 pixels, dois tons)"""
import glob,os,io,subprocess,numpy as np
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
B=lambda s:np.array([[c=='1' for c in r] for r in s.split()])
HP=B('11011011111 11111011011 11111011111 11011011000'); PS=B('11111011111 11011011100 11111000111 11000011111')
def acha(a):
    r=[]; h,w=a.shape
    for y in range(h-3):
        for x in range(w-10):
            c,d=a[y,x],a[y+3,x]
            if a[y,x+1]!=c or a[y+1,x]!=c or a[y+2,x]!=d or a[y+3,x+1]!=d: continue
            p=a[y:y+4,x:x+11]; cor=np.array([[c],[c],[d],[d]])
            if ((p==cor)==HP).all(): r.append((y,x))
    return r
if __name__=='__main__':
    for p in sorted(glob.glob(D+'res/graphics/**/*.png',recursive=True))+[D+'res/fonts/font_special_chars.png']:
        i=Image.open(p); 
        if i.mode not in 'PL' or i.width*i.height>200000: continue
        a=np.array(i); r=acha(a)
        if not r: continue
        for y,x in r:
            q=a[y:y+4,x:x+11]; c=np.array([[a[y,x]],[a[y,x]],[a[y+3,x]],[a[y+3,x]]]); f=np.full((4,11),0)
            f=np.array([[next((int(q[l,k]) for k in sorted(range(11),key=lambda k:abs(k-j)) if not HP[l,k]),0) for j in range(11)] for l in range(4)]); q[:]=np.where(PS,c,f)
        print(p[len(D):],i.mode,r)
        if i.mode=='P': o=Image.fromarray(a); o.putpalette(i.getpalette()); o.save(p,**({'bits':4} if a.max()<16 else {}))
        else: o=Image.fromarray((15-a//17).astype('u1')); o.putpalette([v for k in range(16) for v in [255-17*k]*3]); o.save(p,bits=4)
    # 'Lv' -> 'Nv' nas três peças de nível (mulher, homem, sem sexo): topo nos quadros 60..65, base nos 72..77
    p=D+'res/graphics/battle/healthbox/healthbox_parts.png'; i=Image.open(p); a=np.array(i); N=['e2fe2','ee2e2','eeee2','e2ee2','e22e2','e2fe2','22f22']
    for k in range(3):
        for y,l in enumerate(N,5):
            for x,c in enumerate(l,6): X=(60 if y<8 else 72)*8+k*16+x; a[y%8,X]=int(c,16) if c!='f' else 15
    o=Image.fromarray(a); o.putpalette(i.getpalette()); o.save(p,bits=4)
