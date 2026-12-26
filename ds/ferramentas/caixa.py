"""caixa.py: itens das ferramentas (no lugar das HMs) e do Postinho: dados, ícones e registro nas listas."""
import os,re,json
from PIL import Image,ImageDraw
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
I=[('FACAO','Facão','Facões','um','Corta as arvorezinhas que fecham o caminho.'),
('ASA_DELTA','Asa-Delta','Asas-Deltas','uma','Leva você voando a uma cidade já visitada.'),
('JANGADA','Jangada','Jangadas','uma','Navega por rios, lagoas e pelo mar.'),
('ALAVANCA','Alavanca','Alavancas','uma','Ferro comprido que faz as pedras enormes andarem.'),
('LAMPIAO','Lampião','Lampiões','um','Clareia a caverna e corta a neblina.'),
('MARRETA','Marreta','Marretas','uma','Quebra as pedras rachadas do caminho.'),
('CORDA_RAPEL','Corda de Rapel','Cordas de Rapel','uma','Sobe e desce cachoeira sem medo.'),
('BOTA_ESCALADA','Bota de Trilha','Botas de Trilha','uma','Escala paredão de pedra com firmeza.'),
('POSTINHO','Postinho','Postinhos','um','Cura o time todo, em qualquer lugar. Recarrega no Centro Pokémon.')]
import sys; sys.path.insert(0,D+'ferramentas'); import textos as T
p=D+'generated/items.txt'; s=open(p).read()
for i,(k,*_) in enumerate(I): s=s.replace(f'ITEM_UNUSED_{113+i}\n',f'ITEM_{k}\n')
open(p,'w').write(s)
p=D+'generated/vars_flags.txt'; s=open(p).read(); open(p,'w').write(s.replace('VAR_UNUSED_0x4031\n','VAR_POSTINHO_USADAS\n'))
base=json.load(open(D+'res/items/data/vs_seeker.json'))
for k,n,pl,a,d in I:
    L=T.quebra(d,150)[0]; assert len(L)<=3,(k,L)
    j=dict(base,name=n,plural=pl,article=a,description=[x+('\n' if i<len(L)-1 else '') for i,x in enumerate(L)],icon=dict(sprite=k.lower()+'_NCGR',palette=k.lower()+'_NCLR'),gbaID='GBA_ITEM_NONE',fieldUseFunc='ITEM_USE_FUNC_'+k)
    json.dump(j,open(D+f'res/items/data/{k.lower()}.json','w'),ensure_ascii=False,indent=2)
# ícones: desenho em 32x32, cor 0 = fundo
C=dict(k=(41,33,41),w=(246,246,246),g=(172,180,197),G=(106,115,139),b=(148,90,41),B=(98,57,24),r=(222,57,49),R=(148,24,32),y=(255,213,74),o=(238,139,32),v=(74,172,82),V=(32,106,57),a=(82,164,238),A=(41,82,172),l=(222,189,131))
nomes=list(C); pal=[(164,222,106)]+[C[c] for c in nomes]
def novo():
    im=Image.new('P',(32,32),0); im.putpalette(sum(map(list,pal+[(0,0,0)]*(256-len(pal))),[])); return im,ImageDraw.Draw(im)
c=lambda x:nomes.index(x)+1
def contorno(im):
    o=im.copy()
    for y in range(32):
        for x in range(32):
            if im.getpixel((x,y))==0 and any(0<=x+i<32 and 0<=y+j<32 and im.getpixel((x+i,y+j))>1 for i,j in((1,0),(-1,0),(0,1),(0,-1))): o.putpixel((x,y),c('k'))
    return o
def desenho(k):
    im,d=novo()
    P=lambda pts,cor: d.polygon(pts,fill=c(cor)); L=lambda pts,cor,w=1: d.line(pts,fill=c(cor),width=w); E=lambda bb,cor: d.ellipse(bb,fill=c(cor)); R=lambda bb,cor: d.rectangle(bb,fill=c(cor))
    if k=='FACAO':
        P([(12,18),(24,3),(28,4),(28,9),(16,21)],'g'); L([(13,18),(24,4)],'w',2); L([(17,20),(28,9)],'G')
        P([(5,24),(12,17),(16,21),(8,28)],'b'); L([(6,25),(12,19)],'l'); L([(11,17),(16,22)],'y',2); E((8,23,9,24),'y')
    elif k=='ASA_DELTA':
        P([(16,4),(2,16),(9,16),(16,13)],'r'); P([(16,4),(30,16),(23,16),(16,13)],'y'); P([(16,4),(9,16),(16,13)],'o'); P([(16,4),(23,16),(16,13)],'v')
        L([(16,13),(10,25)],'G'); L([(16,13),(22,25)],'G'); L([(9,25),(23,25)],'g',2); L([(4,15),(16,5)],'w')
    elif k=='JANGADA':
        P([(17,2),(17,20),(29,20)],'w'); L([(18,8),(26,19)],'g'); P([(17,14),(17,20),(29,20),(25,15)],'r'); L([(16,2),(16,22)],'B',2)
        for i,y in enumerate((21,23,25)): R((4+i,y,27-i,y),'b'); R((4+i,y+1,27-i,y+1),'l' if i<2 else 'B')
        L([(2,28),(7,27),(12,28),(17,27),(22,28),(29,27)],'a',2)
    elif k=='ALAVANCA':
        L([(7,27),(23,9)],'G',4); L([(6,26),(22,8)],'g',2); P([(21,8),(25,3),(29,4),(29,8),(27,8),(26,6),(24,11)],'g'); P([(4,25),(8,29),(4,29)],'g'); L([(9,23),(15,16)],'r',4); L([(9,22),(14,16)],'w')
    elif k=='LAMPIAO':
        d.arc((8,2,23,18),180,360,fill=c('G'),width=2); R((11,8,20,10),'r'); E((8,10,23,24),'y'); E((12,13,19,23),'o'); E((14,16,17,22),'w'); R((9,23,22,25),'r'); R((7,26,24,28),'R'); L([(9,24),(20,24)],'w'); L([(8,12),(8,23)],'G'); L([(23,12),(23,23)],'G')
    elif k=='MARRETA':
        L([(8,28),(18,14)],'B',5); L([(8,27),(17,14)],'b',3); P([(10,8),(16,3),(28,14),(22,20)],'G'); P([(10,8),(16,3),(19,6),(13,11)],'g'); P([(19,17),(25,11),(28,14),(22,20)],'g'); L([(12,8),(16,5)],'w')
    elif k=='CORDA_RAPEL':
        for r,cor in ((11,'o'),(9,'l'),(7,'o')): d.ellipse((14-r,17-r+1,14+r,17+r-1),outline=c(cor),width=2)
        E((9,13,19,21),'k'); im.paste(0,(10,14,19,21)); L([(20,8),(12,26)],'r',3); d.rounded_rectangle((21,3,29,15),3,outline=c('g'),width=2); L([(22,5),(22,12)],'w'); L([(23,14),(20,18)],'l',2)
    elif k=='BOTA_ESCALADA':
        P([(9,4),(19,4),(20,15),(28,19),(29,24),(8,24)],'b'); P([(9,4),(19,4),(19,7),(9,7)],'l'); R((7,24,29,27),'G'); 
        for x in (8,13,18,23,27): R((x,27,x+1,29),'g')
        for y in (9,12,15): L([(15,y),(20,y+1)],'y')
        L([(10,9),(10,22)],'B')
    elif k=='POSTINHO':
        d.rounded_rectangle((4,9,27,28),3,fill=c('w')); P([(3,13),(8,5),(23,5),(28,13)],'r'); L([(8,6),(22,6)],'o'); R((4,13,27,14),'R'); R((13,16,18,27),'r'); R((10,19,21,23),'r'); R((5,27,26,28),'g'); d.arc((11,0,20,9),180,360,fill=c('G'),width=2)
    return contorno(im)
mb=D+'res/items/icons/meson.build'; s=open(mb).read(); od=D+'res/items/item_icon.order'; o=open(od).read()
fol=Image.new('RGB',(9*68,68),(164,222,106))
for i,(k,*_) in enumerate(I):
    im=desenho(k); f=k.lower(); im.save(D+f'res/items/icons/{f}.png',bits=4); fol.paste(im.convert('RGB').resize((64,64),0),(i*68,2))
    open(D+f'res/items/icons/{f}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n256\r\n'+''.join('%d %d %d\r\n'%t for t in pal+[(0,0,0)]*(256-len(pal))))
    for ext in('png','pal'):
        if f"'{f}.{ext}'" not in s: s=s.replace(f"    'vs_seeker.{ext}',\n",f"    'vs_seeker.{ext}',\n    '{f}.{ext}',\n")
    if f+'.NCGR' not in o: o=o.rstrip('\n')+f'\n{f}.NCGR\n{f}.NCLR\n'
open(mb,'w').write(s); open(od,'w').write(o)
if len(sys.argv)>1: fol.save(sys.argv[1])
