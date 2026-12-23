# Sprites de mapa dos lendários e arte da tela de título, gerados a partir dos sprites de batalha
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import struct,sys
G='/home/user/pokemon-brasil/graphics/'
def rd(s):
    i=Image.open(G+f'pokemon/{s}/front.png'); return i,i.getpalette()[:48]
def small(i,n):
    """reduz por maioria de cor, mantendo o contorno"""
    bb=Image.eval(i.convert('L').point(lambda v:v),lambda v:v)
    m=i.point(lambda v:1 if v else 0,'1'); i=i.crop(m.getbbox()); w,h=i.size; k=max(w,h)/n
    W,H=max(1,int(w/k)),max(1,int(h/k)); o=Image.new('P',(n,n),0); px=i.load(); q=o.load()
    p=i.getpalette()
    for y in range(H):
        for x in range(W):
            c={}
            a=[px[u,v] for v in range(int(y*k),max(int(y*k)+1,int((y+1)*k))) for u in range(int(x*k),max(int(x*k)+1,int((x+1)*k))) if u<w and v<h]
            z=[t for t in a if t]
            if len(z)*2>=len(a) and z:
                q[x+(n-W)//2,y+n-H]=max(set(z),key=z.count)
    return o
def pal(p,arq):
    open(arq,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(p[3*k:3*k+3]) for k in range(16)))
def save(o,p,arq):
    o.putpalette(p); o.save(arq,bits=4)
O=G+'object_events/'
def flip(i): return i.transpose(0)
def shift(i,d):
    o=Image.new('P',i.size,0); o.paste(i,(0,d)); return o
for s,nome,lado in [('curupiro','groudon',True),('iarapema','kyogre',False)]:
    i,p=rd(s); m=small(i,32); W=Image.new('P',(128,32),0)
    l=flip(m) if lado else m
    for k,f in enumerate([m,shift(m,-1),l,shift(l,-1)]): W.paste(f,(k*32,0))
    save(W,p,O+f'pics/pokemon_old/{nome}.png'); pal(p,O+f'palettes/{nome}.pal')
    pal([min(255,v//2+60) for v in p],O+f'palettes/{nome}_reflection.pal')
i,p=rd('sacirol'); m=small(i,32); W=Image.new('P',(32*9,32),0)
for k in range(9): W.paste(shift(m,-(k%3>0)) ,(k*32,0))
save(W,p,O+'pics/pokemon_old/sacirol.png'); pal(p,O+'palettes/sacirol.pal')
i,p=rd('aeroara'); m=small(i,40); W=Image.new('P',(320,64),0)
c=Image.new('P',(64,64),0); c.paste(m,(12,20))
for k in range(4): W.paste(shift(c,-(k>1)-(k>2)),(k*64,0))
W.paste(i,(256,0)); save(W,p,O+'pics/pokemon_old/rayquaza_cutscene.png'); save(c,p,O+'pics/pokemon_old/rayquaza_still.png'); pal(p,O+'palettes/aeroara.pal')
# título
i,p=rd('aeroara'); E=4
a=i.point(lambda v:255 if v else 0).convert('L'); a=Image.eval(i.convert('RGB').convert('L'),lambda v:0); 
px=i.load(); a=Image.new('L',(64,64)); d=Image.new('L',(64,64))
for y in range(64):
    for x in range(64):
        c=px[x,y]
        if c: a.putpixel((x,y),255); 
        r=p[3*c:3*c+3]
        if c and sum(r)>640: d.putpixel((x,y),255)
def big(m,t):
    # recorta 64x~46 do corpo e amplia
    m=m.resize((280,280),Image.BICUBIC).filter(ImageFilter.GaussianBlur(2.2)); return m.point(lambda v:255 if v>t else 0)
A=big(a,120); D=big(d,150)
g=[10]*2+[9]*3+[8]*3+[7]*3+[6]*3+[5]*3+[4]*2+[3]*1
T=Image.new('P',(240,160))
for y in range(160):
    b=y//8
    for x in range(240):
        v=g[b]
        if b+1<20 and g[b+1]!=v and y%8 in(4,6,7): v=g[b+1]
        X,Y=x+18,y+2
        if A.getpixel((X,Y)): v=15 if D.getpixel((X,Y)) else 11
        T.putpixel((x,y),v)
P=Image.open(G+'title_screen/rayquaza.png').getpalette()
c=i.convert('RGB')
e=[(x,y) for y in range(26) for x in range(26) if (lambda r:r[0]>190 and r[1]>140 and r[2]<120)(c.getpixel((x,y)))]; print('olho',e)
k=280/64
for x,y in e: ImageDraw.Draw(T).ellipse((x*k-18-1,y*k-2-1,x*k-18+k+1,y*k-2+k+1),fill=15)
tiles={bytes(64):0}; L=[Image.new('P',(8,8),0)]; tm=[14<<12]*1024
for ty in range(20):
    for tx in range(30):
        t=T.crop((tx*8,ty*8,tx*8+8,ty*8+8)); ok=None
        for f in range(4):
            u=t
            if f&1:u=u.transpose(0)
            if f&2:u=u.transpose(1)
            if u.tobytes() in tiles: ok=tiles[u.tobytes()]|f<<10;break
        if ok is None: ok=len(L); tiles[t.tobytes()]=ok; L.append(t)
        tm[ty*32+tx]=ok|14<<12
print('tiles',len(L)); assert len(L)<=416
h=(len(L)+15)//16*8; S=Image.new('P',(128,h))
for k,t in enumerate(L): S.paste(t,(k%16*8,k//16*8))
S.putpalette(P[:48]); S.save(G+'title_screen/rayquaza.png',bits=4)
open(G+'title_screen/rayquaza.bin','wb').write(struct.pack('<1024H',*tm))
# faixa "versão"
v=Image.open(G+'title_screen/emerald_version.png'); vp=v.getpalette()[:48]; print([tuple(vp[k:k+3]) for k in range(0,48,3)])
M=Image.new('L',(128*4,32*4)); R=ImageDraw.Draw(M); F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def txt(t,y,z,cor,st):
    f=ImageFont.truetype(F,z); R.text((256,y),t,font=f,fill=cor,anchor='mm',stroke_width=st,stroke_fill=128)
txt('PINDORAMA',38,78,255,8); txt('VERSÃO BRASIL',102,40,255,7)
M=M.resize((128,32),Image.LANCZOS)
bg=v.getpixel((0,0)); lum=[sum(vp[k:k+3]) for k in range(0,48,3)]
cand=[k for k in range(16) if k!=bg]; br=max(cand,key=lambda k:lum[k]); es=min(cand,key=lambda k:lum[k])
print(bg,br,es)
o=Image.new('P',(128,32),bg)
for y in range(32):
    for x in range(128):
        q=M.getpixel((x,y)); o.putpixel((x,y), bg if q<50 else es if q<185 else br)
o.putpalette(v.getpalette()); o.save(G+'title_screen/emerald_version.png')
Z=Image.new('RGB',(960,700)); 
T.putpalette(P); Z.paste(T.convert('RGB').resize((480,320),0),(0,0)); Z.paste(o.convert('RGB').resize((512,128),0),(0,330))
for k,(n,y) in enumerate([('groudon',470),('kyogre',540),('sacirol',610)]): 
    q=Image.open(O+f'pics/pokemon_old/{n}.png').convert('RGB'); Z.paste(q.resize((q.width*2,64),0),(0,y))
q=Image.open(O+'pics/pokemon_old/rayquaza_cutscene.png').convert('RGB'); Z.paste(q,(500,0)); Z.save('/tmp/claude-0/s/032453793863/scratchpad/v/lend.png')
