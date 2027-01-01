import sys; from PIL import Image
N=sys.argv[2:]; k=7; W=Image.new('RGB',(250*k,310*-(-len(N)//k)),'#9fb6a4')
for i,n in enumerate(N):
    a=Image.open(f'arte/{n}_c.png').convert('RGBA'); a.thumbnail((246,306)); W.paste(a,(i%k*250,i//k*310),a)
W.save(sys.argv[1])
