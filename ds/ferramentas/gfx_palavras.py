"""gfx_palavras.py: palavras desenhadas nos gráficos (POKéDEX BRASIL, BOLSA...). Parte sempre do original no git."""
import sys,os,io,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nitro import *
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
L=dict(B='###. #### ##.# ##.# ###. #### ##.# ##.# #### ###.',R='###. #### ##.# ##.# ###. #### ##.# ##.# ##.# ##.#',A='.##. #### ##.# ##.# ##.# #### #### ##.# ##.# ##.#',S='.### #### ##.. ##.. ###. .### ..## ..## #### ###.',I='## '*10,
 L='##.. '*8+'#### ####',N='##..## ##..## ###.## ###.## ###### ###### ##.### ##.### ##..## ##..##',C='.### #### ##.. ##.. ##.. ##.. ##.. ##.. #### .###',O='.##. #### ##.# ##.# ##.# ##.# ##.# ##.# #### .##.')
L.update(P='###. #### ##.# ##.# #### ###. ##.. ##.. ##.. ##..',K='##.# ##.# ##.# ###. ##.. ##.. ###. ##.# ##.# ##.#',D='###. #### ##.# ##.# ##.# ##.# ##.# ##.# #### ###.',E='#### #### ##.. ##.. ###. ###. ##.. ##.. #### ####',X='##.# ##.# ##.# ###. .#.. .#.. ###. ##.# ##.# ##.#')
L['é']='..## .##. .... .##. #### ##.# #### ##.. #### .###'
def escreve(t,esp=2,larga=0):
    c=[]
    for x in t:
        if x==' ': c.append(np.zeros((10,2),bool)); continue
        g=np.array([[k=='#' for k in r] for r in L[x].split()])
        if g.shape[1]==4 and x!='é': g=np.concatenate([g[:,:2]]+[g[:,1:2]&g[:,2:3]]+[g[:,2:]],1); g[:,3]|=g[:,4]&(g.sum(1)>2) # miolo mais aberto
        c+= [g,np.zeros((10,esp),bool)]
    return np.concatenate(c[:-1],1)
def ab(p): 
    i=Image.open(io.BytesIO(subprocess.check_output(['git','-C',D,'show','fe02bc64:'+p]))); return i,np.array(i)
if __name__=='__main__':
    from scipy import ndimage as nd
    p='res/graphics/pokedex/scroll_main_background.png'; i,a=ab(p)
    for t,y,cor,som,fundo in(('POKéDEX BRASIL',6,12,13,10),('POKéDEX NACIONAL',30,12,13,8)):
        a[y-1:y+11,131:221]=fundo; g=escreve(t,1); x=176-g.shape[1]//2; z=np.zeros_like(a,bool); z[y:y+10,x:x+g.shape[1]]=g; a[nd.binary_dilation(z,np.ones((3,3)))]=som; a[z]=cor; print(t,g.shape[1])
    o=Image.fromarray(a); o.putpalette(i.getpalette()); o.save(D+p); o.convert('RGB').crop((112,0,256,48)).resize((1152,384),0).save(sys.argv[1]) if len(sys.argv)>1 else 0

    # bolsa: o azulejo é usado uma vez só, dá para redesenhar direto
    q='res/graphics/bag/'; i,a=ab(q+'bag_ui_main_tileset.png'); a=15-a//17; m=mapa(open(D+q+'bag_ui_main.NSCR','rb').read())
    def onde(x,y): k=int(m[y//8,x//8])&1023; return k//32*8+y%8,k%32*8+x%8
    def poe(t,x0,x1,y0,cor,som,fundo,esp):
        g=escreve(t,esp); x=(x0+x1-g.shape[1])//2; z=np.zeros((12,x1-x0),bool); z[1:11,x-x0:x-x0+g.shape[1]]=g; s=nd.binary_dilation(z,np.ones((3,3)))
        for y in range(12):
            for c in range(x1-x0): a[onde(x0+c,y0-1+y)]=cor if z[y,c] else som if s[y,c] and som is not None else fundo(y0-1+y)
    b0={y:int(a[onde(5,y)]) for y in range(3,16)}
    poe('BOLSA',5,53,5,8,0xd,lambda y:b0[y],2); poe('BOLSO',56,96,126,6,None,lambda y:8,2)
    o=Image.fromarray(a.astype('u1')); o.putpalette([v for k in range(16) for v in [255-17*k]*3]); o.save(D+q+'bag_ui_main_tileset.png',bits=4)
