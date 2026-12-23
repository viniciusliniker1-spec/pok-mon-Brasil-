# trilha.py: gera a trilha brasileira (MIDI) do Pokémon Brasil.
# Três origens, sempre declaradas em ORIGEM: 'trad' (cantiga tradicional), 'dp' (autor morto há 70 anos ou mais) e 'orig' (tema novo, no gênero da região).
import re,json,struct,sys,os,math
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
# ---------- temas originais: duração em semicolcheias, escritos em Dó maior / Lá menor ----------
O={}
def o(id,titulo,reg,gen,q,som,tr,ca,A,cb,B): O[id]=dict(t=titulo,reg=reg,gen=gen,q=q,som=som,tr=tr,ca=ca.split(),A=A,cb=cb.split(),B=B,or_='orig')
o('vanerao','Vanerão do Planalto','SU','vanerao',136,'sanfona',5,'C C G7 G7 G7 G7 C C','G2c2e2c2|g2e2c2e2|f2d2B2d2|g4f2d2|f2d2B2G2|A2B2c2d2|e2c2d2e2|c4z4','F F C C G7 G7 C C','a2f2c2f2|a2a2g2f2|g2e2c2e2|g4e4|f2e2d2c2|B2A2G2B2|c2e2d2B2|c4z4')
o('chamame','Chamamé da Fronteira','SU','chamame',164,'sanfona',0,'Am Am Dm Dm E7 E7 Am Am','e4c2A2c2e2|a6g2e4|f4d2A2d2f2|a6f2d4|e4B2^G2B2d2|f6e2d4|c4e2c2B2c2|A8z4','F F C C E7 E7 Am Am',"c'6b2a4|a4f4c4|g6f2e4|e4c4G4|d4e4f4|^g4e4d4|c4B4c4|A8z4")
o('milonga','Milonga do Fogo de Chão','SU','milonga',84,'violao',-5,'Am Am E7 E7 E7 E7 Am Am','A3c3e2|e3d1c2B2|B3d3f2|f3e1d2c2|^G3B3d2|d1c1B2A2^G2|A3c3B2|A6z2','Dm Dm Am Am E7 E7 Am Am','f3a3f2|d3e1f2d2|e3a3e2|c3d1e2c2|B3e3d2|c2B2A2^G2|A2E2A2B2|A6z2')
o('xotegaucho','Xote da Serra','SU','xote',80,'sanfona',2,'C C G7 G7 F C G7 C','e3e1g2e2|c4G4|d3d1f2d2|B4G4|f3f1a2f2|e2d2c2B2|A2c2B2d2|c4z4','F F C C G7 G7 G7 C',"a3a1c'2a2|f4c4|g3g1c'2g2|e4c4|d3e1f2d2|B2c2d2e2|f2e2d2B2|c4z4")
o('rancheira','Rancheira do Chimarrão','SU','valsa',156,'sanfona',7,'C C G7 G7 G7 G7 C C','G4c4e4|g6e2c4|B4d4f4|a6f2d4|g4f4d4|B4c4d4|e4g4e4|c8z4','F F C C G7 G7 C C',"c'4a4f4|a6g2f4|g4e4c4|e6d2c4|f4e4d4|g4B4d4|c4e4B4|c8z4")
o('bugio','Bugio do Mato','SU','bugio',112,'sanfona',3,'Am E7 E7 Am Am E7 E7 Am','A2A1c1e2c2|B2^G2E4|B2B1d1f2d2|c2A2E4|A1B1c1d1e2a2|^g2e2d2B2|d2c1B1A2^G2|A4z4','C G7 G7 C F Am E7 Am','g2g1e1c2e2|d2B2G4|f2f1d1B2d2|e2c2G4|a2a1f1c2f2|e2c2A2c2|B2e2d1c1B2|A4z4')
o('chimarrita','Chimarrita da Lagoa','SU','vanerao',104,'flauta',5,'C G7 G7 C C G7 G7 C','c2c1d1e2c2|d2d1e1f2d2|B2B1c1d2f2|e4c4|g2g1f1e2g2|f2f1e1d2f2|e2d2B2d2|c4z4','F F C C G7 G7 C C',"f2a2a2g1f1|c'4a4|e2g2g2f1e1|g4e4|d2f2f2e1d1|B2d2g2f2|e2c2d2B2|c4z4")
o('polcagalpao','Polca do Galpão','SU','polca',124,'sanfona',-2,'C G7 G7 C C F G7 C',"c1d1e1f1g2g2|a1g1f1e1d4|d1e1f1g1a2a2|g1f1e1d1c4|e2g2c'2g2|a2f2d4|g2f2B2d2|c2c2c4",'F C G7 C F C G7 C',"c'2a1c'1a2f2|g2e1g1e2c2|f2d1f1d2B2|e2g2c4|c'2a1c'1a2f2|g2e1g1e2c2|d2B2G2B2|c2e2c4")
o('fandango','Fandango Caiçara','SU','fandango',108,'rabeca',2,'C C Bb C C C Bb C','G2c2c1d1e2|f2e1d1e4|d2_B2_B1c1d2|e2d1c1c4|g2g2f1e1d2|f2e1d1e4|d2_B2c1d1_B2|c4z4','C F Bb C C F Bb C','g2e2c1e1g2|a2g1f1g4|f2d2_B1d1f2|g2f1e1e4|e2c2c1d1e2|f2f1e1d4|_B2d2f1e1d2|c4z4')
O['balaio']=dict(t='Balaio (variações sobre a cantiga)',reg='SU',gen='xote',q=92,som='sanfona',tr=5,or_='trad',ca='C G7 G7 C C G7 G7 C'.split(),A='c3c1d2e2|f1f2d1B2G2|d3d1e2f2|g1g2e1c2G2|c3c1d2e2|f1f2d1B2G2|A2B2c2d2|c4z2G2',cb='C G7 F C C F G7 C'.split(),B="e2e2g2e2|d1d2c1d4|f2f2a2f2|e1e2d1e4|g2g2c'2g2|a1a2g1f4|e2c2d2B2|c4z4")
o('catira','Catira do Terreiro','CO','catira',96,'viola',2,'C G7 G7 C C F G7 C','e2e2e1d1c2|d2d2f4|d2d2d1c1B2|c2c2e4|g2g2g1f1e2|f2f2a4|g1f1e1d1c2B2|c4z4','F F G7 C Dm C G7 C',"c'2c'2b1a1g2|a2a2f4|g2g2f1e1d2|e2e2c4|d2e2f2a2|g2e2c4|d1e1f1d1B2d2|c4z4")
o('cururu','Cururu da Viola de Cocho','CO','cururu',88,'viola',9,'C C F C F C G C','G2G1A1G2E2|G2A1G1E4|G2G1A1c2A2|G2E1D1C4|c2c1d1c2A2|G2A1G1E4|D2E1G1A2G2|E2D2C4','C F F C F C G C','e2e1d1c2d2|e2d1c1A4|c2c1A1G2A2|c2A1G1E4|A2A1c1A2G2|E2G1A1G4|D2E1G1E2D2|C4z4')
o('siriri','Siriri do Pantanal','CO','siriri',138,'flauta',2,'C C G7 G7 C C G7 C',"g4e2g4e2|a4g2e6|f4d2f4d2|g4f2d6|e4c2e4g2|c'4a2g6|f4d2B4d2|c6z6",'F C Dm C F C G7 C',"c'6a4c'2|a4g2e6|d6f4a2|g4e2c6|A4c2f4a2|g4e2c6|d4B2G4B2|c6z6")
o('guarania','Guarânia do Rio Paraguai','CO','guarania',96,'harpa',2,'Am Am Dm Dm E7 E7 E7 Am','E4A4B4|c8B2c2|d4f4e4|d8z4|B4e4d4|^G8A2B2|c4B4^G4|A8z4','Am Am Dm Dm E7 Am E7 Am',"c'4b4a4|a4e4z4|a4g4f4|f4d4z4|e4f4d4|c4B4A4|^G4B4e4|A8z4")
o('rasqueado','Rasqueado Cuiabano','CO','siriri',156,'sanfona',0,'C C Dm Dm G7 G7 G7 C','e2f2g2e4c2|g6e6|f2g2a2f4d2|a6f6|g2f2e2d4B2|f6d6|e2d2c2B4d2|c6z6','F F C C Dm G7 G7 C',"c'4c'2b2a2g2|a6f6|g4g2f2e2d2|e6c6|f4f2e2d2c2|B6d6|g2f2d2B4d2|c6z6")
o('chamamepan','Chamamé Pantaneiro','CO','chamame',168,'sanfona',-3,'C F Dm C G7 G7 C C',"g4e2c2e2g2|c'6b2a4|a4f2d2f2a2|g6f2e4|f4d2B2d2f2|a6g2f4|e4g2e2d2c2|c8z4",'F F C C Dm C G7 C',"c'4a4f4|a6g2f4|g4e4c4|e6d2c4|d4f4a4|g4e4c4|d4B4G4|c8z4")
o('moda','Moda de Viola do Cerrado','CO','moda',69,'viola',4,'C C C G7 G7 G7 G7 C','G2c2d2e2|e3d1c4|e2f2g2f2|f3e1d4|d2g2f2e2|d3c1B4|G2B2d2f2|e3d1c4','F C G7 C F G7 G7 C','a3g1f2a2|g3e1c4|f3e1d2f2|e3c1G4|A2c2f2e2|d3c1B4|G2B2d2B2|c6z2')
o('folia','Folia do Divino','CO','folia',104,'rabeca',5,'C C G7 C C F G7 C',"c2e2g2g2|a2g1f1e4|g2f1e1d2f2|e4c4|c2e2g2c'2|a2c'1a1g4|f2e1d1B2d2|c4z4",'Am C F C Dm C G7 C',"c'4b2a2|g2a1g1e4|a4g2f2|e2f1e1c4|d2d2e2f2|g2e2c4|d2f1d1B2G2|c4z4")
o('cavalhada','Cavalhada de Mouros e Cristãos','CO','marcha',112,'trompete',-2,'C C G7 G7 C F G7 C','G1G1c2c2e2|g4e2c2|f2f1e1d2f2|g4z2G2|c2c2e2g2|a2g1f1e2c2|d2g2B2d2|c4z4','C C G7 G7 F C G7 C',"e1f1g2g2a2|g4e4|d1e1f2f2g2|f4d4|c'2c'1b1a2f2|g2g1f1e2c2|d2f2e2d2|c4c4")
o('mascarados','Dança dos Mascarados','CO','polca',118,'trompete',0,'C C Dm Dm G7 G7 G7 C','e1e1e2g2e2|c2e2g4|f1f1f2a2f2|d2f2a4|g1g1g2b2g2|f2d2B4|c2B1c1d2B2|c2e2c4','F C F C Dm G7 G7 C',"c'2a2a1b1c'2|g2e2e4|a2f2f1g1a2|e2c2c4|d2f1e1d2c2|B2d1c1B2A2|G2A2B2d2|c2e2c4")
o('carimbo','Carimbó do Ver-o-Rio','NO','carimbo',122,'flauta',2,'C C G7 C C C G7 C',"c1c1e1g1z1g1e2|g1a1g1e1c2z2|d1d1f1a1z1a1f2|g1f1d1B1c2z2|c1c1e1g1z1g1e2|g1a1c'1a1g2z2|f1f1d1B1z1B1d2|c2e2c2z2",'F C G7 C F C G7 C',"c'2a1c'1z1a1f2|g2e1g1z1e1c2|f2d1f1z1d1B2|c1d1e1f1g2z2|c'2a1c'1z1a1f2|g2e1g1z1e1c2|d1d1f1d1B1G1B2|c2c2c2z2")
o('siria','Siriá do Camarão','NO','carimbo',134,'sax',0,'C C G7 G7 C C G7 C',"g2g1e1g2a2|g1e1c2c4|f2f1d1f2g2|f1d1B2B4|g2g1e1g2a2|c'1a1g2e4|f1e1d1c1B2d2|c2c1c1c4",'C C G7 G7 C Am G7 C',"e1g1z1g1e1g1z2|a1a1g1e1c4|d1f1z1f1d1f1z2|g1g1f1d1B4|e1g1z1g1e1g1z2|c'1c'1a1g1e4|f2d2B2d2|c4z4")
o('lundu','Lundu Marajoara','NO','lundu',84,'flauta',5,'Am Am Dm Dm E7 E7 Am Am','A2c1B1A1^G1A2|e3d1c2B2|d2f1e1d1^c1d2|f3e1d4|e2^g1f1e1d1B2|d3c1B2^G2|A1B1c1d1e2B2|A4z4','Am Am Dm Dm E7 E7 E7 Am',"a2a1^g1a2e2|c'2b1a1e4|f2f1e1f2d2|a2g1f1d4|^g2e2d1c1B2|e2d1c1B1A1^G2|A1c1B1d1c1B1^G2|A4z4")
o('toada','Toada do Boi na Arena','NO','toada',102,'cordas',3,'Am Am G Am Am F G Am',"e3e1e2d2|e2g2e4|d3d1d2c2|d2e2A4|a3a1a2g2|a2c'2a4|g2e2d1c1B2|A4z4",'F C F C Dm Am E7 Am',"c'3c'1b2a2|g2g2e4|a3a1g2f2|e2e2c4|f2f1e1d2f2|e2c2A4|B2B1c1d2B2|A4z4")
o('marabaixo','Marabaixo da Beira do Rio','NO','marabaixo',92,'apito',0,'Am G Am Am Am G G Am','A2A1c1d2e2|d2c1A1G4|A2A1c1d2c2|A4z4|e2e1g1a2g2|e2d1c1d4|d2c1A1G2A2|A4z4','Am C Am G C Am G Am','a4g2e2|g2e1d1e4|a4g2e2|d2c1A1d4|c2c1d1e2g2|e2d1c1A4|G2A1c1d2c2|A4z4')
o('guitarrada','Guitarrada da Palafita','NO','guitarrada',130,'guitarra',2,'C F C G7 C F G7 C',"g1e1c1e1g1e1c2|a1f1c1f1a1f1c2|g1e1c1e1g1c'1g2|f1d1B1d1G2z2|g1e1c1e1g1e1c2|a1f1c1f1a1c'1a2|g1f1e1d1c1B1d2|c2c1c1c2z2",'F Dm C G7 F Dm G7 C',"c'3b1a1g1f2|a3g1f1e1d2|g3f1e1d1c2|e2d1c1B2z2|c'3b1a1g1f2|a3g1f1e1d2|b1a1g1f1e1d1B2|c2c1c1c2z2")
o('retumbao','Retumbão da Marujada','NO','retumbao',100,'rabeca',2,'C C G7 G7 C C G7 C','c2c1d1e2e1f1|g2e1c1d4|B2B1c1d2d1e1|f2d1B1c4|e2e1f1g2g1a1|g2e1c1f4|e1d1c1B1A1B1c1d1|c4z4','F C G7 C F C G7 C',"g2c'2c'1b1a2|a2g1f1g4|f2b2b1a1g2|g2f1e1e4|a2a1g1f2a2|g2g1f1e2c2|d1e1f1d1B1c1d2|c4z4")
o('xotebrag','Xote Bragantino','NO','xote',82,'rabeca',4,'C C Dm Dm G7 G7 G7 C','G1c1e2e1d1e2|g2e1c1G4|A1d1f2f1e1f2|a2f1d1A4|B1d1g2g1f1g2|f2d1B1G4|c1e1g1e1d1f1B2|c4z4','F F C C Dm C G7 C',"c'2a1f1c2f2|a4g2f2|g2e1c1G2c2|e4d2c2|f1f1e1d1a2f2|e1e1d1c1g2e2|d1c1B1A1G2B2|c4z4")
o('bangue','Banguê do Tocantins','NO','retumbao',96,'sax',-3,'C C G7 C C C G7 C','e2e1e1d2c2|d2e1f1e4|d2d1d1c2B2|c2d1e1c4|g2g1g1f2e2|f2g1a1g4|f2e1d1c2B2|c4z4','F C Dm C F C G7 C',"a2a1g1f4|g2g1f1e4|f2f1e1d4|e2d1c1G4|a2a1b1c'4|g2a1g1e4|d2e1f1d2B2|c4z4")
o('cacete','Samba de Cacete','NO','marabaixo',114,'apito',5,'Am Am Am Am G Am G Am','z2A1c1z1d1e2|z2e1d1z1c1A2|z2A1c1z1d1e2|g2e1d1e4|z2a1g1z1e1d2|z2e1d1z1c1A2|c1c1d1c1A2G2|A4z4','Am G Am F C Am G Am',"a1a1g1e1g2a2|e1e1d1c1d2e2|a1a1g1e1g2a2|c'2a1g1a4|g1g1e1d1e2g2|e1e1d1c1d2e2|d1d1c1A1G2A2|A4z4")
o('baiao','Baião do Sertão','NE','baiao',108,'sanfona',2,'C Gm C C C F Bb C','G2G1A1_B2c2|c2e1c1_B4|G2G1A1_B2c2|d2c1_B1c4|e2e1f1g2e2|f2e1d1c4|_B2c1d1e2d2|c4z4','C C F C C C Bb C','g3^f1g2_b2|a2g1e1g4|f3e1f2a2|g2f1d1e4|g3^f1g2_b2|a2g1e1c4|d1e1f1d1_B2d2|c4z4')
# ---------- domínio público (partituras em mus/): arquivo, compassos, gênero ----------
D=[('tico','Tico-Tico no Fubá','Zequinha de Abreu (1880-1935)','SE','pdmx/QmaGfHs239J6Ar2Y','choro',104,'flauta'),
('odeon','Odeon','Ernesto Nazareth (1863-1934)','SE','pdmx/QmUomeFjMFCuMGwH','choro',84,'cavaco'),
('brejeiro','Brejeiro','Ernesto Nazareth (1863-1934)','SE','public-domain/brejeiro','maxixe',0,'cavaco'),
('jura','Jura','Sinhô (1888-1930)','SE','public-domain/jura','samba',0,'trompete'),
('floramorosa','Flor Amorosa','Joaquim Callado (1848-1880)','SE','public-domain/flor-amorosa','choro',0,'flauta'),
('pedeanjo','O Pé de Anjo','Sinhô (1888-1930)','SE','public-domain/o-pe-de-anjo','marcha',0,'trompete'),
('comqueroupa','Com que Roupa?','Noel Rosa (1910-1937)','SE','public-domain/com-que-roupa','samba',0,'flauta'),
('escovado','Escovado','Ernesto Nazareth (1863-1934)','SE','public-domain/escovado','maxixe',0,'cavaco'),
('boemio','O Boêmio','Anacleto de Medeiros (1866-1907)','SE','public-domain/o-boemio','maxixe',0,'sax'),
('sururu','Sururu na Cidade','Zequinha de Abreu (1880-1935)','SE','public-domain/sururu-na-cidade','choro',0,'flauta'),
('vassourinhas','Vassourinhas','Mathias da Rocha e Joana Batista Ramos','NE','public-domain/vassourinhas','frevo',150,'trompete'),
('luar','Luar do Sertão','João Pernambuco (1883-1947) e Catulo da Paixão Cearense (1863-1946)','NE','public-domain/luar-do-sertao','toada2',100,'violao'),
('jangada','A Jangada','Alberto Nepomuceno (1864-1920)','NE','public-domain/a-jangada','xote',66,'flauta'),
('iaia','Iaiá, Você Quer Morrer?','Xisto Bahia (1841-1894)','NE','public-domain/iaia-voce-quer-morrer','lundu',0,'violao'),
('emboladas','As Emboladas do Norte','João Pernambuco (1883-1947)','NE','public-domain/as-emboladas-do-norte','coco',84,'pifano'),
('interrogando','Interrogando (jongo)','João Pernambuco (1883-1947)','NE','public-domain/interrogando','coco',0,'violao'),
('podemico','Pó de Mico','João Pernambuco (1883-1947)','NE','public-domain/po-de-mico','baiao',0,'violao'),
('yara','Yara (Rasga o Coração)','Anacleto de Medeiros (1866-1907)','NO','public-domain/yara','toada2',0,'cordas'),
('guarany','O Guarany (tema)','Carlos Gomes (1836-1896)','NO','public-domain/o-guarany','marcha',0,'cordas')]
# ---------- cantigas tradicionais: (arquivo, semicolcheias por tempo do arquivo, compassos de folga) ----------
T=[('rendeira','Mulher Rendeira','NE','xaxado',104,'sanfona',[('Mulher Rendeira',2,4)]),
('sambalele','Sambalelê','NE','coco',96,'pifano',[('Sambalelê',2,0)]),
('peixevivo','Peixe Vivo','SE','toada2',92,'violao',[('Peixe Vivo',2,0)]),
('ciranda','Ciranda, Cirandinha','NE','ciranda',84,'sanfona',[('Ciranda Cirandinha',4,-2)]),
('escravos','Escravos de Jó e Cai, Cai, Balão','SE','polca',104,'flauta',[('Escravos de Jó',4,-2),('Cai Cai Balão',2,0)])]
# ---------- utilidades ----------
PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def nota(t):
    m=re.fullmatch(r"([_^=]*)([A-Ga-gz])([',]*)(\d*)",t); a,n,oit,d=m.groups()
    d=int(d or 1)
    if n=='z': return None,d
    p=60+PC[n.upper()]+(12 if n.islower() else 0)+a.count('^')-a.count('_')+12*oit.count("'")-12*oit.count(',')
    return p,d
def acorde(c):
    m=re.match(r'([A-G])([b#]?)(.*)',c); r=(PC[m[1]]+(m[2]=='#')-(m[2]=='b'))%12; q=m[3]
    return r,{'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10)}.get(q,(0,3,7) if q.startswith('m') else (0,4,7))
def linha(s,bar):
    o=[]; t=0
    for k,b in enumerate(s.split('|')):
        n0=t
        for x in re.findall(r"[_^=]*[A-Ga-gz][',]*\d*",b):
            p,d=nota(x)
            if p is not None: o.append((t,p,d))
            t+=d
        assert t-n0==bar,(s,k,t-n0,bar)
    return o,t
# harmonização automática: tom por perfil e acordes por Viterbi
MA=[6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]; ME=[6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17]
def tom(n):
    h=[0]*12
    for t,p,d in n: h[p%12]+=d
    def c(P,k):
        x=[h[(i+k)%12] for i in range(12)]; mx=sum(x)/12; mp=sum(P)/12
        return sum((a-mx)*(b-mp) for a,b in zip(x,P))/(math.sqrt(sum((a-mx)**2 for a in x)*sum((b-mp)**2 for b in P))+1e-9)
    fim=n[-1][1]%12
    return max(((c(P,k)+(.12 if fim==k else 0),k,m) for k in range(12) for P,m in ((MA,'M'),(ME,'m'))))[1:]
def harmoniza(n,total,passo):
    k,m=tom(n); S3=(0,4,7);m3=(0,3,7);S7=(0,4,7,10)
    G=[(0,S3,0),(5,S3,.4),(7,S7,.2),(9,m3,.9),(2,m3,.8),(2,S7,1.6),(9,S7,1.8),(4,m3,1.6)] if m=='M' else [(0,m3,0),(5,m3,.4),(7,S7,.2),(8,S3,1),(3,S3,1),(10,S3,1.2),(0,S7,1.8),(2,S7,1.9)]
    N=total//passo; cus=[]
    for b in range(N):
        a,z=b*passo,(b+1)*passo; L=[]
        for g,q,pen in G:
            s=-pen
            for t,p,d in n:
                ov=min(t+d,z)-max(t,a)
                if ov>0:
                    f=(p-k-g)%12; w=ov*(1.6 if t%4==0 else 1); s+=w*(1 if f in q else -1.1)*4/passo
            L.append(s)
        cus.append(L)
    def tr(i,j):
        if i==j: return .15
        a,b=G[i],G[j]; return .5 if (b[0]-a[0])%12==5 else (.1 if j in(0,1,2) else -.6)
    best=[(c+(.8 if j==0 else 0),[j]) for j,c in enumerate(cus[0])]
    for b in range(1,N): best=[max((best[i][0]+tr(i,j)+cus[b][j]+(1.5 if b==N-1 and j==0 else 0),best[i][1]+[j]) for i in range(len(G))) for j in range(len(G))]
    return [((G[j][0]+k)%12,G[j][1]) for j in max(best)[1]],k,m
def abc(arq):
    tx=open(AQ+'mus/nes-genetic-arranger/data/catalog/abc/'+arq+'.abc',encoding='utf-8').read(); M=re.search(r'^M:(\d+)/(\d+)',tx,re.M); q=float(re.search(r'^Q:1/4=([\d.]+)',tx,re.M)[1])
    corpo=''.join(l for l in tx.split('P:A',1)[1].split('\n')[1:] if l and l[0]!='%'); corpo=re.sub(r'"[^"]*"','',corpo)
    o=[];t=0;lig=False
    for x in re.finditer(r"([_^=]*[A-Ga-gz][',]*\d*)(-?)",corpo.replace('|',' ').replace('_ _','__')):
        p,d=nota(x[1])
        if p is not None:
            if lig and o and o[-1][1]==p and o[-1][0]+o[-1][2]==t: o[-1]=(o[-1][0],p,o[-1][2]+d)
            else: o.append((t,p,d))
        lig=bool(x[2]); t+=d
    return o,t,int(M[1])*16//int(M[2]),q
# ---------- gêneros: bateria (faixa->desenho em semicolcheias), baixo (R raiz, 5 quinta, 3 terça), base (x acorde curto), dedilhado (0-3) ----------
K,S,CX,PD,AG,GR,TA,TF,CB,SU,PL,GZ=36,38,40,54,62,64,81,80,56,41,39,70
GEN={'baiao':({K:'x..x....',S:'......x.',TA:'x...x...',TF:'.xxx.xxx'},'R..5....','..x...x.',''),
'xaxado':({K:'x..x....',S:'..x...x.',TA:'x.x.x.x.',GZ:'.x.x.x.x'},'R..5..R.','..x...x.',''),
'xote':({K:'x.....x.',S:'....x...',TA:'x..xx..x'},'R...5...','..x...x.',''),
'coco':({PD:'x..x..x.',GR:'x..x....',AG:'......xx',GZ:'xxxxxxxx'},'R..R..5.','',"0.1.2.1."),
'frevo':({CX:'x.xxx.xx',K:'x...x...',SU:'....x...',PD:'..x...x.'},'R...5...','..x...x.',''),
'ciranda':({K:'x.......',CX:'..x.xx..',GZ:'x.x.x.x.',SU:'x.....x.'},'R.....5.','..x...x.',''),
'choro':({PD:'x..xx.xx',GZ:'.x.x.x.x'},'R...5...','..x.x..x','0.1.2.1.'),
'maxixe':({PD:'x..x..x.',K:'x.......',GZ:'x.x.x.x.'},'R..5R.5.','.x..x.x.',''),
'samba':({SU:'....x...',PD:'x.xx.xxx',AG:'x..x..x.',GZ:'xxxxxxxx'},'R..RR..R','.x..x.x.',''),
'marcha':({K:'x...x...',CX:'..x.x.xx',CB:''},'R...5...','..x...x.',''),
'toada2':({GZ:'x.x.x.x.',GR:'x.....x.'},'R.....5.','','0.1.2.1.'),
'vanerao':({K:'x..x.x..',PD:'..x...x.',GZ:'x.xxx.xx'},'R..5R.5.','..x...x.',''),
'polca':({K:'x...x...',PD:'..x...x.',CX:'......x.'},'R...5...','..x...x.',''),
'bugio':({K:'x..x....',PD:'..x...xx',CB:''},'R..5..R.','..x..x.x',''),
'milonga':({GR:'x..x..x.'},'R..5..R.','','0.12.1.2'),
'fandango':({CX:'x.x.x.xx',PL:'..x...x.',GR:'x...x...'},'R...5...','.x.x.x.x',''),
'catira':({PL:'x.xx.x..',GR:'x..x..x.'},'R...5...','','0.1.2.1.'),
'cururu':({GR:'x..x..x.',GZ:'x.xxx.xx'},'R..R..5.','','0.12.12.'),
'moda':({},'R...5...','','0.1.2.1.'),
'folia':({CX:'x..xx.x.',SU:'x...x...',PD:'..x...x.'},'R...5...','..x...x.',''),
'carimbo':({GR:'x..x..x.',AG:'..x..x.x',GZ:'xxxxxxxx',CB:'x...x...'},'R..5..R.','.x.x.x.x',''),
'lundu':({GR:'x..xx...',AG:'......x.',GZ:'x.x.x.x.'},'R..RR.5.','','0.12.1.2'),
'toada':({SU:'x..x..x.',CX:'x.xxx.xx',K:'x...x...',PD:'..x...x.'},'R..R..5.','..x...x.',''),
'marabaixo':({SU:'x..x..x.',CX:'..x...xx',GR:'x...x.x.'},'R.....5.','',''),
'guitarrada':({K:'x...x...',S:'..x...x.',GZ:'x.xxx.xx',CB:'x..x..x.'},'R..5R.5.','.x.x.x.x',''),
'retumbao':({SU:'x...x.x.',PD:'x.x.x.xx',GR:'x..x..x.'},'R..5..R.','..x...x.',''),
'valsa':({K:'x...........',PD:'....x...x...'},'R...........','....x...x...',''),
'chamame':({K:'x.....x.....',PD:'....x...x...'},'R.....5.3...','..x.x.x.x.x.',''),
'siriri':({GR:'x.....x...x.',AG:'....x...x...',GZ:'x.x.x.x.x.x.'},'R.....5.....','....x.....x.',''),
'guarania':({},'R...5...3...','','0.1.2.3.2.1.')}
SOM=dict(violao=(1,1),viola=(1,2),sanfona=(2,3),flauta=(3,2),sax=(11,3),trompete=(6,11),rabeca=(9,2),pifano=(12,2),apito=(13,3),cordas=(9,3),harpa=(14,14),guitarra=(15,2),cavaco=(8,3))
VOLM={1:112,2:92,3:98,6:88,8:118,9:92,11:92,12:86,13:80,14:112,15:80}
# ---------- MIDI ----------
def var(n):
    b=[n&127]; n>>=7
    while n: b.append(n&127|128); n>>=7
    return bytes(b[::-1])
def midi(arq,q,comp,partes,total,div=48):
    U=div//4; trk=[]
    def pista(ev):
        d=b'';t=0
        for a,_,e in sorted(ev,key=lambda z:(z[0],z[1])): d+=var(a-t)+e; t=a
        return b'MTrk'+struct.pack('>I',len(d)+4)+d+b'\0\xff\x2f\0'
    num=comp//4; m=int(60e6/q)
    trk.append(pista([(0,0,b'\xff\x51\3'+m.to_bytes(3,'big')),(0,0,b'\xff\x58\4'+bytes([num,2,24,8])),(0,1,b'\xff\x06\1['),(total*U,9,b'\xff\x06\1]')]))
    for ch,prog,vol,pan,notas in partes:
        if not notas: continue
        if prog==13: notas=[(t,p-24,d,v) for t,p,d,v in notas]   # o som do apito foi gravado duas oitavas acima
        ev=[(0,2,bytes([0xC0|ch,prog])),(0,3,bytes([0xB0|ch,7,vol])),(0,3,bytes([0xB0|ch,10,pan]))]
        ap={}
        for x in sorted(notas): ap.setdefault(x[1],[]).append(x)
        notas=[(t,p,min(d,(l[i+1][0]-t) if i+1<len(l) else d),v) for l in ap.values() for i,(t,p,d,v) in enumerate(l) if i+1>=len(l) or l[i+1][0]>t]
        for t,p,d,v in notas:
            a=round(t*U); z=min(round((t+d)*U),total*U)
            if a>=total*U: continue
            ev.append((a,5,bytes([0x90|ch,p,v]))); ev.append((max(z-1,a+1),4,bytes([0x80|ch,p,0])))
        trk.append(pista(ev))
    open(arq,'wb').write(b'MThd'+struct.pack('>IHHH',6,1,len(trk),div)+b''.join(trk))
def limpa(n):   # melodia a uma voz, sem sobreposição
    n=sorted(n); o=[]
    for t,p,d in n:
        if o and o[-1][0]+o[-1][2]>t: o[-1]=(o[-1][0],o[-1][1],t-o[-1][0])
        if o and o[-1][2]<=0: o.pop()
        o.append((t,p,d))
    return o
def arranja(id,mel,ac,passo,comp,total,gen,q,som,arq,secs=()):
    bat,bx,base,ded=GEN[gen]; L=len(bx)
    a,b=SOM[som]; voz=lambda t:(a if not secs or not any(s<=t<e for s,e in secs) else b)
    med=sorted(p for _,p,_ in mel)[len(mel)//2]; tr=0
    while med+tr<66: tr+=12
    while med+tr>80: tr-=12
    P={}
    for t,p,d in mel:
        pp=p+tr
        while pp>93: pp-=12
        while pp<53: pp+=12
        P.setdefault(voz(t),[]).append((t,pp,max(d*.94,.6),(116 if t%4==0 else 104)))
    ch=0; partes=[]
    for prog,ns in P.items(): partes.append((ch,prog,VOLM.get(prog,95),64,ns)); ch+=1
    terca=som in('viola','rabeca') and gen in('catira','moda','folia','cururu','retumbao')
    baixo=[];c1=[];c2=[];dd=[]
    esc=None
    for c0 in range(0,total,L):
        for i in range(L):
            t=c0+i
            if t>=total: break
            r,qd=ac[min(t//passo,len(ac)-1)]
            if bx[i] in 'R53':
                g=r+(0 if bx[i]=='R' else qd[2] if bx[i]=='5' else qd[1]); g=36+(g-4)%12+4
                nx=next((j for j in range(1,L-i) if bx[i+j]!='.'),L-i); baixo.append((t,g,min(nx,4)*.85,108 if i==0 else 94))
            up=sorted(60+(r+x)%12 for x in qd[1:3] if 1); up=[u-12 if u>70 else u for u in up]
            if base and base[i]=='x': c1.append((t,up[0],.8,84)); c2.append((t,up[1],.8,84))
            if ded and ded[i] in '0123':
                f=[r,r+qd[1],r+qd[2],r+12][int(ded[i])]; dd.append((t,48+f if 48+f<66 else 36+f,1.8,88))
    if terca:   # segunda voz: nota do acorde/escala uma terça abaixo
        c1=[];c2=[];sv=[]
        for t,p,d in mel:
            r,qd=ac[min(int(t)//passo,len(ac)-1)]; pp=p+tr
            cand=[pp-3,pp-4] ; k,m=tom(mel); E_=(0,2,4,5,7,9,11) if m=='M' else (0,2,3,5,7,8,10)
            g=next((x for x in cand if (x-k)%12 in E_),pp-3); sv.append((t,g,max(d*.94,.6),96))
        partes.append((ch,1 if a==1 else 11,82,80,sv)); ch+=1
    partes.append((ch,10 if gen in('marcha','frevo','folia','polca') and som=='trompete' else 4,104,64,baixo)); ch+=1
    partes.append((ch,5,58,34,c1)); ch+=1; partes.append((ch,7,58,94,c2)); ch+=1
    partes.append((ch,1,74,44,dd)); ch+=1
    pc=[]
    for lane,des in bat.items():
        for t in range(0,total):
            i=t%L
            if des and des[i]=='x': pc.append((t,lane,1,(112 if i==0 else 92 if i%4==0 else 74)))
    # virada no fim de cada 16 compassos
    if bat and L==8:
        cx=CX if gen in('toada','frevo','marcha','folia') else GR
        for f in range(16*8,total+1,16*8): pc+= [(f-j,cx,1,86) for j in (4,3,2,1)]
    pc=sorted({(t,l):(t,l,d,v) for t,l,d,v in pc}.values()); partes.append((9,0,96,64,pc))
    midi(arq,q,comp,partes,total)
    return ch
def janela(n,total,comp):   # melhor trecho de até 48 compassos: começa em compasso cheio, termina em nota longa
    N=total//comp; dens=[sum(1 for t,p,d in n if t//comp==b) for b in range(N)]
    b0=next((b for b in range(N) if dens[b]>=2),0); fim=N
    while fim>b0 and dens[fim-1]==0: fim-=1
    return b0,fim
TR={}
def tudo(saida):
    os.makedirs(saida,exist_ok=True); R=[]
    for id,x in O.items():
        comp=12 if len(GEN[x['gen']][1])==12 else 8
        A,la=linha(x['A'],comp); B,lb=linha(x['B'],comp); forma=[A,A,B,B,A]; cf=[x['ca'],x['ca'],x['cb'],x['cb'],x['ca']]
        mel=[];t=0;ac=[];secs=[]
        for k,(s,c) in enumerate(zip(forma,cf)):
            mel+=[(t+a,p+x['tr'],d) for a,p,d in s]
            if k in(1,3): secs.append((t,t+la))
            ac+=[((acorde(z)[0]+x['tr'])%12,acorde(z)[1]) for z in c]; t+=la
        arranja(id,limpa(mel),ac,comp,comp,t,x['gen'],x['q'],x['som'],f'{saida}/mus_br_{id}.mid',secs); R.append((id,x['reg'],x['t'],{'orig':'tema original no gênero','trad':'cantiga tradicional'}[x['or_']],x['gen'],t*15/x['q']))
    for id,tit,aut,reg,arq,gen,q,som in D:
        n,tot,comp,q0=abc(arq); n=limpa(n); L=len(GEN[gen][1])
        if id=='luar': n=limpa([(round(t/2)*2,p,max(2,round(d/2)*2)) for t,p,d in n])
        b0,b1=janela(n,tot,comp); b1=min(b1,b0+(48 if comp==8 else 32)); n=[(t-b0*comp,p,min(d,b1*comp-t)) for t,p,d in n if b0*comp<=t<b1*comp]; tot=(b1-b0)*comp
        ac,k,m=harmoniza(n,tot,8); secs=[(s,s+128) for s in range(128,tot,256)]
        arranja(id,n,ac,8,comp if comp%4==0 else 8,tot,gen,q or q0,som,f'{saida}/mus_br_{id}.mid',secs); R.append((id,reg,tit,'domínio público: '+aut,gen,tot*15/(q or q0)))
    for id,tit,reg,gen,q,som,ps in T:
        mel=[];t=0
        for d,f,off in ps:
            j=json.load(open(f'{AQ}mus/harmonicon-songs/Traditional/{d}/song/chart.harpchart')); bpm=j['song']['tempo_bpm']; ns=[]
            for x in j['track']:
                if 'pass 2' in x.get('phrase',''): break
                m=re.match(r'([A-G])(\d)',x['events'][0]['note']); ns.append((x['time']*bpm/60,PC[m[1]]+12*int(m[2])+12,x['duration']*bpm/60))
            t0=ns[0][0]; ns=[(round((a-t0)*f)+off,p,max(1,round(z*f))) for a,p,z in ns]
            fi=max(a+z for a,p,z in ns); fi=-(-fi//8)*8
            for rep in (0,1):
                mel+=[(t+a,p,z) for a,p,z in ns if t+a>=0]; t+=fi
        mel=limpa(mel); ac,k,m=harmoniza(mel,t,8); secs=[(t//2,t)]
        arranja(id,mel,ac,8,8,t,gen,q,som,f'{saida}/mus_br_{id}.mid',secs); R.append((id,reg,tit,'cantiga tradicional',gen,t*15/q))
    return R
if __name__=='__main__':
    R=tudo(sys.argv[1]); json.dump(R,open(sys.argv[1]+'/lista.json','w'),ensure_ascii=False,indent=0)
    for r in sorted(R,key=lambda r:r[1]): print(*r[:4],r[4],f'{r[5]:.0f}s')
    from collections import Counter; print(Counter(r[1] for r in R))
