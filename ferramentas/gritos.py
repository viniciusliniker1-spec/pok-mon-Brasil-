# gritos.py: sintetiza um grito próprio para cada Pokémon de Pindorama (nada copiado: tudo gerado por oscilador, ruído e formantes)
import numpy as np,re,os,wave,sys
from scipy.signal import lfilter
G=os.environ.get('JOGO','/home/user/pokemon-brasil')+'/'; SR=13379
V=dict(a=((800,120),(1250,160)),e=((480,90),(1900,180)),i=((300,70),(2300,200)),o=((460,90),(880,120)),u=((320,70),(720,110)),n=())
def curva(p,n):
    p=np.atleast_1d(np.array(p,float)); return np.interp(np.linspace(0,1,n),np.linspace(0,1,len(p)),p)
def s(d,f,w='s',v='a',k=1.,am=None,fm=None,nz=0.,at=.01,q=1.2,dr=1.5,vol=1.):
    """d segundos; f contorno em Hz; w onda (s serra, p pulso, t triângulo, f sino, n ruído); v vogais em sequência; k tamanho da boca;
    am=(Hz,prof) aspereza; fm=(Hz,semitons) vibrato; nz ruído; at ataque; q queda; dr saturação"""
    n=int(d*SR); t=np.arange(n)/SR; F=np.exp(curva(np.log(np.atleast_1d(f)),n))
    if fm: F=F*2**(fm[1]/12*np.sin(2*np.pi*fm[0]*t))
    ph=np.cumsum(F)/SR; x=ph%1
    o={'s':2*x-1,'p':np.where(x<.3,1.,-1.),'t':4*abs(x-.5)-1,'f':np.sin(2*np.pi*ph+2.2*np.exp(-3*t/d)*np.sin(2*np.pi*ph*2.76)),'n':R.uniform(-1,1,n)}[w]
    o=o*(1-nz)+nz*R.uniform(-1,1,n)
    if am: o=o*(1-am[1]*(.5+.5*np.sign(np.sin(2*np.pi*am[0]*t))*np.abs(np.sin(2*np.pi*am[0]*t))**.5))
    if v!='n':                                                              # filtro de boca, passando de vogal em vogal
        y=np.zeros(n)
        for c,vv in enumerate(v):
            m=np.zeros(n)
            for fr,b in V[vv]:
                fr=min(fr*k,SR*.45); r=np.exp(-np.pi*b*1.3/SR); m+=lfilter([1-r],[1,-2*r*np.cos(2*np.pi*fr/SR),r*r],o)
            pos=np.linspace(0,max(1,len(v)-1),n) if len(v)>1 else np.zeros(n); y+=m*np.clip(1-abs(pos-c),0,1)
        o=y/(abs(y).max()+1e-9)+.18*o
    e=np.minimum(1,t/at)*(1-t/d)**q; o=np.tanh(o*dr)/np.tanh(dr)*e; return vol*o
def j(*p):
    """emenda; número = silêncio em segundos (negativo sobrepõe)"""
    r=np.zeros(0); g=0
    for q in p:
        if isinstance(q,(int,float)): g=int(q*SR); continue
        i=max(0,len(r)+g); z=np.zeros(max(len(r),i+len(q))); z[:len(r)]+=r; z[i:i+len(q)]+=q; r=z; g=0
    return r
def mix(*p): z=np.zeros(max(map(len,p))); [z.__setitem__(slice(0,len(q)),z[:len(q)]+q) for q in p]; return z
def eco(x,d=.09,g=.45,n=3): m=int(d*SR); z=np.zeros(len(x)+m*n); [z.__setitem__(slice(i*m,i*m+len(x)),z[i*m:i*m+len(x)]+x*g**i) for i in range(n+1)]; return z
def rep(f,n,g): r=[]; [r.extend([f(i),g]) for i in range(n)]; return j(*r)
R=np.random.RandomState(27)
def tudo(): return {
 'Pinhapio':j(s(.1,[900,1500],'p','i',1.2),.03,s(.16,[1200,1700,1000],'p','ie',1.2)),
 'Gralpinha':j(s(.13,[700,1000],'s','a',1.2,am=(55,.6)),.03,s(.28,[1000,1250,650],'s','ae',1.2,am=(60,.6))),
 'Gralhuca':j(s(.2,[520,850],'s','a',am=(48,.7)),.03,s(.62,[820,980,900,430],'s','aea',am=(52,.75),nz=.12,q=.8)),
 'Filhonca':j(s(.12,[500,700],'s','i',1.3),.02,s(.3,[650,820,430],'s','iau',1.3)),
 'Brasonca':s(.6,[230,360,210],'s','uaa',am=(32,.6),nz=.15,q=.8),
 'Oncalor':j(s(.28,[90,130],'s','o',.85,am=(24,.8),nz=.2,at=.05,q=.3),-.04,s(.85,[150,230,190,85],'s','oaao',.85,am=(27,.75),nz=.3,q=.8,dr=3)),
 'Mangueco':rep(lambda i:s(.06,[420+90*i,250],'p','o',1.3),4,.03),
 'Parabolejo':j(rep(lambda i:s(.05,[300,180],'p','o'),3,.02),s(.4,[380,1100,500],'p','e',fm=(18,3),am=(90,.5))),
 'Manguebit':mix(j(s(.18,[110,75],'s','o',dr=4),.04,s(.18,[110,75],'s','o',dr=4),.04,s(.6,[165,190,70],'s','oa',dr=5,am=(40,.4))),j(.44*1.,s(.55,[1400,300],'p','n',am=(12,.9),vol=.35))),
 'Pombicho':rep(lambda i:s(.13,[330,420,300],'t','u',1.1,am=(28,.7)),2,.04),
 'Pichombo':j(rep(lambda i:s(.12,[260,340,240],'s','u',am=(26,.8)),3,.03),s(.32,[420,560,260],'s','ou',am=(30,.8),nz=.15)),
 'Botinho':rep(lambda i:s(.09,[1500+300*i,2700,1900],'t','n'),3,.03),
 'Botolabia':j(s(.45,[600,1900,1300],'t','n',fm=(7,1.5),at=.06),-.08,s(.5,[1300,900,2100,700],'t','n',fm=(9,2)),-.4,s(.35,1800,'n','i',am=(38,.95),vol=.3)),
 'Mapingor':j(s(.95,[70,120,105,55],'s','oao',.65,am=(17,.7),nz=.35,q=.6,dr=3.5,at=.06)),
 'Boitacha':mix(s(.9,[1500,2500,1200],'n','i',am=(22,.7),at=.12,vol=.6),s(.85,[240,330,170],'s','ae',fm=(6,1.2),at=.05)),
 'Bumbrasa':j(s(.13,[95,60],'f','n',vol=.9),.03,s(.13,[95,60],'f','n',vol=.9),.03,s(.7,[170,235,215,130],'s','uoa',.8,fm=(6,.6),nz=.1,q=.6)),
 'Bondim':j(s(.32,[1568],'f','n',q=2),-.16,s(.45,[1175],'f','n',q=2)),
 'Bondacu':mix(j(s(.25,[65,45],'n','o',.6,dr=3),s(.7,[60,85,45],'s','ou',.6,am=(13,.8),nz=.4,dr=3,q=.7)),j(.0,s(.7,[784],'f','n',q=2,vol=.45))),
 'Equadim':j(s(.25,[400,900],'s','a',nz=.4),s(.4,[2100,1900],'f','n',q=1.6)),
 'Latexim':rep(lambda i:s(.1,[260,620-90*i],'t','u',1.3,at=.02),3,.04),
 'Seringor':mix(s(1.,[95,75,110,60],'s','uou',.7,am=(9,.8),fm=(3,1.5),at=.15,q=.6),s(.8,3000,'n','n',am=(31,.97),vol=.15)),
 'Guampare':j(s(.35,[300,520,340,600],'t','u',1.1,am=(19,.9)),.02,s(.3,[380,300],'s','ae')),
 'Acaito':j(s(.07,[800,500],'p','e',1.4),.02,s(.07,[900,600],'p','i',1.4),.02,s(.18,[700,1100,900],'p','ia',1.4,am=(34,.7))),
 'Tucacai':j(rep(lambda i:s(.09,[520,380],'s','o',am=(70,.6),nz=.2),3,.05),s(.4,[620,700,310],'s','ao',am=(75,.7),nz=.2)),
 'Mandalouro':mix(s(1.,[523],'f','n',q=1.6),s(1.,[784],'f','n',q=1.8,vol=.6),j(.12*1.,s(.8,[1046,1040],'f','n',fm=(5,.3),vol=.5))),
 'Gingabau':j(s(.16,[196,185],'f','a',q=2),.02,s(.1,[220],'f','a',q=2),.02,s(.1,[220],'f','a',q=2),.02,s(.45,[185,262,250],'f','oa',q=1.2,am=(44,.3))),
 'Jangadim':j(s(.35,[600],'n','u',at=.2,q=.5,vol=.6),-.1,s(.55,[180,300,270,190],'s','oia',.9,fm=(5,.5))),
 'Catassal':mix(s(1.05,2000,'n','u',am=(4.2,.95),at=.1,q=.6),s(1.,[140,165,120],'s','o',.7,am=(8.4,.7),vol=.8)),
 'Bilrenda':j(rep(lambda i:s(.035,[1900-160*(i%3),1500],'t','n'),7,.018),s(.3,[2300,3100],'f','n',vol=.7)),
 'Guerrespelho':j(s(.1,[2093],'f','n'),-.02,s(.1,[1568],'f','n'),-.02,s(.55,[330,494,440],'p','ea',fm=(6,.5))),
 'Estanchama':mix(s(.75,[700,2600],'n','i',at=.3,q=.5,vol=.7),j(s(.55,[350,1700],'p','n',am=(63,.7),vol=.5),s(.14,[180,50],'n','a',dr=4,vol=1.3))),
 'Curupiro':j(s(.42,[900,1900,2100],'t','n',at=.05,q=.4),.03,s(.55,[260,480,200],'s','uia',am=(33,.5),nz=.15)),
 'Iarapema':mix(s(1.25,[523,784,698,880,587],'t','a',fm=(5.5,.45),at=.12,q=.6),s(1.2,[262,392,349,440,294],'s','ou',fm=(5.5,.45),at=.15,q=.6,vol=.5)),
 'Sacirol':j(s(.5,[700,2500,900],'n','i',am=(11,.6),at=.12,q=.5),-.25,s(.5,[1500,2300,1300,2500],'t','n',q=.6),-.05,rep(lambda i:s(.07,[620-70*i,430],'p','a',1.2),3,.03)),
 'Roraipo':j(s(.14,[150,110],'s','o',am=(38,.8)),.08,s(.45,[130,160,95],'s','ou',.8,am=(36,.8))),
 'Cupiluz':mix(s(.7,[120,150,120],'s','n',am=(60,.8),vol=.6),rep(lambda i:s(.06,[1800+250*i],'t','n'),6,.05)),
 'Sousinho':j(s(.12,[420,560],'s','a',1.2,nz=.1),.03,s(.32,[380,600,320],'s','aeo',1.15,am=(29,.6))),
 'Sousauro':j(s(1.15,[120,310,280,75],'s','aeao',.7,am=(21,.7),nz=.35,q=.7,dr=4)),
 'Pintuvara':mix(s(1.,[110,165,98],'t','uou',.8,fm=(4,1),at=.15,q=.6),j(.1*1.,s(.8,1200,'n','o',am=(7,.95),vol=.35))),
 'Panelaro':j(s(.08,[210,170],'f','n'),.03,s(.7,[140,190,120],'t','ou',.8,am=(15,.9),nz=.12),-.3,s(.4,2400,'n','i',at=.15,vol=.4)),
 'Guarazinho':j(s(.09,[800,1000],'s','a',1.3,nz=.1),.05,s(.2,[700,1100,900],'s','au',1.3)),
 'Guaraplano':j(s(.18,[430,330],'s','a',am=(40,.6),nz=.2),.06,s(.8,[380,640,620,430],'t','ou',fm=(5,.4),at=.08,q=.6)),
 'Varginix':mix(s(.9,[700,1300,500,1500,900],'t','n',fm=(27,2),at=.08,q=.5),s(.85,[90],'p','n',am=(13,.8),vol=.3)),
 'Capivaro':j(s(.1,[620,900],'t','i',1.2),.04,s(.1,[640,950],'t','i',1.2),.06,s(.45,[210,230,170],'t','oa',am=(18,.6))),
 'Aeroara':mix(s(1.35,[170,420,390,520,140],'s','oaeao',.8,am=(16,.5),nz=.15,q=.5,dr=3,at=.08),s(1.35,1500,'n','u',at=.4,q=.5,vol=.5),s(1.3,[340,840,780,1040,280],'t','n',fm=(6,.5),at=.1,vol=.35)),
 'Assaltomon':j(rep(lambda i:s(.1,[70,150+25*i],'s','o',dr=4,nz=.15,am=(45,.5)),2,.02),s(.6,[90,260,200,330],'s','oa',dr=4,nz=.12,am=(60,.5),q=.4),-.05,s(.1,[1250,1150],'p','n'),.02,s(.12,[1250,1150],'p','n')),
 'Noion':j(s(.09,[500,1400],'p','e',am=(90,.8)),.05,rep(lambda i:s(.06,[900+R.randint(-250,400),500],'s','i',1.2,nz=.3),4,.025),s(.35,[600,1300,400,900],'s','eaa',1.1,am=(70,.7),nz=.2)),
 'Redengo':j(s(.75,[130,150,165,150],'s','uu',.8,am=(22,.7),nz=.15,at=.3,q=.25),.06,s(.5,[260,300,180],'t','oa',at=.05)),
}
def mega(x,b):                                                              # mega: o mesmo grito, mais grave, longo e com eco
    n=len(x); m=int(n*1.18); y=np.interp(np.linspace(0,n-1,m),np.arange(n),x); return eco(mix(y,b),.07,.4,2)
def monta():
    T=tudo(); T['GralhucaMega']=mega(T['Gralhuca'],s(.8,[210,300,150],'s','ao',am=(26,.6),vol=.6)); T['OncalorMega']=mega(T['Oncalor'],s(1.2,[60,85,42],'s','o',.6,am=(14,.8),nz=.3,vol=.7)); 
    for k,b in dict(Boitacha=s(1.,[110,150,80],'s','oa',.7,am=(19,.7),nz=.2,vol=.6),Bumbrasa=s(.9,[82,110,60],'s','ou',.6,am=(12,.7),vol=.7),Botolabia=s(1.1,[300,600,450],'t','ua',fm=(5,.6),vol=.6),Capivaro=s(.9,[98,120,85],'t','ou',.7,am=(10,.6),vol=.7),Seringor=s(1.1,[48,70,42],'s','o',.6,am=(8,.8),nz=.4,vol=.7),Assaltomon=s(.9,[55,140,200],'s','o',dr=4,am=(48,.6),vol=.6),Redengo=s(1.,[90,130,80],'s','oa',.7,am=(16,.7),nz=.2,vol=.7),Sousauro=s(1.2,[50,95,38],'s','oa',.55,am=(12,.8),nz=.4,vol=.8)).items(): T[k+'Mega']=mega(T[k],b)
    T['ManguebitMega']=mega(T['Manguebit'],s(.9,[2200,400,1800],'p','n',am=(17,.9),vol=.3)); return T
def norm(x):
    x=x-np.convolve(x,np.ones(201)/201,'same'); x=x/abs(x).max(); x=np.tanh(1.6*x); x/=abs(x).max(); n=min(150,len(x)); x[-n:]*=np.linspace(1,0,n); return x
esp=lambda n:re.sub(r'(?<=[a-z])Mega$','_Mega',n).upper()
if __name__=='__main__':
    T={k:norm(v) for k,v in monta().items()}; D=G+'sound/direct_sound_samples/cries/'
    for k,x in T.items():
        w=wave.open(D+'br_'+k.lower()+'.wav','wb'); w.setparams((1,1,SR,0,'NONE','')); w.writeframes(np.clip(x*112+128,1,255).astype(np.uint8).tobytes()); w.close()
    def troca(f,pares):
        t=open(G+f).read()
        for a,b in pares:
            if b.strip() not in t: assert t.count(a)==1,(f,a,t.count(a)); t=t.replace(a,b+a if a!='$' else t)
        open(G+f,'w').write(t)
    troca('include/constants/cries.h',[('    CRY_COUNT,\n',''.join(f'    CRY_{esp(k)},\n' for k in T))])
    t=open(G+'sound/cry_tables.inc').read()
    if 'Cry_Pinhapio' not in t:
        for mac in('cry','cry_reverse'):
            a=f'\t{mac} Cry_Pecharunt\n.endif @ P_FAMILY_PECHARUNT\n'; assert t.count(a)==1; t=t.replace(a,a+''.join(f'\t{mac} Cry_{k}\n' for k in T))
        open(G+'sound/cry_tables.inc','w').write(t)
    t=open(G+'sound/direct_sound_data.inc').read()
    if 'Cry_Pinhapio' not in t:
        t=t.rstrip('\n')+'\n\n@ gritos dos Pokémon de Pindorama (ferramentas/gritos.py)\n'+''.join(f'\t.align 2\nCry_{k}::\n.if TESTING == FALSE\n\t.incbin "sound/direct_sound_samples/cries/br_{k.lower()}.bin"\n.endif\n\n' for k in T); open(G+'sound/direct_sound_data.inc','w').write(t)
    ns={esp(k) for k in T}; fe=set()
    for f in('brasil','brasil2','brasil3','brasil4'):
        p=G+f'src/data/pokemon/species_info/{f}.h'; t=open(p).read(); P=re.split(r'(?m)^(?=\s*\[SPECIES_)',t)
        for i,b in enumerate(P):
            m=re.match(r'\s*\[SPECIES_(\w+)\]',b)
            if m and m[1] in ns: P[i],n=re.subn(r'\.cryId = \w+,( // provisório)?',f'.cryId = CRY_{m[1]},',b); fe|={m[1]} if n else set()
            elif m: print('sem grito próprio:',m[1],re.search(r'cryId = \w+',b))
        open(p,'w').write(''.join(P))
    print(len(T),'gritos;',sum(map(len,T.values()))//1024,'KB sem comprimir; faltou',ns-fe,'| duração',{k:round(len(v)/SR,2) for k,v in T.items() if len(v)/SR>1.4})
