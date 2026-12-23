from mapa import *
def painel(ids,out,W=1400):
    ims=[desenha(i) for i in ids]; x=y=hh=0; P=[]
    for i in ims:
        if x+i.width>W: x=0; y+=hh+6; hh=0
        P.append((i,x,y)); x+=i.width+6; hh=max(hh,i.height)
    w=Image.new('RGB',(W,y+hh)); [w.paste(i,(a,b)) for i,a,b in P]; w.save(out)
if __name__=='__main__': painel(['LAYOUT_'+x for x in sys.argv[2:]],sys.argv[1])
