"""icones_tipo.py: escreve os nomes dos tipos em português nos ícones de batalha e da Pokédex (a partir do original no git)."""
import os,io,subprocess
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
F={'A':'.##.#..##..######..##..##..#','B':'###.#..##..####.#..##..####.','C':'.##.#..##...#...#...#..#.##.','D':'###.#..##..##..##..##..####.','E':'#####...#...###.#...#...####','F':'#####...#...###.#...#...#...','G':'.##.#..##...#.###..##..#.###','I':'#######','L':'#...#...#...#...#...#...####','M':'#...###.###.#.##.#.##...##...##...#','N':'#..###.###.##.###.###..##..#','O':'.##.#..##..##..##..##..#.##.','P':'###.#..##..####.#...#...#...','Q':'.##.#..##..##..##..##.##.###','R':'###.#..##..####.#.#.#..##..#','S':'.####...#....##....#...####.','T':'#####.#...#...#...#...#...#..','U':'#..##..##..##..##..##..#.##.','V':'#..##..##..##..##..#.##..##.','Z':'####...#..#..#..#...#...####','?':'.##.#..#...#..#..#.......#..'}
F['T']='###'+'.#.'*6
LG={'M':5,'I':1,'T':3}
AC={'É':('E','ag'),'Í':('I','ag'),'Á':('A','ag'),'Ã':('A','til'),'Ç':('C','ced')}
def larg(t): return sum(LG.get(AC.get(c,(c,))[0],4)+1 for c in t)-1
def escreve(p,t,x0,x1,y0,br,so,limpa,base):
    for y in range(*limpa):
        c=p[base,y]
        for x in range(x0-(x0==1),x1+1+(x0==1)): p[x,y]=c
    x=x0+(x1-x0+1-larg(t))//2; on=set()
    for c in t:
        b,a=AC.get(c,(c,None)); w=LG.get(b,4); g=F[b]
        for k,v in enumerate(g):
            if v=='#': on.add((x+k%w,y0+k//w))
        if a=='ag': on|={(x+w//2,y0-2)} if w==1 else {(x+2,y0-2)}
        if a=='til': on|={(x,y0-2),(x+1,y0-2),(x+3,y0-2)}
        if a=='ced': on|={(x+2,y0+7),(x+1,y0+8)}
        x+=w+1
    for a,b in on:
        for q in ((a+1,b),(a,b+1),(a+1,b+1)):
            if q not in on and q[0]<=x1+1: p[q]=so
    for q in on: p[q]=br
def abre(arq): return Image.open(io.BytesIO(subprocess.run(['git','-C',D,'show','fe02bc64:'+arq],capture_output=True,check=True).stdout))
def salva(im,arq): im.save(D+arq,bits=8 if len(im.getpalette())>48 else 4)
B=dict(beauty='BELEZA',bug='INSETO',cool='ESTILO',cute='FOFO',dark='SOMBRA',dragon='DRAGÃO',electric='ELÉTR',fighting='LUTA',fire='FOGO',flying='VOADOR',ghost='FANTAS',grass='PLANTA',ground='TERRA',ice='GELO',poison='VENENO',psychic='PSÍQ',rock='PEDRA',smart='SAGAZ',steel='AÇO',tough='DURO',water='ÁGUA')
if __name__=='__main__':
    for k,t in B.items():
        a=f'res/graphics/battle/type_icons/{k}.png'; im=abre(a); p=im.load(); y=set(p[x,7] for x in range(32))
        escreve(p,t,1,30,4,15,14,(4,12),0 if p[0,7] not in (14,15) else 31); salva(im,a)
    a='res/graphics/pokedex/type_icons.png'; im=abre(a); p=im.load()
    for i,t in enumerate('NORMAL FOGO PLANTA ÁGUA ELÉTRICO PEDRA LUTA FANTASMA TERRA AÇO VENENO INSETO SOMBRIO GELO VOADOR PSÍQUICO DRAGÃO'.split()):
        y=17*i; b=p[1,y]&0xF0; escreve(p,t,4,43,y+4,b|14,b|15,(y+3,y+14),2); 
    salva(im,a)
    # tipo Fada (lugar do ???): placa rosa de FOFO na batalha; célula nova no fim da folha da Pokédex
    im=abre('res/graphics/battle/type_icons/cute.png'); p=im.load(); escreve(p,'FADA',1,30,4,15,14,(4,12),0 if p[0,7] not in (14,15) else 31); salva(im,'res/graphics/battle/type_icons/mystery.png')
    im=abre(a); w,h=im.size; jf=D+'res/graphics/pokedex/type_icons_cell.json'; af=D+'res/graphics/pokedex/type_icons_anim.json'
    import json,copy
    j=json.loads(subprocess.run(['git','-C',D,'show','fe02bc64:res/graphics/pokedex/type_icons_cell.json'],capture_output=True).stdout); an=json.loads(subprocess.run(['git','-C',D,'show','fe02bc64:res/graphics/pokedex/type_icons_anim.json'],capture_output=True).stdout)
    im=Image.open(D+a); n=Image.new('P',(w,h+17),0); n.putpalette(im.getpalette()); n.paste(im,(0,0)); n.paste(im.crop((0,17*15,w,17*16)),(0,h)); p=n.load(); b=p[1,h]&0xF0
    escreve(p,'FADA',4,43,h+4,b|14,b|15,(h+3,h+14),2); salva(n,a)
    c=copy.deepcopy(j['cells'][15]); c['OAM'][0]['Attr2']['CharName']=71; c['OAM'][1]['Attr2']['CharName']=73; j['cells'].append(c); j['cellCount']=19; j['labels'].append('CellAnime22'); j['labelCount']=19; json.dump(j,open(jf,'w'),indent=2)
    s=copy.deepcopy(an['sequences'][16]); s['frameData'][0]['resultId']=18; an['sequences'].append(s); an['animationResults'].append({'resultType':0,'index':18}); an['labels'].append('CellAnime22')
    for k in 'sequenceCount','frameCount','resultCount','labelCount': an[k]+=1
    json.dump(an,open(af,'w'),indent=2)
