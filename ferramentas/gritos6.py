# gritos6.py: gritos dos Pokémon do lote 6 (mesmo sintetizador do gritos.py)
import re,wave,numpy as np
import gritos as g
from gritos import s,j,mix,eco,rep,norm,G,SR
g.R=R=np.random.RandomState(100)
def novos(): return {
 'Caramelim':j(s(.09,[700,1100,800],'s','a',1.2),.05,s(.09,[720,1150,820],'s','a',1.2),.05,s(.3,[900,1300,700],'t','iu',1.2)),
 'Caramelord':j(s(.14,[300,480,260],'s','a',.9,nz=.15),.05,s(.14,[320,500,270],'s','a',.9,nz=.15),.04,s(.6,[260,520,480,200],'s','aou',.85,am=(24,.4),nz=.15)),
 'Gatonet':mix(s(.7,[600,1100,900,500],'s','iau',1.2,fm=(6,.6)),rep(lambda i:s(.02,3000,'n','i',vol=.6),9,.05)),
 'Boletrevas':mix(rep(lambda i:s(.03,2600,'n','e',vol=.7),7,.045),s(.7,[900,500,1000,420],'t','iu',1.1,fm=(8,1.5),vol=.7)),
 'Orelhudo':j(s(.28,440,'t','u',am=(25,.9)),.12,s(.28,440,'t','u',am=(25,.9)),.05,rep(lambda i:s(.04,[1200,900],'p','i'),3,.02)),
 'Fuscaravelho':j(rep(lambda i:s(.05,[90+12*i,70],'s','o',nz=.4,dr=3),6,.035),s(.12,[420,420],'p','e'),.03,s(.45,[110,190,170],'s','oa',.8,am=(33,.8),nz=.2)),
 'Mandacabra':s(.85,[420,560,540,400],'s','eae',1.0,am=(15,.85),nz=.1),
 'Calangaco':j(s(.12,2200,'n','i',vol=.7),.02,s(.1,[600,900],'p','i'),.03,s(.45,[700,380,520],'s','iau',am=(44,.6),nz=.15)),
 'Sanfolagarta':j(mix(s(.22,523,'s','e',vol=.7),s(.22,659,'s','e',vol=.6)),.03,mix(s(.3,587,'s','e',vol=.7),s(.3,740,'s','e',vol=.6))),
 'Forrobleta':j(*sum([[mix(s(d,f,'s','e',vol=.6),s(d,f*1.26,'s','e',vol=.5),s(d,f*1.5,'s','e',vol=.4)),.02] for d,f in ((.16,440),(.08,494),(.16,587),(.08,494),(.34,659))],[])[:-1]),
 'Fogueirim':j(rep(lambda i:s(.025,2000+300*(i%3),'n','a',vol=.9),7,.04),s(.12,[700,1000],'t','a',1.2),.03,s(.3,[1000,1400,900],'t','ai',1.2)),
 'Pipacerol':j(s(.5,[800,2600,1500],'n','iu',at=.08,q=.6,vol=.8),-.2,s(.35,[1500,2500,1900],'t','i',1.3,fm=(18,.8))),
 'Pirarubi':j(s(.14,[180,70],'s','u',.7,dr=4),.05,s(.7,[140,240,200,100],'s','uo',.7,am=(20,.7),nz=.2,dr=2)),
 'Vitoregia':eco(j(s(.25,[660,784],'t','u',1.1),.02,s(.25,[784,988],'t','u',1.1),.02,s(.45,[988,880],'t','ua',1.1,fm=(5,.4))),.12,.35,2),
 'Guaranolho':rep(lambda i:s(.05,[900+140*i,1400+140*i],'p','i',1.3),8,.02),
 'Tacacao':j(rep(lambda i:s(.06,[240+R.randint(0,200),420],'t','o',1.1),6,.03),s(.4,[500,300,620],'p','eo',am=(60,.7),nz=.15)),
 'Marajoar':s(1.0,[130,180,210,120],'s','uoau',.75,am=(9,.4),nz=.2,at=.12,dr=2.2),
 'Buiuna':eco(mix(s(1.1,[70,120,95,60],'s','uou',.55,am=(12,.5),nz=.3,dr=3),s(1.0,1500,'n','u',at=.3,vol=.35)),.16,.45,2),
 'Queroquente':j(*sum([[s(.1,[1500,2100],'p','e',1.2,nz=.1),.03,s(.13,[2100,1500],'p','eo',1.2,nz=.1),.05] for _ in range(3)],[])[:-1]),
 'Cucabra':j(s(.6,[420,640,520,380],'s','iae',.9,am=(9,.8),nz=.15),.02,rep(lambda i:s(.07,[560-40*i,420-40*i],'s','e',.9,nz=.2),4,.03)),
 'Vinhedor':j(s(.16,[110,70],'n','o',.7,dr=4),.05,s(.16,[120,75],'n','o',.7,dr=4),.05,s(.55,[160,260,210],'s','ou',.8,am=(18,.5),nz=.15,dr=2)),
 'Mulacefa':j(s(.75,[700,1150,900,420],'s','iea',.95,am=(17,.8),nz=.25,dr=1.8),-.25,s(.6,1800,'n','a',at=.1,vol=.6)),
 'Corpisseco':j(rep(lambda i:s(.03,1200+200*i,'n','o',vol=.9),4,.06),s(.8,[190,280,220,130],'s','ou',.75,fm=(3,1.4),nz=.45)),
 'Caiporco':j(rep(lambda i:s(.09,[170,120],'s','u',.85,am=(48,.9),nz=.35,dr=3),3,.04),s(.45,[380,720,500],'s','ie',.95,am=(30,.6),nz=.2)),
 'Matintuba':j(s(.35,[1700,2500],'t','i',1.1),.06,s(.6,[2500,2600,1400],'t','iu',1.1,fm=(7,.6))),
 'Uirapuro':j(*sum([[s(d,[f,f*1.05],'t','i',1.4),.025] for d,f in ((.1,1568),(.1,2093),(.07,1760),(.14,2349),(.07,2093),(.25,2637))],[])[:-1]),
 'Frevolim':j(*sum([[s(d,[f,f*1.02],'p','a',1.1),.015] for d,f in ((.07,784),(.07,880),(.07,988),(.12,1175),(.07,988),(.25,1319))],[])[:-1]),
 'Guaracol':eco(j(s(.2,[200,300],'s','o',.75,nz=.2),-.02,mix(s(1.0,[260,560,620,300],'s','oaao',.75,am=(26,.5),nz=.2,dr=2),s(.9,[784,1175,1175],'t','a',vol=.35))),.12,.4,2),
 'Jaciluna':eco(j(s(.3,[523,784],'t','u'),-.03,mix(s(.9,[784,1175,1047,784],'t','uia',1.0,fm=(4.5,.35)),s(.9,[1568,2349,2093],'t','u',vol=.3))),.15,.5,3),
 'Tupana':eco(j(s(.22,[95,45],'s','o',.6,dr=6,nz=.5),.04,s(.22,[95,45],'s','o',.6,dr=6,nz=.5),.03,mix(s(1.0,[80,150,120,55],'s','oao',.6,am=(14,.6),nz=.5,dr=3),s(.9,600,'n','o',vol=.6))),.14,.45,2),
 'Candangolem':j(s(.25,[60,45],'n','o',.6,dr=4),.02,s(.85,[90,130,110,60],'s','ou',.6,am=(8,.6),nz=.3,q=.7,dr=3)),
 'Pequizouro':j(s(.1,[900,1300],'p','i',1.3),.02,rep(lambda i:s(.035,2600,'n','i',vol=.7),4,.02),s(.22,[1300,800],'p','iu',1.3)),
 'Sucuriaco':mix(s(.95,2400,'n','i',am=(26,.9),at=.1,vol=.55),s(.95,[110,210,170,80],'s','iu',.7,am=(20,.5),dr=2.5)),
 'Carrancudo':j(rep(lambda i:s(.04,700,'n','o',vol=1),3,.05),s(.7,[200,420,380,170],'s','ae',.8,am=(30,.7),nz=.25,dr=2)),
 'Trioeltro':j(*sum([[mix(s(.16,[110,55],'s','o',.6,dr=5),s(.05,3000,'n','i',vol=.5)),.05,s(.07,[700,700],'p','e',vol=.8),.05] for _ in range(2)],[]),mix(s(.45,[440,880],'s','a',am=(12,.7),dr=2),s(.45,[554,1108],'s','a',vol=.6))),
 'Cordelirio':j(rep(lambda i:s(.035,3000,'n','a',vol=.7),4,.03),s(.12,[880,988],'t','e',1.2),.03,s(.12,[988,1175],'t','i',1.2),.03,s(.3,[1175,880],'t','eo',1.2)),
 'Pororocaco':mix(s(1.15,[300,900,1400,500],'n','uoa',at=.35,vol=.8),s(1.05,[90,190,260,110],'s','uoa',.65,am=(16,.5),nz=.3,at=.2,dr=2.5)),
}
if __name__=='__main__':
    T={k:norm(v) for k,v in novos().items()}; D=G+'sound/direct_sound_samples/cries/'
    for k,x in T.items():
        w=wave.open(D+'br_'+k.lower()+'.wav','wb'); w.setparams((1,1,SR,0,'NONE','')); w.writeframes(np.clip(x*112+128,1,255).astype(np.uint8).tobytes()); w.close()
    rd=lambda f:open(G+f).read()
    def wr(f,t): open(G+f,'w').write(t)
    for k in T:
        t=rd('include/constants/cries.h')
        if f'CRY_{k.upper()},' in t: continue
        wr('include/constants/cries.h',t.replace('    CRY_COUNT,\n',f'    CRY_{k.upper()},\n    CRY_COUNT,\n'))
        t=rd('sound/cry_tables.inc')
        for m in('cry','cry_reverse'): i=[x.end() for x in re.finditer(rf'\t{m} Cry_\w+\n',t)][-1]; t=t[:i]+f'\t{m} Cry_{k}\n'+t[i:]
        wr('sound/cry_tables.inc',t); wr('sound/direct_sound_data.inc',rd('sound/direct_sound_data.inc').rstrip('\n')+f'\n\n\t.align 2\nCry_{k}::\n.if TESTING == FALSE\n\t.incbin "sound/direct_sound_samples/cries/br_{k.lower()}.bin"\n.endif\n')
    p='src/data/pokemon/species_info/brasil6.h'; t=rd(p); wr(p,re.sub(r'(\[SPECIES_(\w+)\](?:(?!\n\},).)*?\.cryId = )\w+,[^\n]*',lambda m:f'{m[1]}CRY_{m[2]},',t,flags=re.S)); print(len(T),'gritos')
