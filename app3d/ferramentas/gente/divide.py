import numpy as np; from PIL import Image; from scipy import ndimage as nd
A='arte/'; T=[('twins',.5,'twin1',0),('interviewer',.47,'reporter',0),('interviewer',.47,'cameraman',1),('old_couple',.53,'vovo_m',0),('old_couple',.53,'vovo_f',1),('sis_and_bro',.49,'irma',0),('sis_and_bro',.49,'irmao',1),('sr_and_jr',.62,'professora',0)]
Z=Image.new('RGB',(8*200,260),(140,165,150))
for i,(p,c,n,l) in enumerate(T):
    for s in 'fc':
        a=np.asarray(Image.open(f'arte_sobra/{p}_{s}.png')).copy(); W=a.shape[1]; x=int(W*c); m=a[...,3]>127
        L,k=nd.label(m); lado=(l==0)==(s=='f')   # nas costas, a figura troca de lado
        if s=='c': x=W-x
        q=np.zeros_like(m); q[:,:x] = m[:,:x]*lado; q[:,x:]=m[:,x:]*(not lado)
        L,k=nd.label(q); ar=nd.sum(q,L,range(1,k+1)); q=L==1+np.argmax(ar); a[...,3]=np.where(q,a[...,3],0); ys,xs=np.where(q); im=Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1]); im.save(A+f'{n}_{s}.png')
        if s=='f': im.thumbnail((190,250)); Z.paste(im,(i*200,5),im)
Z.save('../div.png')
