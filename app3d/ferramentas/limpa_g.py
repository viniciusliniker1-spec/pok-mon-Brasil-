import glob,numpy as np; from PIL import Image,ImageDraw; from scipy import ndimage as nd
S='/tmp/claude-0/s/032453793863/scratchpad/tri/'; P=[]
for f in sorted(glob.glob(S+'gente/*_[fc].png')):
    im=np.asarray(Image.open(f)).astype(float); c=im[...,:3]; a=im[...,3]>127; H,W=a.shape; y=np.arange(H)[:,None]
    mg=np.minimum(c[...,0],c[...,2])-c[...,1]; sat=mg/(c.max(-1)+1)
    d=nd.distance_transform_edt(np.pad(a,1))[1:-1,1:-1]
    # sombra no fundo magenta: roxo forte, na faixa dos pés
    so=a&(sat>.62)&(y>H*.9); so=nd.binary_dilation(so,iterations=1)&(sat>.4)&a&(y>H*.9)
    fr=a&(sat>.7)&(c.max(-1)>120)&(d<5)        # franja do fundo
    a2=a&~so&~fr; L,k=nd.label(a2,np.ones((3,3))); ar=nd.sum(a2,L,range(1,k+1)); g=1+int(np.argmax(ar)); dist=nd.distance_transform_edt(L!=g)
    for s,(q,sl) in enumerate(zip(ar,nd.find_objects(L)),1):
        if s==g: continue
        m=L[sl]==s; perto=dist[sl][m].min(); lado=sl[1].start<=1 or sl[1].stop>=W-1
        if q<40 or (lado and q<.02*ar[g-1]) : a2[sl]&=~m
    o=np.dstack([c,nd.gaussian_filter(a2*255.,.6)*a2]).clip(0,255).astype('uint8'); ys,xs=np.where(a2); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; Image.fromarray(o).save(f.replace('gente/','genteok/')); P.append((f.split('/')[-1][:-4],o,so.sum()))
W=Image.new('RGB',(16*118,6*195),(140,165,150)); D=ImageDraw.Draw(W)
for j,(n,o,_) in enumerate(P): x,y=j%16*118,j//16*195; q=Image.fromarray(o); q.thumbnail((114,178)); W.paste(q,(x+2,y+14),q); D.text((x+2,y),n[:19],fill='black')
W.save(S+'gente2.png')
