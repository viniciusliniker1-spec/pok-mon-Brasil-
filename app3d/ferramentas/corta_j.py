exec(open('corta_g.py').read().split("v=lambda")[0]); from scipy import ndimage as nd
import os
a=np.array(Image.open('jogA.png')); 
R=rg.corta(S+'tri/jogA.png',4)
for n,(a,m,b) in zip(('menino_f','menino_c','menina_f','menina_c'),R):
    s=(slice(b[0],b[1]),slice(b[2],b[3])); Image.fromarray(np.dstack([a[s],m[s]*255.]).astype('uint8')).save(f'gente/{n}.png'); print(n,m[s].shape)
