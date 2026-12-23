import sys; sys.path.insert(0,'/tmp/claude-0/s/032453793863/scratchpad')
import re,numpy as np
from PIL import Image,ImageDraw
A=sys.argv; sys.argv=['x']
import caminha as c
sp=[]
for f in ('','2','3','4'): sp+=re.findall(r'\[SPECIES_(\w+)\] *=',open(c.G+f'src/data/pokemon/species_info/brasil{f}.h').read())
def folha(sp,out,z=3):
    cols=5; W=Image.new('RGB',(cols*(128*z+24),(-(-len(sp)//cols))*(64*z+26)),(150,200,150)); d=ImageDraw.Draw(W)
    for i,s in enumerate(sp):
        X,Y=i%cols*(128*z+24)+6,i//cols*(64*z+26)+18; d.text((X,Y-14),s,(0,0,0))
        for k,n in enumerate(('front','back')):
            im=Image.open(c.pasta(s)+n+'.png').crop((0,0,64,64)); a=np.array(im)&15; r=im.convert('RGB').resize((64*z,64*z),0); m=Image.fromarray(((a>0)*255).astype('uint8')).resize((64*z,64*z),0)
            x=X+k*(64*z+8); d.rectangle((x-1,Y-1,x+64*z,Y+64*z),outline=(255,0,0)); W.paste(r,(x,Y),m)
    W.save(out)
if __name__=='__main__':
    for i in range(0,len(sp),20): folha(sp[i:i+20],f'v/mold{i//20}.png')
