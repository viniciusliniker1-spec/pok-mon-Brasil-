"""musica_ds.py: leva a trilha brasileira do GBA (55 temas regionais e 13 de batalha) para o som do DS.
Lê GBA=/home/user/pokemon-brasil; grava res/sound (SEQ, BANK, WAVARC, pl_sound_data.json) e include/data/musica_regional.h. Pode rodar de novo."""
import os,re,struct,json,wave,glob,sys,math
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lemid import le
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; G=os.environ.get('GBA','/home/user/pokemon-brasil')+'/'
def R(p): return open(p,encoding='utf8').read()
def W(p,t):
    if not os.path.exists(p) or R(p)!=t: open(p,'w',encoding='utf8').write(t)
# ---------------------------------------------------------------- amostras
ond=[]; ARQS=['WAVE_ARC_BRASIL']; BAT=False
def abre(a,bat):
    global Dw,BAT; BAT=bat; ond.clear(); CAC.clear(); Dw=D+f'res/sound/WAVARC/{a}/'; os.makedirs(Dw,exist_ok=True)
    for f in glob.glob(Dw+'*.wav'): os.remove(f)
CAC={}
def grava(x,taxa,laco):
    x=np.clip(np.round(x),-32768,32767).astype('<i2').tobytes(); smpl=b''
    if laco: smpl=struct.pack('<9I',0,0,int(1e9/taxa),60,0,0,0,1,0)+struct.pack('<6I',0,0,laco[0],laco[1],0,0); smpl=b'smpl'+struct.pack('<I',len(smpl))+smpl
    t=round(taxa); f=b'fmt '+struct.pack('<IHHIIHH',16,1,1,t,t*2,2,16); c=b'WAVE'+f+b'data'+struct.pack('<I',len(x))+x+smpl
    n=len(ond); d=b'RIFF'+struct.pack('<I',len(c))+c; p=Dw+f'{n:03}.wav'
    if not os.path.exists(p) or open(p,'rb').read()!=d: open(p,'wb').write(d)
    ond.append(len(x)//4); return n
def amostra(nome,fixa=False):
    if (nome,fixa) in CAC: return CAC[nome,fixa]
    d=open(G+f'sound/direct_sound_samples/{nome}.bin','rb').read(); _,st,fr,ini,tam=struct.unpack('<HHIII',d[:16]); x=np.frombuffer(d[16:16+tam],'i1').astype(float)*256
    taxa=13379 if fixa else fr/1024; laco=bool(st&0x4000)
    # muda a taxa (o DS não suaviza a amostra) e deixa o laço com um número redondo de blocos
    m=2 if taxa<16000 and tam<(0 if BAT else 1400) else 1
    def reamostra(y,raz,n):
        o=np.empty(n); y=np.concatenate([np.zeros(16),y,np.zeros(32)]); j=np.arange(-15,17); han=lambda u:np.where(abs(u)<16,.5+.5*np.cos(np.pi*u/16),0)
        for i0 in range(0,n,4096):
            q=np.arange(i0,min(n,i0+4096))/raz; b=np.floor(q).astype(int); fr_=(q-b)[:,None]; u=j-fr_; o[i0:i0+len(q)]=(y[np.minimum(b[:,None]+j+16,len(y)-1)]*np.sinc(u)*han(u)).sum(1)
        return o
    if laco:
        L=tam-ini; Ln=max(16,round(L*m/16)*16); raz=Ln/L; a=math.ceil(ini*raz/16)*16; ext=np.concatenate([x]+[x[ini:]]*(math.ceil(64/L)+2)); r=grava(reamostra(ext,raz,a+Ln),taxa*raz,(a,a+Ln))
    else:
        n=math.ceil(tam*m/16)*16; r=grava(reamostra(x,m,n),taxa*m,None)
    print('  ',nome,'laço' if laco else '',ond[r]//1024,'KB',round(taxa))
    CAC[nome,fixa]=r; return r
def ruido():
    rng=np.random.default_rng(7); x=rng.normal(0,1,1200); x=np.diff(x,prepend=0); x*=np.exp(-np.arange(1200)/260); return grava(x/abs(x).max()*11000,22000,None)
# ---------------------------------------------------------------- envelope: GBA -> DS
def taxa_ds(db_quadro):
    if db_quadro<=0: return 0
    v=db_quadro/3.2*1280; best=min(range(127),key=lambda x:abs((x*2+1 if x<50 else 0x1E00/(126-x) if x<126 else 0x3C00)-v)); return best
def env(a,d,s,r):
    q=lambda v:0 if v>=256 or v==0 else 20*math.log10(256/v)
    dec=taxa_ds(q(d)) if d else 127
    return 127,(dec if s<255 else 127),round(127*math.sqrt(s/255)),(127 if r==0 else taxa_ds(q(r)))
def voz(l,pan=64):
    m=re.search(r'DirectSoundWaveData_(\w+), (\d+), (\d+), (\d+), (\d+)',l); fixa='no_resample' in l
    e=env(*map(int,m.groups()[1:])); return amostra(m[1],fixa),1,e
SPLIT={'trumpet':[65,83,127],'strings':[68,80,127],'tuba':[41,127],'french_horn':[65,127]}
def usadas(mid):
    """{instrumento: notas} de uma partitura"""
    u={}
    for ev in le(mid)[1]:
        pr=None
        for e in ev:
            if e[1]==12: pr=e[3][0]
            if e[1]==9 and e[3][1]: u.setdefault(pr,set()).add(e[3][0])
    return u
def banco(nome,vg,drum,usa=None):
    V=[l.strip() for l in R(G+f'sound/voicegroups/{vg}.inc').split('\n')[1:] if l.strip()]; B=[l.strip() for l in R(G+f'sound/voicegroups/drumsets/{drum}.inc').split('\n')[1:] if l.strip()]; o=[]; dr=[]; nulos=[]
    for i,l in enumerate(V[:24 if usa else 16]):
        if usa is not None and i not in usa:
            if i<max(usa): nulos.append(f'{i}, NULL')
            continue
        if 'keysplit_all' in l:
            linhas=[]
            for k in range(36,82):
                b=B[k-36] if k-36<len(B) else ''
                m=re.match(r'voice_directsound_no_resample (\d+), (\d+)',b)
                if m and (usa is None or k in usa[i]): w,arc,e=voz(b); linhas.append(f'\t1, {w}, {arc}, {k}, {e[0]}, {e[1]}, {e[2]}, {e[3]}, {m[2]}')
                else: linhas.append(f'\t1, {RU}, 1, {k}, 127, 127, 127, 120, 64')
            dr=[f'{i}, Drums, 36, 81']+linhas; o+=dr
        elif 'keysplit ' in l:
            k=re.search(r'keysplit_(\w+)',l)[1]; L=[x.strip() for x in R(G+f'sound/voicegroups/keysplits/{k}.inc').split('\n') if 'directsound' in x]; s=SPLIT[k]; o.append(f'{i}, Keysplit, '+', '.join(map(str,s+[0]*(8-len(s)))))
            if usa is not None:   # so as faixas tocadas; as outras repetem a vizinha
                q=[next(a for a,z in enumerate(s) if n<=z) for n in usa[i]]; L=[L[min(q,key=lambda b:abs(a-b))] for a in range(len(L))]
            for x in L: w,arc,e=voz(x); o.append(f'\t1, {w}, {arc}, 60, {e[0]}, {e[1]}, {e[2]}, {e[3]}, 64')
        elif 'directsound' in l: w,arc,e=voz(l); o.append(f'{i}, Single, {w}, {arc}, 60, {e[0]}, {e[1]}, {e[2]}, {e[3]}, 64')
        else: o.append(f'{i}, PSG1, {3 if i==5 else 1}, 0, 60, 127, 92, 66, 120, 64')
    b='\r\n'.join(nulos+o)+'\r\n'; q=D+f'res/sound/BANK/{nome}.txt'   # o nitrosfx exige CRLF
    if not os.path.exists(q) or open(q,'rb').read()!=b.encode(): open(q,'wb').write(b.encode())
def fecha(AQ):
    W(Dw+'meson.build',f"{AQ} = custom_target('{AQ}.swar',\n    input: [ files([\n"+''.join(f"        '{i:03}.wav',\n" for i in range(len(ond)))+f"    ]),],\n    output: '{AQ}.swar',\n    command: [\n        nitrosfx_exe,\n        '@CURRENT_SOURCE_DIR@', '@OUTPUT0@',\n    ],\n)\n")
    print(AQ,len(ond),'amostras',sum(ond)//1024,'KB')
abre('WAVE_ARC_BRASIL',False); RU=ruido(); banco('BANK_BGM_BRASIL','brasil','brasil_bateria'); fecha('WAVE_ARC_BRASIL')
# ---------------------------------------------------------------- partituras
def var(n):
    b=[n&127]; n>>=7
    while n: b.append(n&127|128); n>>=7
    return bytes(b[::-1])
raiz=lambda v,k=1:max(1,min(127,round(127*math.sqrt(min(1,v*k/127)))))
def seq(arq,nome):
    div,T=le(arq); assert div==48; ini=0; tempo=None
    for ev in T:
        for e in ev:
            if e[1]=='meta' and e[2]==6: 
                if e[3]==b'[': ini=e[0]
                if e[3]==b']': fim=e[0]
            if e[1]=='meta' and e[2]==0x51: tempo=e[3]
    out=[]
    for ev in T:
        ns=[e for e in ev if e[1]==9 and e[3][1]]
        if not ns: continue
        n=len(out); ch=n; prog=next(e[3][0] for e in ev if e[1]==12); q=[(0,0,bytes([0xB0|ch,127,0]))]
        if n==0: q.append((0,1,b'\xff\x51\3'+tempo))
        psg=prog in(5,7)
        for e in ev:
            if e[1]==12: q.append((e[0],2,bytes([0xC0|ch,e[3][0]])))
            elif e[1]==11 and e[3][0]==7: q.append((e[0],3,bytes([0xB0|ch,7,raiz(e[3][1],.42 if psg else 1)])))
            elif e[1]==11 and e[3][0]==10: q.append((e[0],3,bytes([0xB0|ch,10,e[3][1]])))
            elif e[1]==9 and e[3][1] and e[0]<fim: q.append((e[0],6,bytes([0x90|ch,e[3][0],raiz(e[3][1])])))
            elif e[1]==8 or e[1]==9: q.append((min(e[0],fim),4,bytes([0x80|ch,e[3][0],0])))
        q.append((ini,5,b'\xff\1\7LABEL'+b'%02X'%n)); q.append((fim,9,b'\xff\1\6JUMP'+b'%02X'%n))
        d=b''; t=0
        for a,_,b in sorted(q,key=lambda z:(z[0],z[1])): d+=var(a-t)+b; t=a
        d+=b'\0\xff\x2f\0'; out.append(b'MTrk'+struct.pack('>I',len(d))+d)
    b=b'MThd'+struct.pack('>IHHH',6,1,len(out),48)+b''.join(out); p=D+f'res/sound/SEQ/{nome}.mid'
    if not os.path.exists(p) or open(p,'rb').read()!=b: open(p,'wb').write(b)
h=R(G+'include/constants/songs.h'); num=lambda pre:[a for a,_ in sorted(re.findall(r'#define '+pre+r'(\w+)\s+(\d+) //',h),key=lambda x:int(x[1]))]
BR=num('MUS_BR_'); LU=num('MUS_LUTA_'); print(len(BR),'temas',len(LU),'lutas')
for n in BR: seq(G+f'sound/songs/midi/mus_br_{n.lower()}.mid','SEQ_BR_'+n)
for n in LU:   # cada luta tem o seu banco: a memoria de som da batalha e curta
    seq(G+f'sound/songs/midi/mus_luta_{n.lower()}.mid','SEQ_LUTA_'+n); a='WAVE_ARC_LUTA_'+n; ARQS.append(a)
    abre(a,True); RU=ruido(); banco('BANK_BGM_LUTA_'+n,'luta','luta_bateria',usadas(D+f'res/sound/SEQ/SEQ_LUTA_{n}.mid')); fecha(a)
# ---------------------------------------------------------------- registro
P=D+'res/sound/pl_sound_data.json'; J=json.loads(R(P))
for i,(n,v,b,pl) in enumerate([('SEQ_BR_'+n,92,'BANK_BGM_BRASIL','PLAYER_FIELD') for n in BR]+[('SEQ_LUTA_'+n,88,'BANK_BGM_LUTA_'+n,'PLAYER_BGM') for n in LU]):
    assert J['seqInfo'][1227+i]['name'] in('',) or J['seqInfo'][1227+i]['name'].startswith(('SEQ_BR_','SEQ_LUTA_'))
    J['seqInfo'][1227+i]=dict(name=n,fileName=n+'.sseq',bank=b,volume=v,channelPriority=30,playerPriority=64,player=pl)
LIVRE=[i for i in range(700,746) if J['bankInfo'][i]['name'] in('','BANK_BGM_BRASIL') or 'LUTA' in J['bankInfo'][i]['name']][::-1]; assert len(LIVRE)>=len(ARQS)
for i in LIVRE+[746]: J['wavarcInfo'][i]=dict(name=''); J['bankInfo'][i]=dict(name='')
for i,AQ in zip(LIVRE,ARQS): n=AQ.replace('WAVE_ARC_','BANK_BGM_'); J['wavarcInfo'][i]=dict(name=AQ,fileName=AQ+'.swar'); J['bankInfo'][i]=dict(name=n,fileName=n+'.sbnk',waves=['WAVE_ARC_BASIC',AQ,'',''])
W(P,json.dumps(J,ensure_ascii=False,indent='\t')+'\n')
def poe(p,anc,linhas):
    t=R(D+p)
    novo=[l for l in linhas if l not in t]
    if novo: assert anc in t; W(D+p,t.replace(anc,''.join(novo)+anc,1))
poe('res/sound/SEQ/meson.build',"    'SEQ_BADGE.mid',\n",[f"    'SEQ_BR_{n}.mid',\n" for n in BR]+[f"    'SEQ_LUTA_{n}.mid',\n" for n in LU])
poe('res/sound/BANK/meson.build',"    'BANK_BGM_DEMO01.txt',\n",["    'BANK_BGM_BRASIL.txt',\n",*[f"    'BANK_BGM_LUTA_{n}.txt',\n" for n in LU]])
poe('res/sound/WAVARC/meson.build',"subdir('WAVE_ARC_BGM_OPEND')\n",[f"subdir('{a}')\n" for a in ARQS])
poe('res/sound/meson.build',"        copy_gen.process(WAVE_ARC_BGM_OPEND),\n",[f"        copy_gen.process({a}),\n" for a in ARQS])
# ---------------------------------------------------------------- que lugar toca o quê
REG=dict(SE='pal_park cafe trophy_garden twinleaf sandgem jubilife hearthome sunyshore lake_verity verity amity route_201 route_202 route_208 route_213 route_219 route_220 route_221 route_222 route_223 poketch jubilife_tv pokemon_research contest poffin vista trainers_school global',
NE='battleground stark_mountain oreburgh canalave veilstone fight_area survival battle_ route_203 route_207 route_215 route_218 route_225 route_226 route_227 route_228 route_224 iron_island mining',
CO='flower_ footstep restaurant route_210_grandma sendoff spring_path floaroma solaceon resort pokemon_day_care villa route_204 route_209 route_210_south route_229 route_230 fuego valley_windworks seabreak pokemon_league',
SU='pastoria snowpoint lake_valor lake_acuity valor acuity grand_lake route_212 route_214 route_216 route_217 pokemon_mansion',
NO='eterna celestic route_205 route_206 route_210_north route_211 cycle_shop rotoms')
ordem=['SE','NE','CO','SU','NO']; mapa=json.loads('{}'); ini={}
reg=re.findall(r'primeira = MUS_BR_(\w+);\s+total = (\d+);',R(G+'src/overworld.c')); tot={r:(BR.index(a),int(n)) for r,(a,n) in zip(ordem,reg)}; print(tot)
TROCA=re.compile(r'SEQ_(CITY0\d|CITY11|TOWN0\d|ROAD_\w+?)_D_sseq')
H=[]; lug={}
for f in sorted(glob.glob(D+'res/field/maps/*/header.json')):
    m=f.split('/')[-2]; mu=json.load(open(f))['musicDay']
    if not TROCA.match(mu): continue
    c=max(((len(k),r,k) for r,l in REG.items() for k in l.split() if m.startswith(k)),default=None)
    if not c:
        if not m.startswith('unknown') and not m.startswith('unused'): print('sem região:',m,mu)
        continue
    a,n=tot[c[1]]; x=lug.setdefault(c[2],len([1 for v in lug if lug[v][0]==c[1]]) if 0 else (c[1],sum(1 for v in lug.values() if v[0]==c[1]))); H.append((m,ordem.index(c[1]),(x[1]*3)%n))
W(D+'include/data/musica_regional.h','// Gerado por ferramentas/musica_ds.py: a trilha de cada canto de Pindorama\nstatic const struct {\n    u16 primeira;\n    u16 total;\n} sTrilhas[] = {\n'+''.join(f'    {{ SEQ_BR_{BR[tot[r][0]]}_sseq, {tot[r][1]} }}, // {r}\n' for r in ordem)+'};\n\nstatic const struct {\n    u16 mapa;\n    u8 trilha;\n    u8 faixa;\n} sMusicaDoLugar[] = {\n'+''.join(f'    {{ MAP_HEADER_{m.upper()}, {r}, {i} }},\n' for m,r,i in H)+'};\n')
print(len(H),'mapas com música regional')
