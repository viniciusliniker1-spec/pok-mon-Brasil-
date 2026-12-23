import re
G='/home/user/pokemon-brasil/src/data/'
T=dict(Fire='Fogo',Water='Água',Electric='Elétrica',Grass='Planta',Ice='Gelo',Fighting='Luta',Poison='Veneno',Ground='Terra',Flying='Voo',Psychic='Psíquica',Bug='Inseto',Rock='Pedra',Ghost='Fantasma',Dragon='Dragão',Dark='Sombria',Steel='Aço',Fairy='Fada',Normal='Normal',Stellar='Estelar')
def ex(x):
    m=re.fullmatch(r'(\w+) Berry',x)
    if m: return 'Fruta '+m[1]
    m=re.fullmatch(r'(TM|HM)(\d+)',x)
    if m: return {'TM':'MT','HM':'MO'}[m[1]]+m[2]
    m=re.fullmatch(r'(\w+) (Gem|Memory|Tera Shard)',x)
    if m and m[1] in T: return {'Gem':'Joia ','Memory':'Memória ','Tera Shard':'Tera '}[m[2]]+T[m[1]]
    return x
d={int(l.split(' ',1)[0]):l.rstrip('\n').split(' ',1)[1] for l in open('it.txt')}; n=[-1]
def r(m): n[0]+=1; return m[1]+(d.get(n[0]) or ex(m[2]))+m[3]
s=open(G+'items.h').read(); s=re.sub(r'(\.name = (?:ITEM_NAME|_|COMPOUND_STRING)\(")([^"]*)("\))',r,s); open(G+'items.h','w').write(s); print(n)
