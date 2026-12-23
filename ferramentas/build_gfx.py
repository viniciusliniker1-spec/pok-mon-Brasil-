import colorsys,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
S='/tmp/claude-0/s/032453793863/scratchpad/v2/'; G='/home/user/pokemon-brasil/graphics/pokemon/'
N={'gralhuca':['pinhapio','gralpinha','gralhuca'],'onca':['filhonca','brasonca','oncalor'],'manguebit':['mangueco','parabolejo','manguebit']}
icp=[]
for i in range(6):
    L=open(f'{G}icon_palettes/pal{i}.pal').read().split('\n')[3:19]; icp.append(np.array([list(map(int,l.split())) for l in L]))
def jasc(p,c): open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(x) for x in c))
def shiny(line,c):
    r=[]
    for q,(R,Gc,B) in enumerate(c):
        h,s,v=colorsys.rgb_to_hsv(R/255,Gc/255,B/255); H=h*360
        if q:
            if line=='gralhuca' and 185<H<260 and s>.25: h=275/360   # azul -> roxo
            if line=='onca' and 22<H<62 : h=250/360; s=.28; v=v*.62    # onça-preta
            elif line=='onca' and (H<=22 or H>340) and s>.5: h=(H+190)%360/360  # fogo azul
            if line=='manguebit' and 140<H<230 and s>.15: h=350/360; s=min(1,s*1.35)
        r.append([int(z*255)//8*8 for z in colorsys.hsv_to_rgb(h,s,v)])
    return r
sheet=Image.new('RGB',(9*140,4*140),(232,240,224))
for li,(l,names) in enumerate(N.items()):
    for j,n in enumerate(names):
        d=G+n; os.makedirs(d,exist_ok=True); im=Image.open(S+f'{l}_{j+1}.png'); pal=[tuple(im.getpalette()[k*3:k*3+3]) for k in range(16)]
        a=np.array(im); im.save(d+'/front.png',bits=4)
        b=Image.fromarray(a[:,::-1].copy()); b.putpalette(im.getpalette()); b.save(d+'/back.png',bits=4)   # provisório: frente espelhada
        jasc(d+'/normal.pal',pal); sh=shiny(l,pal); jasc(d+'/shiny.pal',sh)
        rgba=np.array(Image.open(S+f'{l}_{j+1}.png').convert('RGBA')).astype('f4'); ys,xs=np.where(a>0); c=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]; al=c[...,3]/255
        f=[24,28,31][j]/max(al.shape); t=(max(1,round(al.shape[1]*f)),max(1,round(al.shape[0]*f)))
        rz=lambda z:np.array(Image.fromarray(z.astype('f4')).resize(t,Image.BOX)); A=rz(al); P=np.stack([rz(c[...,q]*al) for q in range(3)],-1)/np.maximum(A,1e-3)[...,None]; op=A>.45
        best=None
        for pi,pp in enumerate(icp):
            dd=((P[...,None,:]-pp[None,None,1:])**2).sum(-1); e=dd.min(-1)[op].mean()
            if best is None or e<best[0]: best=(e,pi,dd.argmin(-1)+1)
        e,pi,ix=best; ix=np.where(op,ix,0).astype('u1'); ic=np.zeros((64,32),'u1'); x0=(32-t[0])//2
        ic[31-t[1]:31,x0:x0+t[0]]=ix; ic[64-t[1]:64,x0:x0+t[0]]=ix
        I=Image.fromarray(ic); I.putpalette([int(v) for r in icp[pi] for v in r]); I.save(d+'/icon.png',bits=4); print(n,'icon pal',pi)
        k=li*3+j
        for r,(src,p) in enumerate([(im,pal),(im,sh)]):
            z=src.copy(); z.putpalette([int(v) for q in p for v in q]); z.info['transparency']=0; z=z.convert('RGBA').resize((128,128),0); sheet.paste(z,(k*140+6,r*140+6),z)
        z=I.copy(); z.info['transparency']=0; z=z.convert('RGBA').resize((128,256),0); sheet.paste(z,(k*140+6,2*140+6),z)
sheet.save(S+'sheet.png')
