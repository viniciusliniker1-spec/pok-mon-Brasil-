import os,sys; from assa import *; from multiprocessing import Pool
def g(n):
    for l in 'fc':
        p=S+f'arte0/{n}_{l}.png'; im=np.asarray(Image.open(p)); im=np.pad(im,((8,8),(8,8),(0,0))); o=lisa(im,True); 
        if o is im: continue
        t=S+f'arte/{n}_{l}.tmp.png'; Image.fromarray(o).save(t); os.replace(t,S+f'arte/{n}_{l}.png')
    return n
if __name__=='__main__':
    N=[x[:-6] for x in sorted(os.listdir(S+'arte0')) if x.endswith('_f.png') and not os.path.exists(S+f'bruto/{x[:-6]}_mini1.npz')]
    with Pool(2) as p: print(len(p.map(g,N)))
