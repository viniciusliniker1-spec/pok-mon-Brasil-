# lutas.py: compõe e instala as músicas de batalha. Uso: python3 lutas.py [pasta do jogo]
# Só há temas originais, um canto tradicional de capoeira e obras em domínio público (Grieg, Wagner, Rossini, Beethoven, Bach).
import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import trilha
from trilha import linha,acorde,limpa
G=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('JOGO','/home/user/pokemon-brasil')).rstrip('/')+'/'
# instrumentos do conjunto "luta"
VIO,ACO,FLA,BXO,Q1,TPT,Q2,PIZ,CDS,TUB,OBO,SHA,APT,HAR,DIS,OVR,ORG,TRO,SYN,SLA,TIM,COR=1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23
VOL={VIO:112,ACO:98,FLA:98,TPT:92,CDS:92,OBO:92,SHA:92,APT:84,HAR:110,DIS:78,OVR:84,ORG:84,TRO:100,COR:88,PIZ:112}
K,S,CX,PD,AG,GR,CB,SU,PL,GZ,CR,TT,TM=36,38,40,54,62,64,56,41,39,70,49,45,47
BAT={'rock':{K:'x.....x.x.x.....',S:'....x.......x...',GZ:'x.x.x.x.x.x.x.x.'},
'rock2':{K:'x..x..x.x.x..x..',S:'....x.......x.xx',GZ:'xxxxxxxxxxxxxxxx',PD:'....x.......x...'},
'capoeira':{GR:'x..x..x.x..x..x.',AG:'..x....x..x..x.x',PD:'x.x.x.xxx.x.x.xx',SU:'x.......x.....x.',CB:'x...x...x...x...',PL:'....x.......x...'},
'capoeira2':{GR:'x..x..x.x..x..x.',AG:'..xx...x..xx.x.x',PD:'xxx.xxx.xxx.xxx.',K:'x...x...x...x...',S:'....x.......x..x',CB:'x..x..x...x.x...'},
'baiao':{K:'x..x....x..x....',S:'......x.......x.',GZ:'xxxxxxxxxxxxxxxx',PL:'....x.......x...',SU:'x.......x.......'},
'funk':{K:'x..x....x..x....',S:'...x..x....x..x.',GR:'x..x..x...x.x...',AG:'..x..x.x.x.x..xx',PL:'....x.......x...'},
'tango':{K:'x.......x.......',CX:'x.....x.x.x...xx',GR:'x..x..x.x..x..x.',PL:'......x.......x.'},
'galope':{K:'x...x...x...x...',S:'..x...x...x...x.',CX:'x.xxx.xxx.xxx.xx',GZ:'x.x.x.x.x.x.x.x.'},
'marcha':{SU:'x.......x.......',CX:'x.x.xxx.x.x.xxxx',K:'x...x...x...x...',PD:'....x.......x...'},
'samba':{SU:'....x.......x.x.',K:'x.......x.......',PD:'x.xx.x.xx.xx.x.x',CX:'xxxxxxxxxxxxxxxx',AG:'x..x..x...x.x...',S:'....x.......x...'},
'valq':{K:'x.....x.....x.....',CX:'x..xx.x..xx.x.xxxx',SU:'x.................',S:'......x.....x.....',GZ:'x..x.xx..x.xx..x.x'},
'nada':{}}
# baixo: R raiz, 5 quinta, 8 oitava
BX={'pedal':'R.RRR.RRR.RRR.RR','rock':'R.R.R.R.R.R.R.R.','salto':'R.8.R.8.R.8.R.8.','baiao':'R..5..8.R..5..8.','funk':'R..R..8.R..R..5.','tango':'R.....5.R...5...','samba':'R..RR..5R..RR..8','valq':'R..RR.R..RR.R..RR.','marcha':'R...5...R...5...'}
ST={'tras':'..x...x...x...x.','forte':'x.....x.....x...','marca':'x..x..x...x.x...','valq':'x.....x.....x.....','nada':'.'*16}
L={}
def m(id,nome,quem,q,som,som2,sec,forma,**k): L[id]=dict(nome=nome,quem=quem,q=q,som=som,som2=som2,sec=sec,forma=forma,**k)
c=lambda s:s.split()
m('capoeira','Zum Zum Zum (canto de capoeira)','tradicional',124,VIO,TPT,dict(
 A=('d3d3B2c3c3A2|A2A1B1c2B1A1G6z2|d3d3B2e3e3c2|c2c1d1c2B1A1G6z2',c('G D7 D7 G G C D7 G')),
 B=('G3G1_B2G2c3_B1G4|F3F1G2_B2G8|G3G1_B2c2d3c1_B4|c2_B2G2F2G8',c('Gm Gm F Gm Gm Gm F Gm'))),
 'A1 A2 B3 A2 A4',bat='capoeira',bat2='capoeira2',bx='baiao',st='tras',arco=1)
m('briga','Briga no Beco','original',160,OVR,DIS,dict(
 A=('E2E1E1G2E2A2G1E1D4|E2E1E1G2A2B4A2G2|e2d1B1A2B2G2A1G1E4|D2D1E1G2A2E8',c('Em Em Em D Em C D Em')),
 B=('c4B2A2G4A4|B4A2G2E8|c4B2A2G2A2B4|^d4B4e8',c('C D G Em C D B7 Em'))),'A1 A2 B3 B4 A2',bat='rock',bat2='rock2',bx='rock',st='nada')
m('caatinga','Peleja na Caatinga','original',150,ACO,VIO,dict(
 A=('A2A1G1A2c2e2d1c1A4|G2G1A1G2E2D2E1G1A4|A2A1G1A2c2e2^f1g1e4|d2c1A1G2B2A8',c('Am Am G Am Am Am G Am')),
 B=('e3e1g2e2d2c1d1e4|d3d1e2d2c2A1c1d4|c3c1d2c2B2G1A1B4|A2c1B1G2B2A8',c('Am Am Dm Dm C G G Am'))),'A1 A2 B1 B2 A4',bat='baiao',bat2='baiao',bx='baiao',st='tras')
m('dragao','Punho do Dragão','original, no estilo dos filmes de kung fu',148,SHA,CDS,dict(
 A=("A4c1d1e2g2e2d2c2|d3e1d2c2A4G2A2|c4d1e1g2a4g2e2|d2e1d1c2A2A8",c('Am Am G Am C Am Dm Am')),
 B=("a3g1e2g2a2c'2a4|g3e1d2e2g8|e3d1c2d2e2g2e2d2|c2d1c1A2G2A8",c('Am F C C Am G F Am'))),'A1 A2 B3 B2 A4',bat='baiao',bat2='rock2',bx='pedal',st='marca',arco=1)
m('montagem','Treino do Campeão','original, no estilo dos filmes de boxe',124,TPT,COR,dict(
 A=('C2z2C1C1_E2G4F2_E2|_B,2z2_B,1_B,1D2F4_E2D2|_A2z2G1F1_E2c6_B2|G8z2G2_A2_B2',c('Cm Cm Bb Bb Ab Ab Eb Gm')),
 B=('c4_B2c2_e6d2|_B4_A2_B2d6c2|_A4G2_A2c4_B2_A2|G4B4d8',c('Cm Cm Bb Bb Ab Fm G7 G7'))),'A1 A2 B3 B4 A2',bat='rock',bat2='rock2',bx='pedal',st='forte')
m('passinho','Passinho do Craudin','original, funk carioca',130,Q1,ACO,dict(
 A=('D2z1D1F2D2z2G1F1D2C2|D2z1D1F2A2z2G1F1D4|D2z1D1F2D2z2c1A1G2F2|G2F1D1C2C2D8',c('Dm Dm Dm Dm Dm Dm C Dm')),
 B=('d4c2A2c4A2G2|A4G2F2D8|_B4A2G2A4F2D2|E4^C4D8',c('Dm C F Dm Gm Dm A7 Dm'))),'A1 A2 B3 A2 B4',bat='funk',bat2='funk',bx='funk',st='tras')
m('tango','Tango do Progresso','original, tango argentino',122,ACO,CDS,dict(
 A=('D2G2^F2G2_B2A1G1D4|_E2G2^F2G2c2_B1A1G4|A2A1_B1A2G2^F2D2^F2A2|_B2A1G1^F2A2G8',c('Gm Gm Cm Cm D7 D7 D7 Gm')),
 B=('g4f1_e1d2_e4d1c1_B2|c4_B1A1G2A4D4|_e4d1c1_B2c4A1_B1c2|d2c1_B1A2^F2G8',c('Gm Eb Cm D7 Cm F D7 Gm'))),'A1 A2 B3 A2 B4',bat='tango',bat2='tango',bx='tango',st='marca')
m('galope','Galope de Guilherme Tell','Rossini (1792-1868)',142,TPT,FLA,dict(
 A=('B2B1B1B2B1B1B2e2^f2^g2|B2B1B1B2B1B1B2e1^g1^f2^d2|B2B1B1B2B1B1B2e2^f2^g2|z2e1^g1b4a1^g1^f1^d1e4',c('E E E B7 E E E E')),
 B=('^c2^c1^c1^c2^c1^c1^c2^d1e1^d2^c2|^c2^B1^c1^d2^c1^B1^c2^d1e1^d2^c2|^c2^c1^c1^c2^c1^c1^c2^d1e1^d2^c2|^g2^f1e1^d2^f2e4B4',c('C#m C#m G#7 C#m C#m C#m B7 E'))),'A1 A2 B1 B2 A4',bat='galope',bat2='galope',bx='salto',st='tras')
m('montanha','Na Gruta do Rei da Montanha','Grieg (1843-1907)',146,TUB,CDS,dict(
 A=('B,2^C2D2E2^F2D2^F4|F2^C2F4E2C2E4|B,2^C2D2E2^F2D2^F2B2|A2^F2D2^F2A8',c('Bm Bm C#7 C Bm Bm D D')),
 B=('^F2^G2^A2B2^c2^A2^c4|d2^A2d4^c2^A2^c4|^F2^G2^A2B2^c2^A2^c4|d2^A2d4^c8',c('F# F# Bm F# F# F# Bm F#'))),'A0 A1 B2 B2 A3 A4',bat='marcha',bat2='rock2',bx='marcha',st='tras')
m('valquirias','Cavalgada das Valquírias','Wagner (1813-1883)',150,TRO,CDS,dict(
 A=('B,3^F,1B,2D6B,6|D3B,1D2^F6D6|^F3D1^F2A6A,6|D3A,1D2^F12',c('Bm Bm D D')),
 B=('D3A,1D2^F6D6|^F3D1^F2A6^F6|A3^F1A2^c6^C6|^F3^C1^F2^A12',c('D D F#m F#'))),'A1 A2 B2 B4',comp=18,bat='valq',bat2='valq',bx='valq',st='valq')
m('quinta','Quinta Sinfonia','Beethoven (1770-1827)',138,CDS,TRO,dict(
 A=('z2G2G2G2_E8|z2F2F2F2D8|z2G2G2G2_E2_A2_A2_A2|G2_e2_e2_e2c8|z2G2G2G2D2_A2_A2_A2|G2f2f2f2d8|z2g2g2f2_e2g2g2f2|_e4c4G8',c('Cm Cm G7 G7 Cm Cm Cm Cm G7 G7 G7 G7 Cm Cm Cm G')),
 B=('z2_B2_B2_B2_e8|f8_B8|_B4_e4d4_e4|f4c4c4_B4|_B4_e4d4_e4|f4c4c4_B4|z2G2G2G2_A4G4|F4D4G8',c('Eb Eb Bb Bb Eb Eb F7 Bb Eb Eb F7 Bb Cm Fm G7 G7'))),'A1 A2 B1 A4',bat='marcha',bat2='rock2',bx='pedal',st='forte')
m('tocata','Tocata e Fuga em Ré Menor','Bach (1685-1750)',128,ORG,OVR,dict(
 I=('a1g1a10z4|g1f1e1d1^c4d8',c('Dm Dm A7 Dm')),
 A=('A,1A1G1A1F1A1E1A1D1A1^C1A1D1A1E1A1|F1A1A,1A1B,1A1^C1A1D1A1^C1A1D1A1E1A1|D1d1c1d1_B1d1A1d1G1d1^F1d1G1d1A1d1|_B1d1D1d1E1d1^F1d1G1d1^F1d1G1d1A1d1',c('Dm A7 Dm A7 Gm D7 Gm D7')),
 B=('f1e1f1d1e1^c1d1A1_B1A1_B1G1A1F1G1E1|F1E1F1D1E1^C1D1A,1D4^C4|d4f4e4g4|f4a4^g4a4',c('Dm Gm Dm A7 Dm C Dm A7'))),'I0 A1 A2 B2 B3 A4',bat='rock',bat2='rock2',bx='rock',st='nada')
m('final','Final da Liga','original, samba-enredo',146,TPT,CDS,dict(
 A=('B4e4g4^f2e2|^d4B4^f8|e4g4b4a2g2|^f2g1^f1e2^d2e8',c('Em Em B7 B7 Em C B7 Em')),
 B=("c'4b2a2g4a2b2|a4g2^f2e8|g4^f2e2^d4e2^f2|g2a1g1^f2^d2e8",c('C G D Em Em B7 B7 Em'))),'A1 A2 B3 B2 A4',bat='samba',bat2='samba',bx='samba',st='marca')
# trechos: 0 só melodia e baixo | 1 normal | 2 com segunda voz | 3 troca de instrumento | 4 tudo junto
def compoe(id,x,arq):
    C=x.get('comp',16); mel=[];mel2=[];voz=[];bx=[];s1=[];s2=[];ar=[];dr=[]
    sec={k:(linha(a,C),[acorde(z) for z in h]) for k,(a,h) in x['sec'].items()}
    med=sorted(p for (n,_),_ in sec.values() for _,p,_ in n); med=med[len(med)//2]; tr=0
    alvo=(58,72) if x['som']==TUB else (68,80)
    while med+tr<alvo[0]: tr+=12
    while med+tr>alvo[1]: tr-=12
    # entrada: um compasso de virada
    t=C; r,q=sec[x['forma'].split()[0][0]][1][0]; g=36+r%12
    for i in range(C):
        if i%2==0: bx.append((i,g if i<C-4 else g+(7 if i<C-2 else 12),1.6,104))
        if i%2==0 or i>=C-6: dr.append((i,(SU,TT,TM,CX)[min(3,i*4//C)],1,80+i*2))
    s1.append((0,60+(r+q[1])%12,C-2,70)); s2.append((0,60+(r+q[2])%12,C-2,70)); dr.append((0,CR,1,96))
    for bl in x['forma'].split():
        k,e=bl[0],int(bl[1]); (n,T),h=sec[k]; ps=T//len(h); B=BAT['nada' if e==0 else x['bat2'] if e>=2 else x['bat']]; P=BX[x['bx']]; Z=ST[x['st']]
        for a,p,d in n:
            z=(t+a,p+tr,max(d*.93,.7),116 if a%4==0 else 106); (mel2 if e==3 else mel).append(z)
            if e in(2,4):   # segunda voz: nota do acorde logo abaixo
                r,q=h[min(a//ps,len(h)-1)]; w=next(p+tr-j for j in range(3,10) if (p+tr-j-r)%12 in q); voz.append((t+a,w,max(d*.93,.7),96))
        if e: dr.append((t,CR,1,100))
        for i in range(T):
            r,q=h[min(i//ps,len(h)-1)]; j=i%C; g=36+(r-4)%12+4
            if P[j]!='.':
                nx=next((y for y in range(1,C-j) if P[j+y]!='.'),C-j); bx.append((t+i,g+{'R':0,'5':7,'8':12}[P[j]]-(12 if g>45 and P[j]=='8' else 0),min(nx,3)*.85,110 if j==0 else 98))
            if Z[j]=='x' and e: s1.append((t+i,60+(r+q[1])%12,1,82)); s2.append((t+i,60+(r+q[2])%12,1,82))
            if (Z[0]=='.' and '.x' not in Z and e) or e==4:
                ar.append((t+i,60+[r,r+q[1],r+q[2],r+12][(0,1,2,3,2,1)[i%6] if C==18 else i%4]%24,.8,66 if e!=4 else 60))
            if x.get('arco') and e and j%2==0:   # berimbau: corda solta e presa
                ar.append((t+i,(55+(r==2)*2) if '1.11.1.1'[j//2%8]=='1' and 0 else 0,0,0)) if 0 else None
            for ln,ds in B.items():
                if ds[j]=='x': dr.append((t+i,ln,1,112 if j==0 else 96 if j%4==0 else 78))
        if e: dr+=[(t+T-y,CX if y%2 else TT,1,92) for y in (4,3,2,1)]
        t+=T
    dr=sorted({(a,b):(a,b,d,v) for a,b,d,v in dr}.values())
    P=[(0,x['som'],VOL.get(x['som'],88),64,mel),(1,x['som2'],VOL.get(x['som2'],88),58,mel2),(2,x['som2'] if x['som2'] not in(DIS,) else CDS,60,84,voz),
       (3,{'rock':SLA,'pedal':SYN,'marcha':PIZ,'funk':SYN}.get(x['bx'],BXO),100,64,bx),(4,Q1 if x['som']!=Q1 else Q2,54,34,s1),(5,Q2 if x['som']!=Q1 else VIO,54,94,s2),(6,Q2 if x['som']!=Q1 else HAR,46,50,ar),(9,0,96,64,dr)]
    trilha.midi(arq,x['q'],C if C%4==0 else 12,P,t)
    # o laço volta para depois da entrada
    b=open(arq,'rb').read(); U=12*C; alvo_=b'\0\xff\x06\1['; i=b.index(alvo_); tl=int.from_bytes(b[18:22],'big'); tr1=b[22:22+tl]
    fim=t*12-U; novo=tr1.replace(alvo_,trilha.var(U)+b'\xff\x06\1[',1); a=novo.index(b'\xff\x06\1[')+4; novo=novo[:a]+trilha.var(fim)+b'\xff\x06\1]\0\xff\x2f\0'
    open(arq,'wb').write(b[:18]+len(novo).to_bytes(4,'big')+novo+b[22+tl:]); return t*15/x['q']
def le(f): return open(G+f,encoding='utf8').read()
def gr(f,t):
    if not os.path.exists(G+f) or le(f)!=t: open(G+f,'w',encoding='utf8').write(t)
def bloco(t,ini,fim,novo,depois):
    a=t.find(ini)
    if a>=0: b=t.index(fim,a)+len(fim); return t[:a]+novo+t[b:]
    i=t.index(depois)+len(depois); return t[:i]+'\n'+novo+t[i:]
if __name__=='__main__':
    for id,x in L.items():
        p=G+f'sound/songs/midi/mus_luta_{id}.mid'; s=compoe(id,x,'/tmp/_l.mid'); d=open('/tmp/_l.mid','rb').read()
        if not os.path.exists(p) or open(p,'rb').read()!=d: open(p,'wb').write(d)
        print(f'{id:11}{s:5.0f}s  {x["nome"]} — {x["quem"]}')
    os.remove('/tmp/_l.mid')
    t=le('sound/songs/midi/midi.cfg'); t='\n'.join(l for l in t.split('\n') if not l.startswith('mus_luta_')).rstrip('\n')+'\n'+''.join(f'mus_luta_{i}.mid: -E -R40 -G_luta -V088 -P1\n' for i in L); gr('sound/songs/midi/midi.cfg',t)
    t=le('sound/song_table.inc'); gr('sound/song_table.inc',bloco(t,'@ LUTAS','@ FIM LUTAS','@ LUTAS\n'+''.join(f'\tsong mus_luta_{i}, MUSIC_PLAYER_BGM, 0\n' for i in L)+'@ FIM LUTAS','@ FIM BRASIL'))
    h=le('include/constants/songs.h'); n=int(re.search(r'MUS_BR_ULTIMA\s+(\d+)',h)[1])+1
    gr('include/constants/songs.h',bloco(h,'// LUTAS','// FIM LUTAS','// LUTAS: músicas de batalha\n'+''.join(f'#define {"MUS_LUTA_"+i.upper():<27} {n+j} // {x["nome"]} ({x["quem"]})\n' for j,(i,x) in enumerate(L.items()))+'// FIM LUTAS','// FIM BRASIL'))
    ds=lambda s,e,k='':f'\tvoice_directsound{k} 60, 0, DirectSoundWaveData_{s}, {e}\n'
    V=le('sound/voicegroups/brasil.inc').split('\n')[1:17]; V=[v+'\n' for v in V]; V[0]='\tvoice_keysplit_all voicegroup_luta_bateria\n'
    V+=[ds('sd90_classical_distortion_guitar_high','255, 0, 255, 127'),ds('sd90_classical_overdrive_guitar','255, 0, 255, 127'),ds('sc88pro_organ2','255, 0, 255, 127'),'\tvoice_keysplit voicegroup_french_horn_keysplit, keysplit_french_horn\n',ds('sc88pro_synth_bass','255, 0, 255, 127'),ds('sc88pro_slap_bass','255, 249, 0, 165'),ds('sc88pro_timpani','255, 246, 0, 226'),'\tvoice_keysplit voicegroup_strings_keysplit, keysplit_strings\n']
    q='\tvoice_square_1 60, 0, 0, 2, 0, 0, 15, 0\n'; gr('sound/voicegroups/luta.inc','voice_group luta\n'+''.join(V)+q*(128-len(V)))
    B=le('sound/voicegroups/drumsets/brasil_bateria.inc').split('\n'); B[0]='voice_group luta_bateria, 36'
    nr=lambda k,p,s,e:f'\tvoice_directsound_no_resample {k}, {p}, DirectSoundWaveData_{s}, {e}'
    B[1+49-36]=nr(60,64,'trinity_cymbal_crash','255, 235, 0, 231'); B[1+45-36]=nr(56,44,'sd90_ambient_tom','255, 0, 255, 235'); B[1+47-36]=nr(62,84,'sd90_ambient_tom','255, 0, 255, 235')
    gr('sound/voicegroups/drumsets/luta_bateria.inc','\n'.join(B))
    t=le('sound/voice_groups.inc')
    if 'luta.inc' not in t: gr('sound/voice_groups.inc',t.rstrip('\n')+'\n.include "sound/voicegroups/drumsets/luta_bateria.inc"\n.include "sound/voicegroups/luta.inc"\n')
    # escolha da música
    t=le('src/pokemon.c')
    if 'sLutaVez' not in t:
        f=lambda n,l:f'static const u16 {n}[] = {{ '+', '.join('MUS_LUTA_'+a.upper() for a in l.split())+' };\n'
        novo='''// Músicas de batalha: uma lista para cada tipo de luta; a vez anda a cada batalha..
static EWRAM_DATA u8 sLutaVez = 0;

'''+f('sLutasSelvagens','capoeira briga caatinga dragao')+f('sLutasTreinadores','montagem capoeira galope dragao briga')+f('sLutasProgresso','tango tango montanha')+f('sLutasLendarios','tocata montanha')+f('sLutasElite','quinta tocata')+'''
#define LUTA(lista) (lista[sLutaVez % ARRAY_COUNT(lista)])

static void ProximaMusicaDeLuta(void)
{
    sLutaVez++;
}

'''
        t=t.replace('u16 GetBattleBGM(void)\n',novo+'u16 GetBattleBGM(void)\n',1)
        a=t.index('u16 GetBattleBGM(void)\n'); b=t.index('void PlayBattleBGM(void)',a); g=t[a:b]
        for x,y in (('MUS_VS_AQUA_MAGMA_LEADER','MUS_LUTA_MONTANHA'),('MUS_VS_AQUA_MAGMA','LUTA(sLutasProgresso)'),('MUS_VS_GYM_LEADER','MUS_LUTA_VALQUIRIAS'),('MUS_VS_CHAMPION','MUS_LUTA_FINAL'),('MUS_VS_RIVAL','MUS_LUTA_PASSINHO'),('MUS_VS_ELITE_FOUR','LUTA(sLutasElite)'),('MUS_RG_VS_LEGEND','LUTA(sLutasLendarios)'),('MUS_VS_REGI','MUS_LUTA_TOCATA'),('MUS_VS_FRONTIER_BRAIN','MUS_LUTA_QUINTA'),('MUS_VS_TRAINER','LUTA(sLutasTreinadores)'),('MUS_VS_WILD','LUTA(sLutasSelvagens)')): g=re.sub(r'return '+x+';','return '+y+';',g)
        t=t[:a]+g+t[b:]
        t=t.replace('    PlayBGM(GetBattleBGM());','    ProximaMusicaDeLuta();\n    PlayBGM(GetBattleBGM());',1)
        t=t.replace('        PlayNewMapMusic(GetBattleBGM());','    {\n        ProximaMusicaDeLuta();\n        PlayNewMapMusic(GetBattleBGM());\n    }'); gr('src/pokemon.c',t)
